# SYNC.md – Übergabe zwischen Claude Chat und Claude Code (Azizam)

> Gemeinsame Datei für **Claude Chat** und **Claude Code**. Sie ist die einzige Brücke zwischen beiden.
> Zuletzt aktualisiert: 2026-12-08 [Code]

---

## Regeln (gelten für beide)

1. **Zu Beginn jeder Session:** Diese Datei komplett lesen, bevor du etwas tust.
   - Claude Code liest sie selbst aus dem Repo.
   - Claude Chat kann das Repo nicht lesen. Mar fügt die Datei am Chat-Anfang ein. Ist sie nicht da, bitte Mar darum.
2. **Am Ende einer Session, wenn sich der Übergabestatus geändert hat** (Stand, Entscheidung, offene Frage, Aufgabe): Datei aktualisieren. Kleine Änderungen gehören nicht hierher; die Git-Historie hält sie fest.
   - Claude Code bearbeitet die Datei direkt.
   - Claude Chat gibt einen **Update-Block** (Vorlage ganz unten) aus, den Mar in die Datei einfügt.
3. **Nur Gesichertes eintragen:** Was Mar gesagt oder entschieden hat, oder was wirklich umgesetzt wurde. Eigene Vorschläge gehören unter „Offene Fragen“ und beginnen mit „Vorschlag:“. Nie als Entscheidung eintragen.
4. **Jeder Eintrag bekommt Datum und Quelle:** `[Chat]` oder `[Code]`.
5. **Widerspruch:** Gilt Mars aktuelle Aussage, wird die Datei korrigiert. Veraltetes löschen, nicht stehen lassen.
6. **Keine Geheimnisse:** Keine Zugangsdaten, API-Keys, Kundendaten, Rechnungen oder Passwörter in dieser Datei.
7. **Kurz halten:** Maximal ca. 150 Zeilen. Im Log nur die 10 neuesten Einträge mit operativer Relevanz. Älteres in „Verlauf (zusammengefasst)“ in 1–2 Sätzen bündeln oder streichen, wenn es keine Relevanz mehr hat. Keine Datenwerte (Bestand, Preise, Mengen) kopieren, sondern auf die autoritative Datei verweisen. Prüfung: `python3 playbook.py hygiene`.
8. **Rollen:**
   - **Chat:** Strategie, Recherche, Entscheidungen, Texte, Abwägen (z. B. Flakon).
   - **Code:** Dateien, Website, Skripte, Shopify-Importe, Auswertungen.
   - Gehört eine Aufgabe in die andere Umgebung, wird sie unter „Aufgaben und Übergaben“ eingetragen.
9. **Abgrenzung:** Diese Datei und das ganze Repo betreffen nur Azizam.
10. **Kommerzielle Entscheidungen** (Preis, Rabatt, Offer, Bestellung, Sortiment, Experimente) stehen verbindlich im
    Decision Ledger `playbook/azizam/commercial/entscheidungen.csv`. Hier höchstens kurz mit `decision_id`. Die dauerhafte Entscheidungshistorie steht nur dort.

---

## Projekt in Kürze (stabil, nur bei echten Änderungen anpassen)

- **Was:** Azizam Fragrance, nebenberuflich, Kleinunternehmer nach § 19 UStG (keine MwSt.).
- **Produkt:** Nachmach-Düfte mit ca. 30 % Duftöl, Lieferant ist eine Parfumfabrik. Alle Düfte haben eigene Azizam-Namen. Die Fabrik liefert die Rechtsdokumente (u. a. Sicherheitsbewertung, INCI), Mar trägt die Produkte selbst im CPNP-Portal ein.
- **Zielgruppe:** 17,5 bis 25 Jahre. Bisherige Käufer ca. 19–23, kaufen für den Abend bzw. einen Duft, „der was bewirkt“.
- **Rückmeldungen bisher:** Viele Komplimente, gute Haltbarkeit. Meistgelobt: Velvet Vanilla.
- **Rahmen (nächste 3 Monate):** Investitionsbudget 500–1.500 €, unter 5 Std./Woche Zeit.
- **Repo:** `github.com/qesmat899/Mar-vin`, Haupt-Branch heißt `Azizam` und bleibt so.
- **Grundlage für Marketing/Wachstum:** E-Commerce-Playbook liegt im Repo: Original unter `docs/ECommerceBrandPlaybook.md` (+ PDF), Umsetzung für Azizam unter `playbook/` (Einstieg: `playbook/KONTEXT-EXPORT.md`, Stand 09.09.2026).

