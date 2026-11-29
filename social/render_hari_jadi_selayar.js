// Render feed + story Hari Jadi Selayar. Usage: python3 social/build_hari_jadi_selayar.py && node social/render_hari_jadi_selayar.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'hari-jadi-selayar'); fs.mkdirSync(out, { recursive: true });
  const p = await b.newPage({ viewport: { width: 1200, height: 2000 } });
  for (const f of ['hari_jadi_selayar.html', 'hari_jadi_selayar_story.html']) {
    await p.goto('file://' + path.join(__dirname, f)); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
    for (const id of await p.$$eval('.t', ts => ts.map(t => t.id))) { await p.locator('#' + id).screenshot({ path: path.join(out, id + '.png') }); console.log('saved', id); }
  }
  await b.close();
})();
