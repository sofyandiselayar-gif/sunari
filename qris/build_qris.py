"""Kartu QRIS SunaRi (A5). Butuh: pip install segno
Jalankan: python3 qris/build_qris.py && node qris/render.js
PAYLOAD dibaca dari stiker QRIS asli BRI (NMID ID1020048861055). Jangan diubah satu karakter pun."""
import binascii, pathlib, segno
HERE = pathlib.Path(__file__).parent
PAYLOAD = ("00020101021126580013ID.CO.BRI.WWW01189360000200102366530208102366530303UMI"
           "51440014ID.CO.QRIS.WWW0215ID10200488610550303UMI5204703253033605802ID"
           "5913SUNARI RESORT6009BULUKUMBA61059251162070703A0163041877")
assert "%04X" % binascii.crc_hqx(PAYLOAD[:-4].encode(), 0xFFFF) == PAYLOAD[-4:], "CRC QRIS salah"
QR = segno.make(PAYLOAD, error="q", micro=False, boost_error=False).svg_inline(border=4, dark="#2B1B14", light=None, omitsize=True)
F = "../konten-system/brand/fonts/"
face = lambda fam, f, w, s="normal": f"@font-face{{font-family:'{fam}';src:url('{F}{f}-latin-{w}-{s}.woff2');font-weight:{w};font-style:{s}}}"
FONTS = "".join([face("Playfair Display", "playfair-display", 400), face("Playfair Display", "playfair-display", 400, "italic"),
                 *[face("Montserrat", "montserrat", w) for w in (400, 500, 600, 700)]])
HTML = f"""<!doctype html><html lang="id"><meta charset="utf-8"><title>QRIS SunaRi</title><style>{FONTS}
@page{{size:148mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{width:148mm;height:210mm;background:#3A2415;color:#FBF4EC;font-family:Montserrat;text-align:center;position:relative;overflow:hidden;-webkit-print-color-adjust:exact}}
.photo{{position:absolute;inset:0;background:url(../assets/photos/senja/16-perahu-nelayan.jpg) 0% 100%/auto 260.5mm}}
.logo{{position:absolute;top:9mm;left:50%;width:68mm;transform:translateX(-50%);filter:drop-shadow(0 0 1mm #3A1C0C) drop-shadow(0 0 2.5mm #3A1C0C)}}
.card{{position:absolute;top:86mm;left:50%;transform:translateX(-50%);width:77mm;padding:3.8mm 0 3.2mm;background:#FBF4EC;border-radius:4mm;color:#5A3E31}}
.card svg{{display:block;width:69mm;height:69mm;margin:0 auto}}
.q{{font-weight:700;font-size:15pt;letter-spacing:.16em;margin-right:-.16em;color:#5A3E31;line-height:1}}
.name{{font-weight:700;font-size:12.5pt;letter-spacing:.06em;color:#2B1B14}}
.id{{font-size:8.5pt;font-weight:500;margin-top:1.2mm}}
h1{{position:absolute;top:49mm;left:0;right:0;font:400 23pt/1.1 'Playfair Display';text-shadow:0 0 2.5mm rgba(90,40,5,.55)}}
ol{{position:absolute;top:181.5mm;left:11mm;right:11mm;padding:0;list-style:none;display:grid;grid-template-columns:repeat(3,1fr);font-size:8pt;line-height:1.4;font-weight:700;text-shadow:0 0 .5mm #2B1B14,0 0 1.5mm #2B1B14,0 0 3mm #2B1B14}}
li{{padding:0 3mm}}li+li{{border-left:.25mm solid #E6C89B}}
.ft{{position:absolute;bottom:5.5mm;left:11mm;right:11mm;border-top:.25mm solid #E6C89B;padding-top:2mm;display:flex;justify-content:space-between;font-size:7pt;font-weight:700;text-shadow:0 0 .5mm #2B1B14,0 0 1.5mm #2B1B14,0 0 3mm #2B1B14}}
</style><body><div class="photo"></div><img class="logo" src="../assets/logo-sunari-color-dark.png" alt="SunaRi Beach Resort Selayar">
<div class="card"><div class="q">QRIS</div>{QR}<div class="name">SUNARI RESORT</div><div class="id">NMID: ID1020048861055 &nbsp;·&nbsp; A01</div></div>
<h1>Pindai untuk <i>membayar</i></h1>
<ol><li>Buka aplikasi bank atau dompet digital</li><li>Pindai kode, pastikan namanya<br><b>SUNARI&nbsp;RESORT</b></li><li>Masukkan nominal, lalu tunjukkan bukti bayar</li></ol>
<div class="ft"><span>QRIS diterbitkan oleh Bank BRI</span><span>WhatsApp +62 821-8903-3044</span></div></body></html>"""
(HERE / "qris.html").write_text(HTML, encoding="utf-8")
