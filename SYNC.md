# SYNC.md – Übergabe zwischen Claude Chat und Claude Code (Azizam)

> Gemeinsame Datei für **Claude Chat** und **Claude Code**. Sie ist die einzige Brücke zwischen beiden.
> Zuletzt aktualisiert: 2026-12-30 [Code]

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

- Bisher persönlicher Verkauf im Freundeskreis; seit 20.11. sind die fünf Drop-1-Düfte im Shop bestellbar (Kaufweg bis Warenkorb am 21.11. geprüft). Positionierung noch nicht festgelegt.
- **Shop live auf azizamfragrances.de** (Shopify-Shop „Azizam Fragrances“, einziger aktiver Shop seit 20.11.; .com leitet weiter). 19 Düfte mit Azizam-Namen (`duefte.csv`), Grundpreis €/100 ml an allen Preisen; Größen und Preise im Shop weichen seit Dezember von `D-007` ab (siehe Offene Fragen). Live-Theme (31.12.): „#20 – Hero zwei Balken“, von Mar veröffentlicht. **Entwurf #21 – Probierset kurz:** im Hero nur „Probierset - 5 x 2ml“ und Preis (Mar), Grundpreis dort aus, per Schalter zurückholbar; wartet auf Mars Freigabe; nächste Kopie: #22 (Shopify erlaubt höchstens 20 Themes). Theme-Bausteine im Repo unter `shopify/theme/`; Templates und Einstellungen gelten so, wie sie im Shopify-Theme stehen.
- Ziel: In den nächsten 3 Monaten deutschlandweit online verkaufen, Shop komplett neu starten.
- **Flakon und Verpackung provisorisch vorhanden** (Mar, 20.11.); endgültige Lösung weiter offen.
- **Shopify-Stand 17.12. (per Konnektor gelesen [Code]):** aktiv sind Drop 1 und sieben weitere (Alpha Tonka, Ambra Dorata, Velvet Vice, Ombroso, Duna, Oud Majesté, Royal Cedar, seit 08.12.), sieben weitere auf „Entwurf“; nur 30/50 ml zu 29,90/39,90 €, Probierset 5 × 2 ml aktiv. **Yalda-Edition** (Karussell in Pixelcut): Pre-Sale 21.12., 00:00 Uhr bis 27.12.; von Mar bestätigt (17.12.): Versand 28.12., jede Flasche nummeriert, Geschenkkarte über das Notizfeld.
- **Neue Angebote ab 21.12. (live, Mar 20.12.):** Tag & Nacht Set 2 × 50 ml zu 69,99 € (`D-010`), automatischer 2+1-Rabatt auf Drop 1 ab 21.12., 00:00 Uhr, bewusst ohne Enddatum (Mar, 20.12.; `D-011`); Probierset 5 × 2 ml aktiv und bestellbar. Sichtbar über Menüpunkt und Kollektion „Angebote“ sowie Leiste oben im Shop. Shop-Bestand je Duft 10 × 30 ml + 10 × 50 ml (`D-012`); Set und Probierset ziehen keinen Bestand ab.
- **CPNP:** Für die fünf Drop-1-Düfte laut Mar vorhanden, damit verkaufsbereit (Mar, 20.11.); Nachweise noch nicht abgelegt. Für die übrigen Düfte nicht vorhanden (Mar, 17.12.).

---

## Entscheidungen (dauerhaft, mit Datum)

