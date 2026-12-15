"""B2B-Regeln für Visitenkarten (DE/EU): prüfbare Hinweise, keine Rechtsberatung, nie blockierend."""
import sys

import pytest

from conftest import ROOT
sys.path.insert(0, str(ROOT / "scripts"))
import b2b_rules  # noqa: E402
from make_card import render_card  # noqa: E402

OK = {"name": "Mara Beispiel", "headline": "Leiterin Vertrieb", "company": "Beispiel Logistik GmbH",
      "email": "mara@beispiel.de", "phone": "+49 201 000000", "website": "beispiel.de",
      "linkedin_url": "https://www.linkedin.com/in/mara-beispiel/"}


def ids(profile, **kw):
    return {r["id"] for r in b2b_rules.check(profile, **kw)}


def test_clean_card_has_no_warnings():
    assert [r for r in b2b_rules.check(OK) if r["level"] == "warnung"] == []


def test_every_finding_has_id_level_text_and_source():
    res = b2b_rules.check(dict(OK, company="Beispiel", phone="0201 123", headline="Bester Anwalt 🚀"))
    assert res
    for r in res:
        assert set(r) >= {"id", "level", "text", "source"} and r["level"] in ("warnung", "hinweis")
        assert r["text"] and (r["source"].startswith("https://") or r["id"] in ("emoji", "muster"))


def test_company_without_legal_form_is_flagged():
    assert "rechtsform" in ids(dict(OK, company="Beispiel Logistik"))
    for good in ("Beispiel GmbH", "Muster UG (haftungsbeschränkt)", "Muster AG", "Muster GmbH & Co. KG", "Muster e.K.",
                 "Muster GbR", "Muster SE", "Muster Ltd.", "Muster Inc.", "Muster mbH", "Muster e. V."):
        assert "rechtsform" not in ids(dict(OK, company=good)), good


def test_capital_company_gets_register_hint():
    assert "geschaeftsbrief" in ids(OK)
    assert "geschaeftsbrief" not in ids(dict(OK, company="Mara Beispiel e.K."))


def test_website_missing_or_present_gives_imprint_hint():
    assert "impressum_fehlt" in ids(dict(OK, website=""))
    assert "impressum" in ids(OK) and "impressum_fehlt" not in ids(OK)


def test_tracking_parameters_in_website_are_flagged():
    assert "tracking" in ids(dict(OK, website="beispiel.de/?utm_source=karte"))
    assert "tracking" not in ids(OK)


@pytest.mark.parametrize("headline", ["Rechtsanwalt", "Steuerberaterin", "Wirtschaftsprüfer", "Architekt",
                                      "Zahnärztin", "Heilpraktiker"])
def test_regulated_professions_get_chamber_hint(headline):
    assert "beruf" in ids(dict(OK, headline=headline))


def test_lawyer_specialist_claim_is_warned():
    r = b2b_rules.check(dict(OK, headline="Rechtsanwalt und Spezialist für Arbeitsrecht"))
    assert any(x["id"] == "fachanwalt" and x["level"] == "warnung" for x in r)
    assert "fachanwalt" not in ids(dict(OK, headline="Rechtsanwalt"))


@pytest.mark.parametrize("headline", ["Der beste Berater der Region", "Nr. 1 für Logistik", "garantiert günstig",
                                      "Einzigartiger Marktführer"])
def test_superlatives_are_warned(headline):
    r = b2b_rules.check(dict(OK, headline=headline))
    assert any(x["id"] == "alleinstellung" and x["level"] == "warnung" for x in r)


def test_normal_headline_is_not_a_superlative():
    assert "alleinstellung" not in ids(dict(OK, headline="Beraterin für Lieferketten"))


@pytest.mark.parametrize("phone,flag", [("+49 (0)201 000000", True), ("0201 000000", True), ("+49 201 000000", False),
                                        ("+41 44 000 00 00", False)])
def test_phone_format(phone, flag):
    assert ("telefon" in ids(dict(OK, phone=phone))) is flag


def test_mobile_number_gets_privacy_hint():
    assert "mobil" in ids(dict(OK, phone="+49 171 1234567"))
    assert "mobil" in ids(dict(OK, phone="0171 1234567"))
    assert "mobil" not in ids(OK)


def test_freemail_gets_hint():
    assert "freemail" in ids(dict(OK, email="mara@gmail.com"))
    assert "freemail" not in ids(OK)


@pytest.mark.parametrize("field", ["name", "headline", "company", "location"])
def test_emoji_in_text_is_warned(field):
    r = b2b_rules.check(dict(OK, **{field: "Test 🚀"}))
    assert any(x["id"] == "emoji" and x["level"] == "warnung" for x in r)


def test_titles_get_hint():
    assert "titel" in ids(dict(OK, name="Dr. Mara Beispiel"))
    assert "titel" in ids(dict(OK, headline="Prof. für Logistik"))
    assert "titel" not in ids(OK)


def test_design_guardrails():
    assert "muster" in ids(OK, pattern="circuit", intensity="strong")
    assert "muster" not in ids(OK, pattern="circuit", intensity="normal")
    assert "muster" not in ids(OK, pattern="none", intensity="strong")
    assert "format" in ids(OK, fmt="us")
    assert "format" not in ids(OK, fmt="eu")


def test_photo_hint_only_when_photo_used():
    assert "foto" in ids(OK, use_photo=True)
    assert "foto" not in ids(OK)


def test_english_texts_available():
    r = b2b_rules.check(dict(OK, company="Beispiel"), lang="en")
    assert any("legal form" in x["text"].lower() for x in r)


def test_rules_never_raise_on_odd_input():
    assert isinstance(b2b_rules.check({}), list)
    assert isinstance(b2b_rules.check({"name": None, "headline": 5, "phone": ["x"]}), list)


def test_render_card_report_contains_b2b():
    res = render_card(dict(OK, company="Beispiel"), {})
    assert any(r["id"] == "rechtsform" for r in res["report"]["b2b"])
