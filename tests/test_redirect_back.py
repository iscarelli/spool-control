"""set_lang / demo_blocked / handler de CSRF só voltam para Referer do MESMO host
(open redirect, CodeQL py/url-redirection)."""
import pytest


def _lang(client, referer):
    headers = {"Referer": referer} if referer else {}
    return client.get("/lang/en", headers=headers)


def test_same_host_referer_goes_back(client):
    r = _lang(client, "http://localhost/spools?page=2")
    assert r.status_code == 302
    assert r.headers["Location"] == "/spools?page=2"


@pytest.mark.parametrize("ref", [
    "https://evil.example/phish",
    "http://localhost.evil.example/x",
    "http://localhost//evil.example/x",
    "javascript:alert(1)",
    "",
])
def test_foreign_or_odd_referer_goes_to_default(client, ref):
    r = _lang(client, ref)
    assert r.status_code == 302
    assert r.headers["Location"] == "/"


def test_demo_blocked_uses_same_origin_check(auth_client, app_module, db, monkeypatch):
    monkeypatch.setattr(app_module, "DEMO_MODE", True)
    db.create_brand("Acme")
    r = auth_client.post("/admin/brands/fetch", data={"brand_name": "Acme", "domain": "a.com"},
                         headers={"Referer": "https://evil.example/x"})
    assert r.headers["Location"] == "/"
    r = auth_client.post("/admin/brands/fetch", data={"brand_name": "Acme", "domain": "a.com"},
                         headers={"Referer": "http://localhost/admin/brands"})
    assert r.headers["Location"] == "/admin/brands"


def test_csrf_error_handler_ignores_foreign_referer(app_module):
    app_module.app.config.update(WTF_CSRF_ENABLED=True)
    c = app_module.app.test_client()
    r = c.post("/login", data={"username": "a", "password": "b"},
               headers={"Referer": "https://evil.example/x"})
    assert r.status_code == 400
    assert "evil.example" not in r.headers.get("Location", "")
    assert r.headers["Location"] == "/login"
