// Capture haute définition : node capture-hd.js <dossier> → visuel-x-hd.png (4096×3072, la taille maximale gardée par X) et visuel-insta-hd.png (2160×2700)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const dir = path.resolve(process.argv[2]); const b = await chromium.launch();
  for (const [k, f, w, h, s] of [["x", "q", 1600, 1200, 2.56], ["insta", "", 1080, 1350, 2]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: s });
    await p.goto('file://' + path.join(dir, 'index.html') + '?a=1' + (f ? '&f=' + f : ''));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    await p.locator('#card').screenshot({ path: path.join(dir, `visuel-${k}-hd.png`) }); await p.close(); }
  await b.close(); })();