- Werkzeuge für Bild und Video: Videos nur mit **Kling AI** (Mar schließt ein Abo ab) oder **Google Flow** (Mar hat Google Plus); Cantina und Arcads nicht mehr verwenden. [Mar, 2026-12-22] Pixelcut nur für Bilder. [Mar, 2026-12-17] Hero-Video nicht mit Kling, sondern mit GPT-6.3-Astra in Codex. [Mar, 2026-12-30] Für jedes KI-Video gilt Mars Regie-Checkliste: `.claude/skills/ki-video/SKILL.md`. [Mar, 2026-12-22]
- Theme-Kopien von Claude werden fortlaufend nummeriert: „Azizam #NN – Inhalt TT.MM. (Claude)“; vergeben bis #10 (Stand Shopify 17.12.), **nächste: #11**. [Mar, 2026-11-09]
- Shop gewechselt: Alles läuft über den Shopify-Shop „Azizam Fragrances“ (pyxp-v308b4-80.myshopify.com), Hauptdomain azizamfragrances.de. [Mar, 2026-11-20]
- Preisleiter einheitlich für alle Düfte: 10 ml 12,99 €, 30 ml 29,99 €, 50 ml 44,99 €, verbindlich im Ledger `D-007` (ersetzt D-003 und D-005). [Mar, 2026-11-20]
- Frühere interne Namen (Originale) bleiben in `duefte.csv`; nur Kundentexte bleiben ohne fremde Markennamen. Berater: Assassin nicht „elegant“; Royal Cedar, Oud Majesté, Ombroso „unisex-maskulin“. [Mar, 2026-11-09]
- Kostenloser Versand ab 20 €, Details im Ledger `D-006`. [Mar, 2026-11-04]
- Reiseflakon 10 ml je Duft, kein Entdecker-Trio (heute in `D-007`). Theme-Änderungen als Kopie statt GitHub-Verbindung. [Mar, 2026-11-04]
- Discovery-Set als Einstiegsangebot, Details im Ledger `D-004`. [Mar, 2026-11-04]
- Azizam-Namen für alle 19 Düfte (Liste in `duefte.csv`); Markenprüfung der Namen und Intensität 1–5 je Duft (Metafeld `azizam.intensitaet`) von Mar als erledigt bestätigt. [Mar, 2026-11-03]
- Start mit **30 ml und 50 ml**. **100 ml kommt später**, wenn sich einige 30/50-ml-Flaschen verkauft haben. [Mar, 2026-10-03]
- Stil: luxuriös mit Goldakzent, hohe schlanke Form, Glas nicht foliert, Magnetkappe gewünscht. Max. ca. 3 € pro Flakon, erste Bestellung 100–200 Stück. [Chat, 2026-10]
- Drei zuvor vorgeschlagene Standardflakons (schwarz/kantig, mattschwarz mit Goldkappe, schwer quadratisch mit Box) wurden abgelehnt.
- Eigene Kreation/Sample erst später.
- Bleiben gültig aus dem Playbook (09/2026): 30 % Duftöl als Kernversprechen; keine erfundenen Bewertungen; keine Herstellungsaussagen wie „Handgefertigt in Deutschland“, „Seltene Zutaten“, „Haute Parfumerie“. [Mar, 2026-10-03]
- Les Sables Roses ist im Sortiment (`D-002`). [Mar, 2026-10-16]
- Kein Privatkram im Repo: Adresse, Telefon, USt-IdNr. stehen nur im Impressum. [Mar, 2026-10-03]
- Buchhaltung macht der Steuerberater (kein Buchhaltungsprogramm). Geschäftsjahr = Kalenderjahr. Wochenüberblick montags. Claude-Plan: Pro. Geschäfts-E-Mail ist `azizamfragrance@gmail.com` (ohne „s“). [Mar, 2026-10-04]
- Claude Code nutzt Skills von selbst, ohne Mars Ansage: Regel in `CLAUDE.md` („Skills automatisch nutzen“), Hook `.claude/hooks/skill-wahl.py`. `find-skills` läuft bei jeder echten Aufgabe mit. Freigaben bleiben bei Mar. [Mar, 2026-12-30]

## Offene Fragen

