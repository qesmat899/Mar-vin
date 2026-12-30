# Der erste Ring · Reproduktion von Phase 2

Aus dem Ordner mit AUFTRAG.md ausführen. Die Skripte nutzen das mitgelieferte Python, g++ mit OpenMP und FFmpeg mit libzimg und libx264. Sie lesen das Originalfoto material/p-calura.jpg sowie das Lichtbild produktion/1.png. Die übrigen Aufnahmen werden nicht als Eingaben benötigt.

```bash
PY=../../v/bl/bin/python
mkdir -p film pruefen/ring
"$PY" produktion/lichttest.py
for format in desktop mobil
do
  "$PY" produktion/film.py "$format" 0 162
  "$PY" produktion/film.py "$format" encode 4150
  "$PY" produktion/abnahme.py "$format"
done
```

Der Test in pruefen/ring zeigt die Sekunden 1 bis 3. Die beiden Zahlen beim Rendern bezeichnen den ersten enthaltenen und ersten ausgelassenen Frame. Der Render lässt sich in kleinere Abschnitte aufteilen und setzt vorhandene RGB-Dateien voraus, wenn er sie im jeweiligen Ordner findet. Bei Änderungen am Look deshalb pro Format mit einem leeren Zwischenordner in pruefen/ring beginnen. Alle Zwischenbilder zusammen belegen rund 3,43 GB und werden nach der Abnahme nicht mehr benötigt.

- studio.py enthält das fotografische Ausgangsmaterial, den Konturpfad und die Grundbeleuchtung aus Phase 1.
- ring.py setzt die Kamerafahrt, Lichtverteilung, Kappe, Meniskus und Tiefenschärfe um. ring.cpp berechnet für jede Blickrichtung die Wasserhöhe, die Normale und den reflektierten Lichtstrahl. Die Bibliothek wird automatisch gebaut.
- film.py speichert 16-Bit-Zwischenbilder und schreibt die JPEGs sowie H.264 mit zwei Durchgängen und Dithering bei der Umwandlung nach BT.709.
- abnahme.py dekodiert die fertigen Filme. Für jedes Bild projiziert es den Ausschnitt der Prägung in das Koordinatensystem der Originalaufnahme zurück und vergleicht die Konturen getrennt für AZIZAM, Emblem und FRAGRANCES. Die drei Korrelationen stehen mit Bildnummer und Zeit in der CSV. Zusätzlich entstehen Übersichtsbilder zur Sichtprüfung.