---

## Aktueller Stand (überschreiben, nicht anhängen)

- Bisher persönlicher Verkauf im Freundeskreis; seit 20.11. sind die fünf Drop-1-Düfte im Shop bestellbar. Stand Shopify 08.12.: 0 Bestellungen, 323 Besuche (280 direkt), 3 Kontakte auf der Warteliste. Positionierung noch nicht festgelegt.
- **Launch Yalda (Mar, 08.12., `D-016`–`D-019`):** Vorbestellung der Yalda-Edition (Winterdüfte laut `D-017`: Velvet Vanilla, Orphéa, Ambra Dorata, Alpha Tonka, Velvet Vice, Calura, Duna, Oud Majesté, Royal Cedar, Ombroso) ab Do 10.12. (Freunde zuerst, öffentlich ab Fr 11.12.) bis Fr 18.12. 23:59, Versand Sa 19.12., Launch Mo 21.12., Silvester bis 27.12.; Extras nummerierte Flasche und Karte für Beschenkte (`D-018`), Meta Ads 10 €/Tag 21.–31.12. (`D-019`). In Shopify seit 08.12.: Düfte aktiv, Bestand = Obergrenze (88 Flaschen), Kollektion `yalda-edition`. Theme-Kopie #08 gespeichert, wartet auf Mars Veröffentlichung. Plan: Artifact „Azizam Launch-Plan Yalda“, Aufgaben im Todoist-Abschnitt „Launch Yalda 21.12.“.
- **Shop live auf azizamfragrances.de** (Shopify-Shop „Azizam Fragrances“, einziger aktiver Shop seit 20.11.; .com leitet weiter). 19 Düfte mit Azizam-Namen (`duefte.csv`), **seit 25.11. nur 30/50 ml zu 29,90/39,90 €** (`D-010`), Probierset statt Discovery-Set (`D-011`), Versand 4,90 €/frei ab 59 € (`D-012`), Bundles als automatische Rabatte (`D-013`); Grundpreis €/100 ml an allen Preisen. Shop ist öffentlich erreichbar (Produktseite ohne Passwort, geprüft 08.12.; am 25.11. war er passwortgeschützt). #03–#06 (Passwortseite) entstanden 23./24.11. ohne Eintrag hier. Live seit 25.11. (Mar): „Azizam #07 – Preise & Probierset 25.11. (Claude)“ = #06 + neue Texte. Theme-Bausteine im Repo unter `shopify/theme/`; Templates und Einstellungen gelten so, wie sie im Shopify-Theme stehen.
- Ziel: In den nächsten 3 Monaten deutschlandweit online verkaufen, Shop komplett neu starten.
- **Flakon und Verpackung provisorisch vorhanden** (Mar, 20.11.); endgültige Lösung weiter offen.
- **Drop-1-Teaser live (20.11.):** Theme „Azizam – Drop 1 Teaser 20.11. (Claude)“ von Mar veröffentlicht; Nebel als WebGL-Wolke (nach Aceternity „cloud-shader“, `assets/azizam-nebel.js` nur im Theme, Lizenz) live mit Mars Go. Seit 08.12. sind 7 der 14 dunklen Düfte für Yalda aktiv; noch auf „Entwurf“: Marea, Bergamo, Borbus, Mare Vita, Midnight Café, Sicilia Nobile, Sombre (Ausblenden aus dem Kanal ist über den Konnektor gesperrt); zum Enthüllen wieder auf „Aktiv“.
- **CPNP:** Für die fünf Drop-1-Düfte laut Mar vorhanden, damit verkaufsbereit (Mar, 20.11.); Nachweise noch nicht abgelegt.

