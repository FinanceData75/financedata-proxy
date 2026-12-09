// usage : node slides/capture.cjs → slides/netflix-1.png … -7.png (2160 × 2700, HD)
const { chromium } = require('playwright'), path = require('path');
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  for (let i = 1; i <= 7; i++) { await pg.goto('file://' + path.resolve(__dirname, '../carrousel.html') + '?p=' + i); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(250);
    await pg.screenshot({ path: path.resolve(__dirname, 'netflix-' + i + '.png') }); }
  await b.close(); })();
