"""Story Instagram "Siang di SunaRi", 29 frame untuk 3-31 Desember 2026 (1080x1920, satu story per hari).
Run: python3 social/build_siang_story.py && node social/render_siang_story.js && python3 social/export_siang_story.py
-> social/siang-story/ (PNG 2x) dan social/siang-story/upload/ (JPG 1080x1920 siap upload)"""
from PIL import Image, ImageEnhance, ImageOps
import numpy as np, pathlib
H = pathlib.Path(__file__).resolve().parent
R = H.parent / "assets/photos"
G = R / "graded"


def grade_siang(src, s=1.0):
    """Grading siang SunaRi: cerah, sedikit hangat, biru laut tetap segar (tidak sekuat grading senja)."""
    dst = G / ("siang__" + src.replace("/", "__"))
    im = ImageOps.exif_transpose(Image.open(R / src)).convert("RGB")
    a = np.asarray(im, float) / 255
    L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
    a = a * (1 + s*np.array([0.03, 0.01, -0.035]))                       # hangat tipis
    ws = np.clip((0.35-L)/0.35, 0, 1)
    a = a*(1-0.12*s*ws) + np.array([0x3B, 0x28, 0x19])/255*0.12*s*ws     # bayangan kecokelatan
    a = 0.5 + (a-0.5)*(1+0.05*s)                                          # kontras ringan
    a = 0.015 + np.clip(a, 0, 1)*0.98
    out = Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))
    out = ImageEnhance.Color(out).enhance(1 + 0.06*s)
    out.save(dst, quality=96, subsampling=0)
    return "../assets/photos/graded/" + dst.name


