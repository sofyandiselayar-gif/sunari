// Uji logika Code.gs + tampilan memakai tiruan Google Sheets. Jalankan: node voucer/aplikasi/tes.js [folder tangkapan layar]
// Juga menulis demo.html (data contoh, tersimpan di memori saja).
const fs = require('fs'), path = require('path'), assert = require('assert');
const { chromium } = require('playwright');
const baca = f => fs.readFileSync(path.join(__dirname, f), 'utf8');
const TIRUAN = `
var __c = {}, __t = {};
function __sheet() { var d = []; return { d: d, setFrozenRows: function () {}, getMaxRows: function () { return 1000; }, getLastRow: function () { return d.length; },
  getRange: function (r, c, h, w) { h = h || 1; w = w || 1; var R = { setNumberFormat: function () { return R; },
    setValues: function (v) { if (v.length !== h || v[0].length !== w) throw new Error('ukuran range'); v.forEach(function (b, i) { d[r - 1 + i] = d[r - 1 + i] || []; b.forEach(function (x, j) { d[r - 1 + i][c - 1 + j] = x; }); }); return R; },
    getValues: function () { var o = []; for (var i = 0; i < h; i++) { o.push([]); for (var j = 0; j < w; j++) o[i].push((d[r - 1 + i] || [])[c - 1 + j]); } return o; },
    getValue: function () { return d[r - 1][c - 1]; } }; return R; } }; }
var SpreadsheetApp = { flush: function () {}, getActiveSpreadsheet: function () { return { getSheetByName: function (n) { return __t[n] || null; }, insertSheet: function (n) { return __t[n] = __sheet(); } }; } };
var LockService = { getScriptLock: function () { return { waitLock: function () {}, releaseLock: function () {} }; } };
var CacheService = { getScriptCache: function () { return { get: function (k) { return __c[k] || null; }, put: function (k, v) { __c[k] = v; }, remove: function (k) { delete __c[k]; } }; } };
var ScriptApp = { getService: function () { return { getUrl: function () { return 'https://script.google.com/macros/s/CONTOH/exec'; } }; } };
var Utilities = { getUuid: function () { return 'xxxxxxxx-xxxx-4xxx-8xxx-xxxxxxxxxxxx'.replace(/x/g, function () { return Math.floor(Math.random() * 16).toString(16); }); },
  formatDate: function (d, z, p) { var s = new Date(d.getTime() + 288e5).toISOString(); return p === 'yyyy-MM-dd' ? s.slice(0, 10) : s.slice(0, 16).replace('T', ' '); } };
`;
const contoh = `var DATA_AWAL = [{nama:'Tamu Contoh',tipe:'Superior Bungalow',malam:1,berlaku:'Selamanya',jumlah:3},{nama:'Tamu Lama',tipe:'VIP Standard Bungalow',malam:2,berlaku:'2020-01-01',jumlah:1}];`;
const kode = baca('Code.gs').replace(/var DATA_AWAL = .*;/, contoh);
const g = new Function(TIRUAN + kode + ';return {siapkan,apiMasuk,apiPakai,apiStaf,apiStafUbah,apiStafTambah,t:__t,c:__c}')();
g.siapkan(); g.siapkan();
const V = () => g.t.Voucer.d, S = 'SNR-SUPERIOR-000', pin = V()[1][5], staf = g.t.Pengaturan.d[0][1];
assert.equal(V().length, 5); assert.match(pin, /^[1-9]\d{5}$/); assert.match(staf, /^[1-9]\d{7}$/);
assert.equal(g.apiMasuk(S + 1, '0').ok, false); assert.equal(g.apiMasuk('SNR-X', pin).ok, false);
let r = g.apiMasuk(' snr-superior-0001 ', pin); assert.equal(r.data.voucer.length, 3); assert(!JSON.stringify(r).includes(pin));
assert.equal(g.apiPakai(S + 1, pin, 'SNR-VIP-STANDARD-0001').ok, false, 'voucer orang lain');
r = g.apiPakai(S + 1, pin, S + 2); assert.equal(r.data.voucer[1].status, 'Terpakai'); assert(r.data.voucer[1].dipakai);
assert.equal(g.apiPakai(S + 1, pin, S + 2).ok, false, 'pakai dua kali');
const lama = V()[4]; r = g.apiMasuk(lama[0], lama[5]); assert.equal(r.data.voucer[0].status, 'Kedaluwarsa'); assert.equal(g.apiPakai(lama[0], lama[5], lama[0]).ok, false);
assert.equal(g.apiStaf(pin).ok, false); assert.equal(g.apiStafUbah('', S + 2, 'Berlaku').ok, false);
assert.equal(g.apiStafUbah(staf, S + 2, 'Berlaku').data.voucer[1].status, 'Berlaku'); assert.equal(V()[2][7], '');
r = g.apiStafTambah(staf, { nama: 'tamu contoh', tipe: 'Superior Bungalow', malam: '1', jumlah: '2' }); assert.equal(r.data.voucer[5].kode, S + 5); assert.equal(r.data.voucer[5].pin, pin);
for (const x of [{ nama: '=', tipe: 'Superior Bungalow', malam: 1, jumlah: 1 }, { nama: 'A', tipe: 'toString', malam: 1, jumlah: 1 }, { nama: 'A', tipe: 'Superior Bungalow', malam: 1, jumlah: 51 }]) assert.equal(g.apiStafTambah(staf, x).ok, false);
for (let i = 0; i < 5; i++) g.apiMasuk(S + 3, '1'); assert.match(g.apiMasuk(S + 3, pin).pesan, /Terlalu banyak/);
console.log('Logika: lolos');

