import re
import sqlite3
import os
import secrets
import colorsys
from contextlib import closing
from pathlib import Path
from datetime import datetime, timezone, timedelta
import logger as log_cfg

_log = log_cfg.get_logger("spool.db")

# Caminho do banco. Default: data/spool.db ao lado do código. SPOOL_DB_PATH permite
# apontar para outro arquivo (usado pelos testes, que rodam contra um banco temporário).
DB_PATH = Path(os.environ.get("SPOOL_DB_PATH") or (Path(__file__).parent / "data" / "spool.db"))


def get_db():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("PRAGMA foreign_keys=ON")
    return db


# Todas as funções abaixo usam `with closing(get_db()) as db:` — isso garante que a
# conexão seja FECHADA mesmo se a query lançar exceção no meio (sem o closing, um erro
# pulava o db.close() e vazava a conexão, podendo travar a escrita do SQLite em WAL).


# ── Backup / restore (SQLite Online Backup API) ──────────────────────────────
# Usa a API de backup do SQLite, que tira um snapshot consistente (inclui o WAL)
# e respeita o lock — seguro mesmo com a app rodando e conexões por requisição.

def backup_to(dest_path):
    """Copia o conteúdo do DB ativo para dest_path (arquivo .db novo)."""
    src = get_db()
    dst = sqlite3.connect(dest_path)
    try:
        with dst:
            src.backup(dst)
    finally:
        dst.close()
        src.close()


def is_valid_backup_db(path):
    """Confere que `path` é um SQLite com as tabelas essenciais do Spool Control."""
    try:
        con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        try:
            names = {r[0] for r in con.execute(
                "SELECT name FROM sqlite_master WHERE type='table'")}
        finally:
            con.close()
    except Exception:
        _log.error("backup.validation_failed", path=str(path), exc_info=True)
        return False
    return {"users", "filaments", "spools", "settings"}.issubset(names)


def restore_from(src_path):
    """Substitui TODO o conteúdo do DB ativo pelo de src_path (via backup API).
    Valide com is_valid_backup_db() antes de chamar."""
    src = sqlite3.connect(src_path)
    dst = get_db()
    try:
        with dst:
            src.backup(dst)
    finally:
        dst.close()
        src.close()


