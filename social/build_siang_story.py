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
    # (tanggal, hari, foto, posisi, kata suasana, label kiri, baris 1, baris 2, soft selling)
    ("3", "Kamis", "vip-superior-bungalow/05-kamar-dari-loteng.jpg", "50% 50%", "terang.", "VIP Superior Bungalow",
     "Pintu kaca dibuka lebar,", "terang siang masuk sampai ke kasur.",
     "Kamar VIP Superior punya loteng kecil, enak buat rebahan sehabis main di pantai."),
    ("4", "Jumat", "vip-standard-bungalow/03-teras-samping.jpg", "82% 50%", "", "VIP Standard Bungalow",
     "Teras kayu menghadap pantai,", "laut biru di ujung pandang.",
     "Buka pintu kamar, pantainya sudah ada di depan teras."),
    ("5", "Sabtu", "taman/08-meja-taman-kamboja-a.jpg", "45% 50%", "adem.", "Taman SunaRi",
     "Meja kayu di bawah kamboja,", "tempat makan siang yang adem.",
     "Minta saja makan siangnya diantar ke taman, nanti kami siapkan."),
    ("6", "Minggu", "standard-bungalow/03-kamar-depan.jpg", "50% 50%", "rebahan.", "Standard Bungalow",
     "Kasur besar, atap kayu tinggi,", "siang di kamar tetap sejuk.",
     "Standard Bungalow pas untuk yang mau liburan tanpa banyak rencana."),
    ("7", "Senin", "bahuluang/13-berdiri-di-air-dangkal.jpg", "0% 50%", "bening.", "Tur Pulau Bahuluang",
     "Bening sampai ke kaki,", "toska sejauh mata memandang.",
     "Sehari di Bahuluang biasanya jadi cerita yang paling sering diulang sepulang liburan. Tanya jadwal turnya lewat WhatsApp."),
    ("8", "Selasa", "superior-bungalow/06-meja-rias.jpg", "55% 50%", "rapi.", "Superior Bungalow",
     "Cermin besar, meja kayu,", "siap-siap tanpa antre.",
     "Superior Bungalow punya meja rias sendiri, enak buat dandan sebelum makan malam."),
    ("9", "Rabu", "vip-superior-bungalow/07-detail-sabun.jpg", "50% 50%", "wangi.", "VIP Superior Bungalow",
     "Sabun dan handuk sudah disiapkan,", "tinggal mandi lalu bersantai.",
     "Detail kecil di VIP Superior, supaya istirahatmu tidak repot."),
    ("10", "Kamis", "taman/09-meja-taman-kamboja-b.jpg", "40% 50%", "pelan.", "Sudut taman",
     "Bougenvil lagi mekar,", "kursinya kosong, tinggal diisi.",
     "Bawa buku, pesan es kelapa, sisanya biar siang yang atur."),
    ("11", "Jumat", "desa/04-perahu-ke-desa.jpg", "50% 50%", "jalan-jalan.", "Trip ke desa",
     "Naik perahu ke desa seberang,", "airnya bening sampai ke dasar.",
     "Mau lihat kampung nelayan dari dekat? Tripnya bisa kami atur."),
    ("12", "Sabtu", "family-superior-bungalow/05-kamar-bawah-depan.jpg", "50% 50%", "bareng.", "Family Superior Bungalow",
     "Kasur lega di lantai bawah,", "masih ada ruang lagi di atas.",
     "Family Superior cukup untuk satu keluarga, jadi liburannya tidak perlu pisah kamar."),
    ("13", "Minggu", "bahuluang/12-berjalan-di-pasir-timbul.jpg", "50% 50%", "lapang.", "Pasir Timbul · Bahuluang",
     "Berjalan di pasir putih,", "di tengah laut lepas.",
     "Momen seperti ini ada di tur Bahuluang. Ajak teman perjalananmu."),
    ("14", "Senin", "bahuluang/14-snorkeling-makam-karang.jpg", "50% 50%", "menyelam.", "Pulau Bahuluang",
     "Laut toska, karang di bawahnya,", "tinggal mengapung dan lihat ke bawah.",
     "Snorkeling jadi bagian tur Bahuluang. Alatnya bisa disewa di resort."),
    ("15", "Selasa", "vip-standard-bungalow/07-kamar-samping.jpg", "50% 50%", "libur.", "VIP Standard Bungalow",
     "Kamar kayu yang hangat,", "untuk libur akhir tahun yang tenang.",
     "Tanggal akhir Desember mulai terisi. Kabari kami kalau mau ikut menginap."),
    ("16", "Rabu", "vip-superior-bungalow/02-teras.jpg", "68% 50%", "teduh.", "VIP Superior Bungalow",
     "Kursi kayu di teras pribadi,", "ruang kecil yang terasa lapang.",
     "Teras ini hanya untuk tamu bungalow ini, tidak dipakai bersama."),
    ("17", "Kamis", "bahuluang/11-berjalan-ke-laut-dan-kapal.jpg", "25% 50%", "berlabuh.", "Tur Pulau Bahuluang",
     "Turun dari kapal,", "langsung disambut air toska.",
     "Turnya bisa diatur dari resort. Kamu cukup bawa topi dan tabir surya."),
    ("18", "Jumat", "superior-bungalow/10-kamar-mandi-taman.jpg", "35% 50%", "segar.", "Superior Bungalow",
     "Mandi ditemani tanaman hijau,", "lantai batu, cahaya dari atas.",
     "Kamar mandi taman di Superior Bungalow, segar dipakai siang hari."),
    ("19", "Sabtu", "vip-standard-bungalow/05-kamar-sudut.jpg", "50% 50%", "santai.", "VIP Standard Bungalow",
     "Seprai putih, dinding kayu,", "tidur siang yang tidak terburu-buru.",
     "VIP Standard ada di rumah panggung, dekat sekali dengan pantai."),
    ("20", "Minggu", "bahuluang/05-kapal-menuju-pulau.jpg", "50% 50%", "berlayar.", "Menuju Pulau Bahuluang",
     "Bersandar di pinggir kapal,", "melihat warna laut berganti.",
     "Perjalanannya pun sudah terasa seperti liburan. Chat kami, rutenya kami jelaskan."),
    ("21", "Senin", "superior-bungalow/05-kamar-tempat-tidur.jpg", "38% 50%", "tidur siang.", "Superior Bungalow",
     "Kasur putih, cahaya lembut,", "saatnya tidur siang.",
     "Habis seharian di laut, tidur siang di kamar yang tenang rasanya pas."),
    ("22", "Selasa", "family-superior-bungalow/10-lantai-atas-kasur-kettle.jpg", "50% 50%", "ramai.", "Family Superior Bungalow",
     "Lantai atas yang lapang,", "kasur berjajar untuk anak-anak.",
     "Anak-anak tidur di atas, orang tua istirahat di bawah."),
    ("23", "Rabu", "bahuluang/08-gua-lipang-lebar.jpg", "58% 50%", "sejuk.", "Gua Lipang · Bahuluang",
     "Dinding karang yang tinggi,", "udara sejuk di dalamnya.",
     "Satu lagi alasan ikut tur Bahuluang selama menginap."),
    ("24", "Kamis", "bahuluang/03-masuk-gua-lipang.jpg", "55% 50%", "menjelajah.", "Gua Lipang · Bahuluang",
     "Masuk ke Gua Lipang,", "pasir putih sampai ke dalam.",
     "Gua ini salah satu persinggahan tur Bahuluang. Pakai sandal yang nyaman."),
    ("25", "Jumat", "family-superior-bungalow/06-kamar-bawah-sudut.jpg", "50% 50%", "", "Family Superior Bungalow",
     "Damai di hati,", "hangat bersama keluarga.",
     "Salam hangat dari Selayar, semoga damai menyertai keluargamu."),
    ("26", "Sabtu", "resto/02-bakar-cumi-ayam.jpg", "50% 50%", "lapar.", "Bajoy Beach Resto",
     "Cumi dan ayam di atas bara,", "aroma laut di udara.",
     "Makan siang ada di resto kami sendiri, tidak perlu keluar resort."),
    ("27", "Minggu", "family-superior-bungalow/08-lantai-atas-meja.jpg", "50% 50%", "ngeteh.", "Family Superior Bungalow",
     "Meja panjang di lantai atas,", "ketel dan cangkir sudah siap.",
     "Seduh teh sendiri, lalu duduk lama. Family Superior memang enak untuk kumpul."),
    ("28", "Senin", "standard-bungalow/04-kamar-mandi-bambu.jpg", "45% 50%", "alami.", "Standard Bungalow",
     "Dinding bambu, lantai batu kali,", "mandi siang yang terasa alami.",
     "Kamar mandi Standard Bungalow, sederhana dan bersih."),
    ("29", "Selasa", "superior-bungalow/07-tv-minibar.jpg", "50% 50%", "lengkap.", "Superior Bungalow",
     "Meja kayu, bangku panjang,", "semua ada di dalam kamar.",
     "Superior Bungalow sudah ada TV dan minibar, tinggal masuk."),
    ("30", "Rabu", "family-superior-bungalow/04-kamar-bawah-samping.jpg", "50% 50%", "luas.", "Family Superior Bungalow",
     "Kasur besar dekat jendela,", "tirai tipis, siang yang lembut.",
     "Satu bungalow dua lantai, cukup untuk liburan keluarga besar."),
    ("31", "Kamis", "bahuluang/10-air-dangkal-toska.jpg", "50% 50%", "", "Pulau Bahuluang",
     "Siang terakhir di 2026,", "terima kasih sudah singgah.",
     "Mau mulai 2027 di Selayar? Kamar Januari sudah bisa dipesan."),
]
CTA = {"15", "31"}
STRENGTH = {"pantai/02-perahu-nelayan-biru.jpg": 0.6, "pantai/03-pulau-di-seberang.jpg": 0.6}

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500;1,600&family=Montserrat:wght@500;600;700;800&display=swap" rel="stylesheet">'
# Tata letak mengikuti contoh "Selamat pagi" dari pemilik akun (3 Des 2026): sapaan besar di atas, cerita + pill di bawah.
BADGE = {"3": "Kamar dengan loteng", "4": "Teras view pantai", "5": "Makan di taman", "6": "Kamar ber-AC", "7": "Air dangkal",
         "8": "Meja rias", "9": "Perlengkapan mandi", "10": "Bougenvil mekar", "11": "Perahu ke desa", "12": "Dua lantai",
         "13": "Pasir timbul", "14": "Snorkeling", "15": "Libur akhir tahun", "16": "Teras pribadi", "17": "Turun di pulau",
         "18": "Kamar mandi taman", "19": "Rumah panggung", "20": "Naik kapal", "21": "Tidur siang", "22": "Lantai atas",
         "23": "Udara sejuk", "24": "Pasir putih", "25": "Hari Natal", "26": "Makan siang", "27": "Pojok teh",
         "28": "Kamar mandi bambu", "29": "TV & minibar", "30": "Kamar bawah", "31": "Siang terakhir 2026"}
