// Story kamar "Rebah sebentar, senja masih lama." node social/render_story_kamar.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'story_kamar.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  console.log('fonts:', await p.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + ' ' + f.style)));
  await p.locator('#story-kamar').screenshot({ path: path.join(__dirname, 'story-kamar', 'story-kamar.png') });
  await b.close();
})();
