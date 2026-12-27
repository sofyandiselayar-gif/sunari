// Menyiapkan pdf/huruf.json dan pdf/foto-*.jpg untuk pembuat PDF. Perlu: pip install fonttools brotli
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), path = require('path'), fs = require('fs');
const R = path.join(__dirname, '../..'), P = 'assets/photos/', O = path.join(__dirname, 'pdf');
const FOTO = {
  'STANDARD': [P + 'standard-bungalow/02-kamar-sudut.jpg', '2992x1465+0+1130'],
  'VIP-STANDARD': [P + 'vip-standard-bungalow/05-kamar-sudut.jpg', '4000x1958+0+680'],
  'SUPERIOR': [P + 'superior-bungalow/05-kamar-tempat-tidur.jpg', '4000x1958+0+810'],
  'VIP-SUPERIOR': [P + 'vip-superior-bungalow/04-kamar-tempat-tidur.jpg', '2866x1403+0+1080'],
  'FAMILY-SUPERIOR': [P + 'family-superior-bungalow/06-kamar-bawah-sudut.jpg', '4000x1958+0+780'],
};
execFileSync('python3', ['-c', `
import sys,json,base64,io
from fontTools.ttLib import TTFont
r=sys.argv[1]+'/konten-system/brand/fonts/';o={}
for k,f in {'Playfair-normal':'playfair-display-latin-400-normal','Playfair-italic':'playfair-display-latin-400-italic','Montserrat-normal':'montserrat-latin-400-normal','Montserrat-bold':'montserrat-latin-600-normal'}.items():
    t=TTFont(r+f+'.woff2');t.flavor=None
    if 'GSUB' in t:
        # angka sejajar (lining): PDF tidak bisa memakai fitur huruf, jadi ditukar di cmap
        g=t['GSUB'].table;m={}
        for x in g.FeatureList.FeatureRecord:
            if x.FeatureTag=='lnum':
                for i in x.Feature.LookupListIndex:
                    for s in g.LookupList.Lookup[i].SubTable: m.update(getattr(getattr(s,'ExtSubTable',s),'mapping',{}))
        for c in t['cmap'].tables:
            for d in range(48,58):
                if d in c.cmap: c.cmap[d]=m.get(c.cmap[d],c.cmap[d])
    b=io.BytesIO();t.save(b);o[k]=base64.b64encode(b.getvalue()).decode()
json.dump(o,open(sys.argv[2]+'/huruf.json','w'))
`, R, O]);
(async () => {
  const b = await chromium.launch(), logo = 'file://' + path.join(R, 'assets/logo-sunari-color-dark.png');
  await Promise.all(Object.entries(FOTO).map(async ([k, [f, crop]]) => {
    const t = path.join(O, `_${k}.jpg`), h = path.join(O, `_${k}.html`);
    execFileSync('convert', [path.join(R, f), '-auto-orient', '-crop', crop, '+repage', '-resize', '1800x', '-quality', '95', t]);
    fs.writeFileSync(h, `<style>body{margin:0}div{position:relative;width:155mm;height:57mm;overflow:hidden;background:#2d1b12 url(_${k}.jpg) right center/116.5mm auto no-repeat}div:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#2d1b12 25.5%,rgba(45,27,18,.72) 39%,rgba(45,27,18,.2) 55%,rgba(45,27,18,0) 67%)}img{position:absolute;z-index:1;left:7mm;top:5mm;width:44mm}</style><div><img src="${logo}"></div>`);
    const p = await b.newPage({ viewport: { width: 600, height: 230 }, deviceScaleFactor: 3 });
    await p.goto('file://' + h, { waitUntil: 'networkidle' }); await p.locator('div').screenshot({ path: path.join(O, `foto-${k}.jpg`), type: 'jpeg', quality: 86 });
    fs.unlinkSync(t); fs.unlinkSync(h);
  }));
  await b.close();
  execFileSync('convert', [path.join(R, 'assets/logo-sunari-color.png'), '-resize', '900x', '-background', 'white', '-flatten', '-quality', '92', path.join(O, 'logo.jpg')]);
})();
