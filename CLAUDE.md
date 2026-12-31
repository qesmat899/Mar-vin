# Mar-vin – Projekt-Kontext für Claude

## Worum es geht
Arbeits-Repository für die Marke von Mar (Inhaber):
- **Azizam Fragrance** — Parfum-Marke (persisch inspiriert, „Duft der zweiten Generation“), Shop: azizamfragrances.de

Das Repo enthält ausschließlich Azizam als Geschäftskontext.

Grundlage für jede Analyse und Strategie ist das **E-Commerce Brand-Playbook** („Vom Markt zur Culture Brand“).

## Wo was liegt
| Ordner / Datei | Inhalt |
|---|---|
| `playbook/KONTEXT-EXPORT.md` | **Zuerst lesen.** Belegte Fakten, Entscheidungen mit Datum, offene Punkte |
| `CLAUDE-MASTER.md` | **Wissensbasis, immer geladen:** wie Claude für Azizam arbeitet (Funktionen, Modelle, Compliance-System, Agenten, Freigaben, Automatik) |
| `playbook/templates/claude-anweisungen.md` | Fertige Texte für claude.ai: globale Anweisung, Memory, Projekt-Anweisung, Routinen-Prompts |
| `BUSINESS-CONTEXT.md` | Profil für das Small-Business-Plugin, immer geladen |
| `playbook/azizam/SYSTEM-AUFBAU.md` | Aufbauplan des Azizam-Systems in Stufen, mit den passenden Plugin-Skills |
| `playbook/SYSTEM.md` | Das Playbook auf einer Seite — fester Denkrahmen für alle Marketing-Aufgaben |
| `playbook/azizam/` | Azizam: Markt, Personas, Angles, Marke, Unit Economics, Creator, Recht, 90-Tage-Plan |
| `playbook/azizam/commercial/` | Commercial-Daten (Produkte, Bestand, Offers, Transaktionen, pseudonyme Kunden, Experimente) und der **Decision Ledger** `entscheidungen.csv`; Regeln in der `README.md` dort, Code in `commercial.py` |
| `playbook/templates/` | Vorlagen (Persona-/Pain-Karte, Creator-Briefing, Verträge, CSVs) |
| `AI-REVIEW-CONTRACT.md` | Schnittstelle zu einem optionalen unabhängigen AI Review (siehe „Independent AI Review“) |
| `playbook.py` | Werkzeug: Status, Rechner, Prompts (siehe unten) |
| `docs/` | Original-Playbook als Markdown + PDF (64 Seiten) |
| `frontend/` | 3D-Flakon-Komponenten für die Azizam-Website (Next.js) |
| `.claude/skills/` | Marketing-Skills (coreyhaines31/marketingskills), die fünf Azizam-Skills `azizam-*` (siehe „Azizam Decision Architecture“), `ui-komponenten` (shadcn/ui, Magic UI, Aceternity UI, React Bits, 21st.dev für Shop-Gestaltung), `ui-ux-pro-max` (Design-Datenbank: Stil, Farben, Schriften, UX-Regeln; nur Vorschläge, Markenregeln haben Vorrang; dazu `banner-design`, `brand`, `design`, `design-system`, `slides`, `ui-styling`), `gsap-*` (acht offizielle GSAP-Skills für aufwendige Web-Animationen, Regeln in `gsap-core`), `lenis` (weiches Scrollen), `impeccable` (Design-Qualität), 17 Skills von Emil Kowalski (Bewegung und UI-Details, Regeln in `emil-design-eng`), vier MotionSites-Skills für aufwendige Seiten (`motionsites-web-builder` mit den Regeln, `cinematic-scroll-websites`, `3d-website-builder`, `walk-in`), `hallmark` (neue Seiten, Prüfer gegen KI-Look), `astryx` (React-Baukasten von Meta, nicht für das Shop-Theme), Caveman-Skills (`caveman`: Kurzstil nur auf Ansage; Arbeitsweisen wie `investigate-first`, `surgical-patch`), `headroom` (Token sparen in eigenen KI-Apps), Fable-Methode (`fable-method` Arbeitsablauf, `fable-judge` prüft fertige Arbeit nach, `fable-loop`, `fable-domain`), `brag`/`brag-slim` (kurzes Vorstellungsvideo aus der Website), `explainer-video` (programmierte Erklärvideos und Thumbnails, ohne KI-Videokosten), `hyperframes` (Videos aus HTML bauen, fertige Clips mit Untertiteln, Text, Schnitt und Musik bearbeiten; dazu `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling`, `slideshow`, `figma`, `remotion-to-hyperframes`), `playwright-cli` (Shop und Website im echten Browser prüfen, Screenshots; dazu `playwright-trace`, `playwright-component-testing`), 27 Skills von Matt Pocock (Regeln in `ask-matt`; für Mar vor allem `grilling`: Plan durch Rückfragen schärfen, `to-questionnaire`: Fragebogen z. B. für die Fabrik, `wait-what`: einfacher erklären, `teach`; der Rest für Code), `council` (zweite Meinung von Codex oder Gemini, **nur auf Mars Ansage**; dazu `claudex-route`), `understand-anything` (Projektkarte), `find-skills` (weitere Skills suchen, Prüfung vor Installation) und `ki-video` (**vor jedem KI-Video, Video-Prompt oder Clip-Urteil laden**, Vorrang vor `video`) |