- **Compliance, vor dem Pre-Sale 21.12.:** Sieben aktive Shop-Düfte (Alpha Tonka, Ambra Dorata, Velvet Vice, Ombroso, Duna, Oud Majesté, Royal Cedar) haben laut Mar keinen CPNP-Eintrag, sind aber bestellbar und im Yalda-Karussell beworben. Verkauf und Werbung je Duft erst nach CPNP (`D-008`). Mar entscheidet (CPNP nachholen oder Düfte bis dahin auf Entwurf).
- **Preise und Versand widersprüchlich:** Shop und Karussell 29,90/39,90 €, Ledger `D-007` 29,99/44,99 € (10 ml im Shop nicht mehr vorhanden); Karussell „Versand frei ab 59 €“, Ledger `D-006` ab 20 €. Mar: gültigen Stand nennen, dann Ledger nachziehen.
- **Bestand klären:** In Shopify stehen seit 20.12. je Duft 10 × 30 ml + 10 × 50 ml (`D-012`); die letzte Bestandsaufnahme im Repo (07.10., `bestand_bewegungen.csv`) zeigt bei allen Düften außer Velvet Vanilla weniger Duft (z. B. Sicilia Nobile ca. 95 ml). Mar: gibt es neuere Zugänge oder schon abgefüllte Flaschen? Dann in `bestand_bewegungen.csv` nachtragen.
- KI-Duftberater: Claude-API-Kosten (geschätzt ca. 0,02 $ je Beratung mit Sonnet 5.5, Tageslimit 300) und Vercel-Hosting brauchen Mars Zustimmung; API wird separat von Pro bezahlt. Kopf-/Herz-/Basisnote, Haltbarkeit, Sillage sind für alle Düfte UNKNOWN (Vorlage: `npm run luecken`). **Ohne KI seit dem Shopwechsel:** Der Server (mar-vin.vercel.app) lehnte Anfragen von azizamfragrances.de ab (CORS, geprüft 21.11.), der Berater rechnete deshalb nur im Browser. Fix im Code (Branch `claude/relaxed-galileo-s09d74`), wirkt nach Merge und Vercel-Deploy. Ist in Vercel die Variable `ERLAUBTE_HERKUNFT` gesetzt, dort die .de-Domains ergänzen (Mar).
- UI-Bibliotheken shadcn/ui, Magic UI, Aceternity UI und React Bits (seit 30.12.; Code nicht ins öffentliche Repo) über Skill `ui-komponenten` nutzbar (frei, ohne Schlüssel; Mar 20.11.). Design-Datenbank (Stil, Farben, Schriften, UX-Regeln) als Skill `ui-ux-pro-max`, Web-Animationen als Skills `gsap-*` und `lenis`, dazu `impeccable`, `hallmark` und 17 UI-Skills von Emil Kowalski und 4 von MotionSites (Landingpage, Scroll-Film, 3D) installiert (Mar, 30.12.) [Code]; im Shop sind GSAP und Lenis noch nicht eingebaut. 21st.dev: Der hinterlegte Schlüssel wird nicht als Konto erkannt (Antwort „signed-out“, nur 2 freie Abrufe/Tag; Hauptdomain `21st.dev` ohne Schlüssel, nur `api.21st.dev` bekommt ihn). Mar prüft Schlüssel bzw. Abo; der Duftberater braucht 21st.dev nicht.
- Weitere Bundles (Signature, Tag & Nacht) offen; Trio verworfen, Reiseflakon 10 ml umgesetzt (`D-005`). Stückkosten der Proben UNKNOWN.
- Vorschlag: Geldformat in Shopify auf „12,99 €“ statt „€12,99“ (Einstellungen → Shopdetails → Währungsformat); Knopf „Auschecken“ → „Zur Kasse“ (Theme-Texte). Mar entscheidet.
- Shop-Einstellung „Preise inkl. Steuern“ ist an; der Warenkorb schrieb deshalb „Inkl. … Steuern“. In #02 per Theme durch den § 19-Hinweis ersetzt; Einstellung selbst mit dem Steuerberater prüfen (Mar).
- GPSR: Produktseiten brauchen Name, Post- und E-Mail-Adresse der verantwortlichen Person; bisher steht die Anschrift laut Entscheidung nur im Impressum. Mar entscheidet (Feld im Theme-Baustein „Azizam Produktinfos“).
- **Widerruf:** Hausnummer 8 ist richtig (Mar, 21.11.); Mar korrigiert Widerrufsbelehrung (2×) und AGB im Shopify-Admin (Konnektor darf Rechtstexte nicht ändern). Probe zu jeder 30/50-ml-Flasche (`D-009`), kein Siegel. Offen: Probengröße, Wiegen vor Versand/nach Rücksendung (Vorschlag), Hinweis auf Produktseite sobald Proben beiliegen, Rechtstexte-Dienst.
- Endgültiger Flakon (30/50 ml), Verpackung und Etikett offen (provisorisch vorhanden, Mar 20.11.); 100 ml erst nach den ersten Verkäufen.
- Stückkosten, Versandkosten, Gebühren, CAC und Retouren sind `UNKNOWN` (Mar, 05.10.2026); erst damit lässt sich die Marge der neuen Preise (D-003) prüfen.
- Kosmetikrecht: Die Fabrik stellt die nötigen Dokumente bereit (Sicherheitsbewertung, INCI u. a.), Mar trägt die Produkte selbst im CPNP-Portal der EU ein (Mar, 04.10.). Offen: Liste der Fabrik-Dokumente prüfen (deckt sie CPSR/PIF-Inhalte und die erweiterte Allergen-Kennzeichnung nach VO (EU) 2023/1545 ab?), CPNP-Eintrag je Duft vor dem ersten Onlineverkauf.
- Zwei Duftlinien (Heritage/Editions) aus dem Playbook: offen. Mar entscheidet erst, wenn Flakon, Verpackung und Tüte endgültig gekauft sind (Suche läuft, Stand 16.10.).
- Shop-Grundsprache ist Englisch (Rechtstext-Titel, „Email address“ u. a. erscheinen englisch). Vorschlag: in Shopify unter Einstellungen → Sprachen Deutsch als Standard setzen (Mar).
- Positionierung und Markenauftritt für die Zielgruppe.

