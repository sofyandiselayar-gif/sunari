// Render 2x lalu turunkan ke 1080x1920 (Lanczos) agar tajam. Usage: python3 social/build_terimakasih_tiket.py && node social/render_terimakasih_tiket.js
const { chromium } = require('playwright'); const path = require('path'); const { execFileSync } = require('child_process');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  for (const [src, name] of [['terimakasih_sda_fancy.html', 'terimakasih-sda-fancy'], ['terimakasih_sda_fancy_en.html', 'thankyou-sda-fancy-en'], ['terimakasih_diah_fancy.html', 'terimakasih-diah-fancy'], ['terimakasih_diah_fancy_en.html', 'thankyou-diah-fancy-en']].filter(x => !process.argv[2] || x[1].includes(process.argv[2]))) {
  await p.goto('file://' + path.join(__dirname, src)); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  const big = path.join(__dirname, 'story-terima-kasih', name + '-2x.png');
  await p.locator('#s').screenshot({ path: big });
  execFileSync('python3', ['-c', `from PIL import Image;im=Image.open(r'${big}').convert('RGB');im.resize((1080,1920),Image.LANCZOS).save(r'${path.join(__dirname,'story-terima-kasih',name + '.png')}',optimize=True);print('saved 1080x1920')`], { stdio: 'inherit' });
  }
  await b.close();
})();
