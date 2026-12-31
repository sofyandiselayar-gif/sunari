// Versi tanpa tulisan dari semua story suasana malam tahun baru -> <folder>/ig-tanpa-kata/NN.jpg
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const O = path.resolve(__dirname, '..');
const F = ['suasana-malam-tahun-baru', 'cerita-malam-tahun-baru', 'semua-foto-malam-tahun-baru']
  .flatMap(n => ['', '-orang'].map(o => path.join(O, `2026-12-31-${n}-story${o}`))).filter(f => fs.existsSync(f + '/story.html'));
(async () => {
  const b = await chromium.launch();
  const kerja = async f => {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    await p.goto('file://' + f + '/story.html');
    await p.addStyleTag({ content: '.t{display:none!important}.v{background:linear-gradient(180deg,rgba(18,10,20,.4),rgba(18,10,20,0) 18%)!important}' });
    await p.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
    fs.mkdirSync(f + '/ig-tanpa-kata', { recursive: true });
    for (const s of await p.$$('.s'))
      await s.screenshot({ path: `${f}/ig-tanpa-kata/${(await s.getAttribute('id')).slice(1)}.jpg`, type: 'jpeg', quality: 95 });
    await p.close();
  };
  for (let i = 0; i < F.length; i += 3) await Promise.all(F.slice(i, i + 3).map(kerja));
  await b.close();
})();