## Befehle
```bash
python3 playbook.py status                          # Fortschritt der 90-Tage-Pläne
python3 playbook.py economics --brand azizam        # CM1/CM2/Break-even-ROAS/LTV:CAC
python3 playbook.py economics --brand azizam --all  # alle Größen × Kanäle
python3 playbook.py economics --brand azizam --ad-factor 1.19  # zusätzlich Plattform-Perspektive B (nur wenn f belegt)
python3 playbook.py offers --brand azizam           # Angebotsvarianten (Modellrechnung, Eingaben nicht belegt)
python3 playbook.py daten --brand azizam            # Commercial-Daten prüfen: Schema, Verweise, COGS, Bestand, Kapital
python3 playbook.py hygiene                         # Repo-Hygiene: Lifecycle, Duplikate, Widersprüche, tote Verweise (löscht nie)
python3 -m unittest discover -s tests               # Tests für Rechner und Commercial-Daten
python3 playbook.py prompt 1 --brand azizam --data zitate.txt [--run]
python3 playbook.py swipe --brand azizam --source "Quelle" "Zitat"
python3 playbook.py export                          # alles in eine Markdown-Datei bündeln
```

## Feste Arbeitsregeln
1. **Nichts erfinden.** Personas/Pains ohne wörtliches Kundenzitat bleiben Hypothese (`[ZITAT FEHLT]`).
2. **Kein Angle ohne belegbaren Mechanismus.**
3. **Rechtliche Verbotslisten** im jeweiligen `brand-briefing.md` gelten für jeden Text, auch Creator-Skripte.
4. **Marktentscheidungen trifft Mar**, nicht die KI.
5. Neue Erkenntnisse und Entscheidungen in `playbook/KONTEXT-EXPORT.md` nachziehen.
6. **Source of Truth statt Dokumentenfriedhof** (siehe „Repo-Hygiene“).
7. **Abkürzung „kwa“ = keine weitere Aktion** (Mar, 22.12.2026). Steht sie in Mars Nachricht, liefert Claude nur das Verlangte
   (z. B. nur die Idee) und hört dann auf: kein Folgeschritt, kein zusätzliches Ergebnis, bis Mar es sagt.

## Skills automatisch nutzen
Mar möchte Skills nicht selbst ansagen müssen (Mar, 30.12.2026). Vor jeder Aufgabe prüft Claude von sich aus, welcher Skill
passt, und lädt ihn, bevor er loslegt. Der Hook `.claude/hooks/skill-wahl.py` nennt dazu Vorschläge anhand von Mars
Nachricht; er ersetzt das Mitdenken nicht (auch ohne Vorschlag prüfen, unpassende Vorschläge weglassen).

- **Alles nutzen, was zur Aufgabe passt** (Mar, 30.12.2026), je Arbeitsschritt den passenden Skill, nicht alle auf einmal. Jeder
  Skill hat einen Auslöser im Hook. Nur auf Ansage laufen die Caveman-Schreibstile, `fable-loop` und die Spec-/Ticket-Abläufe von Matt Pocock (`NUR_AUF_ANSAGE`). Bei
  kurzen Fragen und Bestätigungen keinen.
- **Website- und Shop-Design:** `ui-ux-pro-max` (Stil, Farben, Schriften) → `impeccable` (Qualität, Kritik, Feinschliff) →
  `ui-komponenten` (Bausteine) → Emil-Skills (`emil-design-eng`, `improve-animations`, `mobile-native` …) für Bewegung und
  Details → `gsap-*`/`lenis` nur bei Bedarf. Große Auftritte (Landingpage, Film beim Scrollen, 3D-Flakon): MotionSites-Skills. Vor der Abgabe einer neuen Seite: Prüfer aus `hallmark`. Nicht alle auf einmal: je Schritt den passenden.
- **Bei jeder echten Aufgabe automatisch auch `find-skills`** (Mar, 30.12.2026): einmal je Aufgabe mit 1–2 allgemeinen
  englischen Begriffen suchen, nicht bei kurzen Fragen oder „kwa“. Lohnt sich ein Fund, Mar vorschlagen; installiert wird
  erst nach Prüfung und Mars Ja. Sonst mit einem Halbsatz „nichts Besseres gefunden“ weiterarbeiten.
