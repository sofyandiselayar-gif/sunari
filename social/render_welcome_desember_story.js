// Render story "Welcome Desember": PNG 2x + JPG tepat 1080x1920 untuk upload.
// Usage: python3 social/build_welcome_desember_story.py && node social/render_welcome_desember_story.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { execSync } = require('child_process');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'welcome-desember-story'); fs.mkdirSync(out, { recursive: true });
  const p = await b.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'welcome_desember_story.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  for (const id of await p.$$eval('.s', ts => ts.map(t => t.id))) {
    const png = path.join(out, id + '.png'); await p.locator('#' + id).screenshot({ path: png });
    execSync(`python3 -c "from PIL import Image,ImageFilter;Image.open('${png}').convert('RGB').resize((1080,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.7,percent=45,threshold=2)).save('${path.join(out, id + '-1080.jpg')}',quality=95,subsampling=0)"`);
    console.log('saved', id);
  }
  await b.close();
})();