---

## Entscheidungen (dauerhaft, mit Datum)

- **Preis-, Sortiments- & Launch-Strategie freigegeben** (Referenz: `playbook/azizam/preis-launch-strategie.md`): 50 ml 39,90 €, 30 ml 29,90 €, 10 ml gestrichen (`D-010`); Probierset 5 × 2 ml 9,90 € mit Gutschein (`D-011`); Versand 4,90 €, frei ab 59 € (`D-012`); Bundles „Tag & Abend“ und 3 × 30 ml, kein Dauerrabatt (`D-013`); Dankeskarte + 2-ml-Probe eines anderen Dufts (`D-014`); Launch neue Linie März/April 2027, keine Vorbestellungen (`D-015`, seit 08.12. ersetzt durch `D-016`). Ersetzt `D-004`, `D-006`, `D-007`. Gilt sofort, beide Proben liegen bei, Flakonpreis vorläufig 4,14 € (`komponenten.csv`, ASSUMPTION) bis Mar den endgültigen nennt. [Mar, 2026-11-25]
- Theme-Kopien von Claude werden fortlaufend nummeriert: „Azizam #NN – Inhalt TT.MM. (Claude)“; vergeben bis #08, **nächste: #09**. [Mar, 2026-11-09]
- UGC-Ads: fester KI-Avatar „Frau Caro“ (UGC-Avatar 01) (Bilder, Prompt, Ablauf in `playbook/azizam/ugc-avatar/`); vor dem Schalten als KI-Inhalt kennzeichnen. [Mar, 2026-12-03]
- Shop gewechselt: Alles läuft über den Shopify-Shop „Azizam Fragrances“ (pyxp-v308b4-80.myshopify.com), Hauptdomain azizamfragrances.de. [Mar, 2026-11-20]
- Frühere interne Namen (Originale) bleiben in `duefte.csv`; nur Kundentexte bleiben ohne fremde Markennamen. Berater: Assassin nicht „elegant“; Royal Cedar, Oud Majesté, Ombroso „unisex-maskulin“. [Mar, 2026-11-09]
- Theme-Änderungen als Kopie statt GitHub-Verbindung. [Mar, 2026-11-04]
- Azizam-Namen für alle 19 Düfte (Liste in `duefte.csv`); Markenprüfung der Namen und Intensität 1–5 je Duft (Metafeld `azizam.intensitaet`) von Mar als erledigt bestätigt. [Mar, 2026-11-03]
- Start mit **30 ml und 50 ml**. **100 ml kommt später**, wenn sich einige 30/50-ml-Flaschen verkauft haben. [Mar, 2026-10-03]
- Stil: luxuriös mit Goldakzent, hohe schlanke Form, Glas nicht foliert, Magnetkappe gewünscht. Max. ca. 3 € pro Flakon, erste Bestellung 100–200 Stück. Abgelehnt: drei Standardflakons (schwarz/kantig, mattschwarz mit Goldkappe, schwer quadratisch mit Box). Eigene Kreation/Sample erst später. [Chat, 2026-10]
- Bleiben gültig aus dem Playbook (09/2026): 30 % Duftöl als Kernversprechen; keine erfundenen Bewertungen; keine Herstellungsaussagen wie „Handgefertigt in Deutschland“, „Seltene Zutaten“, „Haute Parfumerie“. [Mar, 2026-10-03]
- Les Sables Roses ist im Sortiment (`D-002`). [Mar, 2026-10-16]
- **Launch Yalda mit Vorbestellung** (`D-016`, ersetzt `D-015` im Punkt „keine Vorbestellungen“, übrige Punkte gelten weiter): Vorbestellung bis Fr 18.12., Versand Sa 19.12., Launch Mo 21.12.; Extra statt Rabatt (`D-013`); Duft vorhanden, Abfüllen nach Bestellung. Konkretisiert: Düfte und Obergrenzen `D-017` (Midnight Café raus, Flakons verantwortet Mar), Extras A + D `D-018`, Meta Ads 10 €/Tag ab 21.12. `D-019`. Rechtliches erledigt Mar selbst. [Mar, 2026-12-08]
- Kein Privatkram im Repo: Adresse, Telefon, USt-IdNr. stehen nur im Impressum. [Mar, 2026-10-03]
- Buchhaltung macht der Steuerberater (kein Buchhaltungsprogramm). Geschäftsjahr = Kalenderjahr. Wochenüberblick montags. Claude-Plan: Pro. Geschäfts-E-Mail ist `azizamfragrance@gmail.com` (ohne „s“). [Mar, 2026-10-04]

