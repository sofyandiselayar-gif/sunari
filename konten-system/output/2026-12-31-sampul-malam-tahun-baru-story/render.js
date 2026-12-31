const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
let b0 = 7; const R = (a, b) => { b0 = (b0 * 16807) % 2147483647; return a + (b - a) * b0 / 2147483647; };
const api = (cx, cy, r, w, n) => { let g = ''; for (const [m, k] of [[n, 1], [n / 2 | 0, .56]]) for (let i = 0; i < m; i++) {
  const a = 2 * Math.PI * i / m + R(-.06, .06), q = r * k * R(.9, 1.06), c = Math.cos(a), s = Math.sin(a);
  g += `<path d="M${cx + c * q * .2} ${cy + s * q * .2}L${cx + c * q} ${cy + s * q}" stroke="${w}" stroke-width="2.6" stroke-linecap="round"/><circle cx="${cx + c * q}" cy="${cy + s * q}" r="3.6" fill="#FFF0CF"/>`; } return g; };
const V = [ // [folder, x, y, lebar, tinggi panel, ukuran judul, kembang api]
  ['', 0, 770, 1080, 380, 138, api(128, 270, 80, '#FF8552', 14) + api(948, 266, 84, '#FFC65C', 16) + api(292, 214, 42, '#FFA04A', 11) + api(782, 214, 40, '#FF8552', 10)],
  ['-orang', 217, 642, 646, 636, 100, api(130, 120, 78, '#FF8552', 14) + api(500, 128, 98, '#FFC65C', 16) + api(320, 78, 46, '#FFA04A', 11)]];
(async () => { const b = await chromium.launch();
  await Promise.all(V.map(async ([o, x, y, w, h, z, g]) => { const d = __dirname + o; if (!fs.existsSync(d + '/edit/kolase.jpg')) return;
    const lebar = w > 1000, html = `<!doctype html><html lang="id"><meta charset="utf-8"><style>
@font-face{font-family:MS;font-weight:700;src:url(../../brand/fonts/montserrat-latin-700-normal.woff2)}@font-face{font-family:MS;font-weight:500;src:url(../../brand/fonts/montserrat-latin-500-normal.woff2)}
@font-face{font-family:PO;src:url(../2026-12-31-malam-tahun-baru-kamar-countdown/font/poiret-one-latin-400-normal.woff2)}*{margin:0;box-sizing:border-box}
.s{position:relative;width:1080px;height:1920px;overflow:hidden}.p{position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:radial-gradient(ellipse at 50% 120%,#7A2E2A 0%,#3A1730 45%,#1A0C22 100%);display:flex;flex-direction:column;align-items:center;justify-content:${lebar ? 'center' : 'flex-end'};padding-bottom:${lebar ? 0 : 54}px}
.p svg.a{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 0 6px rgba(255,160,70,.7))}.p>div{position:relative;white-space:nowrap}
.j{font:${z}px/1.08 PO;color:#FFD071;-webkit-text-stroke:3px #FFD071}.y{font:${lebar ? 108 : 142}px/1.05 PO;-webkit-text-stroke:3.4px transparent;background:linear-gradient(180deg,#FFD36E 20%,#FFA24A 52%,#FF7A66 82%);-webkit-background-clip:text;color:transparent}
.l{margin-top:${lebar ? 14 : 26}px;text-align:center;font:700 32px/1.25 MS;color:#FFF3E2}.l span{display:block;font:500 25px/1.45 MS;color:#FFE3B0}</style>
<body><div class="s"><img src="edit/kolase.jpg" width="1080" height="1920"><div class="p"><svg class="a" viewBox="0 0 ${w} ${h}">${g}</svg><div class="j">New Year’s Eve</div><div class="y">2027</div><div class="l">SunaRi Beach Resort<span>Desa Patikarya, Kepulauan Selayar</span></div></div></div></body></html>`;
    fs.writeFileSync(d + '/story.html', html); fs.mkdirSync(d + '/ig', { recursive: true });
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); await p.goto('file://' + d + '/story.html'); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: d + '/ig/sampul.jpg', type: 'jpeg', quality: 96 }); }));
  await b.close(); })();
