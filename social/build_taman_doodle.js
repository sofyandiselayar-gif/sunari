// Story kolase taman gaya coretan putih (2x3 foto). Run: node social/build_taman_doodle.js
// Koordinat garis = piksel sel 540x640. Font: Caveat Brush & Gochi Hand (lisensi OFL).
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const D = path.join(__dirname, 'story-taman-doodle'), G = path.join(__dirname, '../assets/photos/graded');
// Warna: default putih; `--sunari` = palet Sunset Beach (BRAND_GUIDE 4.2), hasil ke story-taman-doodle/warna-sunari/.
const SR = process.argv.includes('--sunari'), OUT = SR ? D + '/warna-sunari' : D; fs.mkdirSync(OUT, { recursive: true });
const AK = /segitiga|meong|yuk|^aja|ke pantai/;   // kata aksen Golden Hour
const CSS = SR ? `.t,.h{fill:#FBF4EC}.e{fill:#FDB15D}.o{stroke:#FF8A5C}.i,circle{stroke:#FDB15D}.k{stroke:#FBF4EC}.emas .o{stroke:#FDB15D}.kr .o{stroke:#FBF4EC}` : '';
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
const awan = (x, y, s) => `<g transform="translate(${x} ${y}) scale(${s})">${P('M12,48C-8,46 -4,20 16,24C16,2 48,-4 56,14C72,0 96,12 90,30C108,32 106,50 90,49Z').replace('"i"', '"k"')}</g>`;
const sel = [
 { n: 24, x: 0, y: 215, w: 1500, s:
   L([[42,168],[62,190],[84,180],[108,196],[132,186],[160,212],[186,220],[204,202],[232,216],[256,198],[284,204],[304,188],[326,196]]) + L([[70,204],[90,196],[112,212]], 3.5) +
   L([[330,236],[326,204],[340,168],[372,140],[402,138],[432,154],[440,184],[426,232]]) + L([[448,160],[454,190],[442,222]], 3.5) +
   L([[260,374],[290,362],[330,357],[376,361],[383,384],[384,404]]) +
   T(52, 528, 76, 'today story', -5) + P('M330,496C372,486 412,522 444,496C466,474 440,440 416,458C394,478 436,512 480,456', 4, putus) +
   P('M464,440L520,414L498,466L488,446ZM488,446L520,414', 4) +
   P('M61,572C44,572 42,592 61,612C80,592 78,572 61,572Z', 4) + '<circle cx="61" cy="587" r="4" stroke-width="3"/>' + T(90, 602, 32, 'SunaRi, Selayar', 0, 'H') },
 { n: 29, x: 0, y: 170, w: 1500, s:
   L([[100,148],[146,106],[184,74],[198,66],[207,80],[222,142],[240,208],[254,272],[266,330]]) + L([[128,102],[162,72],[192,48],[206,48],[218,72]], 3.5) +
   L([[340,474],[338,440],[348,400],[380,358],[428,322],[474,282],[512,244]]) + L([[356,496],[386,508],[404,478],[430,436]]) +
   T(284, 566, 56, 'hai, rumah') + T(318, 616, 62, 'segitiga!') + P('M270,540C246,500 288,440 280,364M266,382L279,360L296,378', 4) + T(30, 606, 34, 'jalan pulang', -8, 'H') + P('M36,618C80,620 122,606 168,590', 3.5, putus) },
 { n: 28, x: 600, y: 1099, w: 760, s:
   `<g transform="translate(-128 -219.5) scale(1.342)"><g class="kr">` + L([[300,590],[296,574],[298,555],[311,563],[323,556],[327,573],[347,588],[361,608],[374,630]], 3.6) + L([[338,574],[356,588],[368,606]], 2.8) + L([[299,602],[304,618],[298,636]], 3.4) + '</g>' +
   L([[150,455],[166,441],[220,433],[290,431],[360,433],[408,440],[423,452],[418,468],[380,476]], 3.4) + '</g>' +
   T(384, 448, 52, 'meong!', -6) + P('M434,474C424,490 408,504 388,516M392,500L386,517L404,518', 4) + T(386, 566, 32, 'penjaga', 0, 'H') + T(386, 598, 32, 'taman :)', 0, 'H') +
   T(88, 84, 78, 'lagi ngadem', -3) + P('M456,40q8,-18 18,-4q14,-10 16,6q0,14 -20,26q-20,-12 -14,-28Z', 3.8).replace('"i"', '"o"') },
 { n: 20, x: 0, y: 222, w: 1500, s:
   L([[96,632],[130,584],[152,548],[172,512],[194,484],[204,458],[213,438]]) + L([[392,632],[360,590],[342,556],[326,520],[314,486],[302,458],[294,436]]) + L([[116,574],[138,540],[156,512]], 3.5) + L([[362,566],[346,530]], 3.5) +
   P('M248,620C244,570 256,530 250,470', 4.5, putus) + P('M234,482L250,460L266,480') +
   T(206, 420, 58, 'ke pantai', -3) + awan(46, 108, .62) + awan(278, 70, .82) + T(18, 352, 44, 'pelan-pelan', -3) + T(66, 390, 44, 'aja', -3) + T(398, 560, 34, 'asoka', 8, 'H') + P('M392,552C376,546 366,528 356,510', 3.5, putus) },
 { n: 22, x: 150, y: 600, w: 1180, s:
   L([[196,346],[150,340],[130,328],[146,314],[212,308],[212,288],[250,285],[298,288],[298,310],[344,316],[364,330],[346,344],[310,350]]) + L([[122,310],[142,298],[192,294]], 3.5) + L([[192,362],[196,400],[194,446]]) + L([[308,362],[308,404],[306,446]]) +
   T(64, 104, 66, 'duduk dulu,') + T(196, 172, 86, 'yuk!') + P('M392,140c20,-24 42,-6 28,8c22,-4 24,22 2,20c6,20 -20,22 -22,4c-18,12 -30,-12 -12,-20c-14,-10 0,-24 4,-12Z', 3.6) +
   P('M396,276h46c2,30 -8,40 -23,40s-25,-10 -23,-40ZM442,284c18,-4 18,20 -2,20M408,262c-8,-10 8,-14 0,-26M426,262c-8,-10 8,-14 0,-26', 4) + T(386, 354, 34, 'kopi?', -4, 'H') +
   L([[50,552],[60,540],[78,546],[82,574],[84,598],[66,606],[48,588]], 4, '', true) + L([[98,486],[110,472],[132,482],[122,502],[102,500]], 4, '', true) },
 { n: 15, x: 0, y: 0, w: 1500, s:
   L([[296,176],[318,158],[336,128],[352,98],[368,94],[380,110],[392,138],[416,158],[444,162],[474,166],[492,196],[508,220]]) + L([[318,132],[334,104],[346,84]], 3.5) + L([[192,280],[210,262],[232,250]]) +
   T(276, 62, 58, 'sunny day', -3) + '<circle cx="452" cy="112" r="15" stroke-width="4.5"/>' + P('M452,86v-14M474,98l12,-8M478,116l14,3M430,98l-12,-8M426,117l-13,3M438,134l-6,8') +
   L([[92,232],[94,300],[90,360],[86,428]]) + L([[130,300],[130,360],[122,424]], 3.5) +
   L([[98,500],[112,482],[146,474],[186,482],[208,500]]) + L([[88,488],[104,470],[130,462]], 3.5) + T(256, 470, 40, 'taman SunaRi', -4) },
];
(async () => {
  const b = await chromium.launch(), g = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await g.setContent(`<style>@font-face{font-family:B;src:url(data:font/woff2;base64,${b64(D + '/caveat-brush-latin-400-normal.woff2')})}@font-face{font-family:H;src:url(data:font/woff2;base64,${b64(D + '/gochi-hand-latin-400-normal.woff2')})}
  body{margin:0;width:1080px;display:grid;grid-template-columns:540px 540px;grid-auto-rows:640px}.s{position:relative;overflow:hidden}.s img{position:absolute;filter:brightness(.86) contrast(1.05)}
  svg{position:absolute;inset:0;fill:none;stroke:#fff;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 1px 2px rgba(40,28,20,.55)) drop-shadow(0 0 9px rgba(40,28,20,.45))}text{fill:#fff;stroke:none}${CSS}</style>` +
    sel.map(o => { const k = 540 / o.w; return `<div class="s${o.n == 20 ? ' emas' : ''}"><img src="${foto(o.n)}" style="width:${1500 * k}px;left:${-o.x * k}px;top:${-o.y * k}px"><svg width="540" height="640">${o.s}</svg></div>`; }).join(''));
  await g.evaluate(() => Promise.all([document.fonts.load('20px B'), document.fonts.load('20px H'), ...[...document.images].map(i => i.decode())]));
  await g.screenshot({ path: OUT + '/taman-doodle-story.png' }); await b.close();
})();
