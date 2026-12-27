// Uji claude.html dengan tiruan claude.use('db'): JSPDF=<jspdf.umd.min.js> node voucer/aplikasi/tes-claude.js [folder hasil]
const path = require('path'), assert = require('assert'); const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 844 } }), err = [];
  p.on('pageerror', e => err.push(e.message)); await p.route(/^https:/, r => /jspdf/.test(r.request().url()) && process.env.JSPDF ? r.fulfill({ path: process.env.JSPDF, contentType: 'text/javascript' }) : r.abort());
  const srv = require('http').createServer((q, s) => { const f = path.join(__dirname, q.url === '/' ? 'claude.html' : decodeURIComponent(q.url)); s.setHeader('content-type', f.endsWith('html') ? 'text/html' : f.endsWith('js') ? 'text/javascript' : 'application/octet-stream'); require('fs').createReadStream(f).on('error', () => { s.statusCode = 404; s.end(); }).pipe(s); }).listen(0);
  await p.addInitScript(() => {
    const D = new Map([1, 2].map(i => ['voucer/SNR-SUPERIOR-000' + i, { nama: 'Tamu Contoh', tipe: 'Superior Bungalow', malam: 1, berlaku: 'Selamanya', status: 'Berlaku', dipakai: '' }])); const L = [];
    const S = k => ({ id: k.split('/')[1], exists: D.has(k), data: () => D.get(k), metadata: {} }), Q = () => ({ docs: [...D.keys()].filter(k => k.startsWith('voucer/')).sort().map(S), metadata: { fromCache: false } }), T = () => L.forEach(f => f(Q()));
    window.claude = { use: async n => n === 'downloads' ? { save: async r => { const b = new Uint8Array(await r.data.arrayBuffer()); let s = ''; for (const c of b) s += String.fromCharCode(c); (window.__f ||= {})[r.filename] = btoa(s); } } : ({ collection: () => ({ get: async () => Q(), onSnapshot: f => { L.push(f); setTimeout(T, 50); } }),
      doc: k => ({ get: async () => S(k), set: async v => { D.set(k, v); T(); }, update: async v => { D.set(k, { ...D.get(k), ...v }); T(); }, acquire: async () => ({ acquired: true }) }) }) };
  });
  await p.goto('http://localhost:' + srv.address().port + '/');
  await p.click('text=Tandai terpakai >> nth=0'); await p.click('#dYa'); await p.waitForSelector('text=Batalkan'); assert.equal(await p.locator('.mati').count(), 1);
  await p.click('text=Status untuk tamu >> nth=0'); assert.match(await p.inputValue('#dTeks'), /0001: Terpakai \(/); await p.click('#dBatal');
  if (process.argv[2]) await p.screenshot({ path: path.join(process.argv[2], 'claude.png'), fullPage: true });
  if (process.env.JSPDF) for (const [i, k] of ['text=Unduh PDF >> nth=0', 'text=Unduh PDF >> nth=1', '#pLembar', '#pLaporan'].entries()) {
    await p.click(k); await p.waitForFunction(n => Object.keys(window.__f || {}).length === n, i + 1); await p.waitForSelector('text=PDF siap');
    if (i === 3 && process.argv[2]) for (const [n, d] of Object.entries(await p.evaluate(() => window.__f))) require('fs').writeFileSync(path.join(process.argv[2], n), Buffer.from(d, 'base64'));
  }
  await p.click('text=Batalkan'); await p.click('#dYa'); await p.waitForFunction(() => !document.querySelector('.mati'));
  await p.click('summary'); await p.fill('#tNama', '<i>Tes'); await p.selectOption('#tTipe', 'Superior Bungalow'); await p.fill('#tJumlah', '2'); await p.click('#fTambah .utama');
  await p.waitForSelector('text=sudah dibuat'); assert.deepEqual(await p.locator('.kode').allTextContents(), ['SNR-SUPERIOR-0003', 'SNR-SUPERIOR-0004']);
  assert(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth)); assert.deepEqual(err, []);
  await b.close(); srv.close(); console.log('Lolos');
})().catch(e => { console.error(e); process.exit(1); });
