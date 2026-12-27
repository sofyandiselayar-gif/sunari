// Pembuat PDF voucer SunaRi (jsPDF, satuan mm). Dimuat hanya saat admin menekan tombol PDF.
window.BuatPDF = (() => {
  const TUA = '#5A3E31', KAYU = '#A67C64', PASIR = '#E6C89B', EMAS = '#FDB15D', GARIS = '#D9C39C', LAUT = '#7BA7B6', ABU = '#EFEBE4';
  const simpanan = {};
  const muat = (f, cara) => simpanan[f] ??= fetch(f).then(r => { if (!r.ok) throw new Error(f); return r[cara](); }).then(x => cara === 'json' ? x : new Uint8Array(x)).catch(e => { delete simpanan[f]; throw e; });
  async function dok(opsi) {
    const d = new jspdf.jsPDF({ unit: 'mm', compress: true, putOnlyUsedFonts: true, ...opsi }), h = await muat('pdf/huruf.json', 'json');
    for (const k in h) { const [n, g] = k.split('-'); d.addFileToVFS(k + '.ttf', h[k]); d.addFont(k + '.ttf', n, g); }
    d.setLineCap('round'); d.setLineJoin('round');
    return d;
  }
  // Teks satu baris; mengecil bila melebihi lebar w, lalu dipotong dengan elipsis
  function teks(d, s, x, y, pt, { f = 'Montserrat', g = 'normal', w, c = TUA, align = 'left', spasi = 0, angle } = {}) {
    s = String(s); d.setFont(f, g); d.setTextColor(c); d.setFontSize(pt); d.setCharSpace(spasi);
    const lebar = () => d.getTextWidth(s) + spasi * (s.length - 1);
    const min = Math.min(pt, 5.8); while (w && lebar() > w && pt > min) d.setFontSize(pt -= .1);
    if (w && lebar() > w) { while (s.length > 1 && lebar() > w) s = s.slice(0, -2).trimEnd() + '\u2026'; }
    const l = lebar();
    if (angle) d.text(s, x, y + l / 2, { angle }); else d.text(s, align === 'center' ? x - l / 2 : align === 'right' ? x - l : x, y);
    d.setCharSpace(0); return l;
  }
  const garis = (d, x1, y1, x2, y2, c = KAYU, t = .2) => { d.setDrawColor(c); d.setLineWidth(t); d.line(x1, y1, x2, y2); };
  const label = (d, s, x, y) => teks(d, s.toUpperCase(), x, y, 5.6, { g: 'bold', spasi: .18 });
  function ikon(d, jenis, x, y) { // x,y = pusat, kotak 32 satuan = 7,4 mm
    const k = 7.4 / 32, X = a => x + (a - 16) * k, Y = a => y + (a - 16) * k, L = (...p) => { for (let i = 0; i + 3 < p.length; i += 2) d.line(X(p[i]), Y(p[i + 1]), X(p[i + 2]), Y(p[i + 3])); };
    d.setDrawColor(KAYU); d.setLineWidth(.25); d.circle(x, y, 15 * k);
    if (jenis === 'tgl') { d.rect(X(9), Y(11), 14 * k, 12 * k); L(9, 15, 23, 15); L(13, 9, 13, 13); L(19, 9, 19, 13); }
    if (jenis === 'jam') { d.circle(x, y, 7.5 * k); L(16, 11.5, 16, 16, 19, 18); }
    if (jenis === 'lok') { d.lines([[-4 * k, -4.6 * k, -6 * k, -7.4 * k, -6 * k, -10 * k], [0, -3.3 * k, 2.7 * k, -6 * k, 6 * k, -6 * k], [3.3 * k, 0, 6 * k, 2.7 * k, 6 * k, 6 * k], [0, 2.6 * k, -2 * k, 5.4 * k, -6 * k, 10 * k]], X(16), Y(24.5)); d.circle(X(16), Y(14.5), 2.2 * k); }
    if (jenis === 'kmr') { L(8, 22, 8, 11); L(8, 19, 24, 19, 24, 22); L(24, 19, 24, 16.5, 22.5, 14, 13, 14, 13, 19); d.circle(X(10.6), Y(16), 1.5 * k); }
  }
  function matahari(d, x, y) { // x = tengah, y = garis cakrawala
    d.setFillColor(EMAS); d.circle(x, y - .6, 1.85, 'F'); d.setFillColor('#ffffff'); d.rect(x - 2.2, y - .6, 4.4, 2, 'F');
    garis(d, x - 2.65, y, x + 2.65, y, LAUT, .35); garis(d, x - 1.85, y + .85, x + 1.85, y + .85, LAUT, .35); garis(d, x - .95, y + 1.7, x + .95, y + 1.7, LAUT, .35);
  }
  function tiket(d, v, foto, oy) { // tiket 210 x 90 mm mulai di y = oy
    const Y = a => oy + a;
    d.setFillColor('#ffffff'); d.rect(0, oy, 210, 90, 'F');
    d.addImage(foto, 'JPEG', 0, oy, 155, 57, v.kunci, 'FAST');
    const l = teks(d, 'Voucer ', 8, Y(38), 21, { f: 'Playfair', c: '#FBF4EC' }); teks(d, 'Menginap', 8 + l, Y(38), 21, { f: 'Playfair', g: 'italic', c: EMAS });
    garis(d, 8, Y(42), 66, Y(42), '#C9AE85', .25); teks(d, 'Sebuah jeda di tepi pantai, khusus untuk Anda.', 8, Y(47), 7.5, { c: '#FBF4EC' });
    [['tgl', 'Tanggal', 'Sesuai reservasi', 6, 1, 23.5], ['jam', 'Check-in', '14.00 WITA', 45.6, 0, 18], ['lok', 'Lokasi', 'Pulau Selayar', 76.6, 0, 20], ['kmr', 'Tipe kamar', v.tipe, 109.6, 1, 31]].forEach(([i, a, b, x, isi, w], n) => {
      if (n) garis(d, x - 2.6, Y(60.5), x - 2.6, Y(71.5), GARIS); ikon(d, i, x + 3.7, Y(66)); label(d, a, x + 9.6, Y(64.3)); teks(d, b, x + 9.6, Y(68.4), 7, { w }); if (isi) garis(d, x + 9.6, Y(69.8), x + 9.6 + w, Y(69.8));
    });
    d.setFillColor(PASIR); d.rect(0, Y(75), 155, 15, 'F'); teks(d, 'Tempat senja pulang', 8, Y(83.8), 12.5, { f: 'Playfair', g: 'italic' });
    d.setFillColor('#ffffff'); d.roundedRect(67.5, Y(79.2), 36, 6.6, .8, .8, 'F'); d.roundedRect(125, Y(79.2), 25, 6.6, .8, .8, 'F');
    label(d, 'No. voucer', 50.5, Y(83.2)); teks(d, v.kode, 69.5, Y(83.4), 7, { w: 32 }); label(d, 'Nama tamu', 108, Y(83.2)); teks(d, v.nama, 127, Y(83.4), 7, { w: 21 });
    d.setFillColor(KAYU); for (let y = 1.8; y < 90; y += 3.2) d.circle(155, Y(y), .62, 'F');
    teks(d, 'Voucer', 176.5, Y(8.8), 14.5, { f: 'Playfair', align: 'center' }); teks(d, 'Menginap', 176.5, Y(14.4), 14.5, { f: 'Playfair', g: 'italic', c: '#8A6049', align: 'center' });
    [['Nama', v.nama], ['No. voucer', v.kode], ['Lama menginap', v.malam + ' malam'], v.berlaku === 'Selamanya' ? ['Masa berlaku', 'Selamanya'] : ['Berlaku hingga', v.berlakuTeks]].forEach(([a, b], i) => { const y = 20.5 + i * 9.9; label(d, a, 160.5, Y(y)); teks(d, b, 160.5, Y(y + 4), 7, { w: 32 }); garis(d, 160.5, Y(y + 5.4), 192.5, Y(y + 5.4)); });
    teks(d, 'Berlaku untuk satu kali pakai.', 176.5, Y(68.5), 5.2, { align: 'center' }); teks(d, 'Tidak dapat dipindahtangankan.', 176.5, Y(71.2), 5.2, { align: 'center' });
    d.setFillColor(PASIR); d.roundedRect(160.5, Y(75), 32, 10.6, .8, .8, 'F'); teks(d, 'Selamat beristirahat', 176.5, Y(79.6), 8.8, { f: 'Playfair', align: 'center', w: 30 }); teks(d, 'WA +62 821-8903-3044', 176.5, Y(83.2), 5.6, { align: 'center' });
    garis(d, 197, Y(0), 197, Y(90), GARIS); matahari(d, 203.5, Y(8)); matahari(d, 203.5, Y(81.5)); teks(d, 'SUNARI SELAYAR', 205.2, Y(45), 14.5, { f: 'Playfair', spasi: .66, angle: 90 });
    if (v.st !== 'Berlaku') { // cap pada voucer yang sudah tidak bisa dipakai
      d.setFillColor('#ffffff'); d.setDrawColor(TUA); d.setLineWidth(.8); d.roundedRect(84, Y(20), 58, 18, 1.5, 1.5, 'FD');
      teks(d, v.st.toUpperCase(), 113, Y(29.5), 17, { g: 'bold', spasi: .6, align: 'center', w: 52 }); teks(d, v.dipakaiTeks || 'Tidak dapat digunakan', 113, Y(34.5), 7, { align: 'center', w: 52 });
    }
  }
  const fotoUntuk = v => muat('pdf/foto-' + v.kunci + '.jpg', 'arrayBuffer');
  return {
    async satu(v) {
      const [d, f] = await Promise.all([dok({ format: [210, 90], orientation: 'landscape' }), fotoUntuk(v)]);
      d.setProperties({ title: 'Voucer Menginap ' + v.kode, author: 'SunaRi Beach Resort Selayar' }); tiket(d, v, f, 0); return d.output('blob');
    },
    async lembar(daftar) { // A4, 3 tiket per halaman, garis potong
      const d = await dok({ format: 'a4' }); d.setProperties({ title: 'Voucer Menginap SunaRi', author: 'SunaRi Beach Resort Selayar' });
      for (let i = 0; i < daftar.length; i++) {
        const n = i % 3; if (i && !n) d.addPage(); const y = 13.5 + n * 90; tiket(d, daftar[i], await fotoUntuk(daftar[i]), y);
        d.setLineDashPattern([1.2, 1.2], 0); if (!n) garis(d, 0, y, 210, y, KAYU, .15); garis(d, 0, y + 90, 210, y + 90, KAYU, .15); d.setLineDashPattern([], 0);
      }
      return d.output('blob');
    },
    async laporan(daftar, { waktu, saring }) {
      const [d, logo] = await Promise.all([dok({ format: 'a4' }), muat('pdf/logo.jpg', 'arrayBuffer')]), K = 16, W = 178;
      d.setProperties({ title: 'Laporan Voucer Menginap', author: 'SunaRi Beach Resort Selayar' });
      const n = s => daftar.filter(v => v.st === s).length, malam = s => daftar.filter(v => v.st === s).reduce((a, v) => a + v.malam, 0);
      d.addImage(logo, 'JPEG', K - 1, 11, 44, 22.2);
      teks(d, 'Laporan Voucer Menginap', 194, 21, 20, { f: 'Playfair', align: 'right' }); teks(d, 'Per ' + waktu + (saring ? ' · ' + saring : ''), 194, 27.5, 8.5, { align: 'right', w: 125 });
      garis(d, K, 38, 194, 38, KAYU, .3);
      [['Total voucer', daftar.length], ['Berlaku', n('Berlaku')], ['Terpakai', n('Terpakai')], ['Kedaluwarsa', n('Kedaluwarsa')], ['Sisa malam', malam('Berlaku')]].forEach(([a, b], i) => { const x = K + i * W / 5; teks(d, b, x, 51, 24, { f: 'Playfair' }); teks(d, a, x, 57, 8.5); });
      let y = 70;
      const kepala = (kol, t) => { d.setFillColor(PASIR); d.rect(K, y - 5, W, 7.5, 'F'); kol.forEach((k, i) => teks(d, t[i], k[0], y, 7.5, { g: 'bold', align: k[2] })); y += 8; };
      const baris = (kol, t, tebal) => { kol.forEach((k, i) => teks(d, t[i], k[0], y, 8, { w: k[1], align: k[2], g: tebal && i === tebal - 1 ? 'bold' : 'normal' })); garis(d, K, y + 2.6, 194, y + 2.6, GARIS, .15); y += 7.4; };
      teks(d, 'Ringkasan per tipe kamar', K, y, 13, { f: 'Playfair' }); y += 9;
      const kt = [[18, 70], [118, 20, 'right'], [140, 20, 'right'], [168, 24, 'right'], [192, 20, 'right']]; kepala(kt, ['Tipe kamar', 'Berlaku', 'Terpakai', 'Kedaluwarsa', 'Total']);
      for (const t of [...new Set(daftar.map(v => v.tipe))]) { const p = daftar.filter(v => v.tipe === t), c = s => p.filter(v => v.st === s).length; baris(kt, [t, c('Berlaku'), c('Terpakai'), c('Kedaluwarsa'), p.length]); }
      y += 8; if (y > 250) { d.addPage(); y = 24; }
      teks(d, 'Daftar voucer', K, y, 13, { f: 'Playfair' }); y += 9;
      const kd = [[18, 42], [62, 34], [98, 30], [130, 5, 'right'], [135, 19], [156, 18], [175.5, 17.5]], jd = ['Kode', 'Nama tamu', 'Tipe kamar', 'Malam', 'Berlaku', 'Status', 'Dipakai'];
      kepala(kd, jd);
      for (const v of daftar) { if (y > 274) { d.addPage(); y = 24; kepala(kd, jd); } baris(kd, [v.kode, v.nama, v.tipe.replace(' Bungalow', ''), v.malam, v.berlaku === 'Selamanya' ? 'Selamanya' : 's.d. ' + v.berlakuPendek, v.st, v.dipakaiPendek || '-'], 6); }
      const hal = d.getNumberOfPages();
      for (let i = 1; i <= hal; i++) { d.setPage(i); garis(d, K, 284, 194, 284, GARIS, .2); teks(d, 'SunaRi Beach Resort Selayar · WhatsApp +62 821-8903-3044', K, 289, 7.5); teks(d, `Halaman ${i} dari ${hal}`, 194, 289, 7.5, { align: 'right' }); }
      return d.output('blob');
    }
  };
})();
