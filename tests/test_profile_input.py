"""A-021 (neu): Profiladresse selbst einfügen. Keine Suchmaschine, dafür bereinigt und prüft der Dienst die Eingabe."""
import json
import shutil
import subprocess
import sys

import pytest

from conftest import ROOT
sys.path.insert(0, str(ROOT))
from common import validate_linkedin_url  # noqa: E402

NODE = shutil.which("node")


def js(value):
    code = ("const p=require(%r);process.stdout.write(JSON.stringify(p.normalize(%s)))"
            % (str(ROOT / "public" / "profile-url.js"), json.dumps(value)))
    out = subprocess.run([NODE, "-e", code], capture_output=True, text=True, check=True, timeout=20).stdout
    return json.loads(out)


pytestmark = pytest.mark.skipif(not NODE, reason="node fehlt")


@pytest.mark.parametrize("raw", [
    "https://www.linkedin.com/in/clauszeissler",
    "linkedin.com/in/clauszeissler/",
    "https://de.linkedin.com/in/clauszeissler?utm_source=share&utm_medium=member_ios&utm_campaign=share_via",
    "  https://www.linkedin.com/in/clauszeissler/?originalSubdomain=de#x  ",
    "Schau dir mein Profil an: https://www.linkedin.com/in/clauszeissler?trk=public und melde dich",
    "HTTPS://WWW.LINKEDIN.COM/IN/clauszeissler",
])
def test_js_cleans_all_common_forms(raw):
    r = js(raw)
    assert r["ok"] is True and r["url"] == "https://www.linkedin.com/in/clauszeissler/"


def test_js_umlaut_profile_is_encoded_like_the_server():
    r = js("https://de.linkedin.com/in/clauszeißler")
    assert r["ok"] and r["url"] == validate_linkedin_url("https://de.linkedin.com/in/clauszeißler")


@pytest.mark.parametrize("raw,reason", [
    ("", "leer"),
    ("   ", "leer"),
    ("https://lnkd.in/abc123", "kurzlink"),
    ("https://www.linkedin.com/company/ki-affairs/", "firma"),
    ("https://www.linkedin.com/in/me/", "eigenes-profil-offen"),
    ("https://www.linkedin.com/feed/", "kein-profil"),
    ("https://evil.example/in/clauszeissler", "kein-profil"),
    ("https://www.linkedin.com.evil.example/in/clauszeissler", "kein-profil"),
    ("clauszeissler", "kein-profil"),
])
def test_js_rejects_with_helpful_reason(raw, reason):
    r = js(raw)
    assert r["ok"] is False and r["reason"] == reason and r["message"]


def test_server_rejects_me_placeholder_and_foreign_hosts():
    for bad in ("https://www.linkedin.com/in/me/", "https://www.linkedin.com.evil.example/in/x1/",
                "https://evil.example/in/clauszeissler"):
        with pytest.raises(ValueError):
            validate_linkedin_url(bad)
    assert validate_linkedin_url("linkedin.com/in/clauszeissler?x=1") == "https://www.linkedin.com/in/clauszeissler/"


# --- Brave ist ausgebaut ---------------------------------------------------------------------------------

def test_search_feature_is_gone():
    from service import core
    assert not hasattr(core, "find_profiles") and not hasattr(core, "BRAVE_URL")
    html = (ROOT / "public" / "index.html").read_text(encoding="utf-8")
    app = (ROOT / "public" / "app.js").read_text(encoding="utf-8")
    assert "Brave" not in html and "find-profile" not in app and 'id="find"' not in html
    assert "profile-url.js" in html and "linkedin.com/in/me/" in html


def test_find_route_is_404_and_health_has_no_search():
    import http.client
    import threading
    from http.server import ThreadingHTTPServer

    from service.http import Handler
    srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        c = http.client.HTTPConnection("127.0.0.1", srv.server_address[1], timeout=5)
        c.request("GET", "/api/health")
        assert "search" not in json.loads(c.getresponse().read()).get("configured", {})
    finally:
        srv.shutdown()
