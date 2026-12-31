"""Karteikarte A6 quer bauen: Druck-PDF (3 mm Beschnitt) und zwei Vorschaubilder im Endformat.

Aufruf in diesem Ordner: python3 vorderseite.py && python3 bauen.py
Texte stehen in karte.html, der QR-Code in qr.svg. Braucht node mit playwright, pdftoppm, pikepdf, Pillow.
"""
import os
import pathlib
import subprocess

import pikepdf
from PIL import Image

MM = 72 / 25.4
ZIEL = pathlib.Path("..")
html = pathlib.Path("karte.html").read_text(encoding="utf-8")
tmp = pathlib.Path("_karte.html")
tmp.write_text(html.replace("<!--QR-->", pathlib.Path("qr.svg").read_text(encoding="utf-8")), encoding="utf-8")
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/_karte.html');await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:'_roh.pdf',preferCSSPageSize:true,printBackground:true});await b.close()})()"""
subprocess.run(["node", "-e", js], check=True)
pdf = pikepdf.open("_roh.pdf")
for seite in pdf.pages:
    oben = float(seite.MediaBox[3])
    seite.MediaBox = seite.CropBox = seite.BleedBox = [0, oben - 111 * MM, 154 * MM, oben]
    seite.TrimBox = [3 * MM, oben - 108 * MM, 151 * MM, oben - 3 * MM]
pdf.docinfo["/Title"] = "Azizam Karteikarte A6 quer"
druck = ZIEL / "azizam-karteikarte-a6-druck.pdf"
pdf.save(druck)
subprocess.run(["pdftoppm", "-r", "300", "-png", str(druck), "_s"], check=True)
for nr, name in ((1, "vorderseite"), (2, "rueckseite")):
    Image.open(f"_s-{nr}.png").convert("RGB").crop((35, 35, 35 + 1748, 35 + 1240)).save(
        ZIEL / f"azizam-karteikarte-{name}.png", dpi=(300, 300), optimize=True)
for rest in ("_karte.html", "_roh.pdf", "_s-1.png", "_s-2.png"):
    os.remove(rest)
