"""Gambar katalog WhatsApp Business: Paket Dinner Menu Komplit (1080x1080, 10 gambar = batas WhatsApp per item).
Gaya sama dengan katalog kamar (social/*-wa/): kartu krem, label foto, kartu info. Gambar TANPA harga (harga diisi di kolom Harga).
Foto: potongan resolusi tinggi dari foto asli + grading hangat, di social/paket-dinner-wa/src/.
Run: python3 social/build_paket_dinner_wa.py && node social/render_paket_dinner_wa.js && python3 social/export_paket_dinner_wa.py
"""
import pathlib
H = pathlib.Path(__file__).parent
LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"; P = "paket-dinner-wa/src/"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">'

# ---------------- CONTENT ----------------
MENU = ["Ikan bakar", "Udang krispi", "Sate ayam", "Cah kangkung", "Tahu &amp; tempe", "Nasi putih", "Air mineral", "Buah segar"]
TERMASUK = ["Ruang makan indoor yang nyaman", "Sudah termasuk pajak 10%", "Tiket masuk area gratis",
            "Parkir gratis", "Pelayanan hingga pukul 21.00 WITA"]
WA = "+62 821-8903-3044"
# foto, posisi, label
FOTO = [("ruang.jpg", "50% 50%", "Ruang makan indoor"), ("ikan-bakar.jpg", "50% 50%", "Ikan bakar"),
        ("udang.jpg", "50% 50%", "Udang krispi"), ("sate.jpg", "50% 50%", "Sate ayam"),
        ("kangkung.jpg", "50% 50%", "Cah kangkung"), ("tahu.jpg", "50% 50%", "Tahu &amp; tempe")]
# -----------------------------------------

CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1080px;margin:30px auto;background:#FBF4EC;color:#45301F}
.t img.bg{width:100%;height:100%;object-fit:cover;display:block}
.lg{position:absolute;left:40px;top:36px;width:230px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}
.lb{position:absolute;left:40px;bottom:40px;background:rgba(251,244,236,.94);border-radius:16px;padding:16px 26px;font-weight:700;font-size:24px;letter-spacing:.18em;text-transform:uppercase;color:#45301F;box-shadow:0 6px 20px rgba(0,0,0,.18)}
.emb{text-shadow:0 1.5px 0 rgba(255,255,255,.85),0 2px 4px rgba(90,62,49,.22)}
.kick{font-weight:700;font-size:21px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039}
.ttl{font-family:'Playfair Display',serif;font-weight:400;color:#45301F}
.ttl em{color:#A0603E}
.frame{position:absolute;inset:32px;border:1.5px solid rgba(138,95,72,.4)}
.clg{position:absolute;left:50%;transform:translateX(-50%);top:78px;width:270px}
.foot{position:absolute;left:0;right:0;bottom:62px;text-align:center;font-weight:700;font-size:19px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039}
.dot{display:inline-block;flex:none;width:10px;height:10px;border-radius:50%;background:linear-gradient(90deg,#FDB15D,#FF8A5C)}
.fx{display:grid;grid-template-columns:1fr 1fr;column-gap:44px;border-top:1.5px solid rgba(138,95,72,.3)}
.fx div{display:flex;align-items:center;gap:16px;padding:19px 0;border-bottom:1.5px solid rgba(138,95,72,.3);font-size:29px;color:#45301F}
.ls div{display:flex;align-items:center;gap:18px;padding:16px 0;border-bottom:1.5px solid rgba(138,95,72,.3);font-size:28px}
.ls{border-top:1.5px solid rgba(138,95,72,.3)}
.soft{font-family:'Playfair Display',serif;font-style:italic;font-size:34px;color:#A0603E}
.box{display:flex;margin-top:30px;border:1.5px solid rgba(138,95,72,.4)}
.box div{flex:1;padding:18px 0;text-align:center;font-size:28px}
.box div+div{border-left:1.5px solid rgba(138,95,72,.4)}
.box small{display:block;font-weight:700;font-size:17px;letter-spacing:.3em;text-transform:uppercase;color:#7A5039;margin-bottom:6px}
.st{display:flex;align-items:center;gap:30px;text-align:left;padding:20px 0;border-bottom:1.5px solid rgba(138,95,72,.3)}
.st b{flex:none;width:66px;height:66px;border-radius:50%;border:1.5px solid #A0603E;display:flex;align-items:center;justify-content:center;font-family:'Playfair Display',serif;font-weight:400;font-size:34px;color:#A0603E}
.st span{font-size:28px;line-height:1.35}
"""

T = []
# 01 sampul
T.append(f'''<div class="t" id="wa-dinner-01">
  <div style="position:absolute;left:0;right:0;top:0;height:760px;overflow:hidden"><img class="bg" src="{P}cover.jpg" style="object-position:50% 55%" alt=""></div>
  <img class="lg" src="{LOGO_D}" alt="">
  <div style="position:absolute;left:60px;right:60px;top:800px">
    <div class="kick">SunaRi Beach Resort · Selayar</div>
    <div class="ttl emb" style="font-size:84px;line-height:1.1;margin-top:10px">Paket Dinner <em>Komplit</em></div>
    <div style="font-size:28px;color:#4A3426;margin-top:12px">Prasmanan indoor · 8 menu · Untuk 20 orang ke atas</div></div></div>''')
# 02-07 foto
for k, (img, pos, lb) in enumerate(FOTO, 2):
    T.append(f'''<div class="t" id="wa-dinner-{k:02d}"><img class="bg" src="{P}{img}" style="object-position:{pos}" alt=""><img class="lg" src="{LOGO_D}" alt=""><div class="lb">{lb}</div></div>''')
# 08 menu
T.append(f'''<div class="t" id="wa-dinner-08"><div class="frame"></div><img class="clg" src="{LOGO}" alt="">
  <div style="position:absolute;left:90px;right:90px;top:300px;text-align:center">
    <div class="kick">Isi paket</div>
    <div class="ttl emb" style="font-size:72px;margin:8px 0 34px">Menu <em>Komplit</em></div>
    <div class="fx" style="text-align:left">{"".join(f'<div><i class="dot"></i>{x}</div>' for x in MENU)}</div>
    <div class="soft" style="margin-top:36px">Hangat dari dapur, langsung ke meja.</div></div>
  <div class="foot">Prasmanan · Pantai Sunari · Selayar</div></div>''')
# 09 sudah termasuk
T.append(f'''<div class="t" id="wa-dinner-09"><div class="frame"></div>
  <div style="position:absolute;left:96px;right:96px;top:104px;text-align:center">
    <div class="kick">Sudah termasuk</div>
    <div class="ttl emb" style="font-size:72px;margin:8px 0 6px">Kamu cukup <em>datang</em></div>
    <div style="font-size:27px;color:#4A3426;margin-bottom:30px">Pas untuk acara kantor, arisan, gathering &amp; keluarga</div>
    <div class="ls" style="text-align:left">{"".join(f'<div><i class="dot"></i>{x}</div>' for x in TERMASUK)}</div>
    <div class="box"><div><small>Minimal</small>20 orang</div><div><small>Pemesanan</small>Paling lambat H-1</div></div></div>
  <div class="foot">SunaRi Beach Resort · Selayar</div></div>''')
# 10 cara pesan
ST = ["Ketuk <b style='all:unset;font-weight:700'>Kirim pesan</b> di katalog ini",
      "Tulis tanggal acara, jumlah orang &amp; jam kedatangan", "Kami konfirmasi dan siapkan semuanya untukmu"]
T.append(f'''<div class="t" id="wa-dinner-10"><div class="frame"></div><img class="clg" src="{LOGO}" style="top:70px;width:250px" alt="">
  <div style="position:absolute;left:96px;right:96px;top:262px;text-align:center">
    <div class="kick">Cara reservasi</div>
    <div class="ttl emb" style="font-size:68px;margin:8px 0 22px">Pesan dalam <em>3 langkah</em></div>
    <div style="border-top:1.5px solid rgba(138,95,72,.3)">{"".join(f'<div class="st"><b>{i}</b><span>{s}</span></div>' for i, s in enumerate(ST, 1))}</div>
    <div class="soft" style="margin-top:34px">Ceritakan rencana acaramu, kami bantu siapkan.</div>
    <div class="ttl" style="font-size:44px;margin-top:12px">{WA}</div></div>
  <div class="foot">WhatsApp · Pantai Sunari · Selayar</div></div>''')

(H / "paket_dinner_wa.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>', encoding="utf-8")
print(len(T))
