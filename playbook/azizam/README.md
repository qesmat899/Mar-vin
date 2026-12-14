# Azizam — E-Commerce Brand-Playbook (Umsetzung)

> **azizam** (عزیزم) — „mein Schatz“, „meine Liebe“. Das Wort, das man im Persischen zu Menschen sagt, die man
> nicht verlieren will.

> **Stand 03.10.2026 (gilt vor den Kapiteln):** Kleinunternehmer (keine MwSt.) · Start mit 30 und 50 ml, 100 ml erst nach den ersten Verkäufen ·
> Preise, Flakon und Verpackung offen · Website offline, Neustart nach Flakonwahl · aktuell kein Verkauf.
> Konkrete Preise in den Kapiteln stehen als `[Preis offen]`. `05-offer-unit-economics.md` ist als Ganzes veraltet
> (Stand 09/2026) — aktuelle Zahlen nur über `playbook.py economics`. Im Zweifel gilt `SYNC.md`.
> Die Zuordnung der zwei Duftlinien (Heritage/Editions) ist wieder offen.

## Was hier liegt

| Datei | Schicht / Kapitel | Inhalt |
|---|---|---|
| [01-markt.md](01-markt.md) | Schicht 1 · Kap. 1.2 | Prüfliste, Sophistication, Wettbewerber, Werkzeuge, Kaufgründe der Kategorie |
| [02-personas-pains.md](02-personas-pains.md) | Schicht 2+3 · Kap. 1.3–1.4 | Drei Personas, Pain-Karten mit vier Ebenen, Scoring, Awareness |
| [03-angles-hooks.md](03-angles-hooks.md) | Schicht 4+5 · Kap. 1.5–1.6 | 15 Angles, 15 Hooks, Creative-Aufbau, Landing-Page-Struktur |
| [04-produkt-marke.md](04-produkt-marke.md) | Kap. 2.3 + Teil III | Produktfilter, Unique Mechanism, Brand-Steckbrief, Culture-Brand-Bausteine |
| [05-offer-unit-economics.md](05-offer-unit-economics.md) | Kap. 4.2–4.3 | Echte Zahlen: alle Größen × Kanäle, Offer-Struktur, Break-even-ROAS |
| [06-creator-skalierung.md](06-creator-skalierung.md) | Kap. 3.3, 4.4–4.7 | Creator-Kriterien, Anschreiben, Beispiel-Briefing, Funnel, Skalierungsregel |
| [marketing/ads/ad-formate.md](marketing/ads/ad-formate.md) | Kap. 1.6 (Creatives) | 100 Ad-Formate, je Format eingeordnet (✅/⚠️/✗) mit Auflagen und Startvorschlag |
| [07-recht-retention.md](07-recht-retention.md) | Kap. 5.2–5.3 | Kosmetik-VO, CPNP, Gefahrgut, Markenrecht; Flows und Retention |
| [90-tage-plan.md](90-tage-plan.md) | Kap. 5.4 | Der Fahrplan als Checkliste — Fortschritt mit `playbook.py status` |
| [swipe-file.md](swipe-file.md) | Kap. 2.1 | Voice-of-Customer-Sammlung (wörtliche Zitate mit Quelle) |
| [brand-briefing.md](brand-briefing.md) | Kap. 5.1 | Das permanente Marken-Briefing für die KI — wird bei jedem Prompt mitgegeben |
| [brand.json](brand.json) | — | Zahlen und Prompt-Standardwerte für `playbook.py` |
| [creator-outreach.csv](creator-outreach.csv) | Kap. 4.4 | Outreach-Tracking (100+ Zeilen Ziel) |

## Zahlenstatus

Gilt für diese Datei und alle Dateien in diesem Ordner, die darauf verweisen (Stand 05.10.2026). Aktuelle Bestands- und
Einkaufsdaten stehen nicht hier, sondern in `commercial/` (Prüfung: `python3 playbook.py daten --brand azizam`).

Preise, Kosten, COGS, Versand, Gebühren, CAC, ROAS, Margen, Offer- und Absatzwerte in diesen Dateien sind alte
Modellwerte (`OUTDATED` / `EXAMPLE` / `ASSUMPTION`) oder ohne Quelle (`UNKNOWN`) und von Mar ausdrücklich **nicht
bestätigt**. Markt-, Wettbewerbs- und Persona-Zahlen ohne Quelle sind `UNKNOWN`, Playbook-Richtwerte (Hook Rate, CTR,
Wiederkaufrate …) `EXAMPLE`. Belegt (`RECORDED (Mar)`, `SYNC.md`) sind nur: 30 % Duftöl · Start 30 und 50 ml · Flakon
max. ca. 3 € (Obergrenze, keine Kostenangabe) · erste Flakonbestellung 100–200 Stück · Investitionsbudget
500–1.500 € für 3 Monate. Nichts davon als Fakt verwenden oder daraus ableiten.

## Fakten (Stand September 2026) und offene Annahmen

**Bekannt:**
- Produkt: fertige Düfte aus einer Parfumfabrik (alter Einkaufswert 38 € je 500 ml `UNKNOWN`, nicht bestätigt), in eigene Flakons abgefüllt. Flakon und Verpackung werden gesucht (Obergrenze ca. 3 €); danach muss das 3D-Frontend angepasst werden.
- Größen zum Start 30 und 50 ml, 100 ml später; Preise offen (alte Werte online 29,99 / 44,99 €, privat 25 / 40 € `OUTDATED`, nicht bestätigt). Kleinunternehmer, keine MwSt.
- Website seit ca. 25.09.2026 offline, Neustart nach Flakonwahl. Aktuell kein Verkauf.

**Noch Annahme — bitte korrigieren:**
1. **Zwei Duftlinien — 09/2026 entschieden, laut `SYNC.md` wieder offen:** Azizam **Heritage** (persisch-diasporisch, „Duft der zweiten Generation“, Persona Darius/Roya, Duft **Narcos**) und Azizam **Editions** (generisch-premium, Personas Leon/Selin, die übrigen sechs Düfte der Live-Seite). Zuordnung und offene Notenpyramiden: `04-produkt-marke.md`.
2. **Duftkonzentration:** **30 % Duftöl bei jedem Duft** (bestätigt vom Inhaber, 09/2026) — branchenüblich bei Eau de Parfum sind 12–18 %. Kernmechanismus, siehe `04-produkt-marke.md`. Für Rückfragen von Kunden/Behörden lohnt sich trotzdem eine schriftliche Fabrikbestätigung (INCI, Konzentration, Sicherheitsdatenblatt).
3. Etikett/Box 1,00 € `ASSUMPTION`, Versand 6,50 € (Gefahrgut-LQ) `UNKNOWN` — alte Schätzwerte in `brand.json`, nicht bestätigt.

Was als Nächstes zu tun ist, steht in [`SYNC.md`](../../SYNC.md) (Aktueller Stand, Aufgaben).

## Wo wir stehen

```bash
python3 playbook.py status --brand azizam        # Fortschritt im 90-Tage-Plan
python3 playbook.py economics --brand azizam     # CM1, CM2, Break-even-ROAS, LTV:CAC
python3 playbook.py offers --brand azizam        # Abo vs. 2+1 vs. 1+1+Geschenk
python3 playbook.py prompt 1 --brand azizam --data research/rohzitate.txt
```

**Nächster Schritt:** siehe [`SYNC.md`](../../SYNC.md). Fabrik-Anfrage: `07-recht-retention.md`; Research-Fragen beim Privatverkauf: `swipe-file.md`.
