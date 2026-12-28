// Story taman, 6 frame 1080x1920, gaya resmi SunaRi (BRAND_GUIDE 4.2-4.5) + kontur objek tipis.
// Run: node social/build_taman_sunari.js     Titik kontur = piksel foto 1500x2000.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const R = path.join(__dirname, '..'), G = R + '/assets/photos/graded', O = __dirname + '/story-taman-sunari';
const b64 = p => fs.readFileSync(p).toString('base64'), K = .96;
const foto = n => `data:image/jpeg;base64,${b64(G + '/' + fs.readdirSync(G).find(f => f.startsWith('taman__' + n)))}`;
const font = (nama, f, gaya, w) => `@font-face{font-family:${nama};font-style:${gaya};font-weight:${w};src:url(data:font/woff2;base64,${b64(R + '/konten-system/brand/fonts/' + f)})}`;
const S = (x, y, w, p) => p.map(([a, b]) => [x + a * w / 540, y + b * w / 540]);
const garis = (x0, titik) => { const p = titik.map(([x, y]) => [(x - x0) * K, y * K]), n = p.length, a = i => p[Math.max(0, Math.min(n - 1, i))]; let d = `M${p[0]}`;
  for (let i = 0; i < n - 1; i++) { const [q, r, s, t] = [a(i - 1), a(i), a(i + 1), a(i + 2)];
    d += `C${r[0] + (s[0] - q[0]) / 6},${r[1] + (s[1] - q[1]) / 6} ${s[0] - (t[0] - r[0]) / 6},${s[1] - (t[1] - r[1]) / 6} ${s}`; } return `<path d="${d}"/>`; };
const sel = [
 { id: '01', n: 24, x0: 300, label: 'Taman SunaRi', h: 'Hari berjalan <em>pelan</em> di sini', p: 'Di bawah pohon kelapa Pantai Sunari',
   g: [S(0, 215, 1500, [[330,236],[326,204],[340,168],[372,140],[402,138],[432,154],[440,184],[426,232]])] },
 { id: '02', n: 29, x0: 250, label: 'Bungalow kayu', h: 'Rumah kecil di balik <em>daun kamboja</em>', p: 'Beratap rumbia, dengan taman di depannya',
   g: [S(0, 170, 1500, [[100,148],[146,106],[184,74],[198,66],[207,80],[222,142],[240,208],[254,272],[266,330]])] },
 { id: '03', n: 28, x0: 300, atas: 1, label: 'Penghuni taman', h: 'Ada yang <em>berteduh</em> lebih dulu', p: 'Si oranye di bawah meja taman',
   g: [S(420, 790, 1020, [[300,590],[296,574],[298,555],[311,563],[323,556],[327,573],[347,588],[361,608],[374,630]]), S(420, 790, 1020, [[150,455],[166,441],[220,433],[290,431],[360,433],[408,440],[423,452],[418,468],[380,476]]), S(420, 790, 1020, [[186,330],[206,292],[232,258],[262,240],[290,250],[312,276],[326,304]])] },
 { id: '04', n: 20, x0: 150, atas: 1, label: 'Jalan setapak', h: 'Ikuti batunya, sampai ke <em>laut</em>', p: 'Diapit bunga asoka merah',
   g: [S(0, 222, 1500, [[96,632],[130,584],[152,548],[172,512],[194,484],[204,458],[213,438]]), S(0, 222, 1500, [[392,632],[360,590],[342,556],[326,520],[314,486],[302,458],[294,436]])] },
 { id: '05', n: 22, x0: 130, atas: 1, label: 'Meja taman', h: 'Duduk dulu, <em>tidak perlu</em> buru-buru', p: 'Teduh di bawah pohon kamboja',
   g: [S(150, 600, 1180, [[196,346],[150,340],[130,328],[146,314],[212,308],[212,288],[250,285],[298,288],[298,310],[344,316],[364,330],[346,344],[310,350]])] },
 { id: '06', n: 15, x0: 330, logo: 1, h: 'Taman ini <em>menunggumu</em>', p: 'Reservasi via WhatsApp<br>0821-8903-3044',
   g: [S(0, 0, 1500, [[296,176],[318,158],[336,128],[352,98],[368,94],[380,110],[392,138],[416,158],[444,162],[474,166],[492,196],[508,220]])] },
];
const W = '45,30,22', css = `${font('J', 'playfair-display-latin-400-normal.woff2', 'normal', 400)}${font('J', 'playfair-display-latin-400-italic.woff2', 'italic', 400)}
${font('I', 'montserrat-latin-400-normal.woff2', 'normal', 400)}${font('I', 'montserrat-latin-500-normal.woff2', 'normal', 500)}${font('I', 'montserrat-latin-700-normal.woff2', 'normal', 700)}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;color:#FBF4EC;font-family:I}.f{position:absolute;width:1440px;height:1920px;top:0}
.g{position:absolute;inset:0;background:linear-gradient(var(--a),rgba(${W},.68) 0%,rgba(${W},.62) 20%,rgba(${W},.48) 34%,rgba(${W},.24) 46%,rgba(${W},.08) 55%,rgba(${W},0) 62%)}
svg{position:absolute;inset:0;fill:none;stroke:#FBF4EC;stroke-width:4;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 1px 3px rgba(${W},.5))}
.t{position:absolute;left:80px;right:80px;display:flex;flex-direction:column;gap:28px;align-items:flex-start}
.l{background:#FF8A5C;color:#5A3E31;font-weight:700;font-size:28px;letter-spacing:2px;text-transform:uppercase;padding:10px 22px;border-radius:40px}
h1{font:400 98px/1.1 J;text-shadow:0 2px 14px rgba(${W},.55);text-wrap:balance}em{color:#E6C89B}p{font-size:38px;line-height:1.4;text-shadow:0 1px 8px rgba(${W},.7)}`;
(async () => {
  const b = await chromium.launch(), g = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const o of sel) {
    await g.setContent(`<style>${css}</style><img class="f" style="left:${-o.x0 * K}px" src="${foto(o.n)}"><svg width="1080" height="1920">${o.g.map(q => garis(o.x0, q)).join('')}</svg>
    <div class="g" style="--a:${o.atas ? 180 : 0}deg"></div><div class="t" style="${o.atas ? 'top:270px' : 'bottom:400px'}">${o.logo ? `<img style="width:400px;padding:26px 30px;border-radius:28px;background:rgba(251,244,236,.92)" src="data:image/png;base64,${b64(R + '/assets/logo-sunari-color.png')}">` : `<span class="l">${o.label}</span>`}<h1>${o.h}</h1><p>${o.p}</p></div>`);
    await g.evaluate(async () => { await Promise.all([...document.images].map(i => i.decode())); await document.fonts.ready; });
    await g.screenshot({ path: `${O}/taman-sunari-${o.id}.png` });
  }
  await b.close();
})();
