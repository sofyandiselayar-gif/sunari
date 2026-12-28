// Story "Slow Down Dulu": 3 foto lanskap bertumpuk + coretan kapur, warna SunaRi. Run: node social/build_slow_down.js
// Font: Mali (lisensi OFL). Garis tepi daun di foto 3 ditelusuri otomatis dari siluetnya.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const D = path.join(__dirname, 'story-slow-down'), A = path.join(__dirname, '../assets/photos');
const b64 = p => fs.readFileSync(p).toString('base64'), foto = p => `data:image/jpeg;base64,${b64(path.join(A, p))}`;
const KR = '#FBF4EC', EM = '#FDB15D';
const SK = .64; // skala semua label; judul diatur di translate/scale di bawah
let seed = 7; const r = (a = 1) => { seed = (seed * 16807) % 2147483647; return (seed / 2147483647 * 2 - 1) * a; };
const elips = (cx, cy, rx, ry, w, col, n = 3) => { let o = ''; // lingkaran coretan: beberapa putaran yang tidak persis sama
  for (let k = 0; k < n; k++) { const X = rx + r(7), Y = ry + r(5), dx = r(5), dy = r(4), t0 = r(3), m = r(.05), p = [];
    for (let i = 0; i <= 40; i++) { const t = t0 + i / 40 * 6.5, q = 1 + .03 * Math.sin(t * 2 + k); const x = Math.cos(t) * X * q, y = Math.sin(t) * Y; p.push(`${(cx + dx + x - y * m).toFixed(1)},${(cy + dy + y + x * m).toFixed(1)}`); }
    o += `<polyline points="${p.join(' ')}" stroke="${col}" stroke-width="${w}"/>`; } return o; };
const kata = (x, y, t, s = 33, col = EM, n = 3, w = 1.9) => (s = Math.round(s * SK), elips(x, y, t.length * s * .29 + 40, s * .5 + 14, w, col, n) + `<text x="${x}" y="${y + s * .32}" font-size="${s}" text-anchor="middle" letter-spacing="1.5">${t}</text>`);
const H = (x, y, t) => `<text class="j" x="${x}" y="${y}" font-size="128" text-anchor="middle">${t}</text>`;
const O = (x, y, muka) => `<g transform="translate(${x} ${y - 44})"><ellipse rx="42" ry="44" stroke="${KR}" stroke-width="16"/><g stroke="${muka ? EM : KR}" stroke-width="4.5">${muka
  ? '<path d="M-20,-6q6,-9 12,0M8,-6q6,-9 12,0M-14,8q14,16 28,0"/>' : '<path d="M-21,-9l11,-6M21,-9l-11,-6M-20,-1q5,5 10,0M10,-1q5,5 10,0M-11,18q11,-11 22,0"/>'}</g></g>`;