---

## Offene Fragen

- **Yalda – Mar bestätigt:** (1) Ombroso als zehnter Duft? Mar schrieb „Midnight Café gegen Orphéa tauschen“, Orphéa war schon dabei; Claude hat Midnight Café herausgenommen und den ersten Nachrücker Ombroso aktiviert (Alternativen: Sombre statt Ombroso, oder die Edition ohne zehnten Duft) · (2) Theme-Kopie #08 veröffentlichen, spätestens Do 10.12. früh: bis dahin sind die 7 neuen Düfte live ohne Vorbestell-Hinweis und stehen auf der Startseite noch unter „Was als Nächstes kommt“.
- **Bestand klären:** In Shopify stehen je Duft 10 Stück pro Größe (10/30/50 ml = 900 ml Duft, Mar 04.11.); die letzte Bestandsaufnahme im Repo (07.10., `bestand_bewegungen.csv`) zeigt bei allen Düften außer Velvet Vanilla weniger Duft (z. B. Sicilia Nobile ca. 95 ml). Mar: gibt es neuere Zugänge oder schon abgefüllte Flaschen? Dann in `bestand_bewegungen.csv` nachtragen.
- KI-Duftberater: Claude-API-Kosten (geschätzt ca. 0,02 $ je Beratung mit Sonnet 5.5, Tageslimit 300) und Vercel-Hosting brauchen Mars Zustimmung; API wird separat von Pro bezahlt. Kopf-/Herz-/Basisnote, Haltbarkeit, Sillage sind für alle Düfte UNKNOWN (Vorlage: `npm run luecken`).
- UI-Bibliotheken shadcn/ui, Magic UI, Aceternity UI über Skill `ui-komponenten` nutzbar (frei, ohne Schlüssel; Mar 20.11.). 21st.dev: Der hinterlegte Schlüssel wird nicht als Konto erkannt (Antwort „signed-out“, nur 2 freie Abrufe/Tag; Hauptdomain `21st.dev` ohne Schlüssel, nur `api.21st.dev` bekommt ihn). Mar prüft Schlüssel bzw. Abo; der Duftberater braucht 21st.dev nicht.
- **Umsetzung `D-010`–`D-014` (25.11.), offen:** Probierset-Bestand (in Shopify nicht verfolgt) und 2-ml-Fläschchen · Gutschein-Code `PROBIERSET` gilt für jeden, der ihn kennt (einmal je Kunde); Vorschlag: später Einzelcodes · Tag/Abend: Assassin, Velvet Vanilla, Dolce Sole, Sombre stehen auf „Tag & Abend“ (beide Tags) — Mar legt je einen fest (`D-014` Cross-Sell) · Geschenkset nicht angelegt · Duftberater zeigt keinen 10-ml-Knopf mehr; Vorschlag: Link aufs Probierset (braucht Berater-Build) · endgültiger Flakonpreis · Probierset hat noch kein Foto.
- Theme-Änderungen laufen über Kopien, die Mar veröffentlicht (keine GitHub-Verbindung, Mar 04.11.). Wartet: „Azizam #02 – Next Level 21.11. (Claude)“. Die Kopien aus „My Store 3“ (05.–11.11., u. a. #01 „Nächstbester Duft“) sind mit dem Shopwechsel hinfällig; ihre Inhalte stecken in #02.
- **KI-Duftberater ohne KI seit dem Shopwechsel:** Der Server (mar-vin.vercel.app) lehnte Anfragen von azizamfragrances.de ab (CORS, geprüft 21.11.), der Berater rechnete deshalb nur im Browser. Fix im Code (Branch `claude/relaxed-galileo-s09d74`), wirkt nach Merge und Vercel-Deploy. Ist in Vercel die Variable `ERLAUBTE_HERKUNFT` gesetzt, dort die .de-Domains ergänzen (Mar).
- Vorschlag: Geldformat in Shopify auf „12,99 €“ statt „€12,99“ (Einstellungen → Shopdetails → Währungsformat); Knopf „Auschecken“ → „Zur Kasse“ (Theme-Texte). Mar entscheidet.
- Shop-Einstellung „Preise inkl. Steuern“ ist an; der Warenkorb schrieb deshalb „Inkl. … Steuern“. In #02 per Theme durch den § 19-Hinweis ersetzt; Einstellung selbst mit dem Steuerberater prüfen (Mar).
- GPSR: Produktseiten brauchen Name, Post- und E-Mail-Adresse der verantwortlichen Person; bisher steht die Anschrift laut Entscheidung nur im Impressum. Mar entscheidet (Feld im Theme-Baustein „Azizam Produktinfos“).
- **Widerruf:** Hausnummer 8 ist richtig (Mar, 21.11.); Mar korrigiert Widerrufsbelehrung (2×) und AGB im Shopify-Admin (Konnektor darf Rechtstexte nicht ändern). Probe zu jeder 30/50-ml-Flasche (`D-009`), kein Siegel. Offen: Probengröße, Wiegen vor Versand/nach Rücksendung (Vorschlag), Hinweis auf Produktseite sobald Proben beiliegen, Rechtstexte-Dienst.
- Endgültiger Flakon (30/50 ml), Verpackung und Etikett offen (provisorisch vorhanden, Mar 20.11.); 100 ml erst nach den ersten Verkäufen.
- Stückkosten, Versandkosten, Gebühren, CAC und Retouren sind `UNKNOWN` (Mar, 05.10.2026); erst damit lässt sich die Marge der neuen Preise (D-003) prüfen.
- Kosmetikrecht: Die Fabrik stellt die nötigen Dokumente bereit (Sicherheitsbewertung, INCI u. a.), Mar trägt die Produkte selbst im CPNP-Portal der EU ein (Mar, 04.10.). Offen: Liste der Fabrik-Dokumente prüfen (deckt sie CPSR/PIF-Inhalte und die erweiterte Allergen-Kennzeichnung nach VO (EU) 2023/1545 ab?), CPNP-Eintrag je Duft vor dem ersten Onlineverkauf.
- Zwei Duftlinien (Heritage/Editions) aus dem Playbook: offen. Mar entscheidet erst, wenn Flakon, Verpackung und Tüte endgültig gekauft sind (Suche läuft, Stand 16.10.).
- Shop-Grundsprache ist Englisch (Rechtstext-Titel, „Email address“ u. a. erscheinen englisch). Vorschlag: in Shopify unter Einstellungen → Sprachen Deutsch als Standard setzen (Mar).

