"""Versi Story Instagram (1080x1920) dari carousel "Packing List ke Selayar": 8 frame, isi lengkap sama dengan feed, foto sama dengan feed,
gaya story SunaRi; zona aman atas/bawah ±250 px. Checklist di area krem agar mudah dibaca & di-screenshot.
Run: python3 social/build_packing_list.py && python3 social/build_packing_list_story.py && node social/render_packing_list_story.js
-> social/packing-list-story/"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
G = "../assets/photos/graded/"
LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"
WA = "0821-8903-3044"; TAG = "#sunarisunsetmoment"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = (H / "build_senja_cerita_story.py").read_text().split('CSS = """')[1].split('"""')[0] + """
.cr{background:#FBF4EC}
.top{position:absolute;left:0;right:0;top:0;height:900px;overflow:hidden}
.top img{width:100%;height:100%;object-fit:cover}
.top .sh{position:absolute;left:0;right:0;top:0;height:420px;background:linear-gradient(180deg,rgba(20,12,6,.5),rgba(20,12,6,0))}
.k2{position:absolute;left:76px;top:950px;font-weight:700;font-size:24px;letter-spacing:.34em;text-transform:uppercase;color:#C0592C}
.t2{position:absolute;left:76px;right:76px;top:992px;font-family:'Playfair Display',serif;font-size:76px;line-height:1.08;color:#45301F;text-shadow:0 1.5px 0 #fff}
.t2 em{font-style:italic;color:#A0603E}
.ck{position:absolute;left:76px;right:76px;top:1110px}
.ck div{display:flex;align-items:center;gap:24px;padding:17px 0;border-bottom:1.5px solid rgba(138,95,72,.25);font-size:34px;color:#4A3426}
.ck div:first-child{border-top:1.5px solid rgba(138,95,72,.25)}
.ck i{flex:none;width:40px;height:40px;border-radius:10px;border:3px solid #C0592C;position:relative}
.ck i:after{content:"";position:absolute;left:11px;top:4px;width:10px;height:19px;border:solid #C0592C;border-width:0 4px 4px 0;transform:rotate(45deg)}
.ck.nb i{border-color:#7BA7B6;background:#7BA7B6}.ck.nb i:after{border-color:#fff}
.ck small{display:block;font-size:24px;color:#8A6A55;margin-top:3px}
.ck.cp div{padding:12px 0;font-size:31px}.ck.cp small{font-size:22px}
.nt{position:absolute;left:76px;right:76px;top:1560px;font-size:28px;line-height:1.5;color:#7A5039}
"""
N = 8
def frame(k, img, pos, kick, title, lst, cls="", note=""):
    rows = "".join(f'<div><i></i><span>{a}{f"<small>{b}</small>" if b else ""}</span></div>' for a, b in lst)
    return f'''<div class="s cr" id="pls-{k:02d}"><div class="top"><img src="{G}{img}" style="object-position:{pos}" alt=""><div class="sh"></div></div>
  <img class="lg" src="{LOGO_D}" alt=""><div class="no">{k:02d} / {N:02d}</div>
  <div class="k2">{kick}</div><div class="t2">{title}</div><div class="ck {cls}">{rows}</div>{f'<div class="nt">{note}</div>' if note else ''}</div>'''

T = [f'''<div class="s" id="pls-01"><img class="bg" src="{G}senja__13-berdiri-di-air-dangkal.jpg" style="object-position:50% 50%" alt="">
  <div class="vt" style="height:1000px;background:linear-gradient(180deg,rgba(20,12,6,.6),rgba(20,12,6,.3) 55%,rgba(20,12,6,0))"></div><div class="vb"></div><img class="lg" src="{LOGO_D}" alt="">
  <div class="tx" style="top:420px;bottom:auto;right:440px"><div class="kick" style="color:#FBF4EC;line-height:1.5">Packing list ·<br>Simpan dulu</div>
    <div class="ttl" style="font-size:96px">Mau ke Selayar? Jangan sampai <em>lupa.</em></div></div>
  <div class="tx" style="right:440px"><div style="font-family:'Playfair Display',serif;font-size:170px;line-height:1">18</div>
    <div style="font-weight:700;font-size:28px;letter-spacing:.3em;margin-top:8px;line-height:1.5">BARANG ·<br>4 KATEGORI</div>
    <div class="kick" style="color:#FBF4EC;margin-top:26px">Ketuk &amp; screenshot →</div></div></div>''',
     frame(2, "senja__02-pantai-kayak-di-pasir.jpg", "50% 42%", "01 · Pantai &amp; senja", 'Untuk hari-hari <em>di pantai</em>',
           [("Sunblock", "pakai ulang setelah berenang"), ("Topi &amp; kacamata hitam", ""), ("Pakaian renang", ""),
            ("Sandal", ""), ("Power bank", "senja jam 18.00, jangan sampai baterai habis")]),
     frame(3, "senja__06-gua-lipang-stalaktit.jpg", "50% 50%", "02 · Tur pulau", 'Untuk hari di <em>laut</em>',
           [("Baju ganti &amp; handuk kecil", ""), ("Kantong kedap air (dry bag)", "untuk HP &amp; dompet di kapal"),
            ("Obat anti mabuk laut", "diminum sebelum naik kapal"), ("Sandal air / sepatu karang", "")]),
     frame(4, "malam__13-teras-kayu-pintu-kaca.jpg", "50% 55%", "03 · Malam di resort", 'Untuk malam yang <em>tenang</em>',
           [("Lotion anti nyamuk", "taman tropis, apalagi setelah senja"), ("Baju lengan panjang tipis", "angin laut malam"),
            ("Buku atau kartu permainan", "teras kayu, lampu temaram, tanpa terburu-buru")]),
     frame(5, "senja__08-lantai-atas-meja.jpg", "50% 60%", "04 · Dokumen &amp; kesehatan", 'Yang kecil tapi <em>penting</em>',
           [("KTP / identitas", "saat check-in &amp; naik kapal feri"), ("Tiket disimpan offline", "sinyal di jalan bisa naik-turun"),
            ("Uang tunai secukupnya", "untuk warung &amp; belanja kecil"), ("Obat pribadi", ""),
            ("Plester &amp; minyak kayu putih", ""), ("Simpan nomor WA SunaRi", WA)], cls="cp"),
     frame(6, "senja__08-wastafel-semi-outdoor.jpg", "50% 55%", "05 · Tidak perlu dibawa", 'Sudah kami <em>siapkan</em>',
           [("Handuk &amp; perlengkapan mandi", "tersedia di setiap kamar"), ("Kopi, teh &amp; pemanas air", "set di setiap kamar"),
            ("Alat snorkeling &amp; pelampung", "termasuk di tur pulau SunaRi"), ("Lunchbox &amp; air mineral", "termasuk di tur pulau SunaRi"),
            ("Sarapan", "termasuk di semua kamar")], cls="nb"),
     frame(7, "senja__10-teras-depan-pintu-kaca.jpg", "50% 55%", "Tips terakhir", 'Satu lagi, <em>datang lebih awal</em>',
           [("Senja Desember sekitar 18.00 WITA", "datang ke tepi pantai 30 menit sebelumnya"), ("Check-in 14.00, check-out 12.00", "pagi terakhir tetap bisa santai"),
            ("Tanya jemputan sebelum berangkat", "dari bandara atau pelabuhan, via WhatsApp")],
           note="Sisanya cukup bawa satu hal: waktu luang untuk menikmati senja. 🌅")]
TIPS = ["Screenshot &amp; simpan daftar ini", "Tag teman yang selalu lupa bawa sesuatu", "Tanya kamar, jemputan &amp; tur lewat WhatsApp"]
T.append(f'''<div class="s" id="pls-{N:02d}" style="background:#FBF4EC"><div style="position:absolute;left:40px;right:40px;top:200px;bottom:200px;border:1.5px solid rgba(138,95,72,.4)"></div>
  <img src="{LOGO}" style="position:absolute;left:50%;transform:translateX(-50%);top:290px;width:400px" alt="">
  <div style="position:absolute;left:100px;right:100px;top:620px;text-align:center;color:#45301F">
    <div style="font-weight:700;font-size:24px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Koper sudah siap?</div>
    <div style="font-family:'Playfair Display',serif;font-size:96px;line-height:1.1;margin-top:16px;text-shadow:0 1.5px 0 #fff">Selayar <em style="color:#A0603E">menunggumu</em></div>
    <div style="margin-top:44px;border-top:1.5px solid rgba(138,95,72,.3)">{"".join(f'<div style="padding:24px 0;border-bottom:1.5px solid rgba(138,95,72,.3);font-size:32px">{x}</div>' for x in TIPS)}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:330px;text-align:center">
    <div style="font-weight:700;font-size:22px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Info &amp; reservasi</div>
    <div style="font-family:'Playfair Display',serif;font-size:66px;color:#45301F;margin-top:10px"><i style="color:#A0603E">WhatsApp</i> {WA}</div>
    <div style="font-weight:700;font-size:20px;letter-spacing:.2em;color:#C0592C;margin-top:20px">{TAG}</div></div></div>''')
(H / "packing_list_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
