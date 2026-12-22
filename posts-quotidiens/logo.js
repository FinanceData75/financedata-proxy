// Ajoute un logo (bleu nuit + couleur de marque dans couleur/) (npm simple-icons) recadré au plus juste : node posts-quotidiens/logo.js <dossier simple-icons/icons> nike puma …
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => { const [dir, ...N] = process.argv.slice(2), b = await chromium.launch(), p = await b.newPage();
  for (const n of N) { const f = path.join(dir, n + '.svg'); if (!fs.existsSync(f)) { console.log("absent :", n); continue; }
    const s = fs.readFileSync(f, 'utf8'); await p.setContent(s); const r = await p.evaluate(() => { const b = document.querySelector('path').getBBox(); return [b.x, b.y, b.width, b.height].map(v => +v.toFixed(3)); });
    const J = JSON.parse(fs.readFileSync(path.join(dir, '../data/simple-icons.json'))), t = (s.match(/<title>(.*?)<\/title>/) || [])[1], hex = ((J.icons || J).find(x => x.title === t) || {}).hex;
    const ecrire = (f, c) => fs.writeFileSync(path.join(__dirname, 'assets/logos', f), s.replace(/viewBox="[^"]*"/, `viewBox="${r.join(' ')}" width="${r[2] * 20}" height="${r[3] * 20}"`).replace('<svg ', `<svg fill="${c}" `));
    ecrire(n + '.svg', '#0b1f44'); if (hex) ecrire('couleur/' + n + '.svg', '#' + hex); console.log(hex ? "ok" : "ok, SANS COULEUR", n, r[2] / r[3]); }
  await b.close(); })();
