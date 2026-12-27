// Menggabungkan Code.gs + Index.html menjadi satu teks untuk sekali tempel (gambar diperkecil).
// Pakai: node voucer/aplikasi/satu-berkas.js  -> voucer/output-tamu/aplikasi/Kode-satu-berkas.gs.txt + salin-kode.html (berisi nama tamu, diabaikan git)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const D = f => path.join(__dirname, f), baca = f => fs.readFileSync(D(f), 'utf8');
const gambar = (...a) => execFileSync('convert', a, { maxBuffer: 1e7 }).toString('base64');
exports.buat = dataAwal => {
  const logo = gambar(D('../../assets/logo-sunari-color-dark.png'), '-resize', '340x', '-colors', '32', 'PNG8:-');
  const foto = gambar(D('../src/senja.jpg'), '-resize', '680x', '-quality', '45', '-strip', 'jpg:-');
  const html = baca('Index.html').replace(/data:image\/png;base64,[\w+/=]+/, () => 'data:image/png;base64,' + logo).replace(/data:image\/jpeg;base64,[\w+/=]+/, () => 'data:image/jpeg;base64,' + foto);
  return baca('Code.gs').replace('var DATA_AWAL = [];', () => 'var DATA_AWAL = ' + JSON.stringify(dataAwal) + ';')
    + '\n/* ---------- Tampilan halaman (jangan diubah) ---------- */\nvar HTML_SATU = [\n' + html.trim().split('\n').map(b => JSON.stringify(b)).join(',\n') + '\n].join("\\n");\n';
};
if (require.main === module) {
  const f = D('../data-tamu.json'), tamu = fs.existsSync(f) ? Object.values(JSON.parse(fs.readFileSync(f))) : [];
  const kode = exports.buat(tamu.map(d => ({ nama: d.nama, tipe: d.tipe, malam: parseInt(d.lama) || 1, berlaku: d.berlaku, jumlah: d.jumlah })));
  const out = D('../output-tamu/aplikasi'); fs.mkdirSync(out, { recursive: true });
  fs.writeFileSync(path.join(out, 'Kode-satu-berkas.gs.txt'), kode);
  fs.writeFileSync(path.join(out, 'salin-kode.html'), baca('salin.html').replace('@@KODE@@', () => JSON.stringify(kode).replace(/</g, '\\u003c')));
  console.log(kode.length, 'karakter');
}
