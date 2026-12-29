// Paketkarte „Azizam, wie trägt er sich?“: A6 hoch, 3 mm Beschnitt, PDF.
// Aufruf: node shopify/paketkarte.js qr.png karte.pdf   (qr.png aus Judge.me: „All products page link“)
// Ohne QR-Code entsteht ein Entwurf mit Platzhalter. Schriften kommen aus dem Shop (Cormorant, Jost).
const { chromium } = require('playwright');
const fs = require('fs');
const [, , qr = '', ziel = 'karte.pdf'] = process.argv;
const cdn = 'https://azizamfragrances.de/cdn/fonts';
const schrift = async pfad => {
  const r = await fetch(`${cdn}/${pfad}.woff2`);
  if (!r.ok) throw new Error(`Schrift nicht geladen: ${pfad} (${r.status})`);
  return 'data:font/woff2;base64,' + Buffer.from(await r.arrayBuffer()).toString('base64');
};
(async () => {
  const [normal, kursiv, text] = await Promise.all([
    schrift('cormorant/cormorant_n5.897f6a30ce53863d490505c0132c13f3a2107ba7'),
    schrift('cormorant/cormorant_i5.5f44803b5f0edb410d154f596e709a324a72bde3'),
    schrift('jost/jost_n4.d47a1b6347ce4a4c9f437608011273009d91f2b7'),
  ]);
  const code = qr
    ? `<img src="data:image/png;base64,${fs.readFileSync(qr).toString('base64')}">`
    : '<div class="leer">QR-Code<br>aus Judge.me</div>';
  const html = `<!doctype html><html lang="de"><meta charset="utf-8"><style>
@font-face { font-family: C; src: url(${normal}) } @font-face { font-family: C; font-style: italic; src: url(${kursiv}) } @font-face { font-family: J; src: url(${text}) }
@page { size: 111mm 154mm; margin: 0 } * { box-sizing: border-box; margin: 0 }
body { width: 111mm; height: 154mm; position: relative; background: #f6f0e4; color: #1a1410; font-family: J; print-color-adjust: exact; -webkit-print-color-adjust: exact }
.rahmen, .inhalt { position: absolute; inset: 9mm } .rahmen { border: .25mm solid #b08d4c }
.inhalt { padding: 9mm 8mm 8mm; display: flex; flex-direction: column; align-items: center; text-align: center }
.wort { font-family: C; font-size: 13pt; letter-spacing: .34em; margin-right: -.34em; color: #8a6728 }
h1 { font-family: C; font-style: italic; font-weight: 500; font-size: 27pt; line-height: 1.05; margin-top: 8mm }
.text { font-size: 10.5pt; line-height: 1.5; margin-top: 5mm; max-width: 66mm }
.qr { width: 38mm; height: 38mm; margin: auto 0; padding: 2mm; background: #fff; display: grid; place-items: center }
.qr img { width: 100%; height: 100%; object-fit: contain; image-rendering: pixelated }
.leer { width: 100%; height: 100%; border: .3mm dashed #b08d4c; display: grid; place-content: center; font-size: 8pt; color: #8a6728 }
.fuss { font-size: 8.5pt; line-height: 1.45; color: #5d4f3c }</style>
<div class="rahmen"></div><div class="inhalt"><div class="wort">AZIZAM</div><h1>Azizam,<br>wie trägt er sich?</h1>
<p class="text">Scanne den Code und erzähl uns ehrlich, wie Dir Dein Duft gefällt.</p><div class="qr">${code}</div>
<p class="fuss">Nimm dafür die E-Mail-Adresse<br>Deiner Bestellung.</p></div></html>`;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent(html);
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: ziel, width: '111mm', height: '154mm', printBackground: true, preferCSSPageSize: true });
  await browser.close();
})();
