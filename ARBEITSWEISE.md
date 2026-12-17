# Arbeitsweise – welches Werkzeug wann (Azizam)

> Kurz-Kompass für Mar. Claude Code zeigt ihn bei jedem Sessionstart an und weist darauf hin,
> wenn eine Aufgabe woanders besser aufgehoben ist.

## Die fünf Bausteine

| Baustein | Was es ist | Bei Azizam |
|---|---|---|
| **Kontext** | Was Claude über das Business immer weiß | `SYNC.md`, `CLAUDE.md`, `CLAUDE-MASTER.md` (Wissensbasis), `playbook/`, Projekt-Anweisungen in claude.ai |
| **Skills** | Anleitungen für wiederkehrende Aufgaben | z. B. Produkttext mit Verbotsliste, Wochenreport |
| **Konnektoren** | Zugriff auf Tools | z. B. Shopify, Gmail, Kalender, Drive, GitHub, Todoist — geprüfter Stand mit Datum: `CLAUDE-MASTER.md` §3 |
| **Automatik** | Läuft ohne Mar | Hooks (Code), geplante Aufgaben (Cowork), Routinen (Cloud) |
| **Agents** | Eigenständige Helfer | erst bei großen, abgrenzbaren Aufgaben |

## Was nutze ich wofür?

| Ich will … | Werkzeug |
|---|---|
| abwägen, entscheiden, recherchieren, Texte entwerfen | **Claude Chat** (im Projekt „Azizam“) |
| Dateien ändern, Website/Shop bauen, rechnen, `SYNC.md` pflegen | **Claude Code** |
| etwas regelmäßig erledigen lassen (Montagsbericht, Postfach) | **Cowork** (Rechner an) oder **Cloud-Routine** (Rechner aus) |
| Shop-Daten sehen oder ändern | **Shopify-Konnektor** – lesen frei, ändern nur mit Freigabe |
| E-Mails, Termine | **Gmail/Kalender-Konnektor** – nie automatisch senden |

Faustregel: **Am Ende soll eine Entscheidung stehen → Chat. Am Ende soll eine Datei stehen → Code.**

## Effizient arbeiten (unter 5 Std./Woche)

1. **Eine Frage pro Session.** Lieber kurz und abgeschlossen als lang und halb fertig.
2. **Erst Chat, dann Code.** Entscheidung treffen, direkt danach in Code umsetzen und `SYNC.md` aktualisieren.
3. **Chat startet mit Kontext.** Im Projekt auf „Sync“ klicken (GitHub) oder `SYNC.md` einfügen.
4. **Chat endet mit Update-Block.** Den Block in der nächsten Code-Session einfügen: „arbeite das in SYNC.md ein“.
5. **Wiederholt sich etwas dreimal → Skill oder Automatik daraus machen.**
6. **Entscheiden tut Mar.** Claude liefert Optionen mit Begründung.

## Gerade dran (Stand 17.12.2026)

- **Instagram-Start und Pre-Sale ab Mo 21.12., 00:00 (`D-020`):** Account einrichten und die ersten Beiträge posten (Grafiken neu mit Pixelcut vom 17.12., ZIP aus dem Chat, KI-Label einschalten), bis So jeden Tag ein Reel, Creator-DMs → **Mar** (Instagram/TikTok, Plan: Artifact „Azizam Instagram-Start“); Theme-Kopie „Azizam #10 – Startseite & Berater 16.12. (Claude)“ (enthält #09) ansehen und veröffentlichen, am besten bis Do 17.12. → **Mar** (Shopify); offene Punkte (`D-018` im Pre-Sale, Werbegeld vorab, Velvet-Vanilla-Bestand, Ombroso) → **Mar** (abwägen gern im **Chat**); Reel- und Werbetexte, Montags-Zahlen → **Code**; Rechte am Gründervideo klären (Wasserzeichen, Musik), Name für die Signatur → **Mar**; Feinschliff an #10 nach Rückmeldung → **Code**
- **Website „Next Level“:** Theme-Kopie „Azizam #02 – Next Level 21.11. (Claude)“ in der Vorschau ansehen und veröffentlichen, PR mergen → **Mar**; Feinschliff nach Rückmeldung → **Code**
- **KI-Duftberater:** nach dem Merge prüfen, ob Vercel neu gebaut hat und `/api/status` + Anfrage von .de klappen; sonst `ERLAUBTE_HERKUNFT` in Vercel ergänzen → **Mar** (Vercel) / **Code**
- **Repo auf privat stellen** (ist öffentlich) → **Mar** (GitHub)
- **Logo drucken:** Dateien in `marke/logo/` (Druck-PDF für Flyeralarm, welche Datei ab welcher Größe: README); Gold als Markenfarbe bestätigen → **Mar**; Layout je Produkt (Etikett, Karte) mit Beschnitt → **Code**
- Flakon + Verpackung finden → **Chat**
- `CLAUDE-MASTER.md` ins Projekt „Azizam“ hochladen, globale Anweisung + Memory aus `playbook/templates/claude-anweisungen.md` setzen → **Mar** (claude.ai)
- Azizam-System nach `playbook/azizam/SYSTEM-AUFBAU.md` aufbauen: jetzt Stufe 0–1 (Profil steht, Montag „Monday brief“, Wettbewerbs- und Rechts-Routine) → **Code**/**Cloud-Routine**
- Dokumente der Fabrik je Duft sammeln (die Fabrik liefert die Rechtsdokumente, u. a. Sicherheitsbewertung und INCI), danach jeden Duft selbst im CPNP-Portal eintragen → **Mar** (Stand `SYNC.md`)
- Bestandsaufnahme ergänzen (Kaufdaten, Belege, fehlende Preise/Charge, Azizam-Namen; dann Komponenten) → **Mar** liefert, **Code** trägt in `playbook/azizam/commercial/` ein
- Echte Zahlen aus Quellen erfassen (Angebote Fabrik/Flakon/Versand, Gebühren), alte Werte sind nicht bestätigt → **Mar** sammelt, **Code** trägt ein
- Preise festlegen, sobald Flakonpreis steht → **Chat**, dann **Code** (`brand.json` + Rechner)
- 100 ml erst nach den ersten 30/50-ml-Verkäufen wieder aufgreifen
