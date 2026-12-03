// Story "Dua kursi, satu senja." Render 2x lalu ekspor HD: node social/render_story_senja_payung.js && python3 social/export_story_senja_payung.py
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'story-senja-payung'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'story_senja_payung.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  console.log('fonts:', await p.evaluate(() => document.fonts.check('italic 84px "Playfair Display"')));
  await p.locator('#story-senja-payung').screenshot({ path: path.join(out, 'story-senja-payung@2x.png') });
  await b.close();
})();
