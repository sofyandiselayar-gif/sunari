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
    ("4", "Jumat", "pantai/03-pulau-di-seberang.jpg", "50% 50%", "bawah", "Pantai Sunari",
     "Laut tenang di depan mata,", "Gusung di garis cakrawala.",
     "Pemandangan ini cuma beberapa langkah dari bungalowmu."),
    ("5", "Sabtu", "taman/05-meja-taman-view-laut-gazebo.jpg", "38% 50%", "atas", "Dari taman ke pantai",
     "Dua kursi kayu,", "satu obrolan yang panjang.",
     "Ajak orang tersayang, sudut ini pas untuk berdua."),
    ("6", "Minggu", "standard-bungalow/01-teras-view-laut.jpg", "50% 50%", "bawah", "Standard Bungalow",
     "Teras terbuka menghadap laut,", "angin datang tanpa diundang.",
     "Kamar paling sederhana pun tetap kebagian angin laut."),
    ("7", "Senin", "bahuluang/13-berdiri-di-air-dangkal.jpg", "62% 50%", "bawah", "Tur Pulau Bahuluang",
     "Bening sampai ke kaki,", "toska sejauh mata memandang.",
     "Satu hari di Bahuluang bisa jadi cerita terbaik liburanmu. Tanya jadwal turnya lewat DM."),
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
     "Rumah panggung beratap jerami,", "angin laut lewat di bawahnya.",
     "Suasana rumah pesisir, dengan kenyamanan kamar resort."),
    ("20", "Minggu", "bahuluang/05-kapal-menuju-pulau.jpg", "50% 50%", "atas", "Menuju Pulau Bahuluang",
     "Bersandar di pinggir kapal,", "melihat warna laut berganti.",
     "Perjalanannya pun sudah jadi liburan. Kirim DM, kami jelaskan rutenya."),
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
     "Selamat Hari Natal", "bagi yang merayakan.",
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
     "Masih bingung pilih kamar? Kirim DM, kami rekomendasikan yang paling cocok."),
    ("30", "Rabu", "vip-superior-bungalow/10-teras-depan-pintu-kaca.jpg", "50% 50%", "atas", "VIP Superior Bungalow",
     "Kayu, kaca, dan hijau daun,", "rumah kecil di tengah taman.",
     "Ingin membuka tahun baru di tempat yang tenang? Masih ada waktu merencanakannya."),
    ("31", "Kamis", "vip-standard-bungalow/02-teras-view-pantai.jpg", "50% 50%", "atas", "Terima kasih, 2026",
     "Siang terakhir tahun ini,", "lautnya tetap biru.",
     "Awali 2027 dengan liburan yang sudah lama kamu tunda. Tanggal Januari sudah bisa dipesan."),
]
CTA = {"15", "31"}
STRENGTH = {"pantai/02-perahu-nelayan-biru.jpg": 0.6, "pantai/03-pulau-di-seberang.jpg": 0.6}

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#FBF4EC;color:#5A3E31}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vt{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,rgba(18,92,108,.55),rgba(123,167,182,0))}
.top{position:absolute;top:250px;left:0;right:0;display:flex;flex-direction:column;align-items:center;color:#FBF4EC;text-shadow:0 2px 14px rgba(0,0,0,.55)}
.lg{width:190px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.35))}
.date{margin-top:22px;display:flex;align-items:center;gap:14px;font-weight:600;font-size:20px;letter-spacing:.34em;text-transform:uppercase}
.date i{display:block;width:44px;height:1px;background:#FBF4EC;opacity:.85}
.card{position:absolute;left:60px;right:60px;bottom:270px;text-align:center;color:#FBF4EC;
  text-shadow:0 2px 4px rgba(8,48,58,.55),0 4px 22px rgba(8,48,58,.7)}
.tg{position:absolute;left:0;right:0;bottom:0;height:1150px;background:linear-gradient(0deg,rgba(18,92,108,.86) 0%,rgba(34,118,134,.70) 36%,rgba(123,167,182,.38) 66%,rgba(123,167,182,0) 100%)}
.atas .tg{bottom:auto;top:0;background:linear-gradient(180deg,rgba(18,92,108,.86) 0%,rgba(34,118,134,.70) 36%,rgba(123,167,182,.38) 66%,rgba(123,167,182,0) 100%)}
.sun{display:flex;align-items:center;justify-content:center;gap:16px;margin-bottom:22px}
.sun i{display:block;width:80px;height:2px;background:#FDB15D}
.sun svg{width:40px;height:40px;filter:drop-shadow(0 2px 6px rgba(0,0,0,.5))}
.lb{font-weight:700;font-size:21px;letter-spacing:.32em;text-transform:uppercase;color:#FFD38A;margin-bottom:20px}
.l1{font-family:'Playfair Display',serif;font-weight:500;font-size:62px;line-height:1.16;color:#FBF4EC}
.l2{font-family:'Playfair Display',serif;font-style:italic;font-weight:500;font-size:56px;line-height:1.2;color:#FFD38A;margin-top:6px}
.ss{margin:28px auto 0;max-width:860px;padding-top:26px;border-top:1px solid rgba(251,244,236,.55);font-weight:600;font-size:31px;line-height:1.45;color:#FBF4EC}
.vb{position:absolute;left:0;right:0;bottom:0;height:640px;background:linear-gradient(0deg,rgba(18,92,108,.55),rgba(123,167,182,0))}
.atas .card{bottom:auto;top:250px}.atas .top{top:auto;bottom:270px}
.ht{margin-top:22px;font-weight:700;font-size:21px;letter-spacing:.18em;color:#FFD38A}
"""
SUN = ('<svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="7" fill="#FDB15D"/>'
       + "".join(f'<line x1="20" y1="4" x2="20" y2="9" stroke="#FDB15D" stroke-width="2.2" stroke-linecap="round" transform="rotate({k*45} 20 20)"/>' for k in range(8))
       + '</svg>')
LOGO = "../assets/logo-sunari-cream.png"
T = []
for d, day, img, pos, lay, lb, a, b, ss in F:
    atas = lay == "atas"
    src = grade_siang(img, STRENGTH.get(img, 1.0))
    extra = ""
    if d in CTA:
        extra = ('<div style="margin-top:22px;font-weight:600;font-size:18px;letter-spacing:.34em;color:#FDB15D">RESERVASI VIA WHATSAPP</div>'
                 '<div style="font-family:\'Playfair Display\',serif;font-size:58px;margin-top:6px;color:#FBF4EC">0821-8903-3044</div>')
    T.append(f'''<div class="s{' atas' if atas else ''}" id="siang-{int(d):02d}des"><img class="bg" src="{src}" style="object-position:{pos}" alt="">
  <div class="{'vb' if atas else 'vt'}"></div>
  <div class="top"><img class="lg" src="{LOGO}" alt=""><div class="date"><i></i>{day} · {d} Des<i></i></div></div>
  <div class="tg"></div>
  <div class="card"><div class="sun"><i></i>{SUN}<i style="transform:scaleX(-1)"></i></div>
    <div class="lb">{lb}</div><div class="l1">{a}</div><div class="l2">{b}</div><div class="ss">{ss}</div>{extra}
    <div class="ht">#siangdisunari</div></div></div>''')
(H / "siang_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T), "frames")
