// Story update taman. Render 2x lalu ekspor HD: python3 social/grade_update_taman.py && node social/render_story_update_senja.js && python3 social/export_story_update_senja.py
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'story-update-senja'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'story_update_senja.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  console.log('fonts:', await p.evaluate(() => document.fonts.check('italic 86px "Playfair Display"') && document.fonts.check('300 26px Montserrat')));
  await p.locator('#story-update-senja').screenshot({ path: path.join(out, 'story-update-senja@2x.png') });
  await b.close();
})();
