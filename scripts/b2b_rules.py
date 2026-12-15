"""B2B-Regeln für Visitenkarten (Deutschland/EU). Quellen und Grenzen: references/b2b-regeln.md.

Der Generator blockiert nie. Er meldet Befunde mit Stufe und Quelle, damit niemand aus Versehen eine
Karte druckt, die rechtlich oder im Auftritt angreifbar ist. Das ersetzt keine Rechtsberatung.

Stufen:
- warnung: wahrscheinlich ein Problem (Ausdruck, Abmahnrisiko, unprofessionell). Vor dem Druck beheben.
- hinweis: hängt vom Einzelfall ab. Bitte selbst prüfen.
"""
from __future__ import annotations

import re

SRC = {
    "hgb": "https://www.gesetze-im-internet.de/hgb/__37a.html",
    "gmbhg": "https://www.gesetze-im-internet.de/gmbhg/__35a.html",
    "ddg": "https://www.gesetze-im-internet.de/ddg/__5.html",
    "bora": "https://lxgesetze.de/bora/6",
    "uwg": "https://www.gesetze-im-internet.de/uwg_2004/__5.html",
    "hwg": "https://www.verbraucherzentrale.de/wissen/gesundheit-pflege/aerzte-und-kliniken/wie-aerztinnen-und-aerzte-werben-duerfen-55121",
    "dsgvo": "https://eur-lex.europa.eu/eli/reg/2016/679/oj",
    "din5008": "https://www.gruendung.de/din-5008/telefonnummern/",
    "format": "https://www.macwelt.de/article/957112/know-how-normsatz.html",
    "tracking": "https://www.ihk.de/regensburg/fachthemen/recht/online-recht-und-datenschutz/eu-datenschutzgrundverordnung/anforderungen-an-websites-nach-der-ds-gvo-4158848",
}

LEGAL_FORM = re.compile(
    r"(\bgmbh\b|\bmbh\b|\bug\b|\bag\b|\bse\b|\bkg\b|\bkgaa\b|\bohg\b|\bgbr\b|\bpartg\b|\bpartnerschaft|\be\.?\s?k\.?|\be\.?\s?v\.?"
    r"|\be\.?\s?kfr\.?|\beg\b|\bltd\b|\binc\b|\bllc\b|\bllp\b|\bsarl\b|\bsàrl\b|\bs\.?a\.?\b|\bb\.?v\.?\b|\bgmbh\s*&\s*co)",
    re.IGNORECASE)
CAPITAL_FORM = re.compile(r"(\bgmbh\b|\bmbh\b|\bug\b|\bag\b|\bse\b|\bkgaa\b|\bgmbh\s*&\s*co|\bltd\b|\bllc\b)", re.IGNORECASE)
PROFESSIONS = re.compile(
    r"(rechtsanw[aä]lt|rechtsanw[aä]ltin|steuerberater|wirtschaftspr[uü]fer|architekt|[aä]rztin?\b|arzt\b|zahn[aä]rzt|"
    r"heilpraktiker|psychotherapeut|apotheker|notar)", re.IGNORECASE)
HEALTH = re.compile(r"(arzt|ärzt|aerzt|zahn|heilpraktiker|psychotherapeut|apotheker|therap)", re.IGNORECASE)
LAWYER = re.compile(r"rechtsanw[aä]lt", re.IGNORECASE)
SUPERLATIVE = re.compile(
    r"(\bbeste[rnms]?\b|\bbest\b|\bnr\.?\s?1\b|\bnummer\s?(eins|1)\b|\bmarktf[uü]hrer|\bf[uü]hrend\w*|\bgarantiert\b|"
    r"\beinzigartig\w*|\bg[uü]nstigste\w*|\bunschlagbar\w*|\bnumber\s?(one|1)\b|\bleading\b|\bguaranteed\b)", re.IGNORECASE)
TITLE = re.compile(r"(\bdr\.|\bprof\.|\bdipl\.|\bdoktor\b|\bprofessor\b)", re.IGNORECASE)
MOBILE_DE = re.compile(r"^(\+49\s?\(?0?\)?\s?|0)1[567]\d")
EMOJI = re.compile("[\U0001F000-\U0001FAFF\U00002600-\U000027BF\U0001F900-\U0001F9FF\U00002B00-\U00002BFF←-⇿]")
FREEMAIL = {"gmx.de", "gmx.net", "gmx.at", "gmx.ch", "web.de", "t-online.de", "freenet.de", "gmail.com",
            "googlemail.com", "outlook.com", "outlook.de", "hotmail.com", "hotmail.de", "live.com", "live.de",
            "msn.com", "yahoo.com", "yahoo.de", "icloud.com", "me.com", "mac.com", "aol.com", "aol.de",
            "posteo.de", "mailbox.org", "proton.me", "protonmail.com", "gmx.com", "mail.de", "arcor.de"}

