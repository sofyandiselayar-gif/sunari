// Story "Private Trip Bukit Nane & Bahuluang" (3 frame, 1080x1920). Usage: node social/render_story_private_trip.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'story-private-trip'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: Number(process.env.SCALE || 2) });
  await p.goto('file://' + path.join(__dirname, 'story_private_trip.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  console.log('fonts:', await p.evaluate(() => document.fonts.check('italic 84px "Playfair Display"') && document.fonts.check('500 20px Montserrat')));
  for (const id of ['trip-01', 'trip-02', 'trip-03']) {
    const file = path.join(out, (process.env.SCALE === '1' ? 'preview-' : '') + id + '.png');
    await p.locator('#' + id).screenshot({ path: file }); console.log(file);
  }
  await b.close();
})();
