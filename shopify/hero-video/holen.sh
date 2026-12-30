#!/usr/bin/env bash
# Material laden: Texturen und Nachtplatz von Poly Haven (CC0), Markendateien aus dem Shop, Schrift Cinzel (OFL). Landet in material/ (nicht im Repo).
set -e; cd "$(dirname "$0")"; mkdir -p material/tex material/hdr; cd material
P=https://dl.polyhaven.org/file/ph-assets
for t in oak_veneer_05 white_plaster_02; do for m in diff rough nor_gl; do curl -sf "$P/Textures/jpg/2k/$t/${t}_${m}_2k.jpg" -o "tex/${t}_${m}_2k.jpg"; done; done
curl -sf "$P/HDRIs/hdr/4k/hansaplatz_4k.hdr" -o hdr/h.hdr
S=https://cdn.shopify.com/s/files/1/1049/3411/3663/files
curl -sf "$S/Glaenzendes_goldenes_Parfum-Emblem_im_Rokoko-Stil.png" -o emblem.png; curl -sf "$S/Glaenzendes_goldenes_3D-Wordmark_ALIZAM.png" -o word.png
curl -sfL "https://raw.githubusercontent.com/google/fonts/main/ofl/cinzel/Cinzel%5Bwght%5D.ttf" -o cinzel.ttf
