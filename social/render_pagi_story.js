// Render story "Pagi di SunaRi" 2x (teks tajam), lalu diperkecil ke 1080x1920 oleh export_pagi_story.py.
// Seri lain: node social/render_pagi_story.js pagi2 && python3 social/export_pagi_story.py pagi2
// Usage: python3 social/grade_pagi.py && python3 social/build_pagi_story.py && node social/render_pagi_story.js && python3 social/export_pagi_story.py
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const N = process.argv[2] || 'pagi';
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, N + '-story', '_2x'); fs.mkdirSync(out, { recursive: true });
  const p = await b.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, N + '_story.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  for (const id of await p.$$eval('.s', ts => ts.map(t => t.id))) { await p.locator('#' + id).screenshot({ path: path.join(out, id + '.png') }); console.log('saved', id); }
  await b.close();
})();