T = {
    "de": {
        "rechtsform": "Die Firma „{v}“ nennt keine Rechtsform (z. B. GmbH, UG, e. K.). Die Rechtsform gehört zur Firma, vor allem bei Kapitalgesellschaften. Bitte vollständig eintragen.",
        "geschaeftsbrief": "Bei GmbH, UG oder AG verlangt das Gesetz auf Geschäftsbriefen Sitz, Registergericht, Registernummer und Geschäftsführung. Ob eine übergebene Karte als Geschäftsbrief gilt, ist nicht eindeutig geklärt. Sicher ist: Diese Angaben stehen vollständig im Impressum der verlinkten Seite.",
        "impressum_fehlt": "Keine Website angegeben. Geschäftsmäßige Angebote brauchen ein Impressum (§ 5 DDG). Der QR-Code führt zu LinkedIn, ergänze deshalb die Website mit Impressum.",
        "impressum": "Die Website auf der Karte braucht ein Impressum mit den Pflichtangaben nach § 5 DDG, erreichbar mit höchstens zwei Klicks. Das kann der Generator nicht prüfen.",
        "tracking": "Die Website-Adresse enthält Tracking-Parameter. Tracking braucht in der Regel eine Einwilligung. Auf einer gedruckten Karte besser die saubere Adresse nutzen.",
        "beruf": "Reglementierter Beruf erkannt. Im Impressum der Website gehören Kammer, gesetzliche Berufsbezeichnung und Verleihungsstaat dazu (§ 5 DDG). Die Berufsordnung begrenzt zudem die Werbung. Titel nur führen, wenn du sie verliehen bekommen hast.",
        "fachanwalt": "„Spezialist“ bei Rechtsanwälten kann mit dem Fachanwaltstitel verwechselt werden. „Fachanwalt für …“ darf nur führen, wer ihn von der Kammer verliehen bekam. Bitte Wortwahl mit der Kammer abgleichen.",
        "alleinstellung": "„{v}“ ist eine Spitzen- oder Garantieaussage. Sie muss belegbar sein, sonst droht eine Abmahnung (UWG). Bei Heilberufen gilt zusätzlich das Heilmittelwerbegesetz. Auf einer Visitenkarte besser sachlich bleiben.",
        "telefon": "Telefonnummer bitte international schreiben, ohne (0): „+49 201 123456“. Das ist auch im Ausland wählbar.",
        "mobil": "Das ist eine Mobilnummer. Prüfe, ob du sie bewusst geschäftlich verteilen willst, und nimm sie nicht auf, wenn sie privat ist (Datenminimierung).",
        "freemail": "Die E-Mail-Adresse ist ein Privatanbieter (z. B. gmail.com, gmx.de). Im B2B wirkt eine Adresse mit eigener Firmen-Domain seriöser. Private Adressen gehören nicht ungefragt auf Karten.",
        "emoji": "Emojis oder Symbole im Text wirken auf B2B-Karten unprofessionell und werden im Druck oft falsch dargestellt. Bitte entfernen.",
        "titel": "Akademische Titel nur eintragen, wenn sie dir verliehen wurden und du sie führen darfst. Schreibweise: „Dr. Vorname Nachname“.",
        "muster": "Kräftige Muster wirken auf einer B2B-Karte unruhig und drücken die Lesbarkeit. Empfehlung: „dezent“ oder „normal“.",
        "format": "In Deutschland ist 85 × 55 mm üblich. Das US-Format passt nicht in deutsche Kartenhalter. Nur nutzen, wenn die Karte in den USA verteilt wird.",
        "foto": "Nur dein eigenes Foto verwenden. Fotos anderer Personen brauchen deren Einwilligung (DSGVO).",
    },
    "en": {
        "rechtsform": "The company name “{v}” has no legal form (e.g. GmbH, Ltd, Inc). The legal form is part of the company name, especially for limited companies. Please add it in full.",
        "geschaeftsbrief": "For German GmbH, UG or AG, business letters must show registered seat, court, register number and management. Whether a handed-over card counts as a business letter is unsettled. Safe approach: put these details in the imprint of the linked page.",
        "impressum_fehlt": "No website given. Commercial offers need an imprint (§ 5 DDG). The QR code leads to LinkedIn, so add a website with an imprint.",
        "impressum": "The website on the card needs an imprint with the mandatory details under § 5 DDG, reachable within two clicks. The generator cannot check this.",
        "tracking": "The website address contains tracking parameters. Tracking usually needs consent. Use the clean address on a printed card.",
        "beruf": "Regulated profession detected. The website imprint must name the chamber, the legal job title and the state that granted it (§ 5 DDG). Professional rules also limit advertising. Only use titles you were granted.",
        "fachanwalt": "“Specialist” for lawyers can be confused with the German “Fachanwalt” title, which only the bar chamber grants. Check the wording with your chamber.",
        "alleinstellung": "“{v}” is a superlative or guarantee claim. It must be provable, otherwise a cease-and-desist (UWG) is likely. Health professions also fall under the German Medicinal Products Advertising Act. Keep business cards factual.",
        "telefon": "Write the phone number internationally without (0): “+49 201 123456”.",
        "mobil": "This is a mobile number. Check that you want to hand it out for business and leave it off if it is private (data minimisation).",
        "freemail": "The email address is from a consumer provider (e.g. gmail.com). In B2B an address on your own company domain looks more credible.",
        "emoji": "Emojis or symbols look unprofessional on B2B cards and often print wrongly. Please remove them.",
        "titel": "Only list academic titles you were awarded and may use. Spelling: “Dr. First Last”.",
        "muster": "Strong patterns look busy on a B2B card and hurt legibility. Use “subtle” or “normal”.",
        "format": "85 × 55 mm is common in Germany. The US size does not fit German card holders. Use it only for US distribution.",
        "foto": "Only use your own photo. Photos of other people need their consent (GDPR).",
    },
}

