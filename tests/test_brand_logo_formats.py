"""Logo de marca: só PNG/JPEG/WEBP/ICO entram (labels.LOGO_FORMATS).

Image.open() sem `formats=` expõe todos os decodificadores do Pillow a bytes vindos
de servidor remoto ou de upload; ver docs/ARMADILHAS.md.
"""
import io

import pytest
from PIL import Image

import labels


def _img(fmt):
    buf = io.BytesIO()
    Image.new("RGB", (16, 16), "blue").save(buf, fmt)  # ICO < 16 px sai vazio no Pillow 12 (3.10)
    return buf.getvalue()


@pytest.mark.parametrize("fmt", ["PNG", "JPEG", "WEBP", "ICO"])
def test_allowed_formats_pass(fmt):
    assert labels.is_valid_logo(_img(fmt))


@pytest.mark.parametrize("fmt", ["TIFF", "GIF", "BMP"])
def test_other_formats_rejected(fmt):
    assert not labels.is_valid_logo(_img(fmt))


def test_garbage_and_truncated_rejected():
    assert not labels.is_valid_logo(b"not an image")
    assert not labels.is_valid_logo(_img("PNG")[:20])


def test_fetch_brand_logo_skips_bad_source_and_uses_next(app_module, db, monkeypatch, tmp_path):
    monkeypatch.setattr(app_module, "BRANDS_DIR", tmp_path / "brands")
    db.create_brand("Acme")
    good = _img("PNG")
    payloads = iter([_img("TIFF"), good])
    monkeypatch.setattr(app_module, "_try_fetch_image", lambda url: next(payloads))
    assert app_module._fetch_brand_logo("Acme", "acme.com") is True
    assert (tmp_path / "brands" / "acme.png").read_bytes() == good


def test_fetch_brand_logo_all_sources_bad(app_module, db, monkeypatch, tmp_path):
    monkeypatch.setattr(app_module, "BRANDS_DIR", tmp_path / "brands")
    db.create_brand("Acme")
    monkeypatch.setattr(app_module, "_try_fetch_image", lambda url: _img("GIF"))
    assert app_module._fetch_brand_logo("Acme", "acme.com") is False
    assert not (tmp_path / "brands" / "acme.png").exists()


def test_upload_rejects_non_logo_payload(auth_client, db, monkeypatch, tmp_path):
    import routes.admin as admin_mod
    monkeypatch.setattr(admin_mod, "BRANDS_DIR", tmp_path / "brands")
    db.create_brand("Acme")
    resp = auth_client.post("/admin/brands/upload", data={
        "brand_name": "Acme",
        "logo": (io.BytesIO(_img("TIFF")), "logo.png"),
    }, content_type="multipart/form-data")
    assert resp.status_code == 302
    assert not (tmp_path / "brands" / "acme.png").exists()
