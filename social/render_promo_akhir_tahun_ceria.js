// Render Promo Akhir Tahun versi CERIA: PNG 2x (tajam) + JPG tepat 1080 lebar kualitas tinggi (feed 1080x1350, story 1080x1920).
// Usage: python3 social/build_promo_akhir_tahun_ceria.py && node social/render_promo_akhir_tahun_ceria.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { execSync } = require('child_process');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'promo-akhir-tahun'); fs.mkdirSync(path.join(out, 'UPLOAD'), { recursive: true });
  const p = await b.newPage({ viewport: { width: 1200, height: 2100 }, deviceScaleFactor: 2 });
  for (const [html, id, h, name] of [['promo_akhir_tahun_ceria_feed.html', 'promo-ceria-feed', 1350, 'Promo-Akhir-Tahun-Feed'],
                                      ['promo_akhir_tahun_ceria_story.html', 'promo-ceria-story', 1920, 'Promo-Akhir-Tahun-Story']]) {
    await p.goto('file://' + path.join(__dirname, html)); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
    const png = path.join(out, id + '.png'); await p.locator('#' + id).screenshot({ path: png });
    execSync(`python3 -c "from PIL import Image,ImageFilter;Image.open('${png}').convert('RGB').resize((1080,${h}),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.7,percent=45,threshold=2)).save('${path.join(out, 'UPLOAD', name + '.jpg')}',quality=95,subsampling=0)"`);
    console.log('saved', name);
  }
  await b.close();
})();
