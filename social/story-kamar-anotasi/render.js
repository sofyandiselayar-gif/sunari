// Story kamar bergaya anotasi tulisan tangan (1080x1920). Jalankan: node social/story-kamar-anotasi/render.js
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const ROOT = path.join(__dirname, '../..');
const uri = (f, m) => `data:${m};base64,${fs.readFileSync(f).toString('base64')}`;

// photo: [file, fokus horizontal 0-1]
// label: [teks, x tengah, y atas, [x,y awal panah], [x,y lengkung], [x,y ujung]]
const S = [
 { out:'01-vip-superior', photo:['vip-superior-bungalow/04-kamar-tempat-tidur',.5],
   name:'VIP Superior Bungalow', sub:'2 orang (maks. 3) · termasuk sarapan', labels:[
   ['JENDELA SEGITIGA\nUNTUK CAHAYA PAGI',825,400,[800,490],[800,570],[690,590]],
   ['TV DI KAMAR',190,560,[170,610],[190,700],[95,750]],
   ['TIRAI BLACKOUT\nBIAR TIDUR NYENYAK',260,930,[300,1020],[360,1080],[350,1140]],
   ['KING BED\nYANG LAPANG',850,1070,[850,1165],[900,1240],[870,1330]],
   ['BONUS: BATHTUB &\nAIR PANAS SEMI-OUTDOOR',720,1630,null]]},
 { out:'02-superior', photo:['superior-bungalow/05-kamar-tempat-tidur',.55],
   name:'Superior Bungalow', sub:'2 orang (maks. 3) · termasuk sarapan', labels:[
   ['ATAP A-FRAME\nKAYU MENJULANG',320,420,[320,515],[310,600],[420,640]],
   ['TIRAI BLACKOUT',830,790,[900,845],[990,900],[1020,990]],
   ['KING BED\nUNTUK ISTIRAHAT',270,900,[280,995],[280,1090],[380,1140]],
   ['AC, WI-FI & TV',800,1600,null],
   ['KAMAR MANDI SEMI-OUTDOOR\nDENGAN RAIN SHOWER',540,1680,null]]},
 { out:'03-family-superior', photo:['family-superior-bungalow/09-lantai-atas-4-kasur',.4],
   name:'Family Superior Bungalow', sub:'6 orang (maks. 8) · termasuk sarapan', labels:[
   ['ATAP KAYU TINGGI\nBIKIN LEGA',300,400,[320,495],[330,570],[450,590]],
   ['TIRAI BLACKOUT',260,660,[240,715],[180,760],[190,850]],
   ['4 KASUR\nDI LANTAI ATAS',780,1350,[760,1345],[720,1280],[640,1230]],
   ['LANTAI BAWAH: TEMPAT TIDUR BESAR\nUNTUK 2–3 ORANG',540,1580,null],
   ['KAMAR MANDI DI KEDUA LANTAI',540,1710,null]]},
 { out:'04-standard', photo:['standard-bungalow/03-kamar-depan',.55],
   name:'Standard Bungalow', sub:'2 orang (maks. 3) · termasuk sarapan', labels:[
   ['ATAP TINGGI\nUDARA SEJUK',270,420,[270,515],[330,580],[420,520]],
   ['AC\n& WI-FI',870,720,[820,745],[760,700],[680,680]],
   ['QUEEN BED\nNYAMAN BERDUA',290,1070,[300,1165],[300,1260],[420,1310]],
   ['KOPI, TEH & PEMANAS AIR',540,1620,null],
   ['TERAS PRIBADI MENGHADAP LAUT',540,1700,null]]},
 { out:'05-vip-standard', photo:['vip-standard-bungalow/05-kamar-sudut',.45],
   name:'VIP Standard Bungalow', sub:'2 orang (maks. 3) · termasuk sarapan', labels:[
   ['AC\nBIAR ADEM',175,470,[185,565],[180,620],[260,655]],
   ['LAMPU DINDING\nTEMARAM',800,850,[645,880],[540,880],[465,815]],
   ['KING BED\nUNTUK BERDUA',800,1010,[800,1105],[830,1180],[740,1260]],
   ['RUMAH PANGGUNG\nDI TEPI PANTAI',540,1580,null],
   ['TERAS PRIBADI DENGAN KURSI SANTAI',540,1710,null]]},
];

const star = (x,y,s) => `<path d="M${x} ${y-s}Q${x} ${y} ${x+s} ${y}Q${x} ${y} ${x} ${y+s}Q${x} ${y} ${x-s} ${y}Q${x} ${y} ${x} ${y-s}Z" fill="none" stroke="#fff" stroke-width="3.5" stroke-linejoin="round"/>`;
function arrow([x1,y1],[cx,cy],[x2,y2]) {
  const a = Math.atan2(y2-cy, x2-cx), p = d => `${x2-24*Math.cos(a+d)} ${y2-24*Math.sin(a+d)}`;
  return `<path d="M${x1} ${y1}Q${cx} ${cy} ${x2} ${y2}M${p(.6)}L${x2} ${y2}L${p(-.6)}"/>`;
}
function html(s) {
  const photo = uri(path.join(ROOT,'assets/photos',s.photo[0]+'.jpg'),'image/jpeg');
  return `<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:PH;src:url(${uri(path.join(__dirname,'patrick-hand.woff2'),'font/woff2')})}
*{margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;font-family:PH;color:#fff;position:relative}
.bg{width:100%;height:100%;object-fit:cover;object-position:${s.photo[1]*100}% 50%;filter:brightness(.86) sepia(.12)}
.shade{position:absolute;inset:0;background:linear-gradient(rgba(25,14,6,.66),rgba(25,14,6,0) 24%,rgba(25,14,6,0) 68%,rgba(25,14,6,.78))}
svg{position:absolute;inset:0;filter:drop-shadow(0 2px 5px rgba(0,0,0,.85))}
.t{position:absolute;transform:translateX(-50%);white-space:pre;text-align:center;font-size:40px;line-height:1.08;letter-spacing:1.5px;text-shadow:0 0 6px rgba(0,0,0,.9),0 2px 14px rgba(0,0,0,.85)}
h1{position:absolute;top:215px;width:100%;text-align:center;font-weight:400;font-size:74px;text-shadow:0 2px 14px rgba(0,0,0,.6)}
.sub{top:308px;left:540px;font-size:36px}
.logo{position:absolute;left:60px;bottom:40px;width:230px}
.wa{position:absolute;right:60px;bottom:70px;font-size:34px;text-align:right;line-height:1.15;text-shadow:0 2px 10px #000}
</style><img class="bg" src="${photo}"><div class="shade"></div>
<svg width="1080" height="1920" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
${s.labels.filter(l=>l[3]).map(l=>arrow(l[3],l[4],l[5])).join('')}${star(78,235,22)}${star(112,278,11)}${star(1000,330,17)}</svg>
<h1>${s.name}</h1><div class="t sub">${s.sub}</div>
${s.labels.map(l=>`<div class="t" style="left:${l[1]}px;top:${l[2]}px">${l[0]}</div>`).join('')}
<img class="logo" src="${uri(path.join(ROOT,'assets/logo-sunari-cream.png'),'image/png')}">
<div class="wa">Reservasi via WhatsApp<br>0821-8903-3044</div>`;
}
(async () => {
  const b = await chromium.launch(), p = await b.newPage({viewport:{width:1080,height:1920}});
  for (const s of S) {
    await p.setContent(html(s)); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({path:path.join(__dirname,`story-kamar-${s.out}.jpg`),type:'jpeg',quality:93});
  }
  await b.close();
})();
