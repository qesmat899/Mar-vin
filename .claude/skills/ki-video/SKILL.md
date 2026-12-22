---
name: ki-video
description: Regie-Checkliste, Workflow und Prompt-Vorlage für KI-generierte Videos von Azizam auf externen Generierungs-Websites (Cantina, Kling, Veo, Runway u. a.). Immer zuerst verwenden, sobald ein KI-Video geplant, ein Video-Prompt geschrieben oder verbessert, ein Startbild für Image-to-Video vorbereitet oder ein generierter Clip beurteilt wird. Auslöser u. a. 'KI-Video', 'Video-Prompt', 'Video generieren', 'Cantina', 'Kling', 'Veo', 'Runway', 'Image-to-Video', 'Produktvideo', 'Reel/Clip mit KI', 'Yalda-Video', 'Markenfigur-Video'. Hat bei Azizam Vorrang vor dem allgemeinen Skill 'video'.
---

# KI-Video für Azizam

Grundlage: Checkliste von Mar, eingebracht am 22.12.2026. Mit „Azizam“ markierte Punkte sind aus den Repo-Regeln ergänzt.

**Leitsatz:** Denken wie ein Regisseur. Ein guter Prompt ist nicht möglichst lang, sondern eine möglichst eindeutige
Regieanweisung.

## Vor dem ersten Prompt (Azizam)

1. **Werkzeug:** Welches Tool gilt, steht in `SYNC.md` unter „Entscheidungen“ (Stand 17.12.2026: Videos macht Cantina,
   Pixelcut nur Bilder, Arcads nicht). Kling, Veo und Runway sind in Mars Checkliste Beispiele, kein Werkzeugwechsel.
2. **Credits:** Generieren kostet. Erst Prompt und Zahl der Versuche zeigen, dann nach Mars Freigabe generieren.
3. **Welcher Duft:** Nur Düfte bewerben, die laut `SYNC.md` einen CPNP-Eintrag haben (`D-008`).
4. **Zutaten im Bild sind eine Aussage:** Orange, Vanille, Rose usw. nur zeigen, wenn die Note für diesen Duft bestätigt ist.
5. **Texte:** Verbotsliste in `playbook/azizam/brand-briefing.md` gilt für Sprechertext, Einblendungen und Prompt
   (keine fremden Markennamen, auch nicht als Stilangabe).
6. **Figur:** Spielt die Markenfigur mit, die Kurzfassung aus `playbook/azizam/markenfigur.md` voranstellen. Dann gilt deren
   3D-Animationsfilm-Look statt Fotorealismus; Licht, Physik und Kontinuität aus dieser Checkliste gelten weiter.
7. **Flakon:** Echtes Produktfoto als Startbild. Logo, Schriftzug (auch عزیزم) und Preise nicht generieren lassen, sondern im
   Schnitt einsetzen.

## Workflow

1. **Konzept:** Was soll der Zuschauer sehen, fühlen oder verstehen?
2. **Startbild und Shot:** Motiv, Bildaufbau, Licht, Perspektive, eine zentrale Aktion.
3. **Prompt:** Motiv → Aktion → Kamera → Licht → Materialdetails → Kontinuität (Vorlage unten).
4. **Generieren und kontrollieren** (Prüfliste unten).
5. **Verfeinern und fertigstellen:** gezielt neu generieren, schneiden, Ton, Color Grading, Export.

## Die 12 Prinzipien

1. **Eine Hauptidee pro Clip:** eine zentrale Aktion oder Emotion, nicht fünf.
2. **Starkes Ausgangsbild:** Komposition, Licht, Perspektive, Schärfe, klar erkennbare Objekte. Bei Image-to-Video beschreibt
   der Prompt vor allem, was sich verändert.
3. **Bewegung präzise:** wer oder was, wie, wie schnell. Schwach: „The camera moves.“ Stark: „The camera slowly dollies
   forward toward the bottle while the leaves sway gently in a light breeze.“
4. **Eine konkrete Kamerabewegung:** Dolly-in, Tracking Shot, Pan, Tilt, Orbit oder statische Makroaufnahme. Keine
   widersprüchlichen Befehle.
5. **Licht definieren:** Quelle, Richtung, Härte, Farbtemperatur, Reflexionen. Z. B. „Warm late-afternoon sunlight from camera
   left, soft leaf shadows, realistic glass reflections and gentle golden highlights.“
6. **Realismus konkret statt Buzzwords:** „ultra-realistic, 8K, cinematic“ allein bewirkt nichts. Hautstruktur, Oberflächen,
   plausible Reflexionen, Flüssigkeitsbewegung, natürliche Schatten beschreiben.
7. **Identität sichern:** ausdrücklich nennen, was unverändert bleibt (Produkt, Gesicht, Hände, Logo, Kleidung). Mindert
   Fehler, verhindert sie nicht vollständig.
8. **Weniger Bewegung, mehr Qualität:** lieber eine kontrollierte Kamerafahrt und eine natürliche Objektbewegung.
9. **Dauer an die Aktion anpassen:** Produktaufnahme mit 5–8 Sekunden beginnen. Längere Geschichten aus mehreren
   Einstellungen schneiden.
10. **Fehler gezielt ausschließen:** Negative Prompt, falls das Modell ihn unterstützt, nur mit konkreten Risiken (deformierte
    Hände, flackernde Details, verzerrte Schrift, schmelzende Objekte).
11. **Iterativ:** pro Versuch nur einen wesentlichen Faktor ändern. Erst Bewegung, dann Kamera, dann Details.
12. **Fertige Produktion:** Schnitt, Sounddesign, Musik, Color Grading. Ton trägt viel vom Gefühl.

## Prompt-Vorlage

Prompt auf Englisch, je Einstellung ein eigener. Leere Felder weglassen statt mit Floskeln füllen.

```text
SUBJECT: [Main subject and defining visual characteristics]
ACTION: [One clear, physically plausible action, including speed and progression]
CAMERA: [Shot size, lens aesthetic, camera movement, focus and depth of field]
LIGHTING: [Light source, direction, softness, color temperature and reflections]
ENVIRONMENT: [Setting, background movement, weather and atmosphere]
REALISM: [Material textures, natural physics, believable motion, fine details and realistic shadows]
STYLE AND MOOD: [Desired emotion, commercial aesthetic and color grading]
CONTINUITY: Preserve [specific identity-defining details]. Keep geometry, proportions, materials and appearance consistent throughout the shot.
MOTION CONSTRAINTS: Smooth, coherent motion. No unnecessary movement. All actions remain physically plausible.
AVOID: [Specific likely artifacts or unwanted changes]
```

## Prüfliste je Clip

- Bewegung natürlich, kein Flackern, Physik plausibel (Glas, Flüssigkeit, Schatten)?
- Flakon, Gesicht, Hände und Schrift vom ersten bis zum letzten Bild gleich?
- Genau eine Hauptaktion, Kamera wie bestellt?
- Azizam: Duft, gezeigte Zutaten und Texte zulässig (Punkte 3–5 oben)?
- Urteil: **nehmen**, **neu mit genau einer Änderung** (welche?) oder **verwerfen**.

Fehler ehrlich benennen, nicht schönreden. Veröffentlichen nur nach Mars Freigabe.

## Ausgabe an Mar

Je Einstellung: Ziel in einem Satz · Startbild · Dauer und Format · fertiger Prompt zum Kopieren · was beim Ergebnis zu prüfen ist.
Danach: Schnittfolge, Ton, Einblendungen.
