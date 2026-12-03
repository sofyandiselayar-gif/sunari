// Render story 1 slide at 2x, then HD export to 1080x1920 JPG (Lanczos + unsharp, q98, 4:4:4, sRGB).
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { execSync } = require('child_process');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'story-senja-satu'); fs.mkdirSync(out, { recursive: true });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'story_senja_satu.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  const raw = path.join(out, 'story-senja-satu@2x.png');
  await p.locator('#story-senja-satu').screenshot({ path: raw }); await b.close();
  execSync(`python3 -c "
from PIL import Image, ImageFilter, ImageCms
im=Image.open('${raw}').convert('RGB').resize((1080,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(0.8,45,2))
icc=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
im.save('${path.join(out, 'story-senja-satu.jpg')}',quality=98,subsampling=0,icc_profile=icc)"`);
  console.log('done');
})();
