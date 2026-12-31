// Versi lokasi + nuansa tahun baru dari semua story suasana -> <folder>/ig-lokasi/NN.jpg (jalankan tajamkan.py dulu)
// Alamat dari data/fakta.md. Kembang api dan konfeti hanya ilustrasi grafis.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const O = path.resolve(__dirname, '..');
const F = ['suasana-malam-tahun-baru', 'cerita-malam-tahun-baru', 'semua-foto-malam-tahun-baru']
  .flatMap(n => ['', '-orang'].map(o => path.join(O, `2026-12-31-${n}-story${o}`))).filter(f => fs.existsSync(f + '/story.html'));
let b0 = 7; const R = (a, b) => { b0 = (b0 * 16807) % 2147483647; return a + (b - a) * b0 / 2147483647; };
const api = (cx, cy, r, w, n) => { let g = '';
  for (const [m, k] of [[n, 1], [n / 2 | 0, .56]]) for (let i = 0; i < m; i++) {
    const a = 2 * Math.PI * i / m + R(-.06, .06), q = r * k * R(.9, 1.06), c = Math.cos(a), s = Math.sin(a), f = v => v.toFixed(1);
    g += `<path d="M${f(cx + c * q * .2)} ${f(cy + s * q * .2)}L${f(cx + c * q)} ${f(cy + s * q)}" stroke="${w}" stroke-width="2.8" stroke-linecap="round"/><circle cx="${f(cx + c * q)}" cy="${f(cy + s * q)}" r="4" fill="#FFF0CF"/>`;
  } return g; };
const konfeti = (n, x0, x1, y0, y1) => { let g = ''; const W = ['#FFD36E', '#FFB347', '#FF8A5C', '#FF6F4E', '#FFE3B0'];
  for (let i = 0; i < n; i++) { const x = R(x0, x1), y = R(y0, y1), z = R(8, 14), w = W[R(0, 5) | 0];
    g += i % 3 ? `<rect x="${x}" y="${y}" width="${z}" height="${z * .5}" rx="1.5" fill="${w}" transform="rotate(${R(0, 180)} ${x} ${y})"/>` : `<circle cx="${x}" cy="${y}" r="${z * .32}" fill="${w}"/>`; } return g; };
const svg = g => `<svg class="n" viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px;filter:drop-shadow(0 0 7px rgba(255,150,70,.7))">${g}</svg>`;
const bawah = konfeti(9, 730, 1040, 1385, 1465);
const BIASA = svg(api(905, 190, 150, '#FFC65C', 18) + api(150, 130, 100, '#FF8552', 14) + api(560, 95, 66, '#FFA04A', 12) + konfeti(20, 30, 1050, 20, 330) + bawah);
const ORANYE = svg(api(705, 160, 92, '#FFC65C', 16) + bawah); // kepala orang ada di bagian atas foto
const LOK = `<div class="n" style="position:absolute;left:0;right:0;bottom:0;height:640px;background:linear-gradient(0deg,rgba(18,10,20,.62) 0%,rgba(18,10,20,.72) 58%,rgba(18,10,20,.5) 76%,rgba(18,10,20,0))"></div>
<svg class="n" viewBox="0 0 24 24" style="position:absolute;left:68px;top:1488px;width:66px;height:66px"><path fill="#FFC65C" fill-rule="evenodd" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.800 7-13a7 7 0 0 0-7-7zm0 9.600a2.600 2.600 0 1 1 0-5.200 2.600 2.600 0 0 1 0 5.200z"/></svg>
<div class="n" style="position:absolute;left:150px;top:1480px;white-space:nowrap;text-shadow:0 2px 10px rgba(18,10,20,.8);font:700 38px/1.2 MS;color:#FFF3E2">SunaRi Beach Resort<div style="font:500 28px/1.45 M5;color:#FFE3B0">Desa Patikarya, Kepulauan Selayar</div></div>
<div class="n" style="position:absolute;right:66px;top:1468px;font:112px/1 PO;-webkit-text-stroke:3.4px transparent;background:linear-gradient(180deg,#FFD36E 20%,#FFA24A 52%,#FF7A66 82%);-webkit-background-clip:text;color:transparent">2027</div>`;
// Judul: di bawah kembang api; pada foto "oranye" wajah ada di atas, jadi judul turun ke atas lokasi
const JUDUL = y => `<div class="n" style="position:absolute;left:0;right:0;top:${y}px;text-align:center;white-space:nowrap;font:124px/1.1 PO;color:#FFD071;-webkit-text-stroke:3.2px #FFD071;text-shadow:0 3px 22px rgba(18,10,20,.95),0 0 7px rgba(18,10,20,.75)">New Year’s Eve</div>`;
(async () => {
  const b = await chromium.launch();
  const kerja = async f => {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    await p.goto('file://' + f + '/story.html');
    await p.addStyleTag({ content: `@font-face{font-family:M5;src:url(file://${path.resolve(O, '../brand/fonts/montserrat-latin-500-normal.woff2')})}.t,svg.a{display:none!important}.v{background:linear-gradient(180deg,rgba(18,10,20,.62),rgba(18,10,20,.5) 24%,rgba(18,10,20,0) 34%)!important}` });
    await p.evaluate(async ([biasa, oranye, lok, atas, bawah]) => {
      for (const i of document.querySelectorAll('img.bg')) i.src = i.getAttribute('src').replace('edit/', 'edit-tajam/'); // dari tajamkan.py
      for (const v of document.querySelectorAll('.v')) if (v.parentNode.querySelector('svg.a').style.transform) v.remove(); // wajah di atas tetap terang
      for (const s of document.querySelectorAll('.s'))
        s.insertAdjacentHTML('beforeend', lok + (s.querySelector('svg.a').style.transform ? oranye + bawah : biasa + atas));
      await Promise.all(['700 38px MS', '500 28px M5', '150px PO'].map(x => document.fonts.load(x)));
      await Promise.all([...document.images].map(i => i.decode()));
    }, [BIASA, ORANYE, LOK, JUDUL(352), JUDUL(1318)]);
    fs.mkdirSync(f + '/ig-lokasi', { recursive: true });
    for (const s of await p.$$('.s'))
      await s.screenshot({ path: `${f}/ig-lokasi/${(await s.getAttribute('id')).slice(1)}.jpg`, type: 'jpeg', quality: 97 });
    await p.close();
  };
  for (let i = 0; i < F.length; i += 3) await Promise.all(F.slice(i, i + 3).map(kerja));
  await b.close();
})();