---

## Aufgaben und Übergaben

| Wer | Aufgabe | Status |
|-----|---------|--------|
| Mar | Testbestellung: 4,90 € unter 59 €, kostenlos ab 59 € nach Rabatten? (Entwurfsrechnung im Admin zeigte 5,99 €/Express 9,99 €, Herkunft unklar) · Bestellbestätigungs-E-Mail: Satz „Gemäß § 19 UStG wird keine Umsatzsteuer berechnet.“ ergänzen · AGB § 1: Domain azizamfragrances.de statt .com · Code `PROBIERSET` auf die Karte im Probierset | offen |
| Mar | Launch Yalda: #08 ansehen und veröffentlichen (bis Do 10.12. früh), Ombroso bestätigen, dann Todoist-Abschnitt „Launch Yalda 21.12.“ (Apps „Facebook & Instagram“, „TikTok“, „Google & YouTube“ verbinden inkl. Double-Opt-in und Testkauf, Freunde 10.12., Creator, Filmtag 12.12., Abfüllen 16./18.12., Versand 19.12.) | offen |
| Code | Yalda: Shopify und Theme #08 erledigt (08.12.); offen: 10 Skripte mit Captions, 3 Mails (11./17./21.12.) als Entwürfe, Meta-Anzeigentexte ab 21.12., Montags-Zahlen aus Shopify | offen |
| Mar | Vor den Pixeln klären (Todoist, Label `vor-pixel`): CPNP je Duft eingetragen? · LUCID registriert? · GPSR-Angaben auf Produktseiten · Hausnummer Impressum/Widerruf vereinheitlichen · Titel und Meta-Beschreibung der Startseite im Admin | offen |
| Mar | CPNP-Nachweise der fünf Drop-1-Düfte ablegen (Drive/Repo) | offen |
| Mar | Shop-Livegang: Shopify-Einstellungen (Sprache Deutsch, Shopname, Steuern aus, Versand, Zahlung), Rechtstexte, dann Theme veröffentlichen und Passwort entfernen. Checkliste im Chat vom 03.11. | in Arbeit |
| Mar | Flakon (30 ml), Etikett und Verpackung selbst klären — ohne Claude, bis Mar es wieder einbringt | offen |
| Code | Struktur für Marketing-/Wachstums-Skills im Repo vorbereiten | offen |
| Mar | KI-Duftberater freischalten: (1) Anthropic-API-Schlüssel anlegen, (2) Claude Code anlegen lassen: Vercel-Projekt `azizam-berater` (Team MARN), Schlüssel trägt Mar dort selbst ein, (3) Theme-Kopie „Azizam – KI-Duftberater 05.11. (Claude)“ prüfen und veröffentlichen, (4) API-Adresse in der Section eintragen. Anleitung: `shopify/berater/README.md` | offen |
| Mar | Bestandsaufnahme ergänzen: Kaufdaten/Belege für Imagination und Les Sables Roses, Chargen Velvet Vanilla G-17 und Les Sables Roses G-19 (Termin 16.10. 18:30), Azizam-Namen (Aufgaben auch in Todoist, Projekt „Azizam“); danach Komponenten (Flakons, Proben, Verpackung) — Liste in `playbook/azizam/commercial/README.md` | in Arbeit |
| Mar | Dokumente der Fabrik je Duft sammeln und ins Repo/Drive legen; danach jeden Duft im CPNP-Portal eintragen | offen |
| Mar | `CLAUDE-MASTER.md` ins Chat-Projekt „Azizam“ hochladen; globale Anweisung und Memory aus `playbook/templates/claude-anweisungen.md` in claude.ai setzen | offen |

