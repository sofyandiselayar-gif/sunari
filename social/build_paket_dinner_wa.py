"""Gambar katalog WhatsApp Business: Paket Dinner Menu Komplit (1080x1080, 9 gambar; batas WhatsApp 10 per item).
Gaya elegan makan malam: foto makanan penuh (full-bleed) tanpa logo/label yang menutupi, caption tipis ala editorial,
kartu teks gelap-hangat dengan aksen keemasan (senada poster Paket Dinner). Gambar TANPA harga (harga di kolom Harga).
Foto: potongan rapat dari foto asli resolusi penuh + grading hangat, di social/paket-dinner-wa/src/.
Run: python3 social/build_paket_dinner_wa.py && node social/render_paket_dinner_wa.js && python3 social/export_paket_dinner_wa.py
"""
import pathlib
H = pathlib.Path(__file__).parent
LOGO_D = "../assets/logo-sunari-color-dark.png"; P = "paket-dinner-wa/src/"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">'

# ---------------- CONTENT ----------------
MENU = ["Ikan bakar", "Udang krispi", "Sate ayam", "Cah kangkung", "Tahu &amp; tempe", "Nasi putih", "Air mineral", "Buah segar"]
TERMASUK = ["Ruang makan indoor yang nyaman", "Sudah termasuk pajak 10%", "Tiket masuk area &amp; parkir gratis",
            "Pelayanan hingga pukul 21.00 WITA"]
WA = "+62 821-8903-3044"
# foto, posisi, judul (kata kedua miring), keterangan kecil
FOTO = [("prasmanan.jpg", "50% 50%", "Disajikan", "prasmanan", "Ditata rapi, siap dinikmati bersama"),
        ("ikan-bakar.jpg", "50% 50%", "Ikan", "bakar", "Dibakar hangat, langsung dari dapur"),
        ("udang.jpg", "50% 50%", "Udang", "krispi", "Renyah di luar, manis di dalam"),
        ("sate.jpg", "50% 50%", "Sate", "ayam", "Bumbu meresap, dibakar sampai harum"),
        ("kangkung.jpg", "50% 50%", "Cah", "kangkung", "Segar, ditumis sederhana"),
        ("tahu.jpg", "50% 50%", "Tahu &amp;", "tempe", "Bumbu kecap manis-pedas")]
# -----------------------------------------
N = 1 + len(FOTO) + 2

CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#777;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1080px;margin:30px auto;background:#17110D;color:#FBF4EC}
.t img.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.shade{position:absolute;inset:0;background:linear-gradient(0deg,rgba(18,12,8,.88) 0%,rgba(18,12,8,.55) 20%,rgba(18,12,8,0) 44%)}
.shade.cv{background:linear-gradient(0deg,rgba(18,12,8,.95) 0%,rgba(18,12,8,.82) 30%,rgba(18,12,8,.35) 50%,rgba(18,12,8,0) 64%),linear-gradient(180deg,rgba(18,12,8,.35) 0%,rgba(18,12,8,0) 18%)}
.inset{position:absolute;inset:30px;border:1px solid rgba(251,244,236,.38)}
.kick{font-weight:500;font-size:18px;letter-spacing:.42em;text-transform:uppercase;color:#E6C89B}
.pf{font-family:'Playfair Display',serif;font-weight:400}
.it{font-family:'Playfair Display',serif;font-style:italic;font-weight:400;color:#FDB15D}
.cap{position:absolute;left:72px;right:72px;bottom:70px}
.cap .ln{width:56px;height:1px;background:#E6C89B;margin-bottom:22px}
.cap .pf{font-size:64px;line-height:1.05;margin-top:12px}
.cap .note{font-size:24px;color:rgba(251,244,236,.82);margin-top:10px;letter-spacing:.02em}
.idx{position:absolute;right:72px;bottom:76px;font-size:17px;font-weight:500;letter-spacing:.3em;color:rgba(230,200,155,.85)}
.orn{display:flex;align-items:center;justify-content:center;gap:16px}
.orn i{display:block;width:80px;height:1px;background:linear-gradient(90deg,rgba(230,200,155,0),#E6C89B)}
.orn i.r{transform:scaleX(-1)}
.orn b{flex:none;width:8px;height:8px;transform:rotate(45deg);border:1px solid #E6C89B}
.gold{position:absolute;inset:30px;border:1px solid rgba(230,200,155,.4)}
.mn{display:grid;grid-template-columns:1fr 1fr;gap:0 70px;margin:40px auto 0;width:760px;text-align:left}
.mn div{display:flex;align-items:center;gap:20px;font-family:'Playfair Display',serif;font-size:38px;padding:15px 0;border-bottom:1px solid rgba(230,200,155,.2)}
.mn b,.ls b{flex:none;width:8px;height:8px;transform:rotate(45deg);background:#E6C89B}
.ls{width:780px;margin:30px auto 0;text-align:left}
.ls div{display:flex;align-items:center;gap:22px;font-size:28px;padding:15px 0;border-bottom:1px solid rgba(230,200,155,.2);color:rgba(251,244,236,.92)}
.box{display:flex;width:780px;margin:26px auto 0;border-top:1px solid rgba(230,200,155,.45);border-bottom:1px solid rgba(230,200,155,.45)}
.box div{flex:1;padding:18px 0;font-size:28px}
.box div+div{border-left:1px solid rgba(230,200,155,.45)}
.box small{display:block;font-size:16px;font-weight:500;letter-spacing:.36em;text-transform:uppercase;color:#E6C89B;margin-bottom:6px}
"""

T = []
# 01 sampul: foto penuh, logo & judul di bawah
T.append(f'''<div class="t" id="wa-dinner-01"><img class="bg" src="{P}cover.jpg" style="object-position:50% 40%" alt="">
  <div class="shade cv"></div><div class="inset"></div>
  <div style="position:absolute;left:0;right:0;bottom:84px;text-align:center">
    <img src="{LOGO_D}" style="width:280px;display:block;margin:0 auto 24px" alt="SunaRi">
    <div class="kick">Paket Dinner · Prasmanan</div>
    <div class="pf" style="font-size:96px;line-height:1.05;margin-top:14px">Menu <span class="it">Komplit</span></div>
    <div style="font-size:25px;color:rgba(251,244,236,.85);margin-top:14px;letter-spacing:.04em">8 hidangan · untuk 20 orang ke atas</div></div></div>''')
# 02-07 foto hidangan
for k, (img, pos, a, b, note) in enumerate(FOTO, 2):
    T.append(f'''<div class="t" id="wa-dinner-{k:02d}"><img class="bg" src="{P}{img}" style="object-position:{pos}" alt="">
  <div class="shade"></div><div class="inset"></div>
  <div class="cap"><div class="ln"></div><div class="kick">Menu Komplit</div>
    <div class="pf">{a} <span class="it">{b}</span></div><div class="note">{note}</div></div>
  <div class="idx">{k:02d} / {N:02d}</div></div>''')
k = len(FOTO) + 2
# menu
T.append(f'''<div class="t" id="wa-dinner-{k:02d}"><div class="gold"></div>
  <div style="position:absolute;left:0;right:0;top:120px;text-align:center">
    <div class="kick">Isi paket</div>
    <div class="pf" style="font-size:84px;line-height:1.1;margin:16px 0 26px">Menu <span class="it">Komplit</span></div>
    <div class="orn"><i></i><b></b><i class="r"></i></div>
    <div class="mn">{"".join(f"<div><b></b>{x}</div>" for x in MENU)}</div>
    <div class="it" style="font-size:36px;margin-top:46px">Hangat dari dapur, langsung ke meja.</div></div>
  <div class="idx" style="right:0;left:0;text-align:center;bottom:72px">{k:02d} / {N:02d}</div></div>''')
k += 1
# sudah termasuk + cara pesan
T.append(f'''<div class="t" id="wa-dinner-{k:02d}"><div class="gold"></div>
  <div style="position:absolute;left:0;right:0;top:96px;text-align:center">
    <div class="kick">Sudah termasuk</div>
    <div class="pf" style="font-size:72px;line-height:1.1;margin-top:14px">Kamu cukup <span class="it">datang</span></div>
    <div style="font-size:25px;color:rgba(251,244,236,.8);margin-top:12px">Pas untuk acara kantor, arisan, gathering &amp; keluarga</div>
    <div class="ls">{"".join(f"<div><b></b>{x}</div>" for x in TERMASUK)}</div>
    <div class="box"><div><small>Minimal</small>20 orang</div><div><small>Pemesanan</small>Paling lambat H-1</div></div>
    <div class="it" style="font-size:36px;margin-top:40px">Ceritakan rencana acaramu, kami bantu siapkan.</div>
    <div class="kick" style="margin-top:22px">Ketuk “Kirim pesan” · WhatsApp</div>
    <div class="pf" style="font-size:44px;margin-top:8px">{WA}</div></div></div>''')

(H / "paket_dinner_wa.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>', encoding="utf-8")
print(len(T))
