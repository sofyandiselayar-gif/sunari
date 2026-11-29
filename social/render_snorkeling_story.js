// Render story_snorkeling.html -> story-snorkeling.png (1080x1920 @2x). Usage: node social/render_snorkeling_feed.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 2100 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'story_snorkeling.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  await p.locator('#story-snorkeling').screenshot({ path: path.join(__dirname, 'story-snorkeling.png') });
  await b.close(); console.log('ok');
})();