Status: `offen` · `in Arbeit` · `erledigt` (erledigte Zeilen nach dem nächsten Log-Eintrag löschen)

---

## Log (neueste oben, max. 10)

- **2026-12-08 [Code]** Launch-Plan auf Mars Wunsch (Launch in 2 Wochen mit Presale, Kanäle TikTok/Instagram/Meta/Google; ohne Rechtliches): Artifact „Azizam Launch-Plan Yalda“ mit Zeitstrahl, Kanalbewertung, Tag-für-Tag-Plan, Hooks, Drehliste und Vorlagen; 15 Aufgaben in Todoist. Grundlage: Shopify-Abfrage 08.12., Ledger `D-009`–`D-015`, DHL-Frist Weihnachten (Abgabe bis Mo 21.12.). Offene Branches (Strategie 25.11., Logo, Frau Caro) in `claude/hopeful-cerf-owcl5x` zusammengeführt. Danach auf Mars Antworten umgestellt: Vorbestellung statt Early Access (`D-016`, ersetzt `D-015` „keine Vorbestellungen“; Hinweis in `preis-launch-strategie.md`), Top-10-Winterdüfte aus Mars Duftreferenz (04.11., intern, nicht im Repo) und Shopify-Saison vorgeschlagen, Obergrenzen aus der Inventur 07.10.; Artifact und Todoist angepasst. Abends Mars Antworten umgesetzt (`D-017`–`D-019`): Shopify (7 Düfte aktiviert, Tag `yalda-2026`, Bestand 88, Metafeld `azizam.edition_gesamt`, Kollektion mit Vorlage `collection.yalda`), Theme-Kopie #08 (Countdown-Leiste, Editionsblock „noch X von Y“, Geschenkfeld im Warenkorb, Schritte-Bereich neu nach React Bits/Magic UI, Favoriten auf Yalda, enthüllte Karten aus „Was als Nächstes kommt“ entfernt); Skill `ui-komponenten` um React Bits und Mars Repo-Regeln ergänzt.
- **2026-12-03 [Code]** Logo druckfertig (Auftrag Mar): auf Mars Wunsch komplett nach ihrer neuen Logo-Vorlage (Wortmarke + großes Emblem) als Vektor nachgezeichnet, ersetzt die erste Fassung. Hauptlogo mit ausgesparten Gravurlinien (ab ca. 40 mm Breite), `azizam-logo-klein_*` flach (ab ca. 20 mm), Wortmarke einzeln. Gold CMYK 35/42/77/25 (gemessen; Markenfarbe legt Mar fest), PDF/X-3 mit ISO Coated v2 300 % nach Flyeralarm-Checkliste, dazu K 100, SVG, PNG in `marke/logo/` (README). Pixelcut-Hochskalieren war nicht freigegeben.
- **2026-11-25 [Code]** Preis-, Sortiments- & Launch-Strategie (von Mar freigegeben) als `playbook/azizam/preis-launch-strategie.md` abgelegt und in den Ledger übernommen (`D-010`–`D-015`, ersetzt `D-004`/`D-006`/`D-007`). Mit Mars Go sofort in Shopify: Preise 29,90/39,90 €, 19 × 10 ml gelöscht, Discovery-Set Entwurf, Probierset angelegt, Code `PROBIERSET`, automatische Rabatte Duo/3 × 30 ml, Versand 4,90 €/frei ab 59 €; Menü, Seiten „Versand und Lieferung“ und „Kontakt“ angepasst; Texte in Theme-Kopie #07. Komplettprüfung danach: Vertrauensleiste (Standard „ab 60 €“), Duftberater-Links („Discovery Set“) korrigiert, #07 neu veröffentlicht (Änderungen waren noch nicht live); Tags Tagesduft/Abendduft aus Metafeld Tageszeit; `brand.json` und Playbook-Kapitel auf `D-010`–`D-015`.

