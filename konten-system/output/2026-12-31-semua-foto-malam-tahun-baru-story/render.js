// Render 2x lalu diperkecil Lanczos ke 1080x1920 (ig/NN.jpg)
const { chromium } = require('playwright'), path = require('path'), { execFileSync } = require('child_process');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'story.html')); await p.evaluate(() => document.fonts.ready); await p.waitForFunction(() => [...document.images].every(i => i.complete));
  for (const id of await p.$$eval('.s', e => e.map(x => x.id))) {
    const t = path.join(require('os').tmpdir(), process.pid + '-' + id + '.png'); await p.locator('#' + id).screenshot({ path: t });
    execFileSync('python3', ['-c', `import sys;sys.path.insert(0,sys.argv[3])
from PIL import Image
from warna import simpan
from pathlib import Path
simpan(Image.open(sys.argv[1]).convert('RGB').resize((1080,1920),Image.LANCZOS),Path(sys.argv[2]))`, t, path.join(__dirname, 'ig', id.slice(1) + '.jpg'), path.join(__dirname, '../../scripts')]);
  }
  await b.close();
})();
