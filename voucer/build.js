// Voucer Menginap SunaRi: tiket 210 x 90 mm (bleed 3 mm untuk cetak).
// Pakai: node voucer/build.js            -> semua berkas di voucer/output/
// Voucer terisi: isi voucer/data-tamu.json (lihat README), lalu jalankan lagi.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..'), OUT = path.join(__dirname, 'output'), SRC = path.join(__dirname, 'src');
const url = p => 'file://' + path.join(ROOT, p);
const F = 'konten-system/brand/fonts/';
const FOTO = {
  kamar: { file: 'assets/photos/vip-standard-bungalow/05-kamar-sudut.jpg', crop: '4000x2060+0+620', warna: ['-channel','R','-evaluate','multiply','1.13','-channel','G','-evaluate','multiply','0.97','-channel','B','-evaluate','multiply','0.88','+channel'] },
  superior: { file: 'assets/photos/superior-bungalow/05-kamar-tempat-tidur.jpg', crop: '4000x2060+0+760' },
  senja: { file: 'assets/photos/senja/33-payung-kelapa-senja-1749.jpg', crop: '2400x1020+0+1010' },
};
const esc = s => String(s || '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const ic = d => `<svg class="ic" viewBox="0 0 32 32"><circle cx="16" cy="16" r="15"/>${d}</svg>`;
const I = {
  tgl: ic('<path d="M9 11h14v12H9zM9 15h14M13 9v4M19 9v4"/>'),
  jam: ic('<circle cx="16" cy="16" r="7.5"/><path d="M16 11.5V16l3 2"/>'),
  lok: ic('<path d="M16 24.5c-4-4.6-6-7.4-6-10a6 6 0 0 1 12 0c0 2.600-2 5.400-6 10z"/><circle cx="16" cy="14.500" r="2.200"/>'),
  kmr: ic('<path d="M8 22v-11M8 19h16v3M24 19v-2.500a2.500 2.500 0 0 0-2.500-2.500H13v5"/><circle cx="10.600" cy="16" r="1.500"/>'),
};
const matahari = `<svg class="sun" viewBox="0 0 24 24"><path d="M5 13a7 7 0 0 1 14 0z" fill="#FDB15D"/><path d="M2 15.500h20M5 18.500h14M8.500 21.500h7" stroke="#7BA7B6" stroke-width="1.300" stroke-linecap="round"/></svg>`;

const css = `
@font-face{font-family:M;font-weight:400;src:url(${url(F + 'montserrat-latin-400-normal.woff2')})}
@font-face{font-family:M;font-weight:500;src:url(${url(F + 'montserrat-latin-500-normal.woff2')})}
@font-face{font-family:M;font-weight:600;src:url(${url(F + 'montserrat-latin-600-normal.woff2')})}
@font-face{font-family:P;src:url(${url(F + 'playfair-display-latin-400-normal.woff2')})}
@font-face{font-family:P;font-style:italic;src:url(${url(F + 'playfair-display-latin-400-italic.woff2')})}
*{box-sizing:border-box;margin:0;padding:0}
html,body{-webkit-print-color-adjust:exact;print-color-adjust:exact}
.v{position:relative;width:216mm;height:96mm;overflow:hidden;background:#fff;color:#5A3E31;font-family:M;font-size:7pt;font-variant-numeric:lining-nums}
.v>*{position:absolute}
/* koordinat termasuk bleed 3 mm */
.foto{left:0;top:0;width:158mm;height:60mm;background-size:cover;background-position:center}
.judul{left:11mm;top:8mm;width:72mm;color:#FBF4EC}
.judul img{width:44mm;display:block;margin-left:-1mm}
.judul h1{font:400 21pt/1.05 P;margin-top:3.200mm;white-space:nowrap}
.judul h1 i{color:#FDB15D}
.judul hr{border:0;border-top:.25mm solid #C9AE85;width:58mm;margin:3mm 0 2.400mm}
.judul p{font-size:7.500pt;letter-spacing:.02em}
.info{left:0;top:60mm;width:158mm;height:18mm;padding:0 5mm 0 9mm;display:grid;grid-template-columns:37mm 31mm 33mm 1fr;align-items:center}
.info>div{display:flex;gap:2.200mm;align-items:center;height:11mm}
.info>div+div{border-left:.2mm solid #D9C39C;padding-left:2.600mm}
.ic{width:7.400mm;height:7.400mm;flex:none;fill:none;stroke:#A67C64;stroke-width:1.100;stroke-linecap:round;stroke-linejoin:round}
.lb{font-weight:600;font-size:5.600pt;letter-spacing:.1em;text-transform:uppercase;color:#5A3E31;white-space:nowrap}
.vl{font-size:7pt;white-space:nowrap}
.info .tx{flex:1;min-width:0}.info .vl{margin-top:.9mm;height:3.600mm;line-height:3.600mm}
.info>div:first-child .tx{margin-right:2.600mm}
.info .isi{height:4.400mm;border-bottom:.2mm solid #A67C64}
.pita{left:0;top:78mm;width:158mm;height:18mm;background:#E6C89B;padding:0 5mm 3mm 11mm;display:flex;align-items:center;justify-content:space-between;gap:3mm}
.pita em{font:italic 400 12.500pt P;white-space:nowrap}
.pita .f{display:flex;align-items:center;gap:1.800mm}
.kt{background:#fff;height:6.600mm;border-radius:.8mm;padding:0 2mm;line-height:6.600mm;font-size:7pt;white-space:nowrap;overflow:hidden}
.sobek{left:156.400mm;top:0;width:3.200mm;height:96mm}
.stub{left:160mm;top:3mm;width:39mm;height:90mm;padding:4mm 3.500mm 4mm;text-align:center;display:flex;flex-direction:column}
.stub h2{font:400 14.500pt/1.05 P}.stub h2 i{color:#8A6049}
.stub .r{text-align:left;margin-top:2.500mm}
.stub .r .vl{height:4.500mm;line-height:4.500mm;border-bottom:.2mm solid #A67C64;overflow:hidden}
.stub .k{margin-top:auto;font-size:5.200pt;line-height:1.450;white-space:nowrap}
.stub .b{margin-top:2mm;background:#E6C89B;border-radius:.8mm;padding:1.700mm 1mm;font-size:5.600pt;line-height:1.500}
.stub .b b{display:block;font:400 8.800pt/1.300 P;white-space:nowrap}
.sisi{left:200mm;top:0;width:16mm;height:96mm;background:#fff;border-left:.2mm solid #D9C39C}
.sisi span{position:absolute;left:6.400mm;top:48mm;transform:translate(-50%,-50%) rotate(-90deg);white-space:nowrap;font:400 14.500pt P;letter-spacing:.13em}
.sisi .sun{position:absolute;left:3.200mm;width:6.400mm}
.sisi .sun:first-child{top:7mm}.sisi .sun:last-child{bottom:7mm}
`;
const tiket = (tema, d = {}) => {
  // Kode panjang (mis. SNR-VIP-STANDARD-0001) memakai huruf sedikit lebih kecil
  const v = k => k === 'nomor' && (d[k] || '').length > 18 ? `<span style="font-size:6.100pt">${esc(d[k])}</span>` : esc(d[k]);
  const r = (l, k) => `<div class="r"><div class="lb">${l}</div><div class="vl">${v(k)}</div></div>`;
  const n = (i, l, t, isi) => `<div>${i}<div class="tx"><div class="lb">${l}</div><div class="vl ${isi ? 'isi' : ''}">${t}</div></div></div>`;
  return `<section class="v">
<div class="foto" style="background-image:url(${url('voucer/src/' + tema + '-rata.jpg')})"></div>
<div class="judul"><img src="${url('assets/logo-sunari-color-dark.png')}"><h1>Voucer <i>Menginap</i></h1><hr><p>Sebuah jeda di tepi pantai, khusus untuk Anda.</p></div>
<div class="info">${n(I.tgl, 'Tanggal', v('tanggal'), 1)}${n(I.jam, 'Check-in', '14.00 WITA')}${n(I.lok, 'Lokasi', 'Pulau Selayar')}${n(I.kmr, 'Tipe kamar', v('tipe'), 1)}</div>
<div class="pita"><em>Tempat senja pulang</em><div class="f"><span class="lb">No. voucer</span><div class="kt" style="width:36mm">${v('nomor')}</div></div><div class="f"><span class="lb">Nama tamu</span><div class="kt" style="width:25mm">${v('nama')}</div></div></div>
<svg class="sobek" viewBox="0 0 3.2 96">${Array.from({ length: 30 }, (_, i) => `<circle cx="1.6" cy="${(1.6 + i * 3.2).toFixed(1)}" r=".62" fill="#A67C64"/>`).join('')}</svg>
<div class="stub"><h2>Voucer <i>Menginap</i></h2>${r('Nama', 'nama')}${r('No. voucer', 'nomor')}${r('Lama menginap', 'lama')}${r(d.berlaku === 'Selamanya' ? 'Masa berlaku' : 'Berlaku hingga', 'berlaku')}${d.tema && !d.pesan ? '' : r('Pesan', 'pesan')}
<div class="k">Berlaku untuk satu kali pakai.<br>Tidak dapat dipindahtangankan.</div><div class="b"><b>Selamat beristirahat</b>WA +62 821-8903-3044</div></div>
<div class="sisi">${matahari}<span>SUNARI SELAYAR</span>${matahari}</div></section>`;
};
// Gradasi foto dipakai sekali saat meratakan (lihat 'ratakan')
const cssRata = `.foto{position:relative;width:158mm;height:60mm;background-size:cover;background-position:center}
.foto:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(45,27,18,.88) 0%,rgba(45,27,18,.74) 32%,rgba(45,27,18,.25) 55%,rgba(45,27,18,0) 72%)}
/* foto kamar digeser ke kanan supaya tempat tidur tidak tertutup judul */
.foto.kamar{background-color:#2d1b12;background-size:116.500mm auto;background-position:right center;background-repeat:no-repeat}
.foto.kamar:after{background:linear-gradient(90deg,#2d1b12 27%,rgba(45,27,18,.72) 40%,rgba(45,27,18,.2) 56%,rgba(45,27,18,0) 68%)}
`;
const html = (body, extra) => `<!doctype html><html lang="id"><meta charset="utf-8"><style>${css}${extra}</style><body>${body}</body></html>`;

(async () => {
  fs.mkdirSync(OUT, { recursive: true }); fs.mkdirSync(SRC, { recursive: true });
  for (const [t, f] of Object.entries(FOTO))
    execFileSync('convert', [path.join(ROOT, f.file), '-auto-orient', '-crop', f.crop, '+repage', ...(f.warna || []), '-resize', '2600x', '-quality', '93', path.join(SRC, t + '.jpg')]);
  const hanya = process.argv[2]; // node voucer/build.js <kunci tamu> -> hanya voucer tamu itu
  const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'data.json')));
  const privat = path.join(__dirname, 'data-tamu.json');
  if (fs.existsSync(privat)) Object.assign(data, JSON.parse(fs.readFileSync(privat)));
  // Voucer untuk tamu: entri dengan "tema" + "nomor_awal" + "jumlah" -> satu folder per entri
  const umum = Object.entries(data).filter(([, d]) => !d.tema), tamu = Object.entries(data).filter(([k, d]) => d.tema && (!hanya || k === hanya));
  const b = await chromium.launch();
  const load = async (page, name, h) => {
    const f = path.join(SRC, `_${name}.html`); fs.writeFileSync(f, h);
    await page.goto('file://' + f); await page.evaluate(() => document.fonts.ready); fs.unlinkSync(f);
    const over = await page.evaluate(() => [...document.querySelectorAll('.vl,.kt,.stub,.judul,.pita,.info')].filter(e => e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 2).map(e => e.className + ': ' + e.textContent.slice(0, 40)));
    if (over.length) console.warn('TEKS TERLALU PANJANG', name, over);
  };
  const page = await b.newPage({ viewport: { width: 900, height: 420 }, deviceScaleFactor: 4 });
  // Ratakan foto + gradasi: transparansi di PDF tampil berbeda-beda (kadang kemerahan) antar aplikasi
  for (const t of Object.keys(FOTO)) {
    await load(page, t, `<style>body{margin:0}${cssRata}</style><div class="foto ${t === 'senja' ? '' : 'kamar'}" style="background-image:url(${url('voucer/src/' + t + '.jpg')})"></div>`);
    await page.locator('.foto').screenshot({ path: path.join(SRC, t + '-rata.jpg'), type: 'jpeg', quality: 95 });
  }
  const png = async (t, d, file) => {
    await load(page, t, html(tiket(t, d), 'body{width:210mm;height:90mm;overflow:hidden}.v{margin:-3mm}#w{width:210mm;height:90mm;overflow:hidden}').replace('<body>', '<body><div id="w">').replace('</body>', '</div></body>'));
    await page.locator('#w').screenshot({ path: file });
  };
  const pdf = async (t, ds, base, ulang) => {
    // Percetakan: 216 x 96 mm termasuk bleed 3 mm, satu tiket per halaman
    await load(page, t, html(ds.map(d => tiket(t, d)).join(''), '@page{size:216mm 96mm;margin:0}.v{break-inside:avoid}'));
    await page.pdf({ path: base + '-cetak-bleed3mm.pdf', width: '216mm', height: '96mm', printBackground: true });
    // Printer sendiri: A4, 3 tiket ukuran jadi per halaman, garis potong putus-putus
    const isi = ulang ? [ds[0], ds[0], ds[0]] : ds; let hal = '';
    for (let i = 0; i < isi.length; i += 3) hal += `<main>${isi.slice(i, i + 3).map(d => `<div class="w">${tiket(t, d)}</div>`).join('')}</main>`;
    await load(page, t, html(hal, '@page{size:A4 portrait;margin:0}main{width:210mm;height:296.500mm;padding-top:13mm;overflow:hidden;break-after:page}main:last-child{break-after:auto}.w{width:210mm;height:90mm;overflow:hidden;position:relative}.w .v{margin:-3mm}.w:after{content:"";position:absolute;inset:0;border-bottom:.2mm dashed #A67C64}.w:first-child:after{border-top:.2mm dashed #A67C64}'));
    await page.pdf({ path: base + '-A4-isi3.pdf', format: 'A4', printBackground: true });
  };
  if (!hanya) for (const t of Object.keys(FOTO)) {
    for (const [k, d] of [['kosong', {}], ...umum]) {
      await png(t, d, path.join(OUT, `voucer-${t}-${k}.png`));
    }
    await pdf(t, [{}], path.join(OUT, `voucer-${t}`), true);
  }
  for (const [k, d] of tamu) {
    const dir = path.join(__dirname, 'output-tamu', k); fs.mkdirSync(dir, { recursive: true });
    const ds = Array.from({ length: d.jumlah || 1 }, (_, i) => ({ ...d, nomor: 'SNR-' + (d.kode ? d.kode + '-' : '') + String(d.nomor_awal + i).padStart(4, '0') }));
    for (const x of ds) await png(d.tema, x, path.join(dir, `voucer-${k}-${x.nomor}.png`));
    await pdf(d.tema, ds, path.join(dir, `voucer-${k}`));
  }
  await b.close();
})();