### Verlauf (zusammengefasst)

- 2026-11-04/21: Gesamtcheck Live-Seite, Discovery-Set, Duftberater als React-Insel (09.11. adaptiv, Metafelder `azizam_profil.*`; offen: Dolce Sole zu oft Platz 1, Profilwerte von Mar bestätigen); 20./21.11. Drop 1 (`D-008`) mit Teaser (Kollektion `drop-1`, WebGL-Nebel, übrige Düfte auf „Entwurf“), Grundpreis €/100 ml, Probe zu jeder Flasche (`D-009`), Theme-Kopie #02 „Next Level“.
- 2026-10-02/04: SYNC.md, `CLAUDE-MASTER.md` und `ARBEITSWEISE.md` angelegt.

---

## Update-Block (Vorlage, von Claude Chat auszugeben)

Claude Chat gibt am Ende einer Session genau diesen Block aus. Mar fügt ihn in die passenden Abschnitte ein:

```
UPDATE für SYNC.md – [Datum] [Chat]

Aktueller Stand (ersetzen):
- ...

Neue Entscheidungen:
- ...

Offene Fragen (neu / erledigt):
- ...

Aufgaben und Übergaben (neu / Status geändert):
- Wer | Aufgabe | Status

Log-Eintrag:
- [Datum] [Chat] Ein Satz, was passiert ist.
```
