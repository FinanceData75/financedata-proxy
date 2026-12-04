// Usage : node render.js <config.json> <sortie.mp4> [--stills dossier]
// Rend chaque image du canvas avec Playwright et l'envoie à ffmpeg.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

(async () => {
  const [cfgPath, out, flag, stillsDir] = process.argv.slice(2);
  const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
  const base = path.dirname(path.resolve(cfgPath));
  const data = JSON.parse(fs.readFileSync(path.resolve(base, cfg.data), 'utf8'));
  if (cfg.type === 'bars') { cfg.labels = data.labels; cfg.values = data.values; }
  else {
    cfg.dates = data.dates;
    cfg.series = cfg.series.map(s => ({ ...s, values: data.series.find(d => d.key === s.key).values }));
  }
  cfg.logo = 'data:image/png;base64,' + fs.readFileSync(path.resolve(base, cfg.logoFile)).toString('base64');
  cfg.totalFrames = cfg.introFrames + cfg.drawFrames + cfg.holdFrames;

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, cfg.type === 'bars' ? 'bars.html' : 'chart.html'));
  const info = await page.evaluate(c => window.setup(c), cfg);
  if (info.overflow.length) { console.error('Texte trop large :', info.overflow); process.exit(1); }

  // Mode capture : node render.js cfg.json sortie.png --at 0.5  (rend une seule image)
  if (out.endsWith('.png')) {
    const at = parseFloat(stillsDir ?? '1');
    const target = Math.round(at * (cfg.totalFrames - 1));
    for (let f = 0; f < target; f++) await page.evaluate(i => window.frame(i), f);
    const r = await page.evaluate(i => window.frame(i), target);
    await page.screenshot({ path: out, clip: { x: 0, y: 0, width: 1080, height: 1920 } });
    await browser.close();
    console.log(`OK ${out} (image ${target}) bas du logo y=${Math.round(r.logoBottom)}, bord droit x=${Math.round(r.maxRight)}`);
    return;
  }
  const s0 = cfg.skipFrames || 0, span = cfg.totalFrames - 1 - s0;
  const stills = flag === '--stills' ? new Set([0.0, 0.25, 0.5, 0.75, 1.0].map(p => s0 + Math.round(p * span))) : new Set();
  if (stills.size) fs.mkdirSync(stillsDir, { recursive: true });

  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out],
    { stdio: ['pipe', 'inherit', 'inherit'] });

  let maxLogo = 0, maxRight = 0;
  // skipFrames : images calculées (pour l'état des axes) mais pas écrites, la vidéo démarre en mouvement
  const skip = cfg.skipFrames || 0;
  for (let f = 0; f < skip; f++) await page.evaluate(i => window.frame(i), f);
  for (let f = skip; f < cfg.totalFrames; f++) {
    const r = await page.evaluate(i => window.frame(i), f);
    maxLogo = Math.max(maxLogo, r.logoBottom); maxRight = Math.max(maxRight, r.maxRight);
    const buf = await page.screenshot({ type: 'png', clip: { x: 0, y: 0, width: 1080, height: 1920 } });
    if (!ff.stdin.write(buf)) await new Promise(res => ff.stdin.once('drain', res));
    if (stills.has(f)) fs.writeFileSync(path.join(stillsDir, `f${String(f).padStart(4, '0')}.png`), buf);
  }
  ff.stdin.end();
  await new Promise(res => ff.on('close', res));
  await browser.close();
  console.log(`OK ${out} — ${cfg.totalFrames - (cfg.skipFrames || 0)} images, bas du logo à y=${Math.round(maxLogo)}, bord droit max x=${Math.round(maxRight)}`);
  if (maxRight > 1000 || maxLogo > 1450) { console.error('Hors zone sûre !'); process.exit(2); }
})();