# (tanggal, hari, foto, object-position, tata letak, label, baris1, baris2-miring, kalimat soft selling)
# tata letak: "bawah" = kartu teks di bawah; "atas" = kartu di atas, logo & tanggal di bawah (objek foto di bagian bawah).
F = [
    ("3", "Kamis", "superior-bungalow/02-eksterior-depan.jpg", "50% 40%", "bawah", "Selamat siang dari SunaRi",
     "Matahari tinggi, langit bersih,", "pintu kayu sudah terbuka.",
     "Bayangkan siang seperti ini jadi bagian dari liburan akhir tahunmu."),
    ("4", "Jumat", "vip-standard-bungalow/03-teras-samping.jpg", "82% 50%", "bawah", "VIP Standard Bungalow",
     "Teras kayu menghadap pantai,", "laut biru di ujung pandang.",
     "Buka pintu kamar, pantainya sudah ada di depan teras."),
    ("5", "Sabtu", "taman/05-meja-taman-view-laut-gazebo.jpg", "38% 50%", "atas", "Dari taman ke pantai",
     "Dua kursi kayu,", "satu obrolan yang panjang.",
     "Ajak orang tersayang, sudut ini pas untuk berdua."),
    ("6", "Minggu", "standard-bungalow/01-teras-view-laut.jpg", "50% 50%", "bawah", "Standard Bungalow",
     "Teras terbuka menghadap laut,", "angin datang tanpa diundang.",
     "Kamar paling sederhana pun tetap kebagian angin laut."),
    ("7", "Senin", "bahuluang/13-berdiri-di-air-dangkal.jpg", "62% 50%", "bawah", "Tur Pulau Bahuluang",
     "Bening sampai ke kaki,", "toska sejauh mata memandang.",
     "Satu hari di Bahuluang bisa jadi cerita terbaik liburanmu. Tanya jadwal turnya lewat WhatsApp."),
    ("8", "Selasa", "pantai/04-kursi-santai-bawah-pohon.jpg", "45% 50%", "atas", "Jeda siang",
     "Dua kursi di bawah ketapang,", "tak ada yang perlu dikejar.",
     "Butuh libur yang benar-benar libur? Kursi ini masih kosong."),
    ("9", "Rabu", "vip-superior-bungalow/01-eksterior-a-frame.jpg", "38% 50%", "bawah", "VIP Superior Bungalow",
     "Atap tinggi, kayu hangat,", "rimbun kelapa di sekelilingnya.",
     "Favorit pasangan yang ingin lebih privat. Tanyakan tanggal yang masih tersedia."),
    ("10", "Kamis", "taman/12-meja-taman-portrait.jpg", "50% 50%", "atas", "Sudut taman",
     "Kamboja jatuh di atas meja,", "siang berjalan lebih pelan.",
     "Bawa buku favoritmu, sisanya biar taman yang menemani."),
    ("11", "Jumat", "taman/06-jalan-setapak-kamboja.jpg", "50% 50%", "bawah", "Taman SunaRi",
     "Jalan batu di bawah kamboja,", "ujungnya pasir dan laut.",
     "Dari kamar ke pantai cukup jalan kaki santai, tanpa kendaraan."),
    ("12", "Sabtu", "family-superior-bungalow/01-eksterior-taman.jpg", "40% 50%", "bawah", "Family Superior Bungalow",
     "Dua lantai untuk satu keluarga,", "liburan tanpa berdesakan.",
     "Nyaman untuk 6 orang, pas untuk libur sekolah bersama keluarga."),
    ("13", "Minggu", "bahuluang/12-berjalan-di-pasir-timbul.jpg", "50% 50%", "atas", "Pasir Timbul · Bahuluang",
     "Berjalan di pasir putih,", "di tengah laut lepas.",
     "Momen langka seperti ini ada di tur Bahuluang. Ajak teman perjalananmu."),
    ("14", "Senin", "pantai/02-perahu-nelayan-biru.jpg", "50% 50%", "bawah", "Siang di Selayar",
     "Perahu nelayan pulang pelan,", "laut berkilau di belakangnya.",
     "Hidup di Selayar memang lebih santai, dan kamu boleh ikut merasakannya."),
    ("15", "Selasa", "vip-standard-bungalow/04-teras-view-laut.jpg", "62% 50%", "bawah", "Libur akhir tahun",
     "Sudah tahu mau ke mana", "di penghujung tahun ini?",
     "Tanggal libur biasanya cepat penuh. Tanyakan kamar yang masih ada, tim kami siap membalas."),
    ("16", "Rabu", "vip-superior-bungalow/02-teras.jpg", "68% 50%", "atas", "VIP Superior Bungalow",
     "Kursi kayu di teras pribadi,", "ruang kecil yang terasa lapang.",
     "Teras ini hanya untuk tamu bungalow ini, tanpa berbagi."),
    ("17", "Kamis", "bahuluang/11-berjalan-ke-laut-dan-kapal.jpg", "50% 50%", "atas", "Tur Pulau Bahuluang",
     "Turun dari kapal,", "langsung disambut air toska.",
     "Turnya bisa diatur dari resort. Kamu cukup bawa topi dan tabir surya."),
    ("18", "Jumat", "taman/03-taman-dari-teras-bungalow.jpg", "45% 50%", "bawah", "Taman SunaRi",
     "Dari anak tangga teras,", "taman bunga sudah terlihat.",
     "Pagi sampai siang, taman ini jadi halaman pribadi para tamu."),
    ("19", "Sabtu", "vip-standard-bungalow/01-eksterior-rumah-panggung.jpg", "42% 50%", "bawah", "VIP Standard Bungalow",
     "Rumah panggung tepi laut,", "angin laut lewat di bawahnya.",
     "Suasana rumah pesisir, dengan kenyamanan kamar resort."),
    ("20", "Minggu", "bahuluang/05-kapal-menuju-pulau.jpg", "50% 50%", "atas", "Menuju Pulau Bahuluang",
     "Bersandar di pinggir kapal,", "melihat warna laut berganti.",
     "Perjalanannya pun sudah jadi liburan. Chat kami, rutenya kami jelaskan."),
    ("21", "Senin", "superior-bungalow/05-kamar-tempat-tidur.jpg", "38% 50%", "atas", "Superior Bungalow",
     "Kasur putih, cahaya lembut,", "saatnya tidur siang.",
     "Setelah seharian di laut, kamar yang tenang adalah hadiah terbaik."),
    ("22", "Selasa", "family-superior-bungalow/03-teras-sofa.jpg", "40% 50%", "atas", "Family Superior Bungalow",
     "Teras yang muat semua orang,", "dari kakek sampai cucu.",
     "Rencanakan kumpul keluarga akhir tahun di sini."),
    ("23", "Rabu", "bahuluang/08-gua-lipang-lebar.jpg", "58% 50%", "atas", "Gua Lipang · Bahuluang",
     "Dinding karang yang megah,", "udara sejuk di dalamnya.",
     "Satu lagi alasan ikut tur Bahuluang selama menginap."),
    ("24", "Kamis", "vip-superior-bungalow/06-bathtub-semi-outdoor.jpg", "50% 50%", "atas", "VIP Superior Bungalow",
     "Bathtub di bawah atap kaca,", "langit ikut menemani.",
     "Hadiah kecil untuk diri sendiri setelah setahun bekerja keras."),
    ("25", "Jumat", "taman/07-meja-taman-bougenvil-a.jpg", "62% 50%", "atas", "25 Desember",
     "Damai di hati,", "hangat bersama keluarga.",
     "Salam hangat dari Selayar, semoga damai menyertai keluargamu."),
    ("26", "Sabtu", "resto/02-bakar-cumi-ayam.jpg", "50% 50%", "bawah", "Bajoy Beach Resto",
     "Cumi dan ayam di atas bara,", "aroma laut di udara.",
     "Makan siang ada di resto kami sendiri, tak perlu keluar resort."),
    ("27", "Minggu", "vip-standard-bungalow/06-kamar-depan.jpg", "52% 50%", "atas", "VIP Standard Bungalow",
     "Dinding kayu yang hangat,", "kasur putih yang mengundang.",
     "Untuk kamu yang ingin nyaman tanpa jauh dari pantai."),
    ("28", "Senin", "standard-bungalow/02-kamar-sudut.jpg", "50% 50%", "atas", "Standard Bungalow",
     "Rapi, bersih, apa adanya,", "semua yang perlu sudah ada.",
     "Pas untuk pelancong yang lebih banyak menghabiskan waktu di luar kamar."),
    ("29", "Selasa", "superior-bungalow/03-teras.jpg", "50% 50%", "bawah", "Superior Bungalow",
     "Teras terbuka lebar,", "pohon kelapa jadi pemandangan.",
     "Masih bingung pilih kamar? Chat kami, kami rekomendasikan yang paling cocok."),
    ("30", "Rabu", "vip-superior-bungalow/10-teras-depan-pintu-kaca.jpg", "50% 50%", "atas", "VIP Superior Bungalow",
     "Kayu, kaca, dan hijau daun,", "rumah kecil di tengah taman.",
     "Ingin membuka tahun baru di tempat yang tenang? Masih ada waktu merencanakannya."),
    ("31", "Kamis", "vip-standard-bungalow/02-teras-view-pantai.jpg", "50% 50%", "atas", "Terima kasih, 2026",
     "Siang terakhir tahun ini,", "lautnya tetap biru.",
     "Awali 2027 dengan liburan yang sudah lama kamu tunda. Tanggal Januari sudah bisa dipesan."),
]
CTA = {"15", "31"}
STRENGTH = {"pantai/02-perahu-nelayan-biru.jpg": 0.6, "pantai/03-pulau-di-seberang.jpg": 0.6}

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500;1,600&family=Montserrat:wght@500;600;700;800&display=swap" rel="stylesheet">'
# Tata letak mengikuti contoh "Selamat pagi" dari pemilik akun (3 Des 2026): sapaan besar di atas, cerita + pill di bawah.
BADGE = {"4": "Teras view pantai", "25": "Hari Natal", "31": "Siang terakhir 2026"}
BULAN = "Desember 2026"
# geser foto naik (zoom ringan dari bawah) supaya objek utama tidak tertutup teks bawah
ZOOM = {}
GREET = {"4": '<span class="gn"><span>SunaRi Beach Resort</span><span class="gs"><i></i><em>Selayar</em><i></i></span></span>', "25": 'Selamat <em>Natal.</em>'}
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#5A3E31;color:#FBF4EC}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.gt{position:absolute;left:0;right:0;top:0;height:780px;background:linear-gradient(180deg,rgba(52,34,24,.50),rgba(52,34,24,.28) 55%,rgba(52,34,24,0))}
.gb{position:absolute;left:0;right:0;bottom:0;height:980px;background:linear-gradient(0deg,rgba(52,34,24,.66),rgba(52,34,24,.45) 50%,rgba(52,34,24,0))}
.sh{text-shadow:0 2px 6px rgba(30,18,10,.5),0 4px 26px rgba(30,18,10,.55)}
.hd{position:absolute;top:172px;left:0;right:0;display:flex;flex-direction:column;align-items:center;text-align:center}
.lg{width:250px;filter:drop-shadow(0 2px 10px rgba(0,0,0,.35))}
.kk{margin-top:34px;font-weight:700;font-size:22px;letter-spacing:.34em;text-transform:uppercase}
.gr{margin-top:14px;font-family:'Playfair Display',serif;font-weight:500;font-size:128px;line-height:1;letter-spacing:-.01em}
.gr em{font-style:italic;color:#FDB15D}
.gn{display:flex;flex-direction:column;align-items:center;font-size:72px;line-height:1.1;letter-spacing:.01em;margin:6px 0 2px}
.gs{display:flex;align-items:center;gap:22px;margin-top:2px}
.gs i{display:block;width:90px;height:1.5px;background:#FDB15D;box-shadow:0 1px 4px rgba(0,0,0,.35)}
.fr{position:relative;margin-top:30px;padding:30px 74px 52px;text-align:center}
.fr .bl,.fr .br{position:absolute;top:0;bottom:0;width:58px;border:2px solid #FDB15D;box-shadow:0 1px 6px rgba(0,0,0,.25)}
.fr .bl{left:0;border-right:none}.fr .br{right:0;border-left:none}
.ft1{font-family:'Playfair Display',serif;font-weight:500;font-size:66px;line-height:1.08;letter-spacing:.01em}
.ft2{font-family:'Playfair Display',serif;font-style:italic;font-weight:500;font-size:60px;line-height:1.1;color:#FDB15D}
.ft3{margin-top:16px;font-weight:700;font-size:19px;letter-spacing:.32em;text-transform:uppercase}
.tab{position:absolute;left:50%;bottom:-17px;transform:translateX(-50%);white-space:nowrap;padding:8px 22px 7px;background:linear-gradient(90deg,#FF8A5C,#FDB15D);font-weight:800;font-size:17px;letter-spacing:.22em;text-transform:uppercase;color:#FFF;text-shadow:0 1px 3px rgba(140,60,20,.35);box-shadow:0 6px 16px rgba(0,0,0,.2)}
.dt{margin-top:22px;font-weight:800;font-size:25px;letter-spacing:.2em;text-transform:uppercase}
.bd{margin-top:20px;padding:12px 30px 11px;border-radius:40px;background:linear-gradient(90deg,#FF8A5C,#FDB15D);
  font-weight:800;font-size:20px;letter-spacing:.2em;text-transform:uppercase;color:#FFF;text-shadow:0 1px 3px rgba(140,60,20,.35);box-shadow:0 6px 18px rgba(0,0,0,.18)}
.ft{position:absolute;left:70px;right:70px;bottom:256px;display:flex;flex-direction:column;align-items:center;text-align:center}
.orn{display:flex;align-items:center;gap:16px;margin-bottom:30px}
.orn i{display:block;width:92px;height:2px;background:#FDB15D;box-shadow:0 1px 4px rgba(0,0,0,.3)}
.orn b{width:10px;height:10px;transform:rotate(45deg);border:2px solid #FDB15D}
.l1{font-family:'Playfair Display',serif;font-size:64px;line-height:1.14}
.l2{font-family:'Playfair Display',serif;font-style:italic;font-size:62px;line-height:1.16;color:#FDB15D;margin-top:4px}
.ss{margin-top:24px;max-width:900px;font-weight:600;font-size:29px;line-height:1.45}
.pl{margin-top:30px;display:flex;align-items:center;gap:16px;padding:16px 38px 15px;border-radius:50px;background:rgba(251,244,236,.96);
  box-shadow:0 8px 24px rgba(0,0,0,.22);color:#5A3E31;text-shadow:none}
.pl span{font-weight:700;font-size:21px;letter-spacing:.2em;text-transform:uppercase}
.pl b{font-family:'Playfair Display',serif;font-weight:500;font-size:38px;color:#E0703F;letter-spacing:.01em}
.pl svg{width:34px;height:34px}
.lc{margin-top:22px;font-weight:700;font-size:19px;letter-spacing:.3em;text-transform:uppercase}
.ed .ge{position:absolute;left:0;right:0;top:0;height:1250px;background:linear-gradient(180deg,rgba(52,34,24,.52),rgba(52,34,24,.36) 60%,rgba(52,34,24,0))}
.ed .gf{position:absolute;left:0;right:0;bottom:0;height:760px;background:linear-gradient(0deg,rgba(52,34,24,.72),rgba(52,34,24,.5) 45%,rgba(52,34,24,0))}
.ed .nv{position:absolute;top:250px;left:150px;right:150px;display:flex;align-items:center;gap:84px;font-weight:700;font-size:27px}
.ed .nv .on{color:#FDB15D;position:relative}.ed .nv .on:after{content:"";position:absolute;left:0;right:0;bottom:-10px;height:2px;background:#FDB15D}
.ed .nv .dots{margin-left:auto;letter-spacing:.08em;font-size:30px}
.ed .ht{position:absolute;top:372px;left:166px;font-weight:600;font-size:24px;letter-spacing:.2em}
.ed .bx{position:absolute;top:416px;left:124px;width:156px;height:404px;background:rgba(251,244,236,.2);border-left:2px solid rgba(253,177,93,.85)}
.ed .tt{position:absolute;top:450px;left:168px;font-family:'Playfair Display',serif;font-weight:500;font-size:100px;line-height:1.04;letter-spacing:-.005em}
.ed .tt em{font-style:italic;color:#FDB15D}
.ed .bo{position:absolute;top:694px;left:172px;right:96px;font-weight:500;font-size:26px;line-height:1.55}
.ed .r1,.ed .r2{position:absolute;left:150px;right:150px;display:flex;justify-content:space-between;align-items:flex-end}
.ed .r1{top:905px}.ed .r2{top:1040px}
.ed .ic{width:34px;height:34px;display:block;margin-bottom:10px}
.ed .r1 b{font-weight:800;font-size:27px;letter-spacing:.02em}
.ed .rt{text-align:right}.ed .rt small{display:block;font-weight:500;font-size:25px;margin-bottom:4px}
.ed .r2 div{font-weight:500;font-size:25px;line-height:1.3}
.ed .cta{position:absolute;left:0;right:0;bottom:362px;display:flex;flex-direction:column;align-items:center;gap:10px}
.ed .cta span{font-weight:700;font-size:20px;letter-spacing:.3em;text-transform:uppercase}
.ed .cta b{font-family:'Playfair Display',serif;font-weight:500;font-size:44px;color:#FDB15D}
.ed .cta i{font-style:normal;font-weight:500;font-size:22px;letter-spacing:.06em}
"""
SUNI = ('<svg viewBox="0 0 40 40"><path d="M6 27h28" stroke="#FF8A5C" stroke-width="2.6" stroke-linecap="round"/>'
        '<path d="M12 27a8 8 0 0 1 16 0" fill="#FDB15D"/>'
        + "".join(f'<line x1="20" y1="9" x2="20" y2="13" stroke="#FF8A5C" stroke-width="2.4" stroke-linecap="round" transform="rotate({r} 20 27)"/>' for r in (-70, -35, 0, 35, 70))
        + '</svg>')
LOGO = "../assets/logo-sunari-color-dark.png"
FRAMED = {"4"}
def FRAME_HEAD(day, d, badge):
    return (f'<div class="fr"><i class="bl"></i><i class="br"></i>'
            f'<div class="ft1">SunaRi Beach Resort</div><div class="ft2">Selayar</div>'
            f'<div class="ft3">{day} · {d} {BULAN}</div><div class="tab">{badge}</div></div>')
EDITORIAL = {"4"}
CAL = ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="#FBF4EC" stroke-width="1.8"><rect x="3" y="5" width="18" height="16" rx="2"/>'
       '<path d="M3 10h18M8 3v4M16 3v4" stroke-linecap="round"/></svg>')
def ED_SLIDE(d, day, src, pos, lb, a, b, ss, badge):
    import datetime
    dt = datetime.date(2026, 12, int(d))
    yd = dt.timetuple().tm_yday
    l1, l2 = (lb.rsplit(" ", 1) + [""])[:2]
    b1, b2 = (badge.rsplit(" ", 1) + [""])[:2]
    return f'''<div class="s ed" id="siang-{int(d):02d}des"><img class="bg" src="{src}" style="object-position:{pos}" alt="">
  <div class="ge"></div><div class="gf"></div>
  <div class="sh"><div class="nv"><span>pagi</span><span class="on">siang</span><span>senja</span><span class="dots">•••</span></div>
  <div class="ht">#siangdisunari</div></div><div class="bx"></div>
  <div class="sh"><div class="tt">SunaRi Beach<br>Resort <em>Selayar</em></div>
  <div class="bo">{a} {b}<br>{ss}</div>
  <div class="r1"><div>{CAL}<b>{dt:%d/%m/%Y}</b></div><div class="rt"><small>{day.lower()}, hari ke</small><b>{yd}/365</b></div></div>
  <div class="r2"><div>{l1}<br>{l2}</div><div class="rt">{b1}<br>{b2}</div></div>
  <div class="cta"><span>Reservasi WA</span><b>0821-8903-3044</b><i>Pantai Sunari · Selayar</i></div></div></div>'''
T = []
for d, day, img, pos, lay, lb, a, b, ss in F:
    src = grade_siang(img, STRENGTH.get(img, 1.0))
    greet = GREET.get(d, 'Selamat <em>siang.</em>')
    badge = BADGE.get(d, lb)
    if d in EDITORIAL:
        T.append(ED_SLIDE(d, day, src, pos, lb, a, b, ss, badge)); continue
    T.append(f'''<div class="s" id="siang-{int(d):02d}des"><img class="bg" src="{src}" style="object-position:{pos};{ZOOM.get(d, '')}" alt="">
  <div class="gt"></div><div class="gb"></div>
  <div class="hd sh"><img class="lg" src="{LOGO}" alt=""><div class="kk">Siang di SunaRi</div>
    {FRAME_HEAD(day, d, badge) if d in FRAMED else f'<div class="gr">{greet}</div><div class="dt">{day} · {d} {BULAN}</div><div class="bd">{badge}</div>'}</div>
  <div class="ft sh"><div class="orn"><i></i><b></b><i></i></div>
    <div class="l1">{a}</div><div class="l2">{b}</div><div class="ss">{ss}</div>
    <div class="pl">{SUNI}<span>Reservasi WA</span><b>0821-8903-3044</b></div>
    <div class="lc">Pantai Sunari · Selayar</div></div></div>''')
(H / "siang_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T), "frames")