TITLE = {"4": 'SunaRi Beach<br>Resort <em>Selayar</em>', "25": 'Selamat<br><em>Natal.</em>', "31": 'Siang<br><em>terakhir.</em>'}
def split2(t):
    if " · " in t: a, b = t.split(" · ", 1); return a + " ·", b
    w = t.split(); k = min(range(1, len(w)), key=lambda k: abs(len(" ".join(w[:k])) - len(" ".join(w[k:])))) if len(w) > 1 else 1
    return " ".join(w[:k]), " ".join(w[k:])
BULAN = "Desember 2026"
# geser foto naik (zoom ringan dari bawah) supaya objek utama tidak tertutup teks bawah
ZOOM = {"11": "transform:scale(1.24);transform-origin:50% 0"}
BOW = {"7": "right:auto;width:620px"}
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
.ed .bo{position:absolute;top:694px;left:172px;right:96px;font-weight:500;font-size:26px;line-height:1.55}.ed .bo div{text-wrap:balance}
.ed .r1,.ed .r2{position:absolute;left:150px;right:150px;display:flex;justify-content:space-between;align-items:flex-end}
.ed .r1{top:905px}.ed .r2{top:1040px}
.ed .ic{width:34px;height:34px;display:block;margin-bottom:10px}
.ed .r1 b{font-weight:800;font-size:27px;letter-spacing:.02em}
.ed .rt{text-align:right}.ed .rt small{display:block;font-weight:500;font-size:25px;margin-bottom:4px}
.ed .r2 div{font-weight:500;font-size:25px;line-height:1.3}
.ed .cta{position:absolute;left:0;right:0;bottom:362px;display:flex;flex-direction:column;align-items:center;gap:10px}
.ed .cta span{font-weight:700;font-size:20px;letter-spacing:.3em;text-transform:uppercase}
.ed .cta b{font-family:'Playfair Display',serif;font-weight:500;font-size:44px;color:#FDB15D}
.ed.lo .nv{top:150px}.ed.lo .cta{bottom:200px}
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
EDITORIAL = {r[0] for r in F}
SHIFT = {"4"}  # menu naik, CTA turun (permintaan 4 Des)
CAL = ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="#FBF4EC" stroke-width="1.8"><rect x="3" y="5" width="18" height="16" rx="2"/>'
       '<path d="M3 10h18M8 3v4M16 3v4" stroke-linecap="round"/></svg>')