const demo = baca('Index.html').replace('<main>', '<main><p style="background:#E6C89B;padding:10px 14px;border-radius:8px;font-size:14px;margin:0 0 20px">Demo, data tidak tersimpan. Tamu: SNR-SUPERIOR-0001, PIN 123456. Staf: PIN 12345678.</p>')
  .replace('<script>', () => `<script>(function(){${TIRUAN}${kode}
siapkan();__t.Pengaturan.d[0][1]='12345678';__t.Voucer.d.forEach(function(b,i){if(i)b[5]=i<4?'123456':'654321'});
var F={apiMasuk:apiMasuk,apiPakai:apiPakai,apiStaf:apiStaf,apiStafUbah:apiStafUbah,apiStafTambah:apiStafTambah};
function run(ok){var o={withSuccessHandler:function(f){return run(f)},withFailureHandler:function(){return o}};Object.keys(F).forEach(function(k){o[k]=function(){var a=arguments;setTimeout(function(){ok(JSON.parse(JSON.stringify(F[k].apply(null,a))))},250)}});return o}
window.google={script:{run:run(function(){})}}})()</script>\n<script>`);
fs.writeFileSync(path.join(__dirname, 'demo.html'), demo);
(async () => {
  const b = await chromium.launch(), out = process.argv[2];
  const uji = async (nama, vp, langkah) => {
    const p = await b.newPage({ viewport: vp, deviceScaleFactor: 1 }), err = []; p.on('pageerror', e => err.push(e.message));
    await p.route(/^https:/, r => r.abort()); await p.goto('file://' + path.join(__dirname, 'demo.html'));
    const foto = async n => { assert(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'melebar'); if (out) await p.screenshot({ path: path.join(out, `app-${nama}-${n}.png`), fullPage: true }); };
    await langkah(p, foto); assert.deepEqual(err, []); await p.close();
  };
  await Promise.all([
    uji('tamu', { width: 390, height: 844 }, async (p, foto) => {
      await foto(1); await p.fill('#kode', 'snr-superior-0001'); await p.fill('#pin', '123456'); await p.click('#fMasuk .utama');
      await p.click('text=Gunakan >> nth=0'); await p.waitForSelector('#dlg[open]'); if (out) await p.screenshot({ path: path.join(out, 'app-tamu-2.png') });
      await p.click('#dYa'); await p.waitForSelector('.tiket.mati'); assert.equal(await p.locator('.mati').count(), 1); await foto(3);
    }),
    uji('staf', { width: 390, height: 844 }, async (p, foto) => {
      await p.click('#keStaf'); await p.fill('#pinStaf', '12345678'); await p.click('#fStaf .utama'); await p.click('summary');
      await p.fill('#tNama', '<b>Tes</b>'); await p.selectOption('#tTipe', 'Family Superior Bungalow'); await p.fill('#tJumlah', '2'); await p.click('#fTambah .utama');
      await p.waitForSelector('text=SNR-FAMILY-SUPERIOR-0002'); assert.equal(await p.locator('.tiket').count(), 2); assert.equal(await p.locator('.tiket b b').count(), 0);
      await p.click('summary'); await p.fill('#cari', ''); await p.click('text=Tandai terpakai >> nth=0'); await p.click('#dYa'); await p.waitForSelector('text=Batalkan'); await foto(1);
      await p.click('text=Pesan WhatsApp >> nth=1'); assert.match(await p.inputValue('#dTeks'), /PIN: 123456/); if (out) await p.screenshot({ path: path.join(out, 'app-staf-2.png') });
    }),
  ]);
  await b.close(); console.log('Tampilan: lolos');
})().catch(e => { console.error(e); process.exit(1); });
