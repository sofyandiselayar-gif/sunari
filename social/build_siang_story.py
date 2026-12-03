"""Story Instagram "Siang di SunaRi", 13 frame untuk 3-15 Desember 2026 (1080x1920, satu story per hari).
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


# (tanggal, hari, foto, object-position, label, baris1, baris2-miring)
F = [
    ("3", "Kamis", "superior-bungalow/02-eksterior-depan.jpg", "50% 40%", "Selamat siang",
     "Langit Selayar sedang", "baik hati hari ini."),
    ("4", "Jumat", "pantai/03-pulau-di-seberang.jpg", "50% 50%", "Pantai Sunari",
     "Dari tepi Pantai Sunari,", "Pulau Gusung terasa dekat."),
    ("5", "Sabtu", "taman/05-meja-taman-view-laut-gazebo.jpg", "38% 50%", "Taman ke pantai",
     "Meja untuk berdua,", "laut biru sebagai latar."),
    ("6", "Minggu", "standard-bungalow/01-teras-view-laut.jpg", "50% 50%", "Standard Bungalow",
     "Siang begini, teras", "adalah tempat terbaik."),
    ("7", "Senin", "bahuluang/13-berdiri-di-air-dangkal.jpg", "62% 50%", "Tur Pulau Bahuluang",
     "Air toska setinggi lutut,", "pasirnya putih bersih."),
    ("8", "Selasa", "pantai/04-kursi-santai-bawah-pohon.jpg", "45% 50%", "Jeda siang",
     "Teduh di bawah ketapang,", "angin laut yang pelan."),
    ("9", "Rabu", "vip-superior-bungalow/01-eksterior-a-frame.jpg", "38% 50%", "VIP Superior Bungalow",
     "Rumah kayu beratap A,", "di antara pohon kelapa."),
    ("10", "Kamis", "taman/12-meja-taman-portrait.jpg", "50% 50%", "Sudut taman",
     "Kamboja berguguran pelan,", "siang terasa lebih lambat."),
    ("11", "Jumat", "taman/06-jalan-setapak-kamboja.jpg", "50% 50%", "Taman SunaRi",
     "Jalan setapak kamboja,", "pelan-pelan menuju pantai."),
    ("12", "Sabtu", "family-superior-bungalow/01-eksterior-taman.jpg", "40% 50%", "Family Superior Bungalow",
     "Liburan keluarga,", "ruang lega untuk semua."),
    ("13", "Minggu", "bahuluang/12-berjalan-di-pasir-timbul.jpg", "50% 50%", "Pasir Timbul · Bahuluang",
     "Pulau pasir di tengah laut,", "muncul saat air surut."),
    ("14", "Senin", "pantai/02-perahu-nelayan-biru.jpg", "50% 50%", "Siang di Selayar",
     "Perahu nelayan melintas,", "hari berjalan tanpa terburu."),
    ("15", "Selasa", "vip-standard-bungalow/04-teras-view-laut.jpg", "62% 50%", "Sampai jumpa",
     "Siang yang tenang", "sedang menunggumu."),
]
STRENGTH = {"pantai/02-perahu-nelayan-biru.jpg": 0.6, "pantai/03-pulau-di-seberang.jpg": 0.6}

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#FBF4EC;color:#5A3E31}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vt{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,rgba(40,28,20,.58),rgba(40,28,20,0))}
.top{position:absolute;top:250px;left:0;right:0;display:flex;flex-direction:column;align-items:center;color:#FBF4EC;text-shadow:0 2px 14px rgba(0,0,0,.55)}
.lg{width:190px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.35))}
.date{margin-top:22px;display:flex;align-items:center;gap:14px;font-weight:600;font-size:20px;letter-spacing:.34em;text-transform:uppercase}
.date i{display:block;width:44px;height:1px;background:#FBF4EC;opacity:.85}
.card{position:absolute;left:70px;right:70px;bottom:270px;background:rgba(251,244,236,.94);border-radius:34px;
  padding:46px 56px 40px;text-align:center;box-shadow:0 18px 50px rgba(40,28,20,.28)}
.card:before{content:"";position:absolute;inset:12px;border:1px solid rgba(166,124,100,.45);border-radius:26px;pointer-events:none}
.sun{display:flex;align-items:center;justify-content:center;gap:16px;margin-bottom:20px}
.sun i{display:block;width:70px;height:1px;background:#FDB15D}
.sun svg{width:34px;height:34px}
.lb{font-weight:600;font-size:19px;letter-spacing:.32em;text-transform:uppercase;color:#A67C64;margin-bottom:20px}
.l1{font-family:'Playfair Display',serif;font-size:56px;line-height:1.18;color:#5A3E31}
.l2{font-family:'Playfair Display',serif;font-style:italic;font-size:52px;line-height:1.22;color:#A67C64;margin-top:6px}
.ht{margin-top:26px;font-weight:700;font-size:18px;letter-spacing:.18em;color:#FF8A5C}
"""
SUN = ('<svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="7" fill="#FDB15D"/>'
       + "".join(f'<line x1="20" y1="4" x2="20" y2="9" stroke="#FDB15D" stroke-width="2.2" stroke-linecap="round" transform="rotate({k*45} 20 20)"/>' for k in range(8))
       + '</svg>')
LOGO = "../assets/logo-sunari-cream.png"
T = []
for k, (d, day, img, pos, lb, a, b) in enumerate(F, 1):
    src = grade_siang(img, STRENGTH.get(img, 1.0))
    extra = ""
    if k == len(F):
        extra = ('<div style="margin-top:28px;font-weight:600;font-size:18px;letter-spacing:.34em;color:#A67C64">RESERVASI VIA WHATSAPP</div>'
                 '<div style="font-family:\'Playfair Display\',serif;font-size:50px;margin-top:6px;color:#5A3E31">0821-8903-3044</div>')
    T.append(f'''<div class="s" id="siang-{int(d):02d}des"><img class="bg" src="{src}" style="object-position:{pos}" alt="">
  <div class="vt"></div>
  <div class="top"><img class="lg" src="{LOGO}" alt=""><div class="date"><i></i>{day} · {d} Des<i></i></div></div>
  <div class="card"><div class="sun"><i></i>{SUN}<i style="transform:scaleX(-1)"></i></div>
    <div class="lb">{lb}</div><div class="l1">{a}</div><div class="l2">{b}</div>{extra}
    <div class="ht">#siangdisunari</div></div></div>''')
(H / "siang_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T), "frames")
