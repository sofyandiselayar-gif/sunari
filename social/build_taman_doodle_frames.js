// Story taman gaya coretan putih, 6 frame terpisah 1080x1920. Run: node social/build_taman_doodle_frames.js
// Garis objek (F) memakai titik foto 1500x2000; tulisan & ikon memakai piksel frame. Font: Caveat Brush & Gochi Hand (lisensi OFL).
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const D = path.join(__dirname, 'story-taman-doodle'), G = path.join(__dirname, '../assets/photos/graded');
// Warna: default putih; `--sunari` = palet Sunset Beach (BRAND_GUIDE 4.2), hasil ke story-taman-doodle/warna-sunari/.
const SR = process.argv.includes('--sunari'), OUT = SR ? D + '/warna-sunari' : D; fs.mkdirSync(OUT, { recursive: true });
const AK = /segitiga|meong|yuk|^aja|ke pantai/;   // kata aksen Golden Hour
const CSS = SR ? `.t,.h{fill:#FBF4EC}.e{fill:#FDB15D}.o{stroke:#FF8A5C}.i{stroke:#FDB15D}.k{stroke:#FBF4EC}.emas .o{stroke:#FDB15D}.kr .o{stroke:#FBF4EC}` : '';
const b64 = p => fs.readFileSync(p).toString('base64');
const foto = n => `data:image/jpeg;base64,${b64(path.join(G, fs.readdirSync(G).find(f => f.startsWith('taman__' + n))))}`;
const c = (p, tutup) => { // titik -> kurva halus
  const n = p.length, a = i => tutup ? p[(i + n) % n] : p[Math.max(0, Math.min(n - 1, i))]; let d = `M${p[0]}`;
  for (let i = 0; i < (tutup ? n : n - 1); i++) { const [q, r, s, t] = [a(i - 1), a(i), a(i + 1), a(i + 2)];
    d += `C${r[0] + (s[0] - q[0]) / 6},${r[1] + (s[1] - q[1]) / 6} ${s[0] - (t[0] - r[0]) / 6},${s[1] - (t[1] - r[1]) / 6} ${s}`; } return d; };
