# Aktueller Arbeitsplan

**Sichtbares Arbeitsziel:** Claus kann den Skill `linkedin-business-card` aufrufen und erhält Karte + LinkedIn-Einstellungsanleitung; das Repo ist teilbereit.
**Zielort:** lokales Repo `40_Skills-Agenten/linkedin-business-card` + Symlink `~/.claude/skills/linkedin-business-card`.
**Abschlussnachweis:** `uv run pytest` grün, Beispielkarten visuell geprüft, QR-Decode, lokaler Commit.

Stand: 2026-12-15

## Arbeitsschritte

| Schritt | Anforderungs-IDs | Ergebnis | Status | Prüfung |
| --- | --- | --- | --- | --- |
| S1 | A-001 | references/linkedin-native-card.md | erledigt | Quellenabgleich |
| S2 | – (Gate) | Security Contract (DevSecurity develop, S1 wegen URL-Abruf) | erledigt | Missbrauchstests |
| S3 | A-002, A-003, A-004, A-007 | scripts/make_card.py + Tests | erledigt | pytest, QR-Decode, Sichtprüfung |
| S4 | A-005 | scripts/parse_profile.py + Tests | erledigt | pytest |
| S5 | A-006 | scripts/extract_ci.py + Tests | erledigt | pytest inkl. SSRF |
| S6 | A-008 | SKILL.md, evals, Symlink | erledigt (LLM-Eval offen) | Eval-Durchlauf |
| S8 | A-010, A-011, A-012 | scripts/extras.py, Sticker-Rückseite + Tests | erledigt | pytest, Sichtprüfung |
| S9 | A-013 | scripts/wallet.py (Apple .pkpass, Google-Save-Link) + Tests mit Testschlüsseln | erledigt (Echttest offen) | pytest, Signaturprüfung |
| S10 | A-014 | render.py (resvg + Schriften), App-Abschnitt in SKILL.md, ZIP-Builder | erledigt (App-Test offen) | pytest, ZIP-Inhalt |
| S11 | A-015, A-016, A-017 | Dienst auf Vercel (Login, Wallet, Share, Rechtstexte) | offen | Deploy-Nachweis, Missbrauchstests |
| S12 | A-018, A-019, A-020 | Vorbelegung, freie E-Mail, vCard/Sperrbildschirm/Erinnerung im Dienst + Datenschutz | erledigt (Live-Test offen) | pytest 259, Live-Test nach Deploy |
| S13 | A-021, A-022 | Profiladresse: Eingabehilfe statt Suche (Brave verworfen 15.12.); Login robust | A-022 live, A-021 umgesetzt (Push offen) | pytest 274, Live-Tests |
| S14 | A-023, A-024 | Design im Dienst (umgesetzt 15.12.2026, Browsertest/Live offen); eigene Domain cards.affairs-consulting.de (Claus: erst wenn es funktioniert) | A-023 umgesetzt, A-024 zurückgestellt | pytest 340, Sichtprüfung |
| S15 | A-025 | B2B-Regeln (b2b_rules.py, references/b2b-regeln.md, SKILL.md) | umgesetzt | pytest 340 |
| S7 | A-009 | README DE/EN, Beispiele, CRA, Commit | lokal erledigt, Push offen | Repo-Standard-Check |

## Aktueller Zielabgleich

- Arbeitsbeginn: 2026-11-20 (Recherche abgeschlossen)
- Zum sichtbaren Ergebnis fehlt: Social Preview; Vercel-Deploy mit vollständigen Secrets; Echttests Login/Apple/Google/Share
- 2026-11-25: Entscheidung Claus: alle Zugangsdaten (LinkedIn, Apple, Google) auf einmal, dann ein Deploy.
- Kürzester nächster Schritt: Claus füllt secrets.env komplett nach ANLEITUNG.md (Schritte 1–5), meldet „Deploy fertig“
- 2026-11-25: Dienst live (business-card-wallet-three.vercel.app), A-018 bis A-022 umgesetzt; Profilsuche liefert für Claus nur veraltete Adresse.
- Nächster konkreter Schritt: Claus entscheidet „Design bauen“ (A-023), „Domain umziehen“ (A-024) oder „beides“ und, ob fb05ae0 gepusht oder die Brave-Suche entfernt wird (A-021).

- 2026-12-15: A-023 (Design im Dienst) und A-025 (B2B-Regeln) umgesetzt, pytest 340 grün. Claus: A-024 erst, wenn es funktioniert. Brave-Suche (A-021) liefert laut Claus veraltete Stände; Richtung offen.
- 2026-12-15: A-021 neu gelöst: Brave raus, Eingabehilfe für die Profiladresse (pytest 348). Mistral-Suche getestet, ebenfalls nur alte Adresse. Push und Entfernen des Vercel-Secrets BRAVE_API_KEY warten auf Freigabe.
