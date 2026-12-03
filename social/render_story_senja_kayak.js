// Story "Dayung pelan, ikuti jalur cahayanya." Render 2x lalu ekspor HD: node social/render_story_senja_kayak.js && python3 social/export_story_senja_kayak.py
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'story-senja-kayak'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'story_senja_kayak.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  console.log('fonts:', await p.evaluate(() => document.fonts.check('italic 84px "Playfair Display"')));
  await p.locator('#story-senja-kayak').screenshot({ path: path.join(out, 'story-senja-kayak@2x.png') });
  await b.close();
})();