const L = (p, w = 4.5, x = '', z) => `<path class="o" d="${c(p, z)}" stroke-width="${w}" ${x}/>`;
const P = (d, w = 4.5, x = '') => `<path class="i" d="${d}" stroke-width="${w}" ${x}/>`;
const T = (x, y, s, t, r = 0, f = 'B', a = 'start') => `<text class="${AK.test(t) ? 'e' : f == 'H' ? 'h' : 't'}" x="${x}" y="${y}" font-size="${s}" font-family="${f}" text-anchor="${a}" transform="rotate(${r} ${x} ${y})">${t}</text>`;
const putus = 'stroke-dasharray="11 11"';
const K = .96, F = (x0, p, w = 9) => L(p.map(([x, y]) => [(x - x0) * K, y * K]), w);
const S = (x, y, w, p) => p.map(([a, b]) => [x + a * w / 540, y + b * w / 540]);   // titik sel kolase -> titik foto
const I = (x, y, s, isi, w = 9) => `<g class="${isi == awan ? 'k' : isi == hati ? 'o' : 'i'}" transform="translate(${x} ${y}) scale(${s})" stroke-width="${w / s}">${isi}</g>`;
const p = d => `<path d="${d}"/>`, dash = 'stroke-dasharray="22 24"';
const awan = p('M12,48C-8,46 -4,20 16,24C16,2 48,-4 56,14C72,0 96,12 90,30C108,32 106,50 90,49Z');
const hati = p('M4,10q8,-18 18,-4q14,-10 16,6q0,14 -20,26q-20,-12 -14,-28Z');
const bunga = p('M0,24c20,-24 42,-6 28,8c22,-4 24,22 2,20c6,20 -20,22 -22,4c-18,12 -30,-12 -12,-20c-14,-10 0,-24 4,-12Z');
const cangkir = p('M0,14h46c2,30 -8,40 -23,40s-25,-10 -23,-40ZM46,22c18,-4 18,20 -2,20M12,0c-8,-10 8,-14 0,-26M30,0c-8,-10 8,-14 0,-26');
const surya = '<circle r="15"/>' + p('M0,-26v-14M22,-14l12,-8M26,4l14,3M-22,-14l-12,-8M-26,5l-13,3M-14,22l-6,8M12,23l6,9');
const pin = p('M0,0C-17,0 -19,20 0,40C19,20 17,0 0,0Z') + '<circle cy="15" r="4"/>';
const a = (x, y, w) => q => S(x, y, w, q), A = a(0, 215, 1500), B9 = a(0, 170, 1500), C0 = a(0, 222, 1500), D2 = a(150, 600, 1180), E5 = a(0, 0, 1500);
const sel = [
 { id: '01-today-story', n: 24, x0: 300, s:
   F(300, A([[62,190],[84,180],[108,196],[132,186],[160,212],[186,220],[204,202],[232,216],[256,198],[284,204],[304,188],[326,196]])) +
   F(300, A([[330,236],[326,204],[340,168],[372,140],[402,138],[432,154],[440,184],[426,232]])) + F(300, A([[448,160],[454,190],[442,222]]), 7) + F(300, A([[260,374],[290,362],[330,357],[376,361],[383,384],[384,404]])) +
   T(64, 1500, 176, 'today story', -5) + P('M728,1424C830,1400 880,1452 930,1400C970,1346 916,1290 872,1328C836,1366 920,1420 968,1300', 8, dash) + I(940, 1190, 1.9, p('M0,40L56,14L34,66L24,46ZM24,46L56,14')) +
   I(104, 1560, 1.8, pin) + T(150, 1618, 68, 'SunaRi, Selayar', 0, 'H') },
 { id: '02-rumah-segitiga', n: 29, x0: 250, s:
   F(250, B9([[100,148],[146,106],[184,74],[198,66],[207,80],[222,142],[240,208],[254,272],[266,330]])) + F(250, B9([[128,102],[162,72],[192,48],[206,48],[218,72]]), 7) +
   F(250, B9([[340,474],[338,440],[348,400],[380,358],[428,322],[474,282],[512,244]])) +
   T(430, 1610, 118, 'hai, rumah') + T(540, 1722, 134, 'segitiga!') + P('M408,1550C320,1350 480,1260 486,1080M448,1126L484,1074L524,1118', 8) + T(40, 1662, 66, 'jalan pulang', -10, 'H') },
 { id: '03-lagi-ngadem', n: 28, x0: 300, s:
   F(300, [[335,585],[430,500],[512,390],[545,268],[592,246],[640,268],[668,390],[750,520],[880,630],[1078,752]]) + F(300, [[650,250],[690,350],[730,430]], 7) +
   '<g class="kr">' + F(300, S(420, 790, 1020, [[300,590],[296,574],[298,555],[311,563],[323,556],[327,573],[347,588],[361,608],[374,630]])) + F(300, S(420, 790, 1020, [[341,572],[358,586],[371,606]]), 7) + '</g>' +
   F(300, S(420, 790, 1020, [[150,455],[166,441],[220,433],[290,431],[360,433],[408,440],[423,452],[418,468],[380,476]])) + F(300, S(420, 790, 1020, [[186,330],[206,292],[232,258],[262,240],[290,250],[312,276],[326,304]])) +
   T(80, 1010, 190, 'lagi ngadem', -4) + I(900, 860, 2.6, hati) +
   T(832, 1696, 90, 'meong!', -5) + P('M900,1724C886,1750 862,1768 826,1782M840,1748L820,1784L862,1792', 8) + T(866, 1824, 50, 'penjaga', -3, 'H') + T(866, 1874, 50, 'taman :)', -3, 'H') },
 { id: '04-ke-pantai', n: 20, x0: 150, s:
   F(150, C0([[96,632],[130,584],[152,548],[172,512],[194,484],[204,458],[213,438]])) + F(150, C0([[392,632],[360,590],[342,556],[326,520],[314,486],[302,458],[294,436]])) + F(150, C0([[116,574],[138,540],[156,512]]), 7) + F(150, C0([[362,566],[346,530]]), 7) +
   P('M524,1830C512,1720 540,1610 524,1470', 9, dash) + P('M486,1504L524,1456L562,1500', 9) + I(70, 440, 1.5, awan, 8) + I(690, 330, 2, awan, 8) +
   T(90, 1130, 132, 'pelan-pelan', -4) + T(230, 1240, 132, 'aja', -4) + T(400, 1360, 124, 'ke pantai', -3) + T(842, 1600, 72, 'asoka', 8, 'H') + P('M836,1576C800,1560 780,1520 760,1470', 7, dash) },
 { id: '05-duduk-dulu', n: 22, x0: 130, s:
   F(130, D2([[196,346],[150,340],[130,328],[146,314],[212,308],[212,288],[250,285],[298,288],[298,310],[344,316],[364,330],[346,344],[310,350]])) + F(130, D2([[122,310],[142,298],[192,294]]), 7) + F(130, D2([[192,362],[196,400],[194,446]])) + F(130, D2([[308,362],[308,404],[306,446]])) +
   T(90, 760, 172, 'duduk dulu,', -3) + T(400, 940, 220, 'yuk!', -3) + I(790, 830, 2, bunga) + I(850, 1080, 2.2, cangkir) + T(846, 1284, 84, 'kopi?', -4, 'H') +
   F(130, [...D2([[50,552],[60,540],[78,546],[82,574],[84,598],[66,606],[48,588],[50,552]])]) + F(130, D2([[98,486],[110,472],[132,482],[122,502],[102,500],[98,486]])) + P('M300,1700C340,1690 360,1664 390,1640', 7, dash) + T(396, 1650, 66, 'bugenvil', -4, 'H') },
 { id: '06-sunny-day', n: 15, x0: 330, s:
   F(330, E5([[296,176],[318,158],[336,128],[352,98],[368,94],[380,110],[392,138],[416,158],[444,162],[474,166],[492,196],[508,220]])) + F(330, E5([[318,132],[334,104],[346,84]]), 7) + F(330, E5([[192,280],[210,262],[232,250]])) + F(330, E5([[138,514],[148,482],[178,478],[208,500]])) +
   I(876, 250, 2.3, surya) + T(270, 1440, 200, 'sunny day', -4) + T(420, 1560, 96, 'taman SunaRi', -4) + I(170, 1440, 1.9, bunga) },
];
(async () => {
  const b = await chromium.launch(), g = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const o of sel) {
    await g.setContent(`<style>@font-face{font-family:B;src:url(data:font/woff2;base64,${b64(D + '/caveat-brush-latin-400-normal.woff2')})}@font-face{font-family:H;src:url(data:font/woff2;base64,${b64(D + '/gochi-hand-latin-400-normal.woff2')})}
    body{margin:0;overflow:hidden;background:#222}img{position:absolute;width:1440px;height:1920px;left:${-o.x0 * K}px;top:0;filter:brightness(.86) contrast(1.05)}
    svg{position:absolute;inset:0;fill:none;stroke:#fff;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 2px 4px rgba(40,28,20,.55)) drop-shadow(0 0 18px rgba(40,28,20,.45))}text{fill:#fff;stroke:none}${CSS}</style>
    <img src="${foto(o.n)}"><svg class="${o.n == 20 ? 'emas' : ''}" width="1080" height="1920">${o.s}</svg>`);
    await g.evaluate(() => Promise.all([document.fonts.load('20px B'), document.fonts.load('20px H'), document.images[0].decode()]));
    await g.screenshot({ path: `${OUT}/taman-${o.id}.png` });
  }
  await b.close();
})();
