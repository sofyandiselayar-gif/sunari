// Render Sorotan Instagram Traditional Massage: potong kanvas 5400x1920 jadi 5 slide + sampul sorotan.
// Usage: python3 social/build_massage_highlight.py && node social/render_massage_highlight.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'highlight-massage'); fs.mkdirSync(out, { recursive: true });
  const p = await b.newPage({ viewport: { width: 5400, height: 2000 } });
  await p.goto('file://' + path.join(__dirname, 'massage_highlight.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  const box = await p.locator('#strip').boundingBox();
  for (let i = 0; i < 5; i++) {
    await p.screenshot({ path: path.join(out, `sorotan-massage-0${i + 1}.png`), clip: { x: box.x + i * 1080, y: box.y, width: 1080, height: 1920 } });
    console.log('saved slide', i + 1);
  }
  await p.locator('#cover').screenshot({ path: path.join(out, 'sampul-sorotan-massage.png') }); console.log('saved cover');
  await b.close();
})();