// panah kapur
const pan = 'M0,-17L104,-17L98,-50L176,0L98,50L104,17L0,17Z'; let arsir = ''; for (let i = -4; i < 21; i++) arsir += `<path d="M${i * 9 + r(3)},55L${i * 9 + 40 + r(3)},-55"/>`;
const panah = (x, y, d, s) => `<g transform="translate(${x} ${y}) rotate(${d}) scale(${s})" stroke="${KR}"><clipPath id="pn"><path d="${pan}"/></clipPath><g clip-path="url(#pn)" stroke-width="4">${arsir}</g><path d="${pan}" stroke-width="4.5"/><path d="${pan}" transform="translate(2 -3)" stroke-width="2"/></g>`;
const svg = [
 `<g transform="translate(220 186) scale(.56)">` + H(430, 262, 'S') + H(505, 262, 'L') + O(592, 262, 0) + H(700, 262, 'W') + H(414, 402, 'D') + O(512, 402, 1) + H(622, 402, 'W') + H(728, 402, 'N') + H(572, 540, 'DULU') + '</g>' +
 // tiap kalimat menempel pada objek di foto yang menjadi maknanya
 kata(540, 160, 'pikiran ikut ringan', 36) + kata(216, 216, 'dininabobokan angin', 36) + kata(866, 330, 'jauh dari yang bising', 36) + kata(226, 500, 'rumahmu di sini', 36),
 kata(545, 205, 'tanpa jadwal', 40, KR, 5, 2.2) + panah(503, 500, -76, .85) + kata(222, 262, 'pagi tanpa alarm', 36, EM, 2, 2.4) + kata(880, 190, 'bahagia yang kecil', 36, EM, 2, 2.4) + kata(548, 566, 'tak ada yang dikejar', 36, KR, 2, 2.4),
 kata(500, 226, 'lelahmu gugur di sini', 38, KR, 1, 3) + `<path d="M588,196C606,186 622,170 634,146M618,154L635,143L639,163" stroke="${KR}" stroke-width="3"/>` + kata(540, 506, 'senja untuk dibawa pulang', 38, KR, 2, 2.6) + kata(872, 372, 'SunaRi, Selayar', 34, KR, 1, 2.6),
];
const P = [['graded/taman__24-halaman-kelapa-langit-lebar.jpg', .2, 'brightness(.56) saturate(.8) sepia(.12)'], ['graded/taman__16-jalan-batu-asoka-bougenvil.jpg', .45, 'brightness(.74) saturate(.95)'], ['senja/19-pantai-di-bawah-daun.jpg', .235, 'brightness(.8)']];
(async () => {
  const b = await chromium.launch(), g = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await g.setContent(`<style>@font-face{font-family:M;font-weight:500;src:url(data:font/woff2;base64,${b64(D + '/mali-latin-500-normal.woff2')})}@font-face{font-family:M;font-weight:700;src:url(data:font/woff2;base64,${b64(D + '/mali-latin-700-normal.woff2')})}
  body{margin:0}.s{position:relative;width:1080px;height:640px;overflow:hidden}.s img{position:absolute;width:1080px;height:1440px}canvas,svg{position:absolute;inset:0}
  svg{fill:none;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 1px 2px rgba(45,30,22,.6)) drop-shadow(0 0 8px rgba(45,30,22,.4))}text{font:500 30px M;fill:${KR};stroke:none}.j{font-weight:700;stroke:${KR};stroke-width:5}</style>` +
    P.map((p, i) => `<div class="s"><img src="${foto(p[0])}" style="top:${-p[1] * 1440}px;filter:${p[2]}">${i == 2 ? '<canvas width="1080" height="640"></canvas>' : ''}<svg width="1080" height="640">${svg[i].replace(/(<text[^>]*?)font-size="(\d+)"/g, '$1style="font-size:$2px"')}</svg></div>`).join(''));
  await g.evaluate(async ([top, kr]) => {
    await Promise.all([document.fonts.load('500 20px M'), document.fonts.load('700 20px M'), ...[...document.images].map(i => i.decode())]);
    const W = 1080, Hh = 640, buat = () => { const c = document.createElement('canvas'); c.width = W; c.height = Hh; return c.getContext('2d', { willReadFrequently: true }); };
    const a = buat(); a.filter = 'blur(4px)'; a.drawImage(document.images[2], 0, -top * 1440, 1080, 1440);
    const d = a.getImageData(0, 0, W, Hh);
    for (let i = 0; i < d.data.length; i += 4) { const y = (i / 4 / W) | 0, l = Math.max(d.data[i + 2], d.data[i + 1] * .8); const m = y < 260 && l < 74; d.data[i] = d.data[i + 1] = d.data[i + 2] = 255; d.data[i + 3] = m ? 255 : 0; }
    a.putImageData(d, 0, 0);
    const e = buat(); e.filter = 'blur(9px)'; e.drawImage(a.canvas, 0, 0); const f = e.getImageData(0, 0, W, Hh), c = parseInt(kr.slice(1), 16);
    for (let i = 0; i < f.data.length; i += 4) { const v = f.data[i + 3] / 255, k = Math.max(0, Math.min(1, 1.5 - Math.abs(v - .13) / .045)); f.data[i] = c >> 16; f.data[i + 1] = c >> 8 & 255; f.data[i + 2] = c & 255; f.data[i + 3] = k * 255; }
    document.querySelector('canvas').getContext('2d').putImageData(f, 0, 0);
  }, [P[2][1], KR]);
  await g.screenshot({ path: D + '/slow-down-story.png' }); await b.close();
})();
