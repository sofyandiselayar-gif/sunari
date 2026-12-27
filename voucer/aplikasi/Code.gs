/**
 * Voucer Digital SunaRi (Google Apps Script + Google Sheets).
 * Cara pasang: lihat PANDUAN.md. Fungsi berakhiran _ tidak bisa dipanggil dari luar.
 */

/** Jalankan sekali saat pasang. Hasilnya (alamat Sheet & PIN Admin) tampil di log, hanya terlihat oleh pemilik. */
function mulai() {
  siapkan();
  console.log('BERHASIL. PIN Admin: ' + teks_(ss_().getSheetByName('Pengaturan').getRange(1, 2).getValue()));
  console.log('Data voucer: ' + ss_().getUrl());
}

var ZONA = 'Asia/Makassar';
var KOLOM = ['Kode', 'Nama', 'Tipe kamar', 'Malam', 'Berlaku hingga', 'PIN', 'Status', 'Dipakai pada', 'Ditandai oleh', 'Dibuat'];
var TIPE = {
  'Standard Bungalow': 'STANDARD', 'VIP Standard Bungalow': 'VIP-STANDARD', 'Superior Bungalow': 'SUPERIOR',
  'VIP Superior Bungalow': 'VIP-SUPERIOR', 'Family Superior Bungalow': 'FAMILY-SUPERIOR'
};
// Diisi hanya saat pasang pertama: [{nama, tipe, malam, berlaku, jumlah}]. Jangan simpan nama tamu di repo publik.
var DATA_AWAL = [];