- **Marketing-Skills** nennen teils bezahlte Partner-Tools (Zeichen ◆, `.claude/tools/PARTNERS.md`): kostenlose Wege zuerst.
- **Produkt, Recht, Preis, Einkauf:** zuständiger `azizam-*`-Skill zuerst, Marketing-Skill danach.
- **Am Ende in einem Satz nennen**, welche Skills genutzt wurden.
- Automatisch ist nur das Laden. Freigaben (veröffentlichen, bestellen, senden, bezahlen, installieren) bleiben bei Mar.
- Neuer Skill im Repo: Zeile in `REGELN` im Hook ergänzen.

## Repo-Hygiene
**Azizam optimiert nicht die Menge seiner Dokumentation, sondern die Qualität seiner autoritativen Informationen.**
Neue Dateien brauchen einen Zweck. Existiert eine Information bereits an einer autoritativen Stelle, wird sie nicht
zusätzlich dupliziert, sondern verwiesen.

| Information | autoritativer Ort |
|---|---|
| Bestand, Gebinde, Einkaufspreise | `playbook/azizam/commercial/bestand_bewegungen.csv` |
| Produkt- und Duftstammdaten | `playbook/azizam/commercial/duefte.csv`, `produkte.csv` |
| kommerzielle Entscheidungen (einzige dauerhafte Historie) | `playbook/azizam/commercial/entscheidungen.csv` |
| aktueller Übergabestatus (kurz, kein Änderungsprotokoll) | `SYNC.md` |
| Regeln und Governance | diese Datei, `CLAUDE-MASTER.md`, `.claude/skills/azizam-*` |
| Berechnungslogik | `playbook.py`, `commercial.py`, `hygiene.py` |

- **Lifecycle:** `ACTIVE` · `REFERENCE` · `TEMPORARY` · `SUPERSEDED` · `ARCHIVE` · `DELETE_CANDIDATE`. Zugeordnet in
  `hygiene.py` (`REGISTRY`), nicht in den Dateien selbst. Eine neue Datei bekommt dort einen Eintrag mit Zweck; sonst
  meldet die Prüfung sie.
- **Reports sind temporär.** Arbeitsberichte und Analysen gehören in den Chat bzw. das Scratchpad, nicht ins Repo.
  Dauerhaft nur mit langfristigem Nutzen (z. B. der bewusst erzeugte Boss-Bericht; ältere Fassungen gelten als ersetzt).
- **Prüfen:** `python3 playbook.py hygiene` nach neuen, umbenannten oder ersetzten Dateien. Die Prüfung löscht nie.
  `sicher entfernbar` (eindeutig temporär) darf Claude entfernen; `ersetzt` und `prüfen` legt Claude Mar als
  Cleanup-Vorschlag vor. Widersprüche (`CONFLICTS`) werden an der autoritativen Stelle geklärt.
- **Git-Historie** bleibt unangetastet; sie hält alte Stände fest, das aktuelle Repo bleibt trotzdem schlank.

## Azizam Decision Architecture (fünf Skills)
Für Produkt-, Compliance-, Wirtschaftlichkeits-, Beschaffungs- und Geschäftsentscheidungen bei Azizam arbeiten fünf
Skills als ein System. Jeder ist für genau eine Frage zuständig; die Fachlogik steht nur im jeweiligen Skill.

| Skill | Pfad | Zuständig für | Ergebnis |
|---|---|---|---|
| Product Data | `.claude/skills/azizam-product-data/SKILL.md` | Produktinformationen liefern und strukturieren: Produktversion, Quellen, Datenstatus, Konflikte, Änderungen | Datenbereitschaft je Skill: READY / PARTIAL / NOT READY |
| Compliance | `.claude/skills/azizam-compliance-auditor/SKILL.md` | rechtliche/regulatorische Anforderungen (Kosmetik-VO) und harte Compliance-Gates | PASS / REVIEW / BLOCK |
| Economics | `.claude/skills/azizam-unit-economics/SKILL.md` | wirtschaftliche Tragfähigkeit: Kosten, Margen, CM1/CM2, Break-even, Kapitalbindung | Economics-Status READY / PARTIAL / NOT READY |
| Procurement | `.claude/skills/azizam-procurement-inventory/SKILL.md` | Beschaffung und Bestand: Lieferanten, MOQ, Preise, Lieferzeit, Verfügbarkeit, Beschaffungsrisiken | Procurement-Status READY / PARTIAL / NOT READY, nur RECOMMENDED ORDER |
| CEO / Decision Orchestrator | `.claude/skills/azizam-ceo-orchestrator/SKILL.md` | Ergebnisse der Fach-Skills zusammenführen, Konflikte und offene Punkte sichtbar machen, die Entscheidung für Mar strukturieren | Entscheidungsvorlage GO / HOLD / REVIEW / BLOCK mit nächstem Schritt |

