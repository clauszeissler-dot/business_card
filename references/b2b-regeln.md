# B2B-Regeln für Visitenkarten (Deutschland/EU)

Stand: 2026-12-15 · Quelle der Recherche: Web-Recherche am 15.12.2026 (Gesetzestexte, IHK, Verbraucherzentrale, LinkedIn Brand und Microsoft Learn). Keine Rechtsberatung. Der Generator **blockiert nie**; er meldet Befunde in `report.json` unter `b2b` (Stufe `warnung` = vor dem Druck beheben, `hinweis` = selbst prüfen). Umgesetzt in `scripts/b2b_rules.py`, getestet in `tests/test_b2b_rules.py`.

## Was automatisch geprüft wird

| ID | Stufe | Regel | Quelle |
| --- | --- | --- | --- |
| `rechtsform` | warnung | Firma ohne Rechtsform (GmbH, UG, e. K. …) | § 37a HGB |
| `geschaeftsbrief` | hinweis | Bei GmbH/UG/AG: Sitz, Registergericht, Registernummer, Geschäftsführung gehören vollständig ins Impressum der verlinkten Seite | § 35a GmbHG, § 80 AktG |
| `impressum_fehlt` / `impressum` | hinweis | Website angeben; sie braucht ein Impressum (§ 5 DDG, höchstens zwei Klicks) | § 5 DDG |
| `tracking` | warnung | Tracking-Parameter in der Website-Adresse | IHK Regensburg (sekundär) |
| `beruf` | hinweis | Reglementierter Beruf: Kammer, Berufsbezeichnung, Verleihungsstaat im Impressum; Werbung begrenzt | § 5 DDG |
| `fachanwalt` | warnung | „Spezialist“ bei Rechtsanwälten, verwechselbar mit Fachanwaltstitel | § 6 BORA |
| `alleinstellung` | warnung | Spitzen-/Garantieaussagen („beste“, „Nr. 1“, „garantiert“) nur belegbar; Heilberufe zusätzlich HWG | UWG, Verbraucherzentrale (sekundär) |
| `telefon` | warnung | Nummer international ohne (0): „+49 201 123456“ | DIN 5008 (sekundär) |
| `mobil` | hinweis | Mobilnummer bewusst geschäftlich verteilen (Datenminimierung) | Art. 5 DSGVO |
| `freemail` | hinweis | Firmen-Domain statt Privatanbieter | Art. 5 DSGVO |
| `emoji` | warnung | Keine Emojis/Symbole im Text | Konvention, keine Rechtsquelle |
| `titel` | hinweis | Akademische Titel nur mit Berechtigung | § 5 DDG (Berufsbezeichnung) |
| `muster` | hinweis | Kräftiges Muster wirkt unruhig | Konvention, keine Rechtsquelle |
| `format` | hinweis | In Deutschland 85 × 55 mm üblich, US-Format nur für USA | Branchenüblich, keine Norm |
| `foto` | hinweis | Nur das eigene Foto | DSGVO |

## Feste Regeln im Aufbau (nicht prüfbar, aber eingehalten)

- Kein LinkedIn-Logo und kein Anschein einer Verbindung zu LinkedIn auf der Karte. LinkedIn erlaubt nur unveränderte offizielle Assets, nicht mit eigenem Logo kombiniert, und untersagt Eindruck von Sponsoring (brand.linkedin.com).
- Der QR-Code führt zur Profil-URL, kein Kurzlink, kein Tracking.
- Text-Kontrast ≥ 4,5:1, QR-Code immer dunkel auf hell, QR ≥ 18 mm im Druck.
- LinkedIn-Anmeldung liefert `sub`, `name`, `picture`, `locale` und optional `email`. Die E-Mail kann fehlen und wird nie ungefragt auf die Karte gesetzt. Die Anmeldung wird nicht als Identitätsnachweis beworben (Microsoft Learn, Sign In with LinkedIn using OpenID Connect, Stand 08.08.2024).

## Offen und unsicher (nicht als Pflicht behandeln)

- Ob eine übergebene Visitenkarte ein „Geschäftsbrief“ nach § 35a GmbHG, § 80 AktG oder § 37a HGB ist, ist nach der Recherche nicht eindeutig. Wir empfehlen vorsorglich Rechtsform und Impressumsverweis, behaupten aber keine Pflicht.
- § 125a HGB war nicht abrufbar. Steuerberater, Wirtschaftsprüfer, Architekt, Ingenieur, Doktortitel-Schreibweise und Länderrecht (AT, CH, US) sind nicht recherchiert.
- DIN 676 betrifft den Geschäftsbrief, nicht die Kartengröße. 85 × 55 mm ist verbreitet, keine Norm. Schreibweise der Telefonnummer: Quellen widersprechen sich im Detail (ein oder zwei Leerzeichen).
- LinkedIn API Terms (Speicherung und Weitergabe von API-Daten) sind nicht gelesen. Der Dienst speichert nichts außer dem verschlüsselten Sitzungs-Cookie (eine Stunde).

## Nur eine Anwältin oder ein Anwalt kann klären

Geschäftsbrief-Eigenschaft der Karte; Titel und Bezeichnungen (Dr., Fachanwalt, Facharzt, „Spezialist“); Heilberufewerbung; Rechtsgrundlage für Personenfotos und Tracking über QR-/Kurzlinks; Speicherung von LinkedIn-API-Daten; Markenrecht bei fremden Logos; Haftungsfolgen (Abmahnung, Bußgeld).
