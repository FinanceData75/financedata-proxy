// Rend les visuels du jour : node posts-quotidiens/rendu.js <posts.json>
// Pour chaque post qui a un « visuel » : <id>-x.png (1600×1200 ×2) à côté de posts.json, pour X et Facebook. Vertical <id>-insta.png (1080×1350 ×2) seulement si le post a format: "insta", sur demande.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
// « serif » : "titre", "chiffres" ou "tout" → Instrument Serif sur le titre et/ou les gros chiffres, le reste ne change pas (« chiffres » prend aussi les annotations)
async function serif(g, V) {
  await g.addStyleTag({ content: `@font-face { font-family: "FDSerif"; src: url("file://${path.join(__dirname, 'assets/instrument-serif-latin.woff2')}"); }` });
  await g.evaluate(async V => { await document.fonts.load('80px FDSerif'); const W = document.getElementById('card').offsetWidth, notes = (V.annotations || []).flatMap(a => a.texte || []);
    for (const e of document.querySelectorAll('#card div, #card text')) { if (e.children.length) continue; const t = e.textContent.trim(), c = getComputedStyle(e), titre = t === V.titre;
      const note = notes.includes(t); if (titre ? !/^(titre|tout)$/.test(V.serif) : V.serif === 'titre' || !note && (+c.fontWeight < 800 || !/^[−+]?\d/.test(t))) continue;
      const gros = !note || (V.annotations || []).some(a => a.texte?.[0] === t), ep = gros ? .022 : .006;
      let z = parseFloat(c.fontSize) * (titre ? 1.32 : note ? V.sobre ? gros ? 1.4 : 1.2 : gros ? 2.1 : 1.22 : 1.3), svg = e.tagName === 'text', col = svg ? c.fill : c.color;
      const pose = () => e.style.cssText += `;font-family:FDSerif;font-weight:400;font-size:${z}px;letter-spacing:${gros ? -.035 : -.015}em;` + (svg ? `stroke:${col};stroke-width:${z * ep}px` : `-webkit-text-stroke:${z * ep}px ${col}`); pose();
      if (titre) { const x = e.getBoundingClientRect(), max = W - 2 * x.left; if (x.width > max) { z *= max / x.width; pose(); } } } }, V); }
(async () => {
  const f = path.resolve(process.argv[2]), dir = path.dirname(f), J = JSON.parse(fs.readFileSync(f)), b = await chromium.launch(); let ko = 0;
  await Promise.all(J.posts.filter(p => p.visuel).flatMap(p => (p.format === "insta" ? [["insta", "", 1080, 1350]] : [["x", "?f=q", 1600, 1200]]).map(async ([k, q, w, h]) => {
    if (typeof p.visuel.data === 'string') p.visuel.data = JSON.parse(fs.readFileSync(path.resolve(dir, p.visuel.data)));
    for (const s of p.visuel.series || []) if (typeof s.data === "string") s.data = JSON.parse(fs.readFileSync(path.resolve(dir, s.data)));
    const g = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    g.on('pageerror', e => { ko = 1; console.error("❌", p.id, e.message); }); g.on('requestfailed', r => { ko = 1; console.error("❌ fichier manquant", p.id, r.url()); });
    await g.goto('file://' + path.join(__dirname, ({ annote: 'annote.html', 'cours-pe': 'cours-pe.html', classement: 'classement.html', ferrari: 'ferrari.html', carte: 'carte.html', cycle: 'cycle.html', 'citation-photo': 'citation-photo.html', duo: 'duo.html', moyennes: 'moyennes.html' })[p.visuel.type] || 'visuel.html') + q); await g.evaluate(() => document.fonts.load('800 40px Display'));
    await g.evaluate(v => dessine(v), p.visuel); if (p.visuel.serif) await serif(g, p.visuel); await g.waitForTimeout(300);
    const out = path.join(dir, `${p.id}-${k}.png`); await g.locator('#card').screenshot({ path: out }); console.log(out, Math.round(fs.statSync(out).size / 1024) + " Ko");
  }))); await b.close(); process.exit(ko);
})();