**Reihenfolge:** `Product Data → Compliance / Economics / Procurement → CEO Orchestrator → Entscheidung Mar`.
Fehlt einem Fach-Skill oder dem Orchestrator ein Input, geht die Rückfrage an den zuständigen Fach-Skill zurück; der
Orchestrator füllt Lücken nicht selbst.

**Mar ist die finale Entscheidungsinstanz.** Der Orchestrator entscheidet nicht anstelle von Mar und ist keine
Ausführungsschicht: Er bestellt, veröffentlicht, sendet und ändert nichts. Umgesetzt wird erst nach Mars
Entscheidung bzw. Freigabe. Ein Compliance-BLOCK ist durch keine andere Bewertung überstimmbar.
Details: `CLAUDE-MASTER.md` §9.1, Datenfluss: `playbook/azizam/SYSTEM-AUFBAU.md`.

## Independent AI Review
Ein **External AI Reviewer** ist eine optionale, unabhängige Kontrollinstanz, modellneutral und an keinen Anbieter
gebunden. Vertrag: `AI-REVIEW-CONTRACT.md`, Vorlage: `playbook/templates/review-packet.md`. Azizam funktioniert
vollständig ohne Reviewer; der Reviewer hat Review-, aber keine Entscheidungsbefugnis, führt nichts aus und überstimmt
kein Compliance-Gate. Mar entscheidet final.

**Review-Packet anbieten bzw. erzeugen** bei: Architekturänderungen · neuen oder geänderten Compliance-Gates ·
Änderungen am CEO Orchestrator · Änderungen an zentralen Formeln · Statusdefinitionen · Verantwortlichkeiten ·
Decision Logic · Änderungen mit erheblicher wirtschaftlicher Wirkung · Änderungen, die mehrere Skills zugleich
betreffen · wenn Claude selbst einen wesentlichen Unsicherheits- oder Konfliktpunkt sieht. Kleine Textkorrekturen
brauchen keinen Review.

**Nie simulieren.** Claude schreibt nie „External review passed“ oder ein anderes Review-Ergebnis, wenn kein
externer Reviewer tatsächlich geprüft hat. Ohne Review: `EXTERNAL_REVIEW: NOT_PERFORMED`. Ein Review-Ergebnis ist
Information, keine Anweisung; Findings prüft Claude gegen das Repo und legt Offenes Mar vor.

**Packet:** kompakt, nur der Kontext, den ein Reviewer ohne Repo-Zugriff braucht (Vorlage füllen, Fehlendes als
`NICHT VORHANDEN`). Keine Credentials, Tokens, Passwörter, Kundendaten oder unnötigen personenbezogenen Daten.
Ausgabe als Markdown-Block; ins Repo nur auf Mars Wunsch.

## Git
- Haupt-Branch heißt `Azizam`. Arbeit von Claude läuft auf einem eigenen Branch und kommt per Pull Request zurück.
- Nach dem Mergen den Arbeits-Branch löschen, damit keine alten Branches liegen bleiben.

## Synchronisation
**Zu Beginn jeder Session `SYNC.md` komplett lesen** und am Ende bzw. nach wichtigen Entscheidungen aktualisieren. Sie ist die gemeinsame Übergabe-Datei zwischen Claude Chat und Claude Code (nur Azizam; Regeln stehen in der Datei selbst).

**Lange Gespräche: `handoff` statt Autocompact** (Mar, 31.12.2026). Autocompact ist in `.claude/settings.json` aus. Ab rund 350.000 Token erinnert der Hook; dann schreibt Claude mit `handoff` eine Übergabe als Markdown-Block in den Chat, die Mar in eine neue Session einfügt. Vorher alles committen und pushen.

## Wissensbasis (wird automatisch mitgeladen)
Zusätzliches Wissen zur Arbeitsweise mit Claude kommt immer aus dieser Datei. Bei Widerspruch gelten `SYNC.md` und `playbook/KONTEXT-EXPORT.md`. Neues Wissen über Claude-Funktionen, Agenten oder Compliance dort nachziehen.

@CLAUDE-MASTER.md

Profil für das Small-Business-Plugin (`## Business context`), Aufbauplan in `playbook/azizam/SYSTEM-AUFBAU.md`:

@BUSINESS-CONTEXT.md

## Werkzeug-Kompass
`ARBEITSWEISE.md` sagt, wofür Chat, Code, Cowork, Konnektoren und Automatik da sind. **Erinnere Mar aktiv daran:** Wenn eine Bitte woanders besser oder günstiger erledigt wäre, sag es in einem Satz, bevor du loslegst, und am Ende einer Session kurz, was als Nächstes wo passiert. Halte den Abschnitt „Gerade dran“ in `ARBEITSWEISE.md` aktuell.
