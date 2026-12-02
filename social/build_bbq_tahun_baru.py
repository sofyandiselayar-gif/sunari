"""Carousel feed "BBQ Party Malam Tahun Baru" (10 slide, 1080x1350), gaya carousel SunaRi, soft selling.
Script & fakta: social/PROMO_TAHUN_BARU.md.
Run: python3 social/build_bbq_tahun_baru.py && node social/render_bbq_tahun_baru.js -> social/bbq-tahun-baru/"""
import pathlib
import numpy as np
from PIL import Image, ImageOps

H = pathlib.Path(__file__).resolve().parent
R = H.parent / "assets/photos"
LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"
WA = "0821-8903-3044"; N = 10


def grade(src, s=1.0, ember=0.0, crop=None):
    """Grading malam SunaRi (sama dengan grade_malam.py) + opsi ember: bara magenta kamera -> jingga bara."""
    im = ImageOps.exif_transpose(Image.open(R / src)).convert("RGB")
    if crop: im = im.crop(crop)
    im.thumbnail((2600, 2600), Image.LANCZOS)
    a = np.asarray(im, float) / 255
    if ember:
        mag = np.clip((np.minimum(a[..., 0:1], a[..., 2:3]) - a[..., 1:2]) * 3, 0, 1) * np.clip(a[..., 0:1] * 1.6 - .2, 0, 1)
        hot = np.stack([np.clip(a.max(-1) * 1.05, 0, 1), a.max(-1) * .42, a.max(-1) * .12], -1)
        a = a * (1 - ember * mag) + hot * ember * mag
        # daging ikan keunguan (pantulan bara) -> keemasan hangat seperti matang dibakar
        Lm = a.mean(-1, keepdims=True)
        pur = np.clip((a[..., 2:3] - a[..., 1:2]) * 6, 0, 1) * np.clip((Lm - .25) * 3, 0, 1) * (1 - mag)
        gold = Lm * np.array([1.18, .92, .62])
        a = a * (1 - .7 * ember * pur) + gold * .7 * ember * pur
    L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
    blue = np.clip((a[..., 2:3] - a[..., 0:1]) * 3, 0, 1)
    navy = np.array([0x1E, 0x24, 0x3A]) / 255
    a = a * (1 - 0.35*s*blue) + (navy * (0.6 + 0.8*L)) * 0.35*s*blue
    a = a * (1 + s*np.array([0.06, 0.02, -0.08]))
    wh = np.clip((L - 0.45) / 0.55, 0, 1)
    a = a*(1 - 0.22*s*wh) + np.array([1.0, 0.80, 0.52])*0.22*s*wh
    ws = np.clip((0.30 - L) / 0.30, 0, 1)
    a = a*(1 - 0.30*s*ws) + np.array([0x2A, 0x1E, 0x18])/255*0.30*s*ws
    gr = np.clip((a[..., 1:2] - np.maximum(a[..., 0:1], a[..., 2:3])) * 4, 0, 1)
    a = a*(1 - 0.25*s*gr) + (a.mean(-1, keepdims=True) * np.array([0.95, 0.95, 0.7]))*0.25*s*gr
    a = 0.02*s + np.clip(a, 0, 1) * (1 - 0.03*s)
    out = "graded/" + src.replace("/", "__")
    Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8)).save(R / out, quality=95, subsampling=0)
    return "../assets/photos/" + out


