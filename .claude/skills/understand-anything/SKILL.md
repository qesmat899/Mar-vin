---
name: understand-anything
description: Übersichtskarte eines Projekts erstellen und befragen (Wissensgraph, Dashboard, Erklärungen, Auswirkungen von Änderungen, Einstiegsguide). Verwenden, wenn Mar verstehen will, wie das Repo, der Duftberater, das Shop-Theme oder ein fremdes Projekt aufgebaut ist oder zusammenhängt, oder wenn „understand“ genannt wird. Nicht für einfache Fragen zu einer einzelnen Datei.
---

# Understand Anything

Einstieg in das Plugin github.com/KnowifyLab/Understand-Anything (MIT, `LICENSE`), Commit
`c52a8315e7e6df3c56cac6313a3d3dd9cbd7900a`, geprüft am 30.12.2026. Das Programm (gebaut ca. 930 MB) liegt nicht im Repo und
wird bei Bedarf geholt; Holen und Bauen dauerte im Test unter einer Minute.

## Regeln für Azizam
- **Kleine Fragen direkt beantworten:** Repo lesen und suchen reicht meist. Die volle Analyse nur, wenn Mar eine Karte bzw.
  Gesamtübersicht will.
- **Die volle Analyse (`/understand`) startet viele Unteragenten und verbraucht viele Token:** vorher Umfang nennen und Mars
  Ja holen. Lieber einen Ordner (`shopify/berater`) als das ganze Repo; `.claude/` immer mit `--exclude ".claude/*"` weglassen.
- **`understand-publish` nie ohne Mars Ja:** lädt die Karte in einen fremden, kostenpflichtigen Cloud-Dienst.
- Hooks und Auto-Update des Plugins nicht einschalten. `UA_NO_UPDATE_CHECK=1` setzen.
- Ergebnis liegt in `.ua/` (per `.gitignore` ausgeschlossen). Für Mar in einfachem Deutsch zusammenfassen.

## Ablauf
1. Holen und bauen, falls noch nicht da (`$SCRATCH` = Scratchpad-Ordner der Sitzung):
   ```bash
   git clone https://github.com/KnowifyLab/Understand-Anything.git "$SCRATCH/ua"
   git -C "$SCRATCH/ua" checkout c52a8315e7e6df3c56cac6313a3d3dd9cbd7900a
   cd "$SCRATCH/ua" && pnpm install --frozen-lockfile
   node understand-anything-plugin/scripts/check-core-build.mjs
   ```
   Im Hauptordner installieren, nicht im Unterordner `understand-anything-plugin` (dort passt die Lock-Datei nicht).
2. `PLUGIN_ROOT="$SCRATCH/ua/understand-anything-plugin"` setzen, die passende Anleitung lesen und ihr folgen:

| Mar will | Anleitung in `$PLUGIN_ROOT/skills/` |
|---|---|
| Karte eines Projekts | `understand/SKILL.md` |
| Karte im Browser ansehen | `understand-dashboard/SKILL.md` |
| Frage an die Karte | `understand-chat/SKILL.md` |
| Auswirkungen einer Änderung | `understand-diff/SKILL.md` |
| eine Datei erklärt bekommen | `understand-explain/SKILL.md` |
| Einstiegsguide | `understand-onboard/SKILL.md` |
| Geschäftsabläufe im Code | `understand-domain/SKILL.md` |
| Wissenssammlung (Wiki) | `understand-knowledge/SKILL.md` |
| Figma-Datei | `understand-figma/SKILL.md` |
| Karte veröffentlichen | `understand-publish/SKILL.md` (nur mit Mars Ja) |