---

## Aufgaben und Übergaben

| Wer | Aufgabe | Status |
|-----|---------|--------|
| Mar/Chat | Yalda-Video (60 s, 9:16) in Kling AI oder Google Flow erstellen, im 3D-Animationsstil mit Mars Avatar (Referenzbild liegt noch in Cantina, Mar lädt es vorher herunter; Character Bible: `playbook/azizam/markenfigur.md`): Claude Chat in der Desktop-App (eingebauter Browser) oder mit Claude in Chrome, Mar meldet sich dort selbst an. Nur Velvet Vanilla, Orphéa, Calura (CPNP), keine Preise. Produktfotos aus dem Shop als Vorlage für die Flakons; Ablauf und Texte im Chat-Prompt vom 17.12. (4 Szenen à 15 s). Vorher `.claude/skills/ki-video/SKILL.md` in den Chat laden (Mar). Vorschlag: nach der Checkliste jede Szene aus Einstellungen von 5–8 s schneiden statt 15 s am Stück. | offen |
| Mar | Vor den Pixeln klären (Todoist, Label `vor-pixel`): CPNP je Duft eingetragen? · LUCID registriert? · GPSR-Angaben auf Produktseiten · Hausnummer Impressum/Widerruf vereinheitlichen · Titel und Meta-Beschreibung der Startseite im Admin | offen |
| Mar | Pixel: Shopify-Apps „Facebook & Instagram“ und „TikTok“ verbinden, Datenschutzerklärung ergänzen, Double-Opt-in an, Testkauf (Anleitung im Artifact „Azizam Release-Plan“) | offen |
| Mar | CPNP-Nachweise der fünf Drop-1-Düfte ablegen (Drive/Repo) | offen |
| Mar | Shop-Livegang: Shopify-Einstellungen (Sprache Deutsch, Shopname, Steuern aus, Versand, Zahlung), Rechtstexte, dann Theme veröffentlichen und Passwort entfernen. Checkliste im Chat vom 03.11. | in Arbeit |
| Mar | Flakon (30 ml), Etikett und Verpackung selbst klären — ohne Claude, bis Mar es wieder einbringt | offen |
| Code | Struktur für Marketing-/Wachstums-Skills im Repo vorbereiten | offen |
| Mar | KI-Duftberater freischalten: (1) Anthropic-API-Schlüssel anlegen, (2) Claude Code anlegen lassen: Vercel-Projekt `azizam-berater` (Team MARN), Schlüssel trägt Mar dort selbst ein, (3) Theme-Kopie „Azizam – KI-Duftberater 05.11. (Claude)“ prüfen und veröffentlichen, (4) API-Adresse in der Section eintragen. Anleitung: `shopify/berater/README.md` | offen |
| Mar | Bestandsaufnahme ergänzen: Kaufdaten/Belege für Imagination und Les Sables Roses, Chargen Velvet Vanilla G-17 und Les Sables Roses G-19 (Termin 16.10. 18:30), Azizam-Namen (Aufgaben auch in Todoist, Projekt „Azizam“); danach Komponenten (Flakons, Proben, Verpackung) — Liste in `playbook/azizam/commercial/README.md` | in Arbeit |
| Mar | Dokumente der Fabrik je Duft sammeln und ins Repo/Drive legen; danach jeden Duft im CPNP-Portal eintragen | offen |
| Mar | `CLAUDE-MASTER.md` ins Chat-Projekt „Azizam“ hochladen; globale Anweisung und Memory aus `playbook/templates/claude-anweisungen.md` in claude.ai setzen | offen |

Status: `offen` · `in Arbeit` · `erledigt` (erledigte Zeilen nach dem nächsten Log-Eintrag löschen)

## Log (neueste oben, max. 10)