P = {
    "hook":   grade("bbq/04-ikan-di-bara-asap-kelapa.jpg", .8, ember=.85),
    "ramai":  grade("malam/29-paviliun-tamu-malam.jpg", .7),
    "senja":  "../assets/photos/senja/35-matahari-cakrawala-1751.jpg",
    "ikan":   grade("bbq/06-ikan-utuh-berjajar-asap.jpg", .8, ember=.85),
    "bara":   grade("bbq/03-potongan-ikan-di-bara.jpg", .8, ember=.85),
    "taman":  grade("malam/30-halaman-lampu-gantung-laut.jpg", .8),
    "unggun": grade("acara/03-api-unggun-percikan.jpg", .5, crop=(0, 0, 2252, 3480)),   # tanpa cap tanggal
    "info":   grade("acara/05-api-unggun-paviliun.jpg", .6),
    "inap":   grade("malam/25-kelapa-bintang-a-frame.jpg", .8),
    "bulan":  grade("malam/27-bulan-gazebo-taman.jpg", .9),
}

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700;800&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#FBF4EC;color:#45301F}
.emb{text-shadow:0 1.5px 0 rgba(255,255,255,.85),0 2px 4px rgba(90,62,49,.22)}
.ph{position:absolute;left:60px;right:60px;top:60px;height:700px;border-radius:24px;overflow:hidden;box-shadow:0 14px 36px rgba(90,62,49,.18);background:#1d1510}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph .lg{position:absolute;left:28px;top:26px;width:190px;height:auto;filter:drop-shadow(0 2px 8px rgba(0,0,0,.55))}
.tag{position:absolute;right:26px;top:24px;background:#C0592C;color:#FBF4EC;font-weight:800;font-size:20px;letter-spacing:.2em;text-transform:uppercase;padding:12px 20px;border-radius:999px}
.kick{position:absolute;left:64px;right:64px;top:800px;font-weight:800;font-size:21px;letter-spacing:.3em;text-transform:uppercase;color:#C0592C}
.ttl{position:absolute;left:64px;right:64px;top:840px;font-family:'Playfair Display',serif;font-size:62px;line-height:1.1}
.ttl em{font-style:italic;color:#A0603E}
.sub{position:absolute;left:64px;right:64px;top:1010px;font-size:29px;line-height:1.5;color:#4A3426}
.bt{position:absolute;left:64px;right:64px;bottom:50px;display:flex;justify-content:space-between;font-weight:700;font-size:18px;letter-spacing:.26em;text-transform:uppercase;color:#7A5039;padding-top:16px;border-top:1.5px solid rgba(138,95,72,.3)}
.bt .h{color:#C0592C;letter-spacing:.12em;text-transform:none}
.fc{background:#120b06}
.fc .bgf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.fc .vt{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,rgba(18,11,6,.78),rgba(18,11,6,.4) 60%,rgba(18,11,6,0))}
.fc .vb{position:absolute;left:0;right:0;bottom:0;height:560px;background:linear-gradient(0deg,rgba(18,11,6,.82),rgba(18,11,6,0))}
.fc .bt{color:#FBF4EC;border-top-color:rgba(251,244,236,.35)}.fc .bt .h{color:#FDB15D}
.sh{text-shadow:0 3px 18px rgba(0,0,0,.55)}
.list div{padding:22px 0 22px 64px;border-bottom:1.5px solid rgba(138,95,72,.28);font-size:31px;line-height:1.35;position:relative}
.list div i{position:absolute;left:0;top:20px;font-style:normal;font-size:32px}
"""


def foot(k, mid="#sunarisunsetmoment"):
    return f'<div class="bt"><span>SunaRi · Selayar</span><span class="h">{mid}</span><span>{k:02d} / {N:02d}</span></div>'


def card(k, img, pos, kick, ttl, body, tag=""):
    return f'''<div class="t" id="bbq-{k:02d}"><div class="ph"><img src="{img}" style="object-position:{pos}" alt=""><img class="lg" src="{LOGO_D}" alt="">{f'<div class="tag">{tag}</div>' if tag else ''}</div>
  <div class="kick">{kick}</div><div class="ttl emb">{ttl}</div><div class="sub">{body}</div>{foot(k)}</div>'''


def full(k, img, pos, kick, ttl, body, mid, top=150, size=84):
    return f'''<div class="t fc" id="bbq-{k:02d}"><img class="bgf" src="{img}" style="object-position:{pos}" alt=""><div class="vt"></div><div class="vb"></div>
  <img src="{LOGO_D}" style="position:absolute;left:50%;transform:translateX(-50%);top:64px;width:210px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))" alt="">
  <div class="sh" style="position:absolute;left:70px;right:70px;top:{top}px;text-align:center;color:#FBF4EC">
    <div style="font-weight:800;font-size:21px;letter-spacing:.32em;text-transform:uppercase;color:#FDB15D">{kick}</div>
    <div style="font-family:'Playfair Display',serif;font-size:{size}px;line-height:1.06;margin-top:18px">{ttl}</div></div>
  <div class="sh" style="position:absolute;left:90px;right:90px;bottom:150px;text-align:center;font-size:30px;line-height:1.5;color:#FBF4EC">{body}</div>
  {foot(k, mid)}</div>'''


T = []
# Konsep: [Topik] BBQ Party malam tahun baru + [Audience state] keluarga & sahabat di Selayar
#         + [Konteks] ingin ngumpul tapi tidak mau repot masak & beres-beres
# 01 · hook (foto penuh): masalah audiens, ditanya dengan lembut
T.append(full(1, P["hook"], "50% 70%", "Untuk keluarga &amp; sahabat di Selayar",
              'Tahun baru mau ngumpul,<br><em style="color:#FDB15D">tapi nggak mau repot?</em>',
              "Biar kami yang siapkan BBQ, api unggun, dan tempatnya di tepi pantai. Kamu tinggal datang.",
              "Geser →", top=178, size=76))
# 02 · sama kuatnya dengan slide 1: suasana ramai yang hangat
T.append(full(2, P["ramai"], "50% 58%", "BBQ Party Malam Tahun Baru · 31 Des",
              'Nggak perlu masak,<br><em style="color:#FDB15D">nggak perlu beres-beres.</em>',
              "Malam ini cukup untuk ngumpul. Keluarga, sahabat, atau orang terkasih, semua duduk di satu meja.",
              "#sunarisunsetmoment", top=170))
T.append(card(3, P["senja"], "50% 55%", "Datang lebih sore",
              'Senja terakhir 2026<br><em>menunggumu di sini.</em>',
              "Lihat matahari terakhir tahun ini tenggelam di laut. Setelah itu, pukul 20.00, bara mulai menyala."))
T.append(card(4, P["ikan"], "50% 62%", "Di atas bara",
              'BBQ di tepi pantai,<br><em>langsung dari arang.</em>',
              "Menu BBQ-nya ikan segar khas Selayar dan ayam, dimasak pelan di atas arang. Air mineral juga sudah kami siapkan."))
T.append(card(5, P["bara"], "50% 52%", "Dibakar dengan sabar",
              'Aroma asap arang,<br><em>dari jauh sudah tercium.</em>',
              "Kamu cukup duduk dan bercerita. Biar kami yang menjaga baranya tetap menyala."))
T.append(card(6, P["taman"], "50% 70%", "Keluarga · Sahabat · Orang terkasih",
              'Meja panjang,<br><em>cerita yang tak habis.</em>',
              "Di bawah lampu gantung dan pohon kelapa, tertawa dan bertukar kabar sampai lupa jam."))
T.append(card(7, P["unggun"], "40% 46%", "Pukul 23.59",
              'Api unggun menyala,<br><em>hitung mundur bersama.</em>',
              "Duduk melingkar di pasir, hangat api di depan, lalu sambut 2027 bersama deburan ombak.", tag="Api unggun"))
# 08 · info lengkap, tetap lembut
items = [("🍢", "BBQ &amp; air mineral"), ("🔥", "Api unggun &amp; hitung mundur di tepi pantai"),
         ("🕗", "Kamis, 31 Desember · 20.00–01.00 WITA"), ("👨‍👩‍👧", "Dewasa &amp; anak, harganya sama"),
         ("🌴", "Terbuka untuk umum, tidak harus menginap")]
T.append(f'''<div class="t" id="bbq-08"><div style="position:absolute;inset:36px;border:1.5px solid rgba(138,95,72,.4)"></div>
  <div class="ph" style="left:84px;right:84px;top:84px;height:330px"><img src="{P['info']}" style="object-position:50% 62%" alt=""><img class="lg" src="{LOGO_D}" style="width:170px" alt=""></div>
  <div style="position:absolute;left:84px;right:84px;top:456px;font-weight:800;font-size:21px;letter-spacing:.3em;text-transform:uppercase;color:#C0592C">Satu malam, semuanya sudah ada</div>
  <div class="emb" style="position:absolute;left:84px;right:84px;top:494px;font-family:'Playfair Display',serif;font-size:72px;line-height:1.08">Cukup Rp70.000 <em style="font-style:italic;color:#A0603E">per orang.</em></div>
  <div class="list" style="position:absolute;left:84px;right:84px;top:600px;border-top:1.5px solid rgba(138,95,72,.3)">{"".join(f"<div><i>{e}</i>{x}</div>" for e, x in items)}</div>
  <div style="position:absolute;left:84px;right:84px;top:1112px;font-family:'Playfair Display',serif;font-style:italic;font-size:30px;color:#A0603E;text-align:center">Belum termasuk bungalow.</div>
  {foot(8)}</div>''')
T.append(card(9, P["inap"], "50% 78%", "Kalau mau sekalian menginap",
              'Pesta usai,<br><em>tinggal pulang ke bungalow.</em>',
              "Bangun di pagi pertama 2027 dengan laut tenang di depan teras. Tanyakan bungalow yang masih kosong lewat WhatsApp."))
# 10 · CTA lembut
T.append(f'''<div class="t" id="bbq-10"><div style="position:absolute;inset:36px;border:1.5px solid rgba(138,95,72,.4)"></div>
  <div class="ph" style="left:84px;right:84px;top:84px;height:420px"><img src="{P['bulan']}" style="object-position:50% 36%" alt=""><img class="lg" src="{LOGO_D}" style="width:170px" alt=""></div>
  <div style="position:absolute;left:84px;right:84px;top:540px;text-align:center">
    <div style="font-weight:800;font-size:21px;letter-spacing:.3em;text-transform:uppercase;color:#C0592C">Tempatnya untuk 100 orang</div>
    <div class="emb" style="font-family:'Playfair Display',serif;font-size:74px;line-height:1.08;margin-top:14px">Kami simpan satu kursi<br><em style="color:#A0603E">untukmu, ya.</em></div>
    <div style="font-family:'Playfair Display',serif;font-size:54px;margin-top:26px"><i style="color:#A0603E">WhatsApp</i> {WA}</div>
    <div style="font-size:24px;line-height:1.5;color:#4A3426;margin-top:10px">DP 50%, sisanya di lokasi · pesan sampai 29 Desember</div>
    <div class="list" style="margin-top:22px;border-top:1.5px solid rgba(138,95,72,.3);text-align:left">
      <div style="font-size:28px;padding-top:16px;padding-bottom:16px"><i style="top:14px">🔖</i>Simpan dulu, biar tidak lupa</div>
      <div style="font-size:28px;padding-top:16px;padding-bottom:16px"><i style="top:14px">👥</i>Tag orang yang ingin kamu ajak ngumpul</div></div></div>
  <div style="position:absolute;left:0;right:0;bottom:66px;text-align:center;font-weight:700;font-size:17px;letter-spacing:.3em;text-transform:uppercase;color:#7A5039">Pantai Sunari · Selayar · <span style="color:#C0592C;letter-spacing:.12em;text-transform:none">#sunarisunsetmoment</span></div></div>''')

(H / "bbq_tahun_baru.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T), "slides")
