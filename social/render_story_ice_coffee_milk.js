// Story Ice Coffee Milk: node social/render_story_ice_coffee_milk.js && python3 social/export_story_ice_coffee_milk.py
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'story_ice_coffee_milk.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  console.log('fonts:', await p.evaluate(() => document.fonts.check('italic 84px "Playfair Display"') && document.fonts.check('700 40px Montserrat')));
  await p.locator('#story').screenshot({ path: path.join(__dirname, 'story-ice-coffee-milk', 'story@2x.png') });
  await b.close();
})();