- **2026-12-30 [Code]** Instagram ausgewertet: Reichweite gut, aber seit 22.12. kein Beitrag, Bio veraltet (Pre-Sale, „Made in Germany“). In Buffer als **Entwurf**: Reel „Lieblingsmensch“ (1.1., 18 Uhr) und Karussell „Welcher Duft bist du?“ (3.1., 18 Uhr), Freigabe Mar. Bio, Skripte und Kalender: Artifact „Azizam Instagram-Plan“. Offen bei Mar: Bio ändern, Gewinnspiel vom 22.12. auflösen.
- **2026-12-30/31 [Code]** Theme #20 (31.12., von Mar veröffentlicht): „Düfte entdecken“ aus dem Hero entfernt, Frage heißt „Wie riechst du gern?“, Frage und Probierset als zwei gleich lange Balken; am Handy passt alles ins erste Bild (Mar). Theme #19 gebaut (durch #20 ersetzt): Im Hero eine Leiste statt drei loser Knöpfe (`azizam-hero-wahl`): Duftfrage, deren Antwort den Duftberater bei Frage 2 startet, sechs Düfte mit CPNP als Bilder, Probierset direkt in den Warenkorb. Desktop, Handy, Berater und Warenkorb geprüft. Neuer Hero-Film „Der erste Ring“ (Flakon auf dunklem Wasser, GPT-6.3-Astra in Codex, Quelle `shopify/hero-video/ring/`) am 30.12. in #19 eingebaut und auf allen Größen geprüft; Blender-Entwurf verworfen.
- **2026-12-30 [Code]** Theme #18 gebaut (von Mar veröffentlicht): Startseite mit bildschirmhohen Farbtafeln für Drop 1 und Sombre (`azizam-farbwelten`, Farben je Duft in `snippets/azizam-farbe.liquid`), Abschluss mit عزیزم (`azizam-wortsinn`) statt Yalda-Text; Produktseite: Kaufknopf vor dem Duftprofil, Galerie mit Vorschaubildern, Set-Inhalt nur noch beim Probierset; Kollektion mit Duftrichtungs-Filter; am Handy „Rechtliches“ nicht mehr verdeckt. Hero unverändert (Mar: nur Logo).
- **2026-12-20 [Code]** Per Konnektor live gestellt: Produkt „Tag & Nacht Set – 2 × 50 ml“ (6 Kombinationen, nur Drop-1-Düfte), automatischer Rabatt „2+1 gratis – Drop 1“ (Start 21.12. 00:00 Berlin); Probierset geprüft (aktiv, im Onlineshop, bestellbar). Ledger `D-010`, `D-011`.
- **2026-12-17 [Code]** Yalda-Video vorbereitet: 6 Yalda-Bilder (Muse Image) und 3 Hochformat-Ausschnitte der Duft-Bilder in Pixelcut; Texte nur aus Shop-Metafeldern und Mars Angaben. Cantina aus der Cloud-Sitzung nicht erreichbar (Anmeldung nötig; Vercel-Desktop: keine Berechtigung; kein Computer verbunden), Übergabe an Chat. Vor Mars Klarstellung 5 Pixelcut-Videoclips erzeugt (565 Credits); Restguthaben 119 Credits (zusätzlich ca. 400 Credits durch einen anderen Vorgang am selben Tag). Mars Character Bible der 3D-Figur als `playbook/azizam/markenfigur.md` abgelegt (mit Kurzfassung für Video-Prompts).

### Verlauf (zusammengefasst)

- 2026-10-02 bis 12-16: SYNC.md, `CLAUDE-MASTER.md`, `ARBEITSWEISE.md` angelegt; Versandprofil, Discovery-Set, Duftberater (React-Insel, adaptive Fragen, Metafelder `azizam_berater.*`/`azizam_profil.*`); Preisleiter `D-007` und Drop 1 (`D-008`) live, Teaser mit Fragezeichen-Karten und Nebel, Kollektion `drop-1`, Warteliste. Danach Theme-Kopien #03–#10 (Passwortseite, Preise & Probierset, Yalda-Vorbestellung, Pre-Sale, Startseite) laut Shopify-Themeliste, Inhalte nicht in diesem Repo protokolliert. 21.11.: Grundpreis €/100 ml live, Probe zu jeder Flasche (`D-009`), Theme-Kopie #02 „Next Level“ (Berater-Design, Startseite neu, Warenkorb deutsch).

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
