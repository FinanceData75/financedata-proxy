// Tweet publié → story Instagram 1080×1920 (×2 ; `"story": false` = post 1080×1440) : node posts-quotidiens/tweet-insta.js tweets.json
// tweets.json = [{"id", "texte", "image": "/chemin.png" ou null, "date": "2026-12-31T10:27:35Z"}]. Écrit <id>-tweet.jpg à côté.
// Le dessin est celui du studio (atelier/index.html, « tweet en image ») : une seule version à modifier.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
(async () => {
  const f = path.resolve(process.argv[2]), src = fs.readFileSync(path.join(__dirname, 'atelier/index.html'), 'utf8').match(/\/\/ tweet en image \(début\)[\s\S]*?\/\/ tweet en image \(fin\)/)[0];
  const url = p => 'data:image/' + (/\.jpe?g$/.test(p) ? 'jpeg' : 'png') + ';base64,' + fs.readFileSync(p).toString('base64'), b = await chromium.launch(), g = await b.newPage();
  await g.addScriptTag({ content: src + '\nwindow.tweetImage=tweetImage' });
  for (const t of JSON.parse(fs.readFileSync(f))) {
    const r = await g.evaluate(async t => { const im = async u => { if (!u) return null; const i = new Image(); i.src = u; await i.decode(); return i; }, z = await tweetImage({ ...t, image: await im(t.image), logo: await im(t.logo) });
      return new Promise(ok => { const l = new FileReader(); l.onload = () => ok(l.result.split(',')[1]); l.readAsDataURL(z); }); }, { ...t, image: t.image && url(t.image), logo: url(path.join(__dirname, 'assets/logo-financedata-blanc.png')) });
    const o = path.join(path.dirname(f), t.id + '-tweet.jpg'); fs.writeFileSync(o, Buffer.from(r, 'base64')); console.log(o);
  }
  await b.close();
})();
