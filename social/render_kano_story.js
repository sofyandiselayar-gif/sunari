// Render story_kano.html -> story-kano.png (1080x1920 @2x). Usage: node social/render_kano_feed.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 2100 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'story_kano.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  await p.locator('#story-kano').screenshot({ path: path.join(__dirname, 'story-kano.png') });
  await b.close(); console.log('ok');
})();
