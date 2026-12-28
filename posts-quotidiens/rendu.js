// Rend les visuels du jour : node posts-quotidiens/rendu.js <posts.json>
// Pour chaque post qui a un « visuel » : <id>-x.png (1600×1200 ×2) à côté de posts.json, pour X et Facebook. Vertical <id>-insta.png (1080×1350 ×2) seulement si le post a format: "insta", sur demande.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
(async () => {
  const f = path.resolve(process.argv[2]), dir = path.dirname(f), J = JSON.parse(fs.readFileSync(f)), b = await chromium.launch(); let ko = 0;
  await Promise.all(J.posts.filter(p => p.visuel).flatMap(p => (p.format === "insta" ? [["insta", "", 1080, 1350]] : [["x", "?f=q", 1600, 1200]]).map(async ([k, q, w, h]) => {
    if (typeof p.visuel.data === 'string') p.visuel.data = JSON.parse(fs.readFileSync(path.resolve(dir, p.visuel.data)));
    for (const s of p.visuel.series || []) if (typeof s.data === "string") s.data = JSON.parse(fs.readFileSync(path.resolve(dir, s.data)));
    const g = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    g.on('pageerror', e => { ko = 1; console.error("❌", p.id, e.message); }); g.on('requestfailed', r => { ko = 1; console.error("❌ fichier manquant", p.id, r.url()); });
    await g.goto('file://' + path.join(__dirname, ({ annote: 'annote.html', classement: 'classement.html' })[p.visuel.type] || 'visuel.html') + q); await g.evaluate(() => document.fonts.load('800 40px Display'));
    await g.evaluate(v => dessine(v), p.visuel); await g.waitForTimeout(300);
    const out = path.join(dir, `${p.id}-${k}.png`); await g.locator('#card').screenshot({ path: out }); console.log(out, Math.round(fs.statSync(out).size / 1024) + " Ko");
  }))); await b.close(); process.exit(ko);
})();