def init_db():
    DB_PATH.parent.mkdir(exist_ok=True)
    with closing(get_db()) as db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS users (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                username      TEXT    UNIQUE NOT NULL,
                password_hash TEXT    NOT NULL,
                role          TEXT    NOT NULL DEFAULT 'viewer',
                created_at    TEXT    NOT NULL
            );

            CREATE TABLE IF NOT EXISTS spool_models (
                id             INTEGER PRIMARY KEY AUTOINCREMENT,
                name           TEXT    NOT NULL,
                tare_weight_g  REAL    NOT NULL,
                notes          TEXT    NOT NULL DEFAULT '',
                created_at     TEXT    NOT NULL
            );

            CREATE TABLE IF NOT EXISTS filaments (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                brand        TEXT    NOT NULL,
                material     TEXT    NOT NULL,
                family       TEXT    NOT NULL,
                color_hex    TEXT    NOT NULL DEFAULT '',
                translucent  INTEGER NOT NULL DEFAULT 0,
                color_hex2   TEXT    NOT NULL DEFAULT '',
                diameter_mm  REAL    NOT NULL DEFAULT 1.75,
                notes        TEXT    NOT NULL DEFAULT '',
                created_at   TEXT    NOT NULL
            );

            CREATE TABLE IF NOT EXISTS spools (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                filament_id     INTEGER NOT NULL REFERENCES filaments(id),
                spool_model_id  INTEGER REFERENCES spool_models(id),
                custom_tare_g   REAL,
                nominal_weight_g REAL NOT NULL DEFAULT 1000,
                location        TEXT NOT NULL DEFAULT '',
                purchase_date   TEXT NOT NULL DEFAULT '',
                purchase_price  REAL,
                notes           TEXT NOT NULL DEFAULT '',
                active          INTEGER NOT NULL DEFAULT 1,
                created_at      TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS weight_readings (
                id             INTEGER PRIMARY KEY AUTOINCREMENT,
                spool_id       INTEGER NOT NULL REFERENCES spools(id),
                gross_weight_g REAL    NOT NULL,
                tare_weight_g  REAL    NOT NULL,
                net_weight_g   REAL    GENERATED ALWAYS AS (gross_weight_g - tare_weight_g) STORED,
                ts             TEXT    NOT NULL,
                recorded_by    TEXT    NOT NULL DEFAULT '',
                notes          TEXT    NOT NULL DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS settings (
                key   TEXT PRIMARY KEY,
                value TEXT NOT NULL DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS login_log (
                id       INTEGER PRIMARY KEY AUTOINCREMENT,
                ts       TEXT NOT NULL,
                username TEXT NOT NULL,
                ip       TEXT NOT NULL DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS login_failures (
                id       INTEGER PRIMARY KEY AUTOINCREMENT,
                ts       TEXT NOT NULL,
                ip       TEXT NOT NULL DEFAULT '',
                username TEXT NOT NULL DEFAULT ''
            );
            CREATE INDEX IF NOT EXISTS idx_login_failures_ip_ts
                ON login_failures (ip, ts);

            CREATE TABLE IF NOT EXISTS label_queue (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                spool_id  INTEGER NOT NULL UNIQUE REFERENCES spools(id),
                added_at  TEXT    NOT NULL
            );

            -- Códigos de recuperação do 2FA: 8 one-time por usuário, guardados
            -- HASHEADOS (generate_password_hash). used_at != '' marca consumido.
            CREATE TABLE IF NOT EXISTS recovery_codes (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id   INTEGER NOT NULL REFERENCES users(id),
                code_hash TEXT    NOT NULL,
                used_at   TEXT    NOT NULL DEFAULT ''
            );

            -- Passkeys (WebAuthn) como SEGUNDO fator do login. credential_id em
            -- base64url; public_key é o COSE cru devolvido pelo py_webauthn.
            CREATE TABLE IF NOT EXISTS webauthn_credentials (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id       INTEGER NOT NULL REFERENCES users(id),
                credential_id TEXT    NOT NULL UNIQUE,
                public_key    BLOB    NOT NULL,
                sign_count    INTEGER NOT NULL DEFAULT 0,
                name          TEXT    NOT NULL DEFAULT '',
                created_at    TEXT    NOT NULL DEFAULT '',
                last_used_at  TEXT    NOT NULL DEFAULT ''
            );

            -- Web Push: um aparelho = uma inscrição. endpoint é único no mundo (o serviço
            -- de push do navegador o emite); p256dh/auth são as chaves do canal.
            CREATE TABLE IF NOT EXISTS push_subscriptions (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                endpoint   TEXT    NOT NULL UNIQUE,
                p256dh     TEXT    NOT NULL,
                auth       TEXT    NOT NULL,
                user_agent TEXT    NOT NULL DEFAULT '',
                created_at TEXT    NOT NULL DEFAULT '',
                last_ok_at TEXT    NOT NULL DEFAULT ''
            );

            -- Preferências de aviso por usuário. Tudo desligado até o usuário ligar.
            CREATE TABLE IF NOT EXISTS notification_prefs (
                user_id               INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
                low_stock_on          INTEGER NOT NULL DEFAULT 0,
                low_stock_g           INTEGER NOT NULL DEFAULT 200,
                last_spool_on         INTEGER NOT NULL DEFAULT 0,
                weigh_reminder_on     INTEGER NOT NULL DEFAULT 0,
                weigh_reminder_days   INTEGER NOT NULL DEFAULT 7,
                weigh_reminder_last_at TEXT   NOT NULL DEFAULT '',
                out_of_stock_on       INTEGER NOT NULL DEFAULT 0
            );

            -- Rolos para os quais o aviso "rolo acabando" já foi enviado a um usuário (um aviso por
            -- cruzamento do limite; a marca sai quando uma pesagem volta a ficar acima dele).
            CREATE TABLE IF NOT EXISTS low_stock_notified (
                user_id  INTEGER NOT NULL,
                spool_id INTEGER NOT NULL,
                PRIMARY KEY (user_id, spool_id)
            );

            CREATE TABLE IF NOT EXISTS brands (
                name       TEXT PRIMARY KEY,
                domain     TEXT NOT NULL DEFAULT '',
                logo_path  TEXT NOT NULL DEFAULT '',
                updated_at TEXT NOT NULL DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS api_keys (
                integration  TEXT PRIMARY KEY,              -- 'scale' | 'homeassistant'
                label        TEXT NOT NULL DEFAULT '',
                key          TEXT NOT NULL,
                scope        TEXT NOT NULL DEFAULT 'read',  -- 'read' | 'write' (write inclui read)
                enabled      INTEGER NOT NULL DEFAULT 1,
                created_at   TEXT NOT NULL,
                last_used_at TEXT NOT NULL DEFAULT ''
            );

            -- Spoolman-compatible API (routes/spoolman_api.py). `uid` is stored
            -- normalised (hex digits only, uppercase); a tag belongs to ONE spool.
            CREATE TABLE IF NOT EXISTS spool_tags (
                uid        TEXT PRIMARY KEY,
                spool_id   INTEGER NOT NULL REFERENCES spools(id),
                format     TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL
            );

            -- Extra fields: `value` is a JSON-encoded string (Spoolman convention).
            CREATE TABLE IF NOT EXISTS spool_extra (
                spool_id INTEGER NOT NULL REFERENCES spools(id),
                key      TEXT NOT NULL,
                value    TEXT NOT NULL DEFAULT '',
                PRIMARY KEY (spool_id, key)
            );

            CREATE TABLE IF NOT EXISTS filament_extra (
                filament_id INTEGER NOT NULL REFERENCES filaments(id),
                key         TEXT NOT NULL,
                value       TEXT NOT NULL DEFAULT '',
                PRIMARY KEY (filament_id, key)
            );

            CREATE TABLE IF NOT EXISTS extra_fields (
                entity        TEXT NOT NULL,     -- 'spool' | 'filament'
                key           TEXT NOT NULL,
                name          TEXT NOT NULL DEFAULT '',
                field_type    TEXT NOT NULL DEFAULT 'text',
                default_value TEXT NOT NULL DEFAULT '',
                PRIMARY KEY (entity, key)
            );

            INSERT OR IGNORE INTO brands (name)
            SELECT DISTINCT brand FROM filaments WHERE brand != '';

            INSERT OR IGNORE INTO settings (key, value) VALUES
                ('low_stock_threshold_g','200'),
                ('low_stock_pct',        '20'),
                ('low_stock_filament_g', '1000'),
                ('label_width_mm',       '60'),
                ('label_height_mm',      '40'),
                ('currency',             'BRL'),
                ('backup_hour',          '3');
        """)
        # app_base_url é semeado a partir do ambiente (APP_BASE_URL, definido na
        # instalação) — cada usuário roda no próprio servidor, então o QR precisa
        # apontar para a URL pública DELE, nunca para localhost.
        db.execute(
            "INSERT OR IGNORE INTO settings (key, value) VALUES ('app_base_url', ?)",
            (os.environ.get("APP_BASE_URL", "").strip() or "http://localhost:5000",),
        )
        db.commit()

        # Migrations: adiciona colunas que não existiam em versões antigas do schema.
        # ALTER TABLE não suporta IF NOT EXISTS no SQLite — usamos try/except.
        for sql in [
            "ALTER TABLE brands ADD COLUMN domain     TEXT NOT NULL DEFAULT ''",
            "ALTER TABLE brands ADD COLUMN updated_at TEXT NOT NULL DEFAULT ''",
            # Força troca de senha no próximo login (senha inicial/temporária). Default 0
            # para instalações existentes — só vale p/ admins do bootstrap e usuários
            # criados/resetados por um admin a partir desta versão.
            "ALTER TABLE users ADD COLUMN must_change_password INTEGER NOT NULL DEFAULT 0",
            # 2FA opcional (TOTP) por usuário. Segredo em texto (precisa do plaintext
            # p/ validar, mesmo precedente das API keys); off por padrão.
            "ALTER TABLE users ADD COLUMN totp_secret  TEXT    NOT NULL DEFAULT ''",
            "ALTER TABLE users ADD COLUMN totp_enabled INTEGER NOT NULL DEFAULT 0",
            "ALTER TABLE filaments ADD COLUMN color_name TEXT NOT NULL DEFAULT ''",
            # Token de sessão server-side (revogação de cookie — ver app._validate_session).
            # Default '' p/ instalações existentes: na próxima requisição o cookie legado
            # (sem auth_token) não bate e o usuário reloga, recebendo um token gerado.
            "ALTER TABLE users ADD COLUMN session_token TEXT NOT NULL DEFAULT ''",
            # Data em que o rolo foi finalizado (active=0). Até aqui `deactivate_spool`
            # só escrevia active=0 e a informação "quando" se perdia — sem ela não há
            # histórico de consumo, só um total. '' = desconhecida.
            "ALTER TABLE spools ADD COLUMN finished_at TEXT NOT NULL DEFAULT ''",
            # 1 = a data foi INFERIDA (backfill a partir da última pesagem), não medida.
            # A UI marca essas com ≈; sem esta coluna o relatório apresentaria
            # estimativa como fato.
            "ALTER TABLE spools ADD COLUMN finished_at_estimated INTEGER NOT NULL DEFAULT 0",
            # 1 = filamento transparente/translúcido (ex.: PETG "Clear", PLA "Natural").
            # Sem isso um clear vira #FFFFFF e é indistinguível de Branco em toda a UI.
            # Default 0 p/ instalações existentes — nenhum filamento antigo muda de cor.
            "ALTER TABLE filaments ADD COLUMN translucent INTEGER NOT NULL DEFAULT 0",
            # Segunda cor opcional (filamento bicolor, ex.: Silk "Black Green"). '' = uma cor só.
            # Default '' p/ instalações existentes — nenhum filamento antigo muda de aparência.
            "ALTER TABLE filaments ADD COLUMN color_hex2 TEXT NOT NULL DEFAULT ''",
            # Aviso "acabou o filamento" (último rolo finalizado). Desligado p/ quem já tem prefs.
            "ALTER TABLE notification_prefs ADD COLUMN out_of_stock_on INTEGER NOT NULL DEFAULT 0",
            # Last use reported by an external client (Spoolman API `last_used`). '' = never
            # set; the API reports max(this, latest weighing).
            "ALTER TABLE spools ADD COLUMN last_used_at TEXT NOT NULL DEFAULT ''",
            # Spoolman-API filament data (SpoolmanScale create flow). NULL / '' = unknown.
            "ALTER TABLE filaments ADD COLUMN article_number  TEXT NOT NULL DEFAULT ''",
            "ALTER TABLE filaments ADD COLUMN external_id     TEXT NOT NULL DEFAULT ''",
            "ALTER TABLE filaments ADD COLUMN density         REAL",
            "ALTER TABLE filaments ADD COLUMN weight_g        REAL",
            "ALTER TABLE filaments ADD COLUMN spool_weight_g  REAL",
            "ALTER TABLE filaments ADD COLUMN extruder_temp   INTEGER",
            "ALTER TABLE filaments ADD COLUMN bed_temp        INTEGER",
            # Empty-spool weight of the maker: last link of the tare chain (EFFECTIVE_TARE_SQL).
            "ALTER TABLE brands ADD COLUMN empty_spool_g REAL",
            # Stable vendor id exposed by the Spoolman API (brands has a TEXT primary key, so
            # rowid is not stable across VACUUM / restore).
            "ALTER TABLE brands ADD COLUMN vendor_id INTEGER",
        ]:
            try:
                db.execute(sql)
            except sqlite3.OperationalError:
                pass  # coluna já existe
        db.commit()

        # vendor_id: one-time backfill from rowid where NULL (idempotent), then every new
        # brand gets max+1 from a trigger (covers all INSERT paths, seed scripts included).
        db.execute("UPDATE brands SET vendor_id = rowid WHERE vendor_id IS NULL")
        db.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_brands_vendor_id ON brands(vendor_id)")
        db.execute("""
            CREATE TRIGGER IF NOT EXISTS trg_brands_vendor_id
            AFTER INSERT ON brands WHEN NEW.vendor_id IS NULL
            BEGIN
                UPDATE brands
                   SET vendor_id = (SELECT COALESCE(MAX(vendor_id), 0) + 1 FROM brands)
                 WHERE name = NEW.name;
            END
        """)
        db.commit()

        # Backfill (idempotente pelo `finished_at = ''`): rolos finalizados ANTES de a
        # coluna existir não têm data. A última pesagem é um limite inferior defensável
        # — o rolo acabou em algum momento a partir dali —, não a verdade; por isso
        # entra marcada como estimada. Rolo finalizado que nunca foi pesado fica com
        # finished_at = '' e cai no balde "sem data" do relatório: não se inventa data.
        db.execute("""
            UPDATE spools
               SET finished_at = (SELECT MAX(ts) FROM weight_readings WHERE spool_id = spools.id),
                   finished_at_estimated = 1
             WHERE active = 0
               AND finished_at = ''
               AND EXISTS (SELECT 1 FROM weight_readings WHERE spool_id = spools.id)
        """)
        db.commit()


def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ── Users ──────────────────────────────────────────────────────────────────

def get_user_by_username(username):
    with closing(get_db()) as db:
        return db.execute("SELECT * FROM users WHERE username=?", (username,)).fetchone()


def get_user_by_id(user_id):
    with closing(get_db()) as db:
        return db.execute("SELECT * FROM users WHERE id=?", (user_id,)).fetchone()


def list_users():
    with closing(get_db()) as db:
        return db.execute("SELECT * FROM users ORDER BY username").fetchall()


def ensure_admin_user(username, password_hash, must_change=True):
    with closing(get_db()) as db:
        db.execute(
            "INSERT OR IGNORE INTO users (username, password_hash, role, created_at, must_change_password) VALUES (?,?,?,?,?)",
            (username, password_hash, "admin", now_iso(), 1 if must_change else 0),
        )
        db.commit()


def create_user(username, password_hash, role="viewer", must_change=True):
    with closing(get_db()) as db:
        db.execute(
            "INSERT INTO users (username, password_hash, role, created_at, must_change_password) VALUES (?,?,?,?,?)",
            (username, password_hash, role, now_iso(), 1 if must_change else 0),
        )
        db.commit()


def update_user_password(user_id, password_hash, must_change=False):
    with closing(get_db()) as db:
        db.execute(
            "UPDATE users SET password_hash=?, must_change_password=? WHERE id=?",
            (password_hash, 1 if must_change else 0, user_id),
        )
        db.commit()


def set_must_change_password(user_id, must_change):
    with closing(get_db()) as db:
        db.execute(
            "UPDATE users SET must_change_password=? WHERE id=?",
            (1 if must_change else 0, user_id),
        )
        db.commit()


def delete_user(user_id):
    with closing(get_db()) as db:
        db.execute("DELETE FROM users WHERE id=?", (user_id,))
        db.commit()


def log_login(username, ip):
    with closing(get_db()) as db:
        db.execute(
            "INSERT INTO login_log (ts, username, ip) VALUES (?,?,?)",
            (now_iso(), username, ip),
        )
        db.commit()


# ── Token de sessão (revogação server-side — ver app._validate_session) ──────
# Cada usuário tem um token; o login grava na sessão e toda requisição autenticada
# revalida contra o banco. Rotacionar (logout / troca de senha) invalida na hora
# qualquer cookie de sessão antigo.

def get_session_token(user_id):
    """Token de sessão atual do usuário ('' se nenhum/usuário inexistente)."""
    with closing(get_db()) as db:
        row = db.execute("SELECT session_token FROM users WHERE id=?", (user_id,)).fetchone()
    return (row["session_token"] if row else "") or ""


def get_or_create_session_token(user_id):
    """Token atual; gera e persiste um se ainda vazio (usuário/instalação legados)."""
    token = get_session_token(user_id)
    if token:
        return token
    return rotate_session_token(user_id)


def rotate_session_token(user_id):
    """Gera um token novo, persiste e o devolve — invalida sessões anteriores."""
    token = secrets.token_hex(16)
    with closing(get_db()) as db:
        db.execute("UPDATE users SET session_token=? WHERE id=?", (token, user_id))
        db.commit()
    return token


# ── 2FA (TOTP opcional por usuário) ──────────────────────────────────────────
# Segredo TOTP em texto (igual às API keys; preciso p/ validar). Códigos de
# recuperação ficam HASHEADOS na tabela recovery_codes. Tudo opt-in: off até o
# usuário ativar em /account/2fa.

def set_totp_secret(user_id, secret):
    with closing(get_db()) as db:
        db.execute("UPDATE users SET totp_secret=? WHERE id=?", (secret, user_id))
        db.commit()


def enable_totp(user_id):
    with closing(get_db()) as db:
        db.execute("UPDATE users SET totp_enabled=1 WHERE id=?", (user_id,))
        db.commit()


def disable_totp(user_id):
    """Desliga o 2FA: zera o segredo, o flag e apaga TODOS os códigos de recuperação."""
    with closing(get_db()) as db:
        db.execute(
            "UPDATE users SET totp_secret='', totp_enabled=0 WHERE id=?", (user_id,)
        )
        db.execute("DELETE FROM recovery_codes WHERE user_id=?", (user_id,))
        # Sem 2FA não pode sobrar passkey órfã como segundo fator.
        db.execute("DELETE FROM webauthn_credentials WHERE user_id=?", (user_id,))
        db.commit()


# ── Passkeys (WebAuthn, segundo fator) ───────────────────────────────────────

def add_passkey(user_id, credential_id, public_key, sign_count, name):
    with closing(get_db()) as db:
        db.execute(
            "INSERT INTO webauthn_credentials "
            "(user_id, credential_id, public_key, sign_count, name, created_at) "
            "VALUES (?,?,?,?,?,?)",
            (user_id, credential_id, public_key, sign_count, name, now_iso()),
        )
        db.commit()


def list_passkeys(user_id):
    with closing(get_db()) as db:
        return db.execute(
            "SELECT * FROM webauthn_credentials WHERE user_id=? ORDER BY id", (user_id,)
        ).fetchall()


def get_passkey_by_credential_id(credential_id):
    with closing(get_db()) as db:
        return db.execute(
            "SELECT * FROM webauthn_credentials WHERE credential_id=?", (credential_id,)
        ).fetchone()


def touch_passkey(passkey_id, sign_count):
    with closing(get_db()) as db:
        db.execute(
            "UPDATE webauthn_credentials SET sign_count=?, last_used_at=? WHERE id=?",
            (sign_count, now_iso(), passkey_id),
        )
        db.commit()


def delete_passkey(user_id, passkey_id):
    """Apaga só se a passkey for do usuário. Devolve True se apagou."""
    with closing(get_db()) as db:
        cur = db.execute(
            "DELETE FROM webauthn_credentials WHERE id=? AND user_id=?",
            (passkey_id, user_id),
        )
        db.commit()
        return cur.rowcount > 0


def delete_all_passkeys(user_id):
    with closing(get_db()) as db:
        db.execute("DELETE FROM webauthn_credentials WHERE user_id=?", (user_id,))
        db.commit()


# ── Web Push: inscrições e preferências ─────────────────────────────────────

def save_push_subscription(user_id, endpoint, p256dh, auth, user_agent=""):
    """Insere a inscrição ou, se o endpoint já existe, a passa para este usuário."""
    with closing(get_db()) as db:
        db.execute(
            "INSERT INTO push_subscriptions (user_id, endpoint, p256dh, auth, user_agent, created_at) "
            "VALUES (?,?,?,?,?,?) ON CONFLICT(endpoint) DO UPDATE SET "
            "user_id=excluded.user_id, p256dh=excluded.p256dh, auth=excluded.auth, "
            "user_agent=excluded.user_agent",
            (user_id, endpoint, p256dh, auth, (user_agent or "")[:300], now_iso()),
        )
        db.commit()


def list_push_subscriptions(user_id):
    with closing(get_db()) as db:
        return db.execute(
            "SELECT * FROM push_subscriptions WHERE user_id=? ORDER BY id", (user_id,)
        ).fetchall()


def delete_push_subscription(user_id, sub_id):
    """Apaga só se a inscrição for do usuário. Devolve True se apagou."""
    with closing(get_db()) as db:
        cur = db.execute(
            "DELETE FROM push_subscriptions WHERE id=? AND user_id=?", (sub_id, user_id))
        db.commit()
        return cur.rowcount > 0


def delete_push_subscription_by_endpoint(user_id, endpoint):
    with closing(get_db()) as db:
        cur = db.execute(
            "DELETE FROM push_subscriptions WHERE endpoint=? AND user_id=?", (endpoint, user_id))
        db.commit()
        return cur.rowcount > 0


def drop_push_subscription(sub_id):
    """Remove inscrição expirada (o serviço de push respondeu 404/410)."""
    with closing(get_db()) as db:
        db.execute("DELETE FROM push_subscriptions WHERE id=?", (sub_id,))
        db.commit()


def touch_push_subscription(sub_id):
    with closing(get_db()) as db:
        db.execute("UPDATE push_subscriptions SET last_ok_at=? WHERE id=?", (now_iso(), sub_id))
        db.commit()


def _default_low_stock_g():
    try:
        return int(get_setting("low_stock_threshold_g", "200"))
    except ValueError:
        return 200


def get_notification_prefs(user_id):
    """Preferências do usuário como dict; sem linha gravada devolve os padrões (tudo desligado)."""
    with closing(get_db()) as db:
        row = db.execute("SELECT * FROM notification_prefs WHERE user_id=?", (user_id,)).fetchone()
    if row:
        return dict(row)
    return {"user_id": user_id, "low_stock_on": 0, "low_stock_g": _default_low_stock_g(),
            "last_spool_on": 0, "weigh_reminder_on": 0, "weigh_reminder_days": 7,
            "weigh_reminder_last_at": "", "out_of_stock_on": 0}


def save_notification_prefs(user_id, low_stock_on, low_stock_g, last_spool_on,
                            weigh_reminder_on, weigh_reminder_days, out_of_stock_on=False):
    """Grava as preferências; o carimbo do último lembrete (`weigh_reminder_last_at`) é preservado."""
    with closing(get_db()) as db:
        db.execute(
            "INSERT INTO notification_prefs (user_id, low_stock_on, low_stock_g, last_spool_on, "
            "weigh_reminder_on, weigh_reminder_days, out_of_stock_on) VALUES (?,?,?,?,?,?,?) "
            "ON CONFLICT(user_id) DO UPDATE SET low_stock_on=excluded.low_stock_on, "
            "low_stock_g=excluded.low_stock_g, last_spool_on=excluded.last_spool_on, "
            "weigh_reminder_on=excluded.weigh_reminder_on, "
            "weigh_reminder_days=excluded.weigh_reminder_days, "
            "out_of_stock_on=excluded.out_of_stock_on",
            (user_id, int(bool(low_stock_on)), low_stock_g, int(bool(last_spool_on)),
             int(bool(weigh_reminder_on)), weigh_reminder_days, int(bool(out_of_stock_on))),
        )
        db.commit()


def list_notification_recipients(pref_column):
    """[(user_id, prefs dict)] dos usuários com a preferência `pref_column` ligada."""
    if pref_column not in ("low_stock_on", "last_spool_on", "weigh_reminder_on", "out_of_stock_on"):
        raise ValueError(pref_column)
    with closing(get_db()) as db:
        rows = db.execute(
            f"SELECT np.*, u.role FROM notification_prefs np JOIN users u ON u.id = np.user_id "
            f"WHERE np.{pref_column} = 1").fetchall()
    return [dict(r) for r in rows]


def mark_low_stock_notified(user_id, spool_id):
    """True se a marca é nova (quem ganhar a corrida envia o aviso; o outro não)."""
    with closing(get_db()) as db:
        cur = db.execute("INSERT OR IGNORE INTO low_stock_notified (user_id, spool_id) VALUES (?,?)",
                         (user_id, spool_id))
        db.commit()
        return cur.rowcount == 1


def clear_low_stock_notified(user_id, spool_id):
    with closing(get_db()) as db:
        db.execute("DELETE FROM low_stock_notified WHERE user_id=? AND spool_id=?",
                   (user_id, spool_id))
        db.commit()


def set_weigh_reminder_last_at(user_id, ts):
    with closing(get_db()) as db:
        db.execute("UPDATE notification_prefs SET weigh_reminder_last_at=? WHERE user_id=?",
                   (ts, user_id))
        db.commit()


def count_spools_unweighed_since(cutoff_iso):
    """Rolos ATIVOS cuja última pesagem é anterior a `cutoff_iso` (ou que nunca foram pesados)."""
    with closing(get_db()) as db:
        return db.execute(
            """SELECT COUNT(*) FROM spools s
               LEFT JOIN (SELECT spool_id, MAX(ts) AS ts FROM weight_readings GROUP BY spool_id) lw
                      ON lw.spool_id = s.id
               WHERE s.active = 1 AND (lw.ts IS NULL OR lw.ts < ?)""", (cutoff_iso,)).fetchone()[0]


def count_active_spools_of_filament(filament_id):
    with closing(get_db()) as db:
        return db.execute("SELECT COUNT(*) FROM spools WHERE filament_id=? AND active=1",
                          (filament_id,)).fetchone()[0]


def store_recovery_codes(user_id, code_hashes):
    """Substitui os códigos de recuperação do usuário pelos novos (já hasheados)."""
    with closing(get_db()) as db:
        db.execute("DELETE FROM recovery_codes WHERE user_id=?", (user_id,))
        db.executemany(
            "INSERT INTO recovery_codes (user_id, code_hash) VALUES (?,?)",
            [(user_id, h) for h in code_hashes],
        )
        db.commit()


def consume_recovery_code(user_id, code):
    """Acha um código não-usado cujo hash bate com `code`, marca como usado e
    retorna True. Retorna False se nenhum bate (ou todos já foram usados).
    O check é feito em Python (hashes são por-código, não dá p/ comparar em SQL)."""
    from werkzeug.security import check_password_hash
    with closing(get_db()) as db:
        rows = db.execute(
            "SELECT id, code_hash FROM recovery_codes WHERE user_id=? AND used_at=''",
            (user_id,),
        ).fetchall()
        for r in rows:
            if check_password_hash(r["code_hash"], code):
                db.execute(
                    "UPDATE recovery_codes SET used_at=? WHERE id=?",
                    (now_iso(), r["id"]),
                )
                db.commit()
                return True
    return False


def count_recovery_codes_remaining(user_id):
    with closing(get_db()) as db:
        return db.execute(
            "SELECT COUNT(*) FROM recovery_codes WHERE user_id=? AND used_at=''",
            (user_id,),
        ).fetchone()[0]


# ── Login throttle (anti força-bruta) ──────────────────────────────────────

def record_login_failure(ip, username):
    with closing(get_db()) as db:
        db.execute(
            "INSERT INTO login_failures (ts, ip, username) VALUES (?,?,?)",
            (now_iso(), ip, username),
        )
        db.commit()


def count_recent_login_failures(ip, window_minutes):
    """Falhas de login deste IP nos últimos window_minutes."""
    cutoff = (datetime.now(timezone.utc)
              - timedelta(minutes=window_minutes)).strftime("%Y-%m-%dT%H:%M:%SZ")
    with closing(get_db()) as db:
        return db.execute(
            "SELECT COUNT(*) FROM login_failures WHERE ip=? AND ts >= ?",
            (ip, cutoff),
        ).fetchone()[0]


def clear_login_failures(ip):
    with closing(get_db()) as db:
        db.execute("DELETE FROM login_failures WHERE ip=?", (ip,))
        db.commit()


# ── Settings ───────────────────────────────────────────────────────────────

def get_setting(key, default=""):
    with closing(get_db()) as db:
        row = db.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
    return row["value"] if row else default


def set_setting(key, value):
    with closing(get_db()) as db:
        db.execute(
            "INSERT INTO settings (key, value) VALUES (?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
            (key, value),
        )
        db.commit()


def get_all_settings():
    with closing(get_db()) as db:
        rows = db.execute("SELECT key, value FROM settings ORDER BY key").fetchall()
    return {r["key"]: r["value"] for r in rows}


# ── API keys (integrações: balança, Home Assistant, …) ───────────────────────
# Uma chave por integração (slug). Chaves independentes: rotacionar uma não afeta
# as outras. scope 'write' (balança, grava pesagem) inclui 'read'; 'read' (HA) só lê.

def new_api_token():
    return secrets.token_urlsafe(32)


def list_api_keys():
    with closing(get_db()) as db:
        return db.execute("SELECT * FROM api_keys ORDER BY integration").fetchall()


def get_api_key(integration):
    with closing(get_db()) as db:
        return db.execute(
            "SELECT * FROM api_keys WHERE integration=?", (integration,)
        ).fetchone()


def ensure_api_key(integration, scope="read", label="", key=None, enabled=True):
    """Cria a chave da integração se ainda não existir (idempotente). Usado no seed."""
    with closing(get_db()) as db:
        db.execute(
            """INSERT OR IGNORE INTO api_keys
               (integration, label, key, scope, enabled, created_at)
               VALUES (?,?,?,?,?,?)""",
            (integration, label, key or new_api_token(), scope,
             1 if enabled else 0, now_iso()),
        )
        db.commit()


def regenerate_api_key(integration):
    """Gera um novo token SÓ para esta integração (não toca nas outras)."""
    token = new_api_token()
    with closing(get_db()) as db:
        db.execute(
            "UPDATE api_keys SET key=?, created_at=? WHERE integration=?",
            (token, now_iso(), integration),
        )
        db.commit()
    return token


def set_api_key_enabled(integration, enabled):
    with closing(get_db()) as db:
        db.execute(
            "UPDATE api_keys SET enabled=? WHERE integration=?",
            (1 if enabled else 0, integration),
        )
        db.commit()


def touch_api_key(integration):
    with closing(get_db()) as db:
        db.execute(
            "UPDATE api_keys SET last_used_at=? WHERE integration=?",
            (now_iso(), integration),
        )
        db.commit()


def verify_api_key(presented, need_write=False):
    """Slug da integração cuja chave (habilitada) casa com `presented`, ou None.
    Timing-safe; se need_write, exige scope='write'. Fallback: aceita a env
    SPOOL_API_KEY legada (escopo write) p/ não quebrar installs antigos."""
    presented = presented or ""
    with closing(get_db()) as db:
        rows = db.execute(
            "SELECT integration, key, scope FROM api_keys WHERE enabled=1"
        ).fetchall()
    for r in rows:
        if secrets.compare_digest(presented, r["key"]):
            if need_write and r["scope"] != "write":
                continue
            return r["integration"]
    env_key = os.environ.get("SPOOL_API_KEY", "").strip()
    if env_key and secrets.compare_digest(presented, env_key):
        return "scale"   # legado: env sempre tratada como balança (write)
    return None


# ── Brands ─────────────────────────────────────────────────────────────────

def list_brands():
    with closing(get_db()) as db:
        return db.execute("""
            SELECT b.*, COUNT(DISTINCT f.id) AS filament_count
            FROM brands b
            LEFT JOIN filaments f ON f.brand = b.name
            GROUP BY b.name ORDER BY b.name
        """).fetchall()


def list_brands_ordered():
    with closing(get_db()) as db:
        return db.execute("""
            SELECT b.name, b.logo_path,
                   COUNT(DISTINCT f.id) AS filament_count
            FROM brands b
            LEFT JOIN filaments f ON f.brand = b.name
            GROUP BY b.name
            ORDER BY
                CASE WHEN COUNT(DISTINCT f.id) > 0 THEN 0 ELSE 1 END,
                b.name
        """).fetchall()


def get_brand(name):
    with closing(get_db()) as db:
        return db.execute("SELECT * FROM brands WHERE name=?", (name,)).fetchone()


def create_brand(name, domain=""):
    with closing(get_db()) as db:
        db.execute(
            "INSERT OR IGNORE INTO brands (name, domain) VALUES (?,?)",
            (name, domain),
        )
        db.commit()


def delete_brand(name):
    with closing(get_db()) as db:
        count = db.execute(
            "SELECT COUNT(*) FROM filaments WHERE brand=?", (name,)
        ).fetchone()[0]
        if count > 0:
            raise ValueError("Marca possui filamentos vinculados — remova-os antes")
        db.execute("DELETE FROM brands WHERE name=?", (name,))
        db.commit()


def update_brand_domain(name, domain):
    with closing(get_db()) as db:
        db.execute(
            "INSERT INTO brands (name, domain) VALUES (?,?) ON CONFLICT(name) DO UPDATE SET domain=excluded.domain",
            (name, domain),
        )
        db.commit()


def update_brand_logo_path(name, logo_path):
    with closing(get_db()) as db:
        db.execute(
            "UPDATE brands SET logo_path=?, updated_at=? WHERE name=?",
            (logo_path, now_iso(), name),
        )
        db.commit()


# ── Spool Models ───────────────────────────────────────────────────────────

def list_spool_models():
    with closing(get_db()) as db:
        return db.execute("SELECT * FROM spool_models ORDER BY name").fetchall()


def get_spool_model(model_id):
    with closing(get_db()) as db:
        return db.execute("SELECT * FROM spool_models WHERE id=?", (model_id,)).fetchone()


def create_spool_model(name, tare_weight_g, notes=""):
    with closing(get_db()) as db:
        db.execute(
            "INSERT INTO spool_models (name, tare_weight_g, notes, created_at) VALUES (?,?,?,?)",
            (name, tare_weight_g, notes, now_iso()),
        )
        db.commit()


def update_spool_model(model_id, name, tare_weight_g, notes=""):
    with closing(get_db()) as db:
        db.execute(
            "UPDATE spool_models SET name=?, tare_weight_g=?, notes=? WHERE id=?",
            (name, tare_weight_g, notes, model_id),
        )
        db.commit()


def delete_spool_model(model_id):
    with closing(get_db()) as db:
        count = db.execute(
            "SELECT COUNT(*) FROM spools WHERE spool_model_id=?", (model_id,)
        ).fetchone()[0]
        if count > 0:
            raise ValueError("Modelo em uso por spools existentes")
        db.execute("DELETE FROM spool_models WHERE id=?", (model_id,))
        db.commit()


# ── Filaments ──────────────────────────────────────────────────────────────

def list_filaments():
    with closing(get_db()) as db:
        return db.execute("""
            SELECT f.*,
                   COUNT(s.id) AS spool_count,
                   SUM(CASE WHEN s.active=1 THEN 1 ELSE 0 END) AS active_count,
                   b.logo_path AS brand_logo,
                   b.empty_spool_g AS brand_empty_spool_g,
                   COALESCE(SUM(CASE WHEN s.active=1 THEN s.nominal_weight_g ELSE 0 END), 0) AS total_nominal_g,
                   COALESCE(SUM(CASE WHEN s.active=1 THEN COALESCE(lw.net_weight_g, s.nominal_weight_g) ELSE 0 END), 0) AS total_net_g
            FROM filaments f
            LEFT JOIN spools s ON s.filament_id = f.id
            LEFT JOIN brands b ON b.name = f.brand
            LEFT JOIN (
                SELECT spool_id, net_weight_g
                FROM weight_readings
                WHERE id IN (SELECT MAX(id) FROM weight_readings GROUP BY spool_id)
            ) lw ON lw.spool_id = s.id
            GROUP BY f.id
            ORDER BY f.material, f.brand, f.family
        """).fetchall()


def get_filament(filament_id):
    with closing(get_db()) as db:
        return db.execute("""
            SELECT f.*, b.logo_path AS brand_logo
            FROM filaments f
            LEFT JOIN brands b ON b.name = f.brand
            WHERE f.id=?
        """, (filament_id,)).fetchone()


def _neighbors(ids, current_id):
    """(prev_id, next_id) de current_id numa lista ordenada de ids — None nas pontas."""
    try:
        i = ids.index(current_id)
    except ValueError:
        return (None, None)
    prev_id = ids[i - 1] if i > 0 else None
    next_id = ids[i + 1] if i < len(ids) - 1 else None
    return (prev_id, next_id)


def filament_neighbors(filament_id):
    """(prev_id, next_id) na mesma ordem da listagem de filamentos."""
    with closing(get_db()) as db:
        ids = [r["id"] for r in db.execute(
            "SELECT id FROM filaments ORDER BY material, brand, family"
        ).fetchall()]
    return _neighbors(ids, filament_id)


_HEX2_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def clean_hex2(value):
    """Segunda cor: só #RGB/#RRGGBB válido é gravado; qualquer outra coisa vira '' (uma cor só)."""
    v = (value or "").strip()
    return v if _HEX2_RE.match(v) else ""


def create_filament(brand, material, family, color_hex="", color_name="", diameter_mm=1.75, notes="",
                    translucent=False, color_hex2=""):
    with closing(get_db()) as db:
        db.execute(
            "INSERT INTO filaments (brand, material, family, color_hex, color_name, diameter_mm, notes, translucent, color_hex2, created_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
            (brand, material, family, color_hex, color_name, diameter_mm, notes, int(bool(translucent)),
             clean_hex2(color_hex2), now_iso()),
        )
        last = db.execute("SELECT last_insert_rowid()").fetchone()[0]
        db.execute("INSERT OR IGNORE INTO brands (name) VALUES (?)", (brand,))
        db.commit()
    return last


def update_filament(filament_id, brand, material, family, color_hex="", color_name="", diameter_mm=1.75, notes="",
                    translucent=False, color_hex2=""):
    with closing(get_db()) as db:
        db.execute(
            "UPDATE filaments SET brand=?, material=?, family=?, color_hex=?, color_name=?, diameter_mm=?, notes=?, translucent=?, color_hex2=? WHERE id=?",
            (brand, material, family, color_hex, color_name, diameter_mm, notes, int(bool(translucent)),
             clean_hex2(color_hex2), filament_id),
        )
        db.execute("INSERT OR IGNORE INTO brands (name) VALUES (?)", (brand,))
        db.commit()


def delete_filament(filament_id):
    with closing(get_db()) as db:
        count = db.execute(
            "SELECT COUNT(*) FROM spools WHERE filament_id=?", (filament_id,)
        ).fetchone()[0]
        if count > 0:
            raise ValueError("Filamento possui spools associados")
        db.execute("DELETE FROM filament_extra WHERE filament_id=?", (filament_id,))
        db.execute("DELETE FROM filaments WHERE id=?", (filament_id,))
        db.commit()


# ── Spools ─────────────────────────────────────────────────────────────────

# ONE tare rule for UI and API: the spool's own, else its model's, else the filament's,
# else the maker's empty-spool weight, else 0. Zero counts as unset at every step.
# Needs aliases s (spools), sm (spool_models), f (filaments), b (brands).
EFFECTIVE_TARE_SQL = ("COALESCE(NULLIF(s.custom_tare_g, 0), NULLIF(sm.tare_weight_g, 0), "
                      "NULLIF(f.spool_weight_g, 0), NULLIF(b.empty_spool_g, 0), 0)")


def _spool_query_base():
    return f"""
        SELECT s.*,
               f.brand, f.material, f.family, f.color_hex, f.color_hex2, f.color_name, f.translucent, f.diameter_mm,
               f.article_number, f.external_id, f.density, f.extruder_temp, f.bed_temp,
               f.weight_g AS filament_weight_g, f.spool_weight_g AS filament_spool_weight_g,
               b.logo_path AS brand_logo,
               b.vendor_id AS brand_id,
               b.empty_spool_g AS brand_empty_spool_g,
               sm.name AS model_name,
               {EFFECTIVE_TARE_SQL} AS effective_tare_g,
               wr.net_weight_g AS current_net_g,
               wr.gross_weight_g AS current_gross_g,
               wr.ts AS last_weighed_at
        FROM spools s
        JOIN filaments f ON f.id = s.filament_id
        LEFT JOIN brands b ON b.name = f.brand
        LEFT JOIN spool_models sm ON sm.id = s.spool_model_id
        LEFT JOIN weight_readings wr ON wr.id = (
            SELECT MAX(id) FROM weight_readings WHERE spool_id = s.id
        )
    """


def list_spools(active_only=True):
    where = "WHERE s.active=1" if active_only else ""
    with closing(get_db()) as db:
        return db.execute(
            f"{_spool_query_base()} {where} ORDER BY f.material, f.brand, f.family, s.id"
        ).fetchall()


def get_spool(spool_id):
    with closing(get_db()) as db:
        return db.execute(
            f"{_spool_query_base()} WHERE s.id=?", (spool_id,)
        ).fetchone()


def list_spools_for_filament(filament_id):
    with closing(get_db()) as db:
        return db.execute(
            f"{_spool_query_base()} WHERE s.filament_id=? ORDER BY s.id",
            (filament_id,),
        ).fetchall()


def spool_neighbors(spool_id):
    """(prev_id, next_id) na mesma ordem da listagem de spools. Navega entre spools
    do mesmo estado (ativos/finalizados) do atual, p/ casar com a lista visível."""
    with closing(get_db()) as db:
        row = db.execute("SELECT active FROM spools WHERE id=?", (spool_id,)).fetchone()
        if row is None:
            return (None, None)
        where = "WHERE s.active=1" if row["active"] else "WHERE s.active=0"
        ids = [r["id"] for r in db.execute(
            f"SELECT s.id FROM spools s JOIN filaments f ON f.id=s.filament_id "
            f"{where} ORDER BY f.material, f.brand, f.family, s.id"
        ).fetchall()]
    return _neighbors(ids, spool_id)


def create_spool(filament_id, spool_model_id, custom_tare_g, nominal_weight_g,
                 location, purchase_date, purchase_price, notes):
    with closing(get_db()) as db:
        db.execute(
            """INSERT INTO spools
               (filament_id, spool_model_id, custom_tare_g, nominal_weight_g,
                location, purchase_date, purchase_price, notes, active, created_at)
               VALUES (?,?,?,?,?,?,?,?,1,?)""",
            (filament_id, spool_model_id or None, custom_tare_g or None,
             nominal_weight_g, location, purchase_date, purchase_price or None,
             notes, now_iso()),
        )
        last = db.execute("SELECT last_insert_rowid()").fetchone()[0]
        db.commit()
    return last


def update_spool(spool_id, filament_id, spool_model_id, custom_tare_g, nominal_weight_g,
                 location, purchase_date, purchase_price, notes):
    with closing(get_db()) as db:
        db.execute(
            """UPDATE spools SET filament_id=?, spool_model_id=?, custom_tare_g=?, nominal_weight_g=?,
               location=?, purchase_date=?, purchase_price=?, notes=?
               WHERE id=?""",
            (filament_id, spool_model_id or None, custom_tare_g or None, nominal_weight_g,
             location, purchase_date, purchase_price or None, notes, spool_id),
        )
        db.commit()


def reactivate_spool(spool_id):
    """Inverse of `deactivate_spool`: the spool is in use again, so it has no finish date."""
    with closing(get_db()) as db:
        db.execute(
            "UPDATE spools SET active=1, finished_at='', finished_at_estimated=0 WHERE id=?",
            (spool_id,),
        )
        db.commit()


def deactivate_spool(spool_id):
    """Finaliza o rolo CARIMBANDO a data. `finished_at_estimated=0` porque daqui em
    diante a data é medida no ato — só o backfill de rolos antigos usa estimativa."""
    with closing(get_db()) as db:
        db.execute(
            "UPDATE spools SET active=0, finished_at=?, finished_at_estimated=0 WHERE id=?",
            (now_iso(), spool_id),
        )
        db.commit()
    import notify  # late: notify imports this module
    notify.after_finish(spool_id)


def delete_spool(spool_id):
    """Apaga o rolo DE VEZ, junto com o histórico de pesagens e a entrada na fila.

    As FKs (weight_readings/label_queue → spools) não têm ON DELETE CASCADE e o
    PRAGMA foreign_keys pode estar desligado, então removemos os filhos
    explicitamente — tudo numa transação para não deixar órfãos."""
    with closing(get_db()) as db:
        db.execute("DELETE FROM label_queue WHERE spool_id=?", (spool_id,))
        db.execute("DELETE FROM weight_readings WHERE spool_id=?", (spool_id,))
        db.execute("DELETE FROM low_stock_notified WHERE spool_id=?", (spool_id,))
        db.execute("DELETE FROM spool_tags WHERE spool_id=?", (spool_id,))
        db.execute("DELETE FROM spool_extra WHERE spool_id=?", (spool_id,))
        db.execute("DELETE FROM spools WHERE id=?", (spool_id,))
        db.commit()


# ── Spoolman-compatible API helpers (routes/spoolman_api.py) ───────────────

def normalise_tag_uid(text):
    """Spoolman/SpoolmanScale rule: drop every non-hex character, uppercase."""
    return re.sub(r"[^0-9A-Fa-f]", "", str(text or "")).upper()


def _like_escape(text):
    return text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def api_list_spools(allow_archived=False, tag=None, extra_filters=None,
                    sort="id:asc", limit=None, offset=0):
    """(rows, total). `total` ignores limit/offset. `extra_filters` = {key: raw value};
    a spool matches when its stored extra value contains the text (case-insensitive)."""
    where, params = [], []
    if not allow_archived:
        where.append("s.active=1")
    if tag is not None:
        where.append("s.id IN (SELECT spool_id FROM spool_tags WHERE uid=?)")
        params.append(normalise_tag_uid(tag))
    for key, raw in (extra_filters or {}).items():
        where.append("s.id IN (SELECT spool_id FROM spool_extra WHERE key=? "
                     "AND LOWER(value) LIKE ? ESCAPE '\\')")
        params += [key, "%" + _like_escape(str(raw).lower()) + "%"]
    clause = ("WHERE " + " AND ".join(where)) if where else ""
    direction = "DESC" if str(sort).endswith(":desc") else "ASC"
    sql = f"{_spool_query_base()} {clause} ORDER BY s.id {direction}"
    args = list(params)
    if limit is not None:
        sql += " LIMIT ? OFFSET ?"
        args += [int(limit), int(offset or 0)]
    elif offset:
        sql += " LIMIT -1 OFFSET ?"
        args.append(int(offset))
    with closing(get_db()) as db:
        rows = db.execute(sql, args).fetchall()
        total = db.execute(
            f"SELECT COUNT(*) FROM spools s {clause}", params).fetchone()[0]
    return rows, total


def _owned_map(table, col, ids, cols):
    ids = list(ids)
    out = {i: [] for i in ids}
    if not ids:
        return out
    with closing(get_db()) as db:
        for r in db.execute(
            f"SELECT {col}, {cols} FROM {table} WHERE {col} IN ({','.join('?' * len(ids))})",
            ids,
        ):
            out[r[0]].append(r)
    return out


def spool_tags_map(spool_ids):
    """{spool_id: [{"uid", "format"}, ...]} for the given ids."""
    rows = _owned_map("spool_tags", "spool_id", spool_ids, "uid, format, created_at")
    return {i: [{"uid": r["uid"], "format": r["format"]}
                for r in sorted(rs, key=lambda r: (r["created_at"], r["uid"]))]
            for i, rs in rows.items()}


def spool_extra_map(spool_ids):
    """{spool_id: {key: json-encoded string}} for the given ids."""
    rows = _owned_map("spool_extra", "spool_id", spool_ids, "key, value")
    return {i: {r["key"]: r["value"] for r in rs} for i, rs in rows.items()}


def filament_extra_map(filament_ids):
    rows = _owned_map("filament_extra", "filament_id", filament_ids, "key, value")
    return {i: {r["key"]: r["value"] for r in rs} for i, rs in rows.items()}


def merge_extra(table, owner_id, values):
    """Merge per key into spool_extra / filament_extra. A value of '""' (the JSON
    empty string, how the scale clears a field) removes the key."""
    col = {"spool_extra": "spool_id", "filament_extra": "filament_id"}[table]
    with closing(get_db()) as db:
        for key, value in values.items():
            if value == '""':
                db.execute(f"DELETE FROM {table} WHERE {col}=? AND key=?", (owner_id, key))
            else:
                db.execute(
                    f"INSERT INTO {table} ({col}, key, value) VALUES (?,?,?) "
                    f"ON CONFLICT({col}, key) DO UPDATE SET value=excluded.value",
                    (owner_id, key, value))
        db.commit()


def list_extra_fields(entity):
    """Registered fields plus any key an entity already holds (accept-any-key model)."""
    table = {"spool": "spool_extra", "filament": "filament_extra"}[entity]
    with closing(get_db()) as db:
        fields = {r["key"]: dict(r) for r in db.execute(
            "SELECT key, name, field_type, default_value FROM extra_fields WHERE entity=?",
            (entity,))}
        for r in db.execute(f"SELECT DISTINCT key FROM {table}"):
            fields.setdefault(r["key"], {"key": r["key"], "name": r["key"],
                                         "field_type": "text", "default_value": ""})
    return sorted(fields.values(), key=lambda f: f["key"])


def upsert_extra_field(entity, key, name, field_type, default_value):
    with closing(get_db()) as db:
        db.execute(
            """INSERT INTO extra_fields (entity, key, name, field_type, default_value)
               VALUES (?,?,?,?,?)
               ON CONFLICT(entity, key) DO UPDATE SET name=excluded.name,
                   field_type=excluded.field_type, default_value=excluded.default_value""",
            (entity, key, name, field_type, default_value))
        db.commit()


def get_tag_owner(uid):
    """spool_id of the spool holding the (normalised) uid, or None."""
    with closing(get_db()) as db:
        r = db.execute("SELECT spool_id FROM spool_tags WHERE uid=?",
                       (normalise_tag_uid(uid),)).fetchone()
    return r["spool_id"] if r else None


def link_tag(spool_id, uid, fmt=""):
    with closing(get_db()) as db:
        db.execute(
            "INSERT OR IGNORE INTO spool_tags (uid, spool_id, format, created_at) VALUES (?,?,?,?)",
            (normalise_tag_uid(uid), spool_id, str(fmt or ""), now_iso()))
        db.commit()


def unlink_tag(spool_id, uid):
    """True if the tag was on this spool (and is now gone)."""
    with closing(get_db()) as db:
        cur = db.execute("DELETE FROM spool_tags WHERE uid=? AND spool_id=?",
                         (normalise_tag_uid(uid), spool_id))
        db.commit()
        return cur.rowcount > 0


def list_locations():
    with closing(get_db()) as db:
        return [r[0] for r in db.execute(
            "SELECT DISTINCT location FROM spools WHERE location != '' ORDER BY location")]


def update_spool_api_fields(spool_id, **fields):
    """Narrow UPDATE for the columns the Spoolman API writes: nominal_weight_g,
    custom_tare_g, location, last_used_at."""
    allowed = {"nominal_weight_g", "custom_tare_g", "location", "last_used_at"}
    cols = [k for k in fields if k in allowed]
    if not cols:
        return
    with closing(get_db()) as db:
        db.execute(f"UPDATE spools SET {', '.join(c + '=?' for c in cols)} WHERE id=?",
                   [fields[c] for c in cols] + [spool_id])
        db.commit()


# -- Vendors and filaments for the Spoolman API (create flow, spec 6.5) -------

def get_brand_by_id(brand_id):
    """Brand row by the id the API exposes (`brands.vendor_id`)."""
    with closing(get_db()) as db:
        return db.execute("SELECT vendor_id AS id, * FROM brands WHERE vendor_id=?", (brand_id,)).fetchone()


def api_list_brands(name=None):
    """Brands with their API id. `name`: exact, case-insensitive match."""
    sql, args = "SELECT vendor_id AS id, * FROM brands", []
    if name is not None:
        sql += " WHERE LOWER(name)=LOWER(?)"
        args.append(name)
    with closing(get_db()) as db:
        return db.execute(sql + " ORDER BY vendor_id", args).fetchall()


def set_brand_empty_spool(name, grams):
    """Maker's empty-spool weight; None / 0 = unset."""
    with closing(get_db()) as db:
        db.execute("UPDATE brands SET empty_spool_g=? WHERE name=?", (grams or None, name))
        db.commit()


_FILAMENT_API_COLS = {"article_number", "external_id", "density", "weight_g", "spool_weight_g",
                      "extruder_temp", "bed_temp"}


def update_filament_api_fields(filament_id, **fields):
    """Narrow UPDATE for the filament columns only the Spoolman API writes, plus notes."""
    cols = [k for k in fields if k in _FILAMENT_API_COLS or k == "notes"]
    if not cols:
        return
    with closing(get_db()) as db:
        db.execute(f"UPDATE filaments SET {', '.join(c + '=?' for c in cols)} WHERE id=?",
                   [fields[c] for c in cols] + [filament_id])
        db.commit()


def api_list_filaments(article_number=None, external_id=None, vendor_name=None,
                       material=None, color_hex=None):
    """Filaments (with brand rowid) matching every given filter exactly, case-insensitively."""
    where, args = [], []
    for col, val in (("f.article_number", article_number), ("f.external_id", external_id),
                     ("f.brand", vendor_name), ("f.material", material)):
        if val is not None:
            where.append(f"LOWER({col})=LOWER(?)")
            args.append(val)
    if color_hex is not None:
        where.append("LOWER(LTRIM(f.color_hex, '#'))=LOWER(?)")
        args.append(color_hex.lstrip("#"))
    clause = ("WHERE " + " AND ".join(where)) if where else ""
    with closing(get_db()) as db:
        return db.execute(
            f"""SELECT f.*, b.vendor_id AS brand_id, b.empty_spool_g AS brand_empty_spool_g
                FROM filaments f LEFT JOIN brands b ON b.name = f.brand
                {clause} ORDER BY f.id""", args).fetchall()


def api_get_filament(filament_id):
    with closing(get_db()) as db:
        return db.execute(
            """SELECT f.*, b.vendor_id AS brand_id, b.empty_spool_g AS brand_empty_spool_g
               FROM filaments f LEFT JOIN brands b ON b.name = f.brand
               WHERE f.id=?""", (filament_id,)).fetchone()


# ── Weight Readings ────────────────────────────────────────────────────────

def add_weight_reading(spool_id, gross_weight_g, tare_weight_g, recorded_by="", notes=""):
    with closing(get_db()) as db:
        db.execute(
            """INSERT INTO weight_readings
               (spool_id, gross_weight_g, tare_weight_g, ts, recorded_by, notes)
               VALUES (?,?,?,?,?,?)""",
            (spool_id, gross_weight_g, tare_weight_g, now_iso(), recorded_by, notes),
        )
        db.commit()
    # Every weight write (form, scanner JSON, quick weigh, scale API) ends here, so the low-stock
    # alert lives here and cannot be forgotten by a new path.
    import notify  # late: notify imports this module
    notify.after_weighing(spool_id)


def list_weight_readings(spool_id=None, filament_id=None, limit=200):
    with closing(get_db()) as db:
        if spool_id:
            return db.execute(
                """SELECT wr.*, f.brand, f.material, f.family, s.location
                   FROM weight_readings wr
                   JOIN spools s ON s.id = wr.spool_id
                   JOIN filaments f ON f.id = s.filament_id
                   WHERE wr.spool_id=?
                   ORDER BY wr.ts DESC LIMIT ?""",
                (spool_id, limit),
            ).fetchall()
        elif filament_id:
            return db.execute(
                """SELECT wr.*, f.brand, f.material, f.family, s.location
                   FROM weight_readings wr
                   JOIN spools s ON s.id = wr.spool_id
                   JOIN filaments f ON f.id = s.filament_id
                   WHERE s.filament_id=?
                   ORDER BY wr.ts DESC LIMIT ?""",
                (filament_id, limit),
            ).fetchall()
        else:
            return db.execute(
                """SELECT wr.*, f.brand, f.material, f.family, s.location
                   FROM weight_readings wr
                   JOIN spools s ON s.id = wr.spool_id
                   JOIN filaments f ON f.id = s.filament_id
                   ORDER BY wr.ts DESC LIMIT ?""",
                (limit,),
            ).fetchall()


# ── Reports ────────────────────────────────────────────────────────────────

def report_by_material():
    with closing(get_db()) as db:
        return db.execute("""
            WITH latest AS (
                SELECT spool_id, net_weight_g
                FROM weight_readings
                WHERE id IN (SELECT MAX(id) FROM weight_readings GROUP BY spool_id)
            )
            SELECT f.material,
                   COUNT(DISTINCT s.id)        AS spool_count,
                   COALESCE(SUM(COALESCE(l.net_weight_g, s.nominal_weight_g)), 0) AS total_net_g,
                   COALESCE(SUM(s.nominal_weight_g), 0) AS total_nominal_g
            FROM spools s
            JOIN filaments f ON f.id = s.filament_id
            LEFT JOIN latest l ON l.spool_id = s.id
            WHERE s.active = 1
            GROUP BY f.material
            ORDER BY f.material
        """).fetchall()


def report_by_location():
    with closing(get_db()) as db:
        return db.execute("""
            WITH latest AS (
                SELECT spool_id, net_weight_g
                FROM weight_readings
                WHERE id IN (SELECT MAX(id) FROM weight_readings GROUP BY spool_id)
            )
            -- Local vazio sai como string vazia: o rótulo "(sem local)" é
            -- apresentação e mora no template, que sabe traduzir. Ver T-883.
            SELECT COALESCE(s.location, '') AS location,
                   COUNT(DISTINCT s.id)        AS spool_count,
                   COALESCE(SUM(COALESCE(l.net_weight_g, s.nominal_weight_g)), 0) AS total_net_g
            FROM spools s
            LEFT JOIN latest l ON l.spool_id = s.id
            WHERE s.active = 1
            GROUP BY location
            ORDER BY location
        """).fetchall()


def report_low_stock(threshold_g=200, threshold_pct=20):
    with closing(get_db()) as db:
        return db.execute("""
            WITH latest AS (
                SELECT spool_id, net_weight_g
                FROM weight_readings
                WHERE id IN (SELECT MAX(id) FROM weight_readings GROUP BY spool_id)
            )
            SELECT s.id, s.location, s.nominal_weight_g,
                   f.brand, f.material, f.family, f.color_hex,
                   f.color_name, f.translucent, f.color_hex2,
                   COALESCE(l.net_weight_g, s.nominal_weight_g) AS current_net_g,
                   CASE WHEN s.nominal_weight_g > 0
                        THEN CAST(COALESCE(l.net_weight_g, s.nominal_weight_g)*100.0/s.nominal_weight_g AS INTEGER)
                        ELSE 0 END AS pct_remaining
            FROM spools s
            JOIN filaments f ON f.id = s.filament_id
            LEFT JOIN latest l ON l.spool_id = s.id
            WHERE s.active = 1
              AND (COALESCE(l.net_weight_g, s.nominal_weight_g) < ? OR
                   (s.nominal_weight_g > 0 AND COALESCE(l.net_weight_g, s.nominal_weight_g)*100.0/s.nominal_weight_g < ?))
            ORDER BY COALESCE(l.net_weight_g, s.nominal_weight_g) ASC
        """, (threshold_g, threshold_pct)).fetchall()


# "Spools near end" is the per-spool concept; "Low stock" (below) is per filament.
report_spools_near_end = report_low_stock


def report_low_stock_by_filament(threshold_g=1000):
    """Filaments whose active spools together hold less than `threshold_g` of net
    filament. Never-weighed spools count as their nominal weight (new, full).
    Filaments with no active spool are not listed."""
    with closing(get_db()) as db:
        return db.execute("""
            WITH latest AS (
                SELECT spool_id, net_weight_g
                FROM weight_readings
                WHERE id IN (SELECT MAX(id) FROM weight_readings GROUP BY spool_id)
            )
            SELECT f.id, f.brand, f.material, f.family, f.color_name,
                   f.color_hex, f.color_hex2, f.translucent,
                   COUNT(s.id) AS spool_count,
                   SUM(COALESCE(l.net_weight_g, s.nominal_weight_g)) AS total_net_g
            FROM filaments f
            JOIN spools s ON s.filament_id = f.id AND s.active = 1
            LEFT JOIN latest l ON l.spool_id = s.id
            GROUP BY f.id
            HAVING SUM(COALESCE(l.net_weight_g, s.nominal_weight_g)) < ?
            ORDER BY total_net_g ASC, f.id ASC
        """, (threshold_g,)).fetchall()


def _month_cutoff(months):
    """Primeiro mês ('YYYY-MM') de uma janela dos últimos `months` meses, contando o
    mês corrente. Devolve None quando `months` é falsy (= sem recorte, "tudo")."""
    if not months:
        return None
    now = datetime.now(timezone.utc)
    idx = now.year * 12 + (now.month - 1) - (months - 1)
    return f"{idx // 12:04d}-{idx % 12 + 1:02d}"


def consumption_report(months=None):
    """Histórico de consumo: quantos rolos foram gastos e quanto filamento saiu por mês.

    `months=12` recorta a janela nos últimos 12 meses (mês corrente incluído);
    `None` traz tudo.

    **Os deltas são calculados em Python, de propósito.** A alternativa natural em SQL
    seria a window function `LAG`, que exige SQLite >= 3.25 — e a versão do SQLite varia
    entre as instalações deste app (há instalações de terceiros que não controlamos).
    Um relatório que estoura em `OperationalError` num servidor antigo é pior do que um
    laço de algumas centenas de linhas aqui.

    Duas limitações que o relatório NÃO esconde (a UI as declara):

    * o total em gramas só enxerga rolos que foram **pesados** — consumo é medido pela
      diferença entre pesagens consecutivas do mesmo rolo, então rolo nunca pesado entra
      na contagem de rolos e não entra nos gramas;
    * datas anteriores a esta versão são **estimadas** (ver o backfill em `init_db`) e
      vêm contadas em `estimated_count` para a UI marcar com ≈.
    """
    cutoff = _month_cutoff(months)

    def _in_window(month):
        return bool(month) and (cutoff is None or month >= cutoff)

    with closing(get_db()) as db:
        readings = db.execute(
            "SELECT spool_id, net_weight_g, ts FROM weight_readings ORDER BY spool_id, ts, id"
        ).fetchall()
        spools = db.execute("""
            SELECT s.id, s.active, s.finished_at, s.finished_at_estimated,
                   f.material, f.brand
              FROM spools s
              JOIN filaments f ON f.id = s.filament_id
        """).fetchall()
        finished_rows = db.execute("""
            SELECT substr(finished_at,1,7)   AS month,
                   COUNT(*)                  AS spools_finished,
                   SUM(finished_at_estimated) AS estimated_count
              FROM spools
             WHERE active = 0 AND finished_at != ''
             GROUP BY month
        """).fetchall()
        # Rolo finalizado sem pesagem nenhuma não tem data e NÃO ganha uma inventada:
        # aparece aqui, fora de qualquer mês. Nunca recortado pela janela — não há mês
        # ao qual atribuí-lo, e escondê-lo faria o total mentir por omissão.
        no_date_count = db.execute(
            "SELECT COUNT(*) FROM spools WHERE active = 0 AND finished_at = ''"
        ).fetchone()[0]

    # ── Deltas: pares consecutivos de pesagens DO MESMO rolo ────────────────
    grams_by_month, grams_by_spool = {}, {}
    prev_id, prev_net = None, None
    for r in readings:
        sid, net, ts = r["spool_id"], r["net_weight_g"], r["ts"]
        if sid != prev_id:                     # primeiro registro do rolo: só ancora
            prev_id, prev_net = sid, net
            continue
        delta, prev_net = prev_net - net, net  # a âncora avança mesmo se o delta cair fora
        if delta <= 0:
            continue        # peso que sobe é troca de tara ou erro de leitura, nunca
                            # consumo negativo — descarta em vez de subtrair
        month = (ts or "")[:7]                 # o consumo é do mês da leitura MAIS RECENTE
        if not _in_window(month):
            continue
        grams_by_month[month] = grams_by_month.get(month, 0.0) + delta
        grams_by_spool[sid] = grams_by_spool.get(sid, 0.0) + delta

    # ── Rolos finalizados por mês ───────────────────────────────────────────
    finished_by_month = {r["month"]: r for r in finished_rows if _in_window(r["month"])}

    by_month = []
    for month in sorted(set(grams_by_month) | set(finished_by_month), reverse=True):
        row = finished_by_month.get(month)
        by_month.append({
            "month": month,
            "spools_finished": row["spools_finished"] if row else 0,
            "estimated_count": (row["estimated_count"] or 0) if row else 0,
            "grams": grams_by_month.get(month, 0.0),
        })

    # ── Quebras por material e por marca ────────────────────────────────────
    def _counts_as_finished(s):
        """Sem janela, todo rolo finalizado conta (inclusive o sem data). Com janela,
        só os que têm data DENTRO dela — sem data não é atribuível a um período."""
        if s["active"]:
            return False
        return True if cutoff is None else _in_window((s["finished_at"] or "")[:7])

    def _breakdown(field):
        """Material/marca ausente vira `name` vazio — o rótulo "(sem material)" /
        "(sem marca)" é apresentação e mora no template, que sabe traduzir. A camada
        de dados não fala i18n. Ver T-883."""
        out = {}
        for s in spools:
            name = (s[field] or "").strip()
            e = out.setdefault(name, {"name": name, "spools_finished": 0, "grams": 0.0})
            if _counts_as_finished(s):
                e["spools_finished"] += 1
            e["grams"] += grams_by_spool.get(s["id"], 0.0)
        return sorted((e for e in out.values() if e["spools_finished"] or e["grams"]),
                      key=lambda e: (-e["grams"], e["name"]))

    return {
        "by_month": by_month,
        "no_date_count": no_date_count,
        "by_material": _breakdown("material"),
        "by_brand": _breakdown("brand"),
        "total_spools_finished": sum(1 for s in spools if _counts_as_finished(s)),
        "total_grams": sum(grams_by_month.values()),
        "period_start": by_month[-1]["month"] if by_month else "",
        "period_end": by_month[0]["month"] if by_month else "",
    }


# ── Label Queue ────────────────────────────────────────────────────────────

def queue_add(spool_id):
    with closing(get_db()) as db:
        db.execute(
            "INSERT OR IGNORE INTO label_queue (spool_id, added_at) VALUES (?,?)",
            (spool_id, now_iso()),
        )
        db.commit()


def queue_remove(spool_id):
    with closing(get_db()) as db:
        db.execute("DELETE FROM label_queue WHERE spool_id=?", (spool_id,))
        db.commit()


def queue_list():
    with closing(get_db()) as db:
        return db.execute(f"""
            {_spool_query_base()}
            WHERE s.id IN (SELECT spool_id FROM label_queue)
            ORDER BY (SELECT added_at FROM label_queue WHERE spool_id = s.id)
        """).fetchall()


def queue_ids():
    with closing(get_db()) as db:
        rows = db.execute("SELECT spool_id FROM label_queue").fetchall()
    return {r["spool_id"] for r in rows}


def queue_count():
    with closing(get_db()) as db:
        return db.execute("SELECT COUNT(*) FROM label_queue").fetchone()[0]


def queue_clear():
    with closing(get_db()) as db:
        db.execute("DELETE FROM label_queue")
        db.commit()


def is_in_queue(spool_id):
    with closing(get_db()) as db:
        row = db.execute("SELECT 1 FROM label_queue WHERE spool_id=?", (spool_id,)).fetchone()
    return row is not None


# ── Search ─────────────────────────────────────────────────────────────────

def search_spools(q):
    p = f"%{q}%"
    with closing(get_db()) as db:
        return db.execute(
            f"""{_spool_query_base()}
                WHERE s.active=1 AND (
                    f.brand LIKE ? OR f.material LIKE ? OR f.family LIKE ?
                    OR s.location LIKE ? OR printf('SP-%04d', s.id) LIKE ?
                )
                ORDER BY f.material, f.brand, s.id LIMIT 100""",
            (p, p, p, p, p),
        ).fetchall()


def search_filaments(q):
    p = f"%{q}%"
    with closing(get_db()) as db:
        return db.execute("""
            SELECT f.*,
                   COUNT(s.id) AS spool_count,
                   SUM(CASE WHEN s.active=1 THEN 1 ELSE 0 END) AS active_count,
                   COALESCE(SUM(CASE WHEN s.active=1 THEN s.nominal_weight_g ELSE 0 END), 0) AS total_nominal_g,
                   COALESCE(SUM(CASE WHEN s.active=1 THEN COALESCE(lw.net_weight_g, s.nominal_weight_g) ELSE 0 END), 0) AS total_net_g
            FROM filaments f
            LEFT JOIN spools s ON s.filament_id = f.id
            LEFT JOIN (
                SELECT spool_id, net_weight_g
                FROM weight_readings
                WHERE id IN (SELECT MAX(id) FROM weight_readings GROUP BY spool_id)
            ) lw ON lw.spool_id = s.id
            WHERE f.brand LIKE ? OR f.material LIKE ? OR f.family LIKE ?
            GROUP BY f.id ORDER BY f.material, f.brand LIMIT 100
        """, (p, p, p)).fetchall()


# ── Materials ──────────────────────────────────────────────────────────────

def get_materials_in_use():
    with closing(get_db()) as db:
        rows = db.execute("SELECT DISTINCT material FROM filaments ORDER BY material").fetchall()
    return [r["material"] for r in rows]


# Baldes de cor básicos (nome PT → hex representante da barra). O nome é a chave
# de tradução usada no template (_()); EN/ES em translations.py.
COLOR_BUCKETS = {
    "Preto":    "#222222",
    "Branco":   "#f5f5f5",
    "Cinza":    "#9aa0a6",
    "Vermelho": "#c0392b",
    "Laranja":  "#e67e22",
    "Amarelo":  "#f1c40f",
    "Verde":    "#27ae60",
    "Ciano":    "#1abc9c",
    "Azul":     "#2e6fd6",
    "Roxo":     "#8e44ad",
    "Rosa":     "#e84393",
    "Marrom":   "#8a5a2b",
}


def classify_color(hex_str):
    """Mapeia um #RRGGBB para um balde de cor básico (junta todos os verdes,
    vermelhos, etc.). Retorna None se o hex for inválido/ausente."""
    s = (hex_str or "").strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        return None
    try:
        r = int(s[0:2], 16) / 255.0
        g = int(s[2:4], 16) / 255.0
        b = int(s[4:6], 16) / 255.0
    except ValueError:
        return None
    h, sat, val = colorsys.rgb_to_hsv(r, g, b)
    hue = h * 360
    if val < 0.18:
        return "Preto"
    if sat < 0.15:
        return "Branco" if val > 0.75 else "Cinza"
    if 10 <= hue < 45 and val < 0.6 and sat > 0.3:
        return "Marrom"
    if hue < 20 or hue >= 345:
        return "Vermelho"
    if hue < 45:
        return "Laranja"
    if hue < 66:
        return "Amarelo"
    if hue < 170:
        return "Verde"
    if hue < 200:
        return "Ciano"
    if hue < 255:
        return "Azul"
    if hue < 290:
        return "Roxo"
    return "Rosa"


def stats_counts():
    """Contagem de spools ATIVOS por marca, material e COR (classificada a partir
    do color_hex). Cada lista vem ordenada por contagem desc."""
    with closing(get_db()) as db:
        brands = db.execute("""
            SELECT f.brand AS name, COUNT(*) AS cnt
            FROM spools s JOIN filaments f ON f.id = s.filament_id
            WHERE s.active = 1
            GROUP BY f.brand ORDER BY cnt DESC, f.brand
        """).fetchall()
        materials = db.execute("""
            SELECT f.material AS name, COUNT(*) AS cnt
            FROM spools s JOIN filaments f ON f.id = s.filament_id
            WHERE s.active = 1
            GROUP BY f.material ORDER BY cnt DESC, f.material
        """).fetchall()
        color_rows = db.execute("""
            SELECT f.color_hex AS hex
            FROM spools s JOIN filaments f ON f.id = s.filament_id
            WHERE s.active = 1
        """).fetchall()
    # Agrupa por balde de cor derivado do hexa.
    buckets = {}
    for r in color_rows:
        name = classify_color(r["hex"])
        if not name:
            continue
        buckets[name] = buckets.get(name, 0) + 1
    colors = sorted(
        ({"name": n, "cnt": c, "color": COLOR_BUCKETS[n]} for n, c in buckets.items()),
        key=lambda d: (-d["cnt"], d["name"]),
    )
    return {
        "brands":    [dict(r) for r in brands],
        "materials": [dict(r) for r in materials],
        "colors":    colors,
    }


def list_inventory(q=None):
    """Spools ATIVOS para o grid de inventário — um item por spool físico
    ('repete' filamentos). Inclui o logo da marca p/ o modal de detalhe."""
    sql = f"""
        SELECT s.id, s.location, s.notes, s.nominal_weight_g, s.purchase_date,
               f.brand, f.material, f.family, f.color_hex, f.color_hex2, f.color_name, f.translucent, f.diameter_mm,
               b.logo_path AS brand_logo,
               {EFFECTIVE_TARE_SQL} AS effective_tare_g,
               sm.name AS model_name,
               wr.net_weight_g AS current_net_g,
               wr.ts AS last_weighed_at
        FROM spools s
        JOIN filaments f ON f.id = s.filament_id
        LEFT JOIN spool_models sm ON sm.id = s.spool_model_id
        LEFT JOIN brands b ON b.name = f.brand
        LEFT JOIN weight_readings wr ON wr.id = (
            SELECT MAX(id) FROM weight_readings WHERE spool_id = s.id
        )
        WHERE s.active = 1
    """
    params = []
    if q:
        p = f"%{q}%"
        sql += (" AND (f.brand LIKE ? OR f.material LIKE ? OR f.family LIKE ?"
                " OR s.location LIKE ? OR printf('SP-%04d', s.id) LIKE ?"
                " OR f.color_name LIKE ?)")
        params = [p, p, p, p, p, p]
    sql += " ORDER BY f.material, f.brand, f.family, s.id"
    with closing(get_db()) as db:
        return db.execute(sql, params).fetchall()


def dashboard_stats():
    with closing(get_db()) as db:
        total_spools = db.execute("SELECT COUNT(*) FROM spools WHERE active=1").fetchone()[0]
        total_filaments = db.execute("SELECT COUNT(*) FROM filaments").fetchone()[0]
        recent_weighings = db.execute("""
            SELECT wr.ts, wr.net_weight_g, f.brand, f.material, f.family, s.id AS spool_id
            FROM weight_readings wr
            JOIN spools s ON s.id = wr.spool_id
            JOIN filaments f ON f.id = s.filament_id
            ORDER BY wr.ts DESC LIMIT 5
        """).fetchall()
    return {
        "total_spools": total_spools,
        "total_filaments": total_filaments,
        "recent_weighings": recent_weighings,
    }
