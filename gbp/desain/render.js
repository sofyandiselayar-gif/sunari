// Render setiap .tpl di desain.html ke gbp/posts-desain/ (1200x900 JPG)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 900 } });
  await p.goto('file://' + path.join(__dirname, 'desain.html')); await p.waitForLoadState('networkidle');
  await p.evaluate(() => document.fonts.ready);
  for (const id of await p.$$eval('.tpl', e => e.map(x => x.id))) {
    await p.locator(`[id="${id}"]`).screenshot({ path: path.join(__dirname, '..', 'posts-desain', id + '.jpg'), type: 'jpeg', quality: 90 });
  }
  await b.close(); console.log('selesai');
})();
