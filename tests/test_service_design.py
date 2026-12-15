"""A-023: Gestaltung im Online-Dienst (Layout, Muster, Farben, LinkedIn-Foto, Vorschau, Download)."""
import base64
import io
import sys
import time

import pytest
from PIL import Image

from conftest import ROOT
sys.path.insert(0, str(ROOT))
from service import core  # noqa: E402

BASE = "https://bc.example.test"
BODY = {"linkedin_url": "linkedin.com/in/mara-beispiel", "headline": "Gründerin", "company": "Beispiel GmbH",
        "email": "mara@beispiel.de", "layout": "split", "pattern": "circuit", "theme": "light",
        "primary": "#0F766E", "secondary": "#F59E0B"}
PIC = "https://media.licdn.com/dms/image/abc/profile-displayphoto.jpg"


@pytest.fixture(autouse=True)
def env(monkeypatch):
    monkeypatch.setenv("SESSION_SECRET", "x" * 48)
    monkeypatch.setenv("PUBLIC_BASE_URL", BASE)
    monkeypatch.setenv("PASS_ORG_NAME", "KI AffAIrs")


def _session(**kw):
    return {"sub": "abc123", "name": "Mara Beispiel", "email": "mara@gmx.de", "picture": PIC, "token": "tok",
            "exp": time.time() + 600, **kw}


def _png_bytes(color=(200, 30, 30)):
    buf = io.BytesIO()
    Image.new("RGB", (64, 64), color).save(buf, "PNG")
    return buf.getvalue()


def _decode(data_uri):
    assert data_uri.startswith("data:image/png;base64,")
    raw = base64.b64decode(data_uri.split(",", 1)[1])
    assert raw.startswith(b"\x89PNG")
    return raw


# --- Control: erlaubte Gestaltung funktioniert ------------------------------------------------------

def test_design_returns_front_and_back_png_and_report():
    res = core.design(_session(), dict(BODY))
    _decode(res["front"])
    _decode(res["back"])
    assert res["report"]["layout"] == "split" and res["report"]["pattern"] == "circuit"
    assert res["report"]["min_text_contrast"] >= 4.5


def test_design_changes_with_layout():
    a = _decode(core.design(_session(), dict(BODY, layout="classic"))["front"])
    b = _decode(core.design(_session(), dict(BODY, layout="diagonal"))["front"])
    assert a != b


def test_design_file_pdf_and_png():
    pdf = core.design_file(_session(), dict(BODY), "pdf")
    assert pdf[0].startswith(b"%PDF") and pdf[2] == "application/pdf"
    png = core.design_file(_session(), dict(BODY), "front")
    assert png[0].startswith(b"\x89PNG") and png[1].endswith(".png")


def test_design_report_carries_b2b_findings():
    res = core.design(_session(), dict(BODY, company="Beispiel", headline="Der beste Berater 🚀"))
    found = {r["id"]: r["level"] for r in res["report"]["b2b"]}
    assert found["rechtsform"] == "warnung" and found["alleinstellung"] == "warnung" and found["emoji"] == "warnung"
    clean = core.design(_session(), dict(BODY, company="Beispiel GmbH", headline="Beraterin"))
    assert [r for r in clean["report"]["b2b"] if r["level"] == "warnung"] == []


# --- Misuse: Eingaben werden am Server geprüft --------------------------------------------------------

def test_design_needs_session():
    with pytest.raises(core.ServiceError) as e:
        core.design(None, dict(BODY))
    assert e.value.status == 401


@pytest.mark.parametrize("field,value", [("layout", "../../etc/passwd"), ("pattern", "<script>"),
                                         ("theme", "neon"), ("corners", "spitz"), ("photo_shape", "stern"),
                                         ("intensity", "extrem"), ("format", "xxl"), ("back", "video")])
def test_design_rejects_unknown_options(field, value):
    with pytest.raises(core.ServiceError) as e:
        core.design(_session(), dict(BODY, **{field: value}))
    assert e.value.status == 400


def test_design_rejects_bad_color_and_non_string():
    for bad in ("rot", "#12", "url(x)", {"a": 1}):
        with pytest.raises(core.ServiceError) as e:
            core.design(_session(), dict(BODY, primary=bad))
        assert e.value.status == 400


def test_design_file_rejects_unknown_kind():
    with pytest.raises(core.ServiceError) as e:
        core.design_file(_session(), dict(BODY), "exe")
    assert e.value.status == 400