LEVEL = {"rechtsform": "warnung", "geschaeftsbrief": "hinweis", "impressum_fehlt": "hinweis", "impressum": "hinweis",
         "tracking": "warnung", "beruf": "hinweis", "fachanwalt": "warnung", "alleinstellung": "warnung",
         "telefon": "warnung", "mobil": "hinweis", "freemail": "hinweis", "emoji": "warnung", "titel": "hinweis",
         "muster": "hinweis", "format": "hinweis", "foto": "hinweis"}
SOURCE = {"rechtsform": "hgb", "geschaeftsbrief": "gmbhg", "impressum_fehlt": "ddg", "impressum": "ddg",
          "tracking": "tracking", "beruf": "ddg", "fachanwalt": "bora", "alleinstellung": "uwg", "telefon": "din5008",
          "mobil": "dsgvo", "freemail": "dsgvo", "emoji": None, "titel": "ddg", "muster": None,
          "format": "format", "foto": "dsgvo"}


def _s(value) -> str:
    return value.strip() if isinstance(value, str) else ""


def check(profile: dict, *, fmt="eu", pattern="none", intensity="normal", use_photo=False, lang="de") -> list[dict]:
    """Liefert Befunde als Liste von {id, level, text, source}. Wirft nie bei ungewöhnlichen Eingaben."""
    p = profile if isinstance(profile, dict) else {}
    tx = T["en" if lang == "en" else "de"]
    name, headline, company = _s(p.get("name")), _s(p.get("headline")), _s(p.get("company"))
    location, website, phone, email = _s(p.get("location")), _s(p.get("website")), _s(p.get("phone")), _s(p.get("email"))
    out: list[dict] = []

    def add(rule_id, **fmt_args):
        out.append({"id": rule_id, "level": LEVEL[rule_id], "text": tx[rule_id].format(**fmt_args),
                    "source": SRC[SOURCE[rule_id]] if SOURCE[rule_id] else ""})  # leer = Konvention ohne Rechtsquelle

    if company and not LEGAL_FORM.search(company):
        add("rechtsform", v=company)
    if company and CAPITAL_FORM.search(company):
        add("geschaeftsbrief")
    add("impressum" if website else "impressum_fehlt")
    if website and re.search(r"[?&#](utm_|fbclid|gclid|mc_|ref=)", website, re.IGNORECASE):
        add("tracking")
    if PROFESSIONS.search(headline):
        add("beruf")
    if LAWYER.search(headline) and re.search(r"\bspezialist\w*\b|\bspecialist\b", headline, re.IGNORECASE):
        add("fachanwalt")
    sup = SUPERLATIVE.search(headline) or SUPERLATIVE.search(company)
    if sup:
        add("alleinstellung", v=sup.group(0))
    if phone:
        if re.search(r"\(0\)", phone) or (phone.startswith("0") and not phone.startswith("00")):
            add("telefon")
        if MOBILE_DE.match(phone.replace(" ", "").replace("-", "")):
            add("mobil")
    if "@" in email and email.rsplit("@", 1)[-1].lower() in FREEMAIL:
        add("freemail")
    if any(EMOJI.search(v) for v in (name, headline, company, location)):
        add("emoji")
    if TITLE.search(name) or TITLE.search(headline):
        add("titel")
    if intensity == "strong" and pattern != "none":
        add("muster")
    if fmt == "us":
        add("format")
    if use_photo:
        add("foto")
    return out