def ED_SLIDE(d, day, src, pos, mood, lb, a, b, ss, badge):
    import datetime
    dt = datetime.date(2026, 12, int(d))
    yd = dt.timetuple().tm_yday
    l1, l2 = split2(lb)
    b1, b2 = split2(badge)
    title = TITLE.get(d, f'{day}<br><em>{mood}</em>')
    return f'''<div class="s ed{' lo' if d in SHIFT else ''}" id="siang-{int(d):02d}des"><img class="bg" src="{src}" style="object-position:{pos};{ZOOM.get(d, '')}" alt="">
  <div class="ge"></div><div class="gf"></div>
  <div class="sh"><div class="nv"><span>pagi</span><span class="on">siang</span><span>senja</span><span class="dots">•••</span></div>
  <div class="ht">#siangdisunari</div></div><div class="bx"></div>
  <div class="sh"><div class="tt">{title}</div>
  <div class="bo" style="{BOW.get(d, "")}"><div>{a} {b}</div><div>{ss}</div></div>
  <div class="r1"><div>{CAL}<b>{dt:%d/%m/%Y}</b></div><div class="rt"><small>{day.lower()}, hari ke</small><b>{yd}/365</b></div></div>
  <div class="r2"><div>{l1}<br>{l2}</div><div class="rt">{b1}<br>{b2}</div></div>
  <div class="cta"><span>Reservasi WA</span><b>0821-8903-3044</b><i>Pantai Sunari · Selayar</i></div></div></div>'''
T = []
for d, day, img, pos, mood, lb, a, b, ss in F:
    src = grade_siang(img, STRENGTH.get(img, 1.0))
    greet = GREET.get(d, 'Selamat <em>siang.</em>')
    badge = BADGE.get(d, lb)
    if d in EDITORIAL:
        T.append(ED_SLIDE(d, day, src, pos, mood, lb, a, b, ss, badge)); continue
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