def test_name_cannot_be_overridden_in_design():
    res = core.design(_session(), dict(BODY, name="Elon Fake"))
    assert "Elon" not in str(res["report"])


# --- Foto: nur LinkedIn-CDN, nur aus der Sitzung, nur wenn gewünscht -------------------------------------

def test_photo_not_fetched_unless_requested():
    called = []
    core.design(_session(), dict(BODY), photo_http=lambda *a, **k: called.append(a))
    assert called == []


def test_photo_fetched_only_from_linkedin_cdn_and_used():
    seen = []

    def fake(url, **kw):
        seen.append(url)
        return _png_bytes()

    res = core.design(_session(), dict(BODY, use_photo=True, layout="split"), photo_http=fake)
    assert seen == [PIC]
    plain = core.design(_session(), dict(BODY, use_photo=False, layout="split"))
    assert _decode(res["front"]) != _decode(plain["front"])


@pytest.mark.parametrize("pic", ["http://media.licdn.com/x.jpg", "https://evil.example/x.png",
                                 "https://media.licdn.com.evil.example/x.png", "file:///etc/passwd",
                                 "https://127.0.0.1/x.png", "https://media.licdn.com@evil.example/x.png", ""])
def test_photo_from_foreign_host_never_fetched(pic):
    called = []
    res = core.design(_session(picture=pic), dict(BODY, use_photo=True),
                      photo_http=lambda *a, **k: called.append(a))
    assert called == []
    assert any("Foto" in w for w in res["report"]["warnings"]) or pic == ""


def test_photo_url_from_form_is_ignored():
    called = []
    core.design(_session(picture=""), dict(BODY, use_photo=True, picture="https://media.licdn.com/evil.png",
                                           photo="https://media.licdn.com/evil.png"),
                photo_http=lambda *a, **k: called.append(a))
    assert called == []


def test_photo_that_is_not_an_image_is_dropped_with_warning():
    res = core.design(_session(), dict(BODY, use_photo=True), photo_http=lambda url, **k: b"<html>nope</html>")
    assert any("Foto" in w for w in res["report"]["warnings"])
    _decode(res["front"])


def test_photo_fetch_error_does_not_break_card():
    def boom(url, **k):
        raise OSError("down")

    res = core.design(_session(), dict(BODY, use_photo=True), photo_http=boom)
    assert any("Foto" in w for w in res["report"]["warnings"])
    _decode(res["front"])


# --- HTTP-Ebene: Herkunft, Sitzung, Download ---------------------------------------------------------------

import http.client  # noqa: E402
import json  # noqa: E402
import threading  # noqa: E402
from http.server import ThreadingHTTPServer  # noqa: E402

from service.http import Handler  # noqa: E402


@pytest.fixture
def server():
    srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield srv.server_address[1]
    srv.shutdown()


def _req(port, path, body, origin=BASE, cookie=True):
    headers = {"Origin": origin, "Content-Type": "application/json"}
    if cookie:
        headers["Cookie"] = f"{core.SESSION_COOKIE}={core.seal(_session())}"
    c = http.client.HTTPConnection("127.0.0.1", port, timeout=20)
    c.request("POST", path, body=json.dumps(body), headers=headers)
    r = c.getresponse()
    return r.status, dict(r.getheaders()), r.read()


def test_http_design_works_for_signed_in_user(server):
    status, _, raw = _req(server, "/api/design", BODY)
    assert status == 200 and json.loads(raw)["front"].startswith("data:image/png;base64,")


def test_http_design_foreign_origin_and_no_session(server):
    assert _req(server, "/api/design", BODY, origin="https://evil.example")[0] == 403
    assert _req(server, "/api/design", BODY, cookie=False)[0] == 401
    assert _req(server, "/api/design/download", dict(BODY, kind="pdf"), cookie=False)[0] == 401


def test_http_design_unknown_option_is_400_and_state_unchanged(server):
    status, headers, raw = _req(server, "/api/design", dict(BODY, layout="x"))
    assert status == 400 and "Set-Cookie" not in headers and b"Traceback" not in raw


def test_http_design_download_pdf(server):
    status, headers, raw = _req(server, "/api/design/download", dict(BODY, kind="pdf"))
    assert status == 200 and raw.startswith(b"%PDF") and "attachment" in headers["Content-Disposition"]
    assert _req(server, "/api/design/download", dict(BODY, kind="zip"))[0] == 400