function doGet() {
  siapkan();
  return (typeof HTML_SATU === 'string' ? HtmlService.createHtmlOutput(HTML_SATU) : HtmlService.createHtmlOutputFromFile('Index')).setTitle('Voucer SunaRi')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

/** Membuat tab Voucer & Pengaturan bila belum ada. Aman dijalankan berulang. */
function siapkan() {
  kunci_(function () {
    var ss = ss_();
    if (!ss.getSheetByName('Pengaturan')) {
      var p = ss.insertSheet('Pengaturan');
      p.getRange(1, 1, 2, 2).setNumberFormat('@').setValues([['PIN Admin', acak_(8)], ['Catatan', 'PIN Admin boleh diganti, minimal 8 karakter. Jangan bagikan Sheet ini.']]);
    }
    if (!ss.getSheetByName('Voucer')) {
      var s = ss.insertSheet('Voucer');
      s.getRange(1, 1, 1, KOLOM.length).setValues([KOLOM]);
      s.setFrozenRows(1);
      DATA_AWAL.forEach(tambah_);
      ss.getSheets().forEach(function (t) { if (['Voucer', 'Pengaturan'].indexOf(t.getName()) < 0 && t.getLastRow() === 0) ss.deleteSheet(t); });
    }
  });
}

/* ---------- Dipanggil halaman pemilik voucer (hanya melihat; status hanya diubah staf) ---------- */
function apiMasuk(kode, pin) {
  return aman_(function () { return { nama: pemilik_(kode, pin)[0].nama, voucer: pemilik_(kode, pin).map(publik_) }; });
}

/* ---------- Dipanggil halaman staf ---------- */
function apiStaf(pin) { return aman_(function () { staf_(pin); return dataStaf_(); }); }
function apiStafUbah(pin, kode, status) {
  return aman_(function () {
    staf_(pin);
    var v = cari_(baca_(), kode);
    if (!v) gagal_('Voucer tidak ditemukan.');
    if (status !== 'Berlaku' && status !== 'Terpakai') gagal_('Status tidak dikenal.');
    if (v.status === status) gagal_('Status sudah ' + status + '. Muat ulang daftar.');
    tandai_(v, status, 'Admin');
    return dataStaf_();
  });
}
function apiStafTambah(pin, d) {
  return aman_(function () {
    staf_(pin);
    d = d || {};
    var baru = { nama: bersih_(d.nama), tipe: String(d.tipe), malam: Number(d.malam), jumlah: Number(d.jumlah), berlaku: String(d.berlaku || 'Selamanya') };
    if (!baru.nama) gagal_('Nama pemilik belum diisi.');
    if (!TIPE.hasOwnProperty(baru.tipe)) gagal_('Pilih tipe kamar.');
    if (!(baru.malam >= 1 && baru.malam <= 30 && baru.malam % 1 === 0)) gagal_('Jumlah malam harus 1 sampai 30.');
    if (!(baru.jumlah >= 1 && baru.jumlah <= 50 && baru.jumlah % 1 === 0)) gagal_('Jumlah voucer harus 1 sampai 50.');
    if (baru.berlaku !== 'Selamanya' && !/^\d{4}-\d{2}-\d{2}$/.test(baru.berlaku)) gagal_('Tanggal berlaku tidak valid.');
    tambah_(baru);
    return dataStaf_();
  });
}

/* ---------- Bagian dalam ---------- */
function kunci_(f) {
  var l = LockService.getScriptLock();
  l.waitLock(15000);
  try { return f(); } finally { SpreadsheetApp.flush(); l.releaseLock(); }
}
function aman_(f) {
  try { return { ok: true, data: kunci_(f) }; }
  catch (e) {
    if (e && e.tamu) return { ok: false, pesan: e.message };
    console.error(e);
    return { ok: false, pesan: 'Sistem sedang sibuk. Coba lagi sebentar.' };
  }
}
function gagal_(pesan) { var e = new Error(pesan); e.tamu = true; throw e; }
var bukaan_ = null;
/** Sheet tempat skrip menempel, atau Sheet "Voucer SunaRi" yang dibuat otomatis untuk skrip mandiri. */
function ss_() {
  if (bukaan_) return bukaan_;
  bukaan_ = SpreadsheetApp.getActiveSpreadsheet();
  if (bukaan_) return bukaan_;
  var p = PropertiesService.getScriptProperties(), id = p.getProperty('SHEET_ID');
  bukaan_ = id ? SpreadsheetApp.openById(id) : SpreadsheetApp.create('Voucer SunaRi');
  if (!id) p.setProperty('SHEET_ID', bukaan_.getId());
  return bukaan_;
}
function sheet_() { return ss_().getSheetByName('Voucer'); }
function teks_(x, pola) { return x instanceof Date ? Utilities.formatDate(x, ZONA, pola) : String(x == null ? '' : x).trim(); }
function bersih_(x) { return String(x || '').replace(/\s+/g, ' ').trim().replace(/^[=+\-@]+/, '').slice(0, 60); }
function acak_(n) { // angka acak, digit pertama tidak nol
  var hex = Utilities.getUuid().replace(/-/g, ''), s = '';
  for (var i = 0; s.length < n; i++) {
    if (i >= 12) { hex = Utilities.getUuid().replace(/-/g, ''); i = 0; }
    var d = parseInt(hex.charAt(i), 16);
    if (d < 10 && (s || d)) s += d;
  }
  return s;
}
function baca_() {
  var s = sheet_(), n = s.getLastRow() - 1;
  if (n < 1) return [];
  return s.getRange(2, 1, n, KOLOM.length).getValues().map(function (r, i) {
    return { baris: i + 2, kode: teks_(r[0]), nama: teks_(r[1]), tipe: teks_(r[2]), malam: Number(r[3]) || 1,
      berlaku: teks_(r[4], 'yyyy-MM-dd') || 'Selamanya', pin: teks_(r[5]), status: teks_(r[6]) === 'Terpakai' ? 'Terpakai' : 'Berlaku',
      dipakai: teks_(r[7], 'yyyy-MM-dd HH:mm'), oleh: teks_(r[8]) };
  }).filter(function (v) { return v.kode; });
}
function cari_(daftar, kode) {
  var k = String(kode || '').trim().toUpperCase();
  return daftar.filter(function (v) { return v.kode.toUpperCase() === k; })[0];
}
function status_(v) {
  if (v.status === 'Terpakai') return 'Terpakai';
  return v.berlaku !== 'Selamanya' && v.berlaku < Utilities.formatDate(new Date(), ZONA, 'yyyy-MM-dd') ? 'Kedaluwarsa' : 'Berlaku';
}
function publik_(v) { return { kode: v.kode, tipe: v.tipe, malam: v.malam, berlaku: v.berlaku, status: status_(v), dipakai: v.dipakai }; }
function tandai_(v, status, oleh) {
  var pakai = status === 'Terpakai';
  var r = sheet_().getRange(v.baris, 7, 1, 3);
  r.setNumberFormat('@').setValues([[status, pakai ? Utilities.formatDate(new Date(), ZONA, 'yyyy-MM-dd HH:mm') : '', oleh]]);
}
/** Batas salah PIN: 5 kali per kode, lalu terkunci 15 menit. */
function periksa_(id, benar, pesan) {
  var c = CacheService.getScriptCache(), k = 'salah_' + id, n = Number(c.get(k) || 0);
  if (n >= 5) gagal_('Terlalu banyak percobaan. Coba lagi 15 menit lagi.');
  if (!benar) { c.put(k, String(n + 1), 900); gagal_(pesan); }
  if (n) c.remove(k);
}
function pemilik_(kode, pin) {
  var semua = baca_(), v = cari_(semua, kode);
  if (!v) gagal_('Kode atau PIN salah.');
  periksa_(v.kode, v.pin && v.pin === String(pin || '').trim(), 'Kode atau PIN salah.');
  return semua.filter(function (x) { return x.pin === v.pin && x.nama.toLowerCase() === v.nama.toLowerCase(); });
}
function staf_(pin) {
  var asli = teks_(ss_().getSheetByName('Pengaturan').getRange(1, 2).getValue());
  periksa_('staf', asli.length >= 8 && asli === String(pin || '').trim(), 'PIN Admin salah.');
}
function dataStaf_() {
  return { tautan: ScriptApp.getService().getUrl(), tipe: Object.keys(TIPE), voucer: baca_().map(function (v) {
    var p = publik_(v); p.nama = v.nama; p.pin = v.pin; p.oleh = v.oleh; return p;
  }) };
}
function tambah_(d) {
  var semua = baca_(), awalan = 'SNR-' + TIPE[d.tipe] + '-', akhir = 0;
  semua.forEach(function (v) {
    if (v.kode.indexOf(awalan) === 0 && /^\d+$/.test(v.kode.slice(awalan.length))) akhir = Math.max(akhir, Number(v.kode.slice(awalan.length)));
  });
  var lama = semua.filter(function (v) { return v.nama.toLowerCase() === d.nama.toLowerCase(); })[0];
  var pin = lama ? lama.pin : acak_(6), kini = Utilities.formatDate(new Date(), ZONA, 'yyyy-MM-dd HH:mm'), baris = [];
  for (var i = 1; i <= d.jumlah; i++)
    baris.push([awalan + ('000' + (akhir + i)).slice(-Math.max(4, String(akhir + i).length)), d.nama, d.tipe, String(d.malam), d.berlaku, pin, 'Berlaku', '', '', kini]);
  var s = sheet_(), kurang = s.getLastRow() + baris.length - s.getMaxRows();
  if (kurang > 0) s.insertRowsAfter(s.getMaxRows(), kurang);
  s.getRange(s.getLastRow() + 1, 1, baris.length, KOLOM.length).setNumberFormat('@').setValues(baris);
}
