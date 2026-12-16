// Exporte un visuel HTML en PNG, dans un ou plusieurs formats.
// Usage : node capture.js <dossier contenant index.html> [formats…]
// Formats : x (4:3 1600×1200, défaut), x169 (1200×675), insta (1080×1350), carre (800×800).
// Le format est passé à la page par ?f=… ; ?a=1 active les annotations.
const { chromium } = require('playwright'); const path = require('path');
const F = { x: ["q", 1600, 1200], x169: ["x", 1200, 675], insta: ["", 1080, 1350], carre: ["c", 800, 800] };
(async () => {
  const dir = path.resolve(process.argv[2] || '.'), list = process.argv.slice(3).length ? process.argv.slice(3) : ["x"];
  const b = await chromium.launch();
  for (const k of list) { const [f, w, h] = F[k]; if (!F[k]) throw new Error("format inconnu : " + k);
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await p.goto('file://' + path.join(dir, 'index.html') + '?a=1' + (f ? '&f=' + f : ''));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    const out = path.join(dir, `visuel-${k}.png`); await p.locator('#card').screenshot({ path: out }); console.log(out, w + '×' + h); await p.close(); }
  await b.close(); })();
