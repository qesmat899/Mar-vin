# Hero-Film „Licht der Nacht“

Echter 3D-Film vom Azizam-Flakon, gerendert mit Blender (kein KI-Generator, keine Credits). Der Flakon steht nachts auf der
Fensterbank, Scheinwerferlicht wandert durchs Glas, der Duft leuchtet auf und wirft goldene Lichtspiele aufs Holz.
6 Sekunden, 24 Bilder/s, ohne Ton. Desktop 16:9, Handy 4:5. Spielt einmal und bleibt auf dem letzten Bild stehen.

| Datei | Zweck |
|---|---|
| `holen.sh` | Material laden (Poly Haven CC0, Markendateien aus dem Shop, Schrift Cinzel OFL) nach `material/`, nicht im Repo |
| `etikett.py` | Schrift und Emblem wie auf dem Produktfoto zu einem Etikett zusammensetzen |
| `szene.py` | Flakon, Raum, Licht, Kamera; rendert Einzelbilder |
| `schnitt.py` | Zwischenbilder berechnen, MP4 schreiben |

```bash
pip install bpy opencv-python-headless pillow     # Python 3.13; schnitt.py braucht zusätzlich ffmpeg
bash holen.sh && python etikett.py && mkdir -p bilder
python szene.py f=[62] res=640x360 spp=16 out=bilder/test                                   # Testbild, wenige Sekunden
python szene.py "f=list(range(0,144,2))+[143]" res=1440x810 spp=20 thr=.05 mb=14 skip=1 out=bilder/q          # Desktop
python szene.py "f=list(range(0,144,2))+[143]" fmt=h res=640x800 spp=24 thr=.05 mb=14 skip=1 out=bilder/h     # Handy
python schnitt.py bilder/q azizam-hero-nacht-desktop.mp4 1920x1080
python schnitt.py bilder/h azizam-hero-nacht-mobil.mp4 960x1200
```

Ohne Grafikkarte dauert ein Film auf vier Kernen ungefähr eine Stunde (`skip=1` setzt nach einem Abbruch fort).

**Schnell ändern** (Optionen von `szene.py`): `rot` anderer Blick auf die Stadt · `sw` Stärke des Scheinwerfers · `rf` Leuchten im
Duft · `dens` Farbtiefe des Dufts · `la` Zimmerlampe · `end` Lichtwinkel am Schluss · `holz` andere Poly-Haven-Textur · `cam`/`tgt`
freie Kamera, z. B. für Produktbilder. Der Flakon zeigt bewusst keine Zutaten und keinen bestimmten Duft.

Im Shop: Hero-Einstellungen `video_url`, `video_url_mobile`, `poster`, `still` (`shopify/theme/templates/index.json`), Bildausschnitt
in `shopify/theme/assets/azizam-hero-wahl.css`.
