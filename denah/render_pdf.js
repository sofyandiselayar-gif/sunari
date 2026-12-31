// node denah/render_pdf.js denah/tamu/<grup> "Nama Grup"  ->  PDF A4 satu halaman: lembar, denah berwarna, denah hitam putih
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const f = path.resolve(process.argv[2]), nama = process.argv[3].replace(/\s+/g, '_'); const b = await chromium.launch(); const p = await b.newPage();
  for (const [src, akhir, latar] of [['_lembar', 'Lembar_A4', ''], ['_lengkap', 'Denah_Berwarna', '#FBF4EC'], ['_lengkap_hitam_putih', 'Denah_Hitam_Putih', '#fff']]) {
    await p.goto('file://' + f + src + '.html');
    if (latar) await p.addStyleTag({ content: `@page{size:A4;margin:0}html,body{width:210mm;height:297mm;background:${latar};overflow:hidden}body>svg{height:289mm;width:auto;margin:4mm auto}` });
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(path.dirname(f), `Pembagian_Kamar_${nama}_${akhir}.pdf`), preferCSSPageSize: true, printBackground: true });
  }
  await b.close();
})();
