"""Carousel "Packing List ke Selayar" (8 slide, 1080x1350), gaya carousel SunaRi (seperti "Senja Hari Ini").
Checklist yang ingin disimpan (ATURAN_CAROUSEL.md poin 5). Foto: hanya yang belum pernah dipakai
(bahuluang/13, bahuluang/06, malam/13, senja/02, family-superior/08, superior/08, vip-superior/10). Fakta "sudah tersedia" dari ota/DESKRIPSI_OTA_GOOGLE.md & services/build_docs_id.py.
Run: python3 social/build_packing_list.py && node social/render_packing_list.js -> social/packing-list/"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
G = "../assets/photos/graded/"

src = (H / "grade_senja_cerita.py").read_text().split("# kekuatan per foto")[0].replace("im.thumbnail((1800, 1800))", "im.thumbnail((2600, 2600))")
ns = {"__file__": str(H / "grade_senja_cerita.py")}; exec(src, ns)
for f, s in {"bahuluang/13-berdiri-di-air-dangkal.jpg": .45, "bahuluang/06-gua-lipang-stalaktit.jpg": .35, "senja/02-pantai-kayak-di-pasir.jpg": .4,
             "family-superior-bungalow/08-lantai-atas-meja.jpg": .5, "superior-bungalow/08-wastafel-semi-outdoor.jpg": .5,
             "vip-superior-bungalow/10-teras-depan-pintu-kaca.jpg": .5}.items(): ns["grade"](f, s)   # senja/02: cap tanggal di bawah dipotong lewat crop
msrc = (H / "grade_malam.py").read_text().split("JOBS")[0].replace("im.thumbnail((1800, 1800))", "im.thumbnail((2600, 2600))")
mns = {"__file__": str(H / "grade_malam.py")}; exec(msrc, mns); mns["grade"]("13-teras-kayu-pintu-kaca.jpg", .9)

LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"
WA = "0821-8903-3044"; TAG = "#sunarisunsetmoment"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = (H / "build_senja_cerita.py").read_text().split('CSS = """')[1].split('"""')[0] + """
.ph.sm{height:450px}
.ck{position:absolute;left:64px;right:64px}
.ck div{display:flex;align-items:center;gap:22px;padding:17px 0;border-bottom:1.5px solid rgba(138,95,72,.25);font-size:30px;color:#4A3426}
.ck div:first-child{border-top:1.5px solid rgba(138,95,72,.25)}
.ck i{flex:none;width:34px;height:34px;border-radius:9px;border:2.5px solid #C0592C;position:relative}
.ck i:after{content:"";position:absolute;left:9px;top:3px;width:9px;height:17px;border:solid #C0592C;border-width:0 3.5px 3.5px 0;transform:rotate(45deg)}
.ck.no i{border-color:#7BA7B6;background:#7BA7B6}
.ck.no i:after{border-color:#fff}
.ck small{display:block;font-size:22px;color:#8A6A55;margin-top:3px}
.ck.l div{font-size:36px;padding:26px 0;gap:26px}.ck.l small{font-size:25px;margin-top:5px}.ck.l i{width:40px;height:40px}.ck.l i:after{left:11px;top:4px;width:11px;height:20px}
.ck.s div{padding:13px 0;font-size:29px}.ck.s small{font-size:21px}
.ck.m div{font-size:33px;padding:20px 0}.ck.m small{font-size:23px}
.big{position:absolute;left:64px;right:64px;font-family:'Playfair Display',serif;font-size:84px;line-height:1.08;color:#45301F}
.big em{font-style:italic;color:#A0603E}
.note{position:absolute;left:64px;right:64px;font-size:25px;line-height:1.5;color:#7A5039}
"""
N = 8
def foot(k): return f'<div class="bt"><span>SunaRi · Selayar</span><span class="h">{TAG}</span><span>{k:02d} / {N:02d}</span></div>'
def items(lst, top, cls=""):
    rows = "".join(f'<div><i></i><span>{a}{f"<small>{b}</small>" if b else ""}</span></div>' for a, b in lst)
    return f'<div class="ck {cls}" style="top:{top}px">{rows}</div>'
def photo_slide(k, img, pos, kick, title, lst, cls="", note=""):
    return f'''<div class="t" id="pl-{k:02d}"><div class="ph sm"><img src="{G}{img}" style="object-position:{pos}" alt=""><img class="lg" src="{LOGO_D}" alt=""></div>
  <div class="kick" style="top:548px">{kick}</div><div class="ttl emb" style="top:586px;font-size:66px">{title}</div>
  {items(lst, 690, cls)}{f'<div class="note" style="bottom:150px">{note}</div>' if note else ''}{foot(k)}</div>'''
def text_slide(k, kick, title, lst, top=430, cls="", note=""):
    return f'''<div class="t" id="pl-{k:02d}"><img src="{LOGO}" style="position:absolute;left:64px;top:70px;width:230px" alt="">
  <div class="kick" style="top:250px">{kick}</div><div class="big emb" style="top:295px">{title}</div>
  {items(lst, top, cls)}{f'<div class="note" style="bottom:150px">{note}</div>' if note else ''}{foot(k)}</div>'''

T = [f'''<div class="t fc" id="pl-01"><img class="bgf" src="{G}senja__13-berdiri-di-air-dangkal.jpg" style="object-position:50% 50%" alt="">
  <div class="vt"></div><div class="vb"></div>
  <div class="fk">Packing list · Simpan dulu</div>
  <div class="fh">Mau ke Selayar?<br>Jangan sampai <em>lupa.</em></div>
  <div class="tm"><b>18</b><span>BARANG · 4 KATEGORI</span></div>
  <div class="fg">Geser &amp; centang satu per satu &nbsp;→</div><img class="fl" src="{LOGO_D}" alt=""></div>''',
     photo_slide(2, "senja__02-pantai-kayak-di-pasir.jpg", "50% 50%", "01 · Pantai &amp; senja", 'Untuk hari-hari <em>di pantai</em>',
                [("Sunblock", "matahari Selayar terik, pakai ulang setelah berenang"), ("Topi &amp; kacamata hitam", ""),
                 ("Pakaian renang", "laut di depan resort tenang untuk berenang"), ("Sandal", "pasir dan jalan setapak taman"),
                 ("Power bank", "senja jam 18.00, jangan sampai baterai habis")]),
     photo_slide(3, "senja__06-gua-lipang-stalaktit.jpg", "50% 50%", "02 · Tur pulau", 'Untuk hari di <em>laut</em>',
                 [("Baju ganti &amp; handuk kecil", ""), ("Kantong kedap air (dry bag)", "untuk HP &amp; dompet di kapal"),
                  ("Obat anti mabuk laut", "diminum sebelum naik kapal"), ("Sandal air / sepatu karang", "")]),
     photo_slide(4, "malam__13-teras-kayu-pintu-kaca.jpg", "50% 55%", "03 · Malam di resort", 'Untuk malam yang <em>tenang</em>',
                 [("Lotion anti nyamuk", "taman tropis, apalagi setelah senja"), ("Baju lengan panjang tipis", "angin laut malam"),
                  ("Buku atau kartu permainan", "teras kayu, lampu temaram, tanpa terburu-buru")]),
     photo_slide(5, "senja__08-lantai-atas-meja.jpg", "50% 60%", "04 · Dokumen &amp; kesehatan", 'Yang kecil tapi <em>penting</em>',
                [("KTP / identitas", "diperlukan saat check-in &amp; naik kapal feri"), ("Tiket disimpan offline", "sinyal di perjalanan bisa naik-turun"),
                 ("Uang tunai secukupnya", "untuk warung &amp; belanja kecil di jalan"), ("Obat pribadi", ""),
                 ("Plester &amp; minyak kayu putih", ""), ("Simpan nomor WA SunaRi", WA)], cls="s"),
     photo_slide(6, "senja__08-wastafel-semi-outdoor.jpg", "50% 60%", "05 · Tidak perlu dibawa", 'Sudah kami <em>siapkan</em>',
                [("Handuk &amp; perlengkapan mandi", "tersedia di setiap kamar"), ("Kopi, teh &amp; pemanas air", "set di setiap kamar"),
                 ("Alat snorkeling &amp; pelampung", "sudah termasuk di tur pulau SunaRi"), ("Lunchbox &amp; air mineral", "sudah termasuk di tur pulau SunaRi"),
                 ("Sarapan", "sudah termasuk di semua kamar")], cls="no"),
     photo_slide(7, "senja__10-teras-depan-pintu-kaca.jpg", "50% 55%", "Tips terakhir", 'Satu lagi, <em>datang lebih awal</em>',
                [("Senja Desember sekitar 18.00 WITA", "datang ke tepi pantai 30 menit sebelumnya"), ("Check-in 14.00, check-out 12.00", "pagi terakhir tetap bisa santai"),
                 ("Tanya jemputan sebelum berangkat", "dari bandara atau pelabuhan, via WhatsApp")],
                note="Sisanya cukup bawa satu hal: waktu luang untuk menikmati senja. 🌅")]
TIPS = ["Simpan packing list ini", "Tag teman yang selalu lupa bawa sesuatu", "Tanya kamar, jemputan &amp; tur lewat WhatsApp"]
T.append(f'''<div class="t" id="pl-{N:02d}"><div style="position:absolute;inset:36px;border:1.5px solid rgba(138,95,72,.4)"></div>
  <img src="{LOGO}" style="position:absolute;left:50%;transform:translateX(-50%);top:120px;width:360px" alt="">
  <div style="position:absolute;left:100px;right:100px;top:440px;text-align:center;color:#45301F">
    <div style="font-weight:700;font-size:21px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Koper sudah siap?</div>
    <div class="emb" style="font-family:'Playfair Display',serif;font-size:80px;line-height:1.1;margin-top:14px">Selayar <em style="color:#A0603E">menunggumu</em></div>
    <div style="margin-top:40px;border-top:1.5px solid rgba(138,95,72,.3)">{"".join(f'<div style="padding:20px 0;border-bottom:1.5px solid rgba(138,95,72,.3);font-size:28px">{x}</div>' for x in TIPS)}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:150px;text-align:center">
    <div style="font-weight:700;font-size:20px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Info &amp; reservasi</div>
    <div style="font-family:'Playfair Display',serif;font-size:58px;color:#45301F;margin-top:8px"><i style="color:#A0603E">WhatsApp</i> {WA}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:96px;text-align:center;font-weight:600;font-size:19px;letter-spacing:.38em;text-transform:uppercase;color:#7A5039">Pantai Sunari · Selayar</div>
  <div style="position:absolute;left:0;right:0;bottom:62px;text-align:center;font-weight:700;font-size:17px;letter-spacing:.2em;color:#C0592C">{TAG}</div></div>''')
(H / "packing_list.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
