"""Kartu QRIS SunaRi (A5). Butuh: pip install segno
Jalankan: python3 qris/build_qris.py && node qris/render.js
PAYLOAD dibaca dari stiker QRIS asli BRI (NMID ID1020048861055). Jangan diubah satu karakter pun."""
import binascii, pathlib, segno
HERE = pathlib.Path(__file__).parent
PAYLOAD = ("00020101021126580013ID.CO.BRI.WWW01189360000200102366530208102366530303UMI"
           "51440014ID.CO.QRIS.WWW0215ID10200488610550303UMI5204703253033605802ID"
           "5913SUNARI RESORT6009BULUKUMBA61059251162070703A0163041877")
assert "%04X" % binascii.crc_hqx(PAYLOAD[:-4].encode(), 0xFFFF) == PAYLOAD[-4:], "CRC QRIS salah"
QR = segno.make(PAYLOAD, error="q", micro=False, boost_error=False).svg_inline(border=4, dark="#2B1B14", light="#fff", omitsize=True)
F = "../konten-system/brand/fonts/"
face = lambda fam, f, w, s="normal": f"@font-face{{font-family:'{fam}';src:url('{F}{f}-latin-{w}-{s}.woff2');font-weight:{w};font-style:{s}}}"
FONTS = "".join([face("Playfair Display", "playfair-display", 400), face("Playfair Display", "playfair-display", 400, "italic"),
                 *[face("Montserrat", "montserrat", w) for w in (400, 500, 600, 700)]])
HTML = f"""<!doctype html><html lang="id"><meta charset="utf-8"><title>QRIS SunaRi</title><style>{FONTS}
@page{{size:148mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{width:148mm;height:210mm;background:#FBF4EC;color:#5A3E31;font-family:Montserrat;text-align:center;position:relative;overflow:hidden;-webkit-print-color-adjust:exact}}
.photo{{position:absolute;left:7mm;right:7mm;top:7mm;height:78mm;border-radius:67mm 67mm 0 0;background:url(../assets/photos/senja/57-matahari-cakrawala-emas-1753.jpg) 50% 67.5%/cover}}
.logo{{position:absolute;top:25.5mm;left:50%;width:50mm;transform:translateX(-50%)}}
.card{{position:absolute;top:55mm;left:50%;transform:translateX(-50%);width:92mm;padding:5mm 5mm 4.5mm;background:#fff;border:.3mm solid #E6C89B;border-radius:4mm}}
.card svg{{display:block;width:76mm;height:76mm;margin:0 auto}}
.q{{font-weight:700;font-size:15pt;letter-spacing:.16em;margin-right:-.16em;color:#5A3E31;line-height:1}}
.name{{font-weight:700;font-size:12.5pt;letter-spacing:.06em;color:#2B1B14}}
.id{{font-size:8.5pt;font-weight:500;margin-top:1.2mm}}
h1{{position:absolute;top:167.5mm;left:0;right:0;font:400 21pt/1.1 'Playfair Display'}}h1 i{{color:#A67C64}}
ol{{position:absolute;top:180mm;left:11mm;right:11mm;padding:0;list-style:none;display:grid;grid-template-columns:repeat(3,1fr);font-size:8pt;line-height:1.4;font-weight:500}}
li{{padding:0 3mm}}li+li{{border-left:.25mm solid #E6C89B}}
.ft{{position:absolute;bottom:7.5mm;left:11mm;right:11mm;border-top:.25mm solid #E6C89B;padding-top:2.6mm;display:flex;justify-content:space-between;font-size:7pt;font-weight:500}}
</style><body><div class="photo"></div><img class="logo" src="../assets/logo-sunari-cream.png" alt="SunaRi Beach Resort Selayar">
<div class="card"><div class="q">QRIS</div>{QR}<div class="name">SUNARI RESORT</div><div class="id">NMID: ID1020048861055 &nbsp;·&nbsp; A01</div></div>
<h1>Pindai untuk <i>membayar</i></h1>
<ol><li>Buka aplikasi bank atau dompet digital</li><li>Pindai kode, pastikan namanya<br><b>SUNARI&nbsp;RESORT</b></li><li>Masukkan nominal, lalu tunjukkan bukti bayar</li></ol>
<div class="ft"><span>QRIS diterbitkan oleh Bank BRI</span><span>WhatsApp +62 821-8903-3044</span></div></body></html>"""
(HERE / "qris.html").write_text(HTML, encoding="utf-8")
