"""Feed 2 slide "BBQ Party Tahun Baru", vibe ceria (1080x1350), gaya carousel SunaRi, soft selling.
Foto lama dari katalog (bukan foto BBQ terbaru). Fakta: social/PROMO_TAHUN_BARU.md.
Run: python3 social/build_bbq_ceria.py && node social/render_bbq_ceria.js && python3 social/export_bbq_tahun_baru.py bbq-ceria"""
import pathlib, random
from build_bbq_tahun_baru import grade, FONTS, LOGO, LOGO_D, WA

H = pathlib.Path(__file__).resolve().parent
N = 2
P = {
    "hook":  "../assets/photos/senja/53-afterglow-lampu-gantung-1807.jpg",
    "pesta": grade("acara/02-acara-malam-taman.jpg", .45),
    "teman": "../assets/photos/senja/75-afterglow-dua-sahabat.jpg",
    "ikan":  "../assets/photos/graded/bbq__06-ikan-utuh-berjajar-asap.jpg",
}
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#FBF4EC;color:#45301F}
.emb{text-shadow:0 1.5px 0 rgba(255,255,255,.85),0 2px 4px rgba(90,62,49,.22)}
.sh{text-shadow:0 3px 18px rgba(0,0,0,.45)}
.bt{position:absolute;left:64px;right:64px;bottom:50px;display:flex;justify-content:space-between;font-weight:700;font-size:18px;letter-spacing:.26em;text-transform:uppercase;color:#7A5039;padding-top:16px;border-top:1.5px solid rgba(138,95,72,.3)}
.bt .h{color:#C0592C;letter-spacing:.12em;text-transform:none}
.ph{position:absolute;border-radius:22px;overflow:hidden;box-shadow:0 12px 30px rgba(90,62,49,.18);background:#1d1510}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.chip{display:inline-flex;align-items:center;gap:10px;padding:14px 22px;border-radius:999px;font-weight:700;font-size:25px;color:#45301F}
.cf{position:absolute;border-radius:50%}
"""


def confetti(seed, n, box, cols, rmin=7, rmax=15):
    """Titik-titik konfeti kecil warna brand, hanya di area kosong (box = x0,y0,x1,y1)."""
    rnd = random.Random(seed); out = []
    for _ in range(n):
        r = rnd.randint(rmin, rmax); x = rnd.randint(box[0], box[2]); y = rnd.randint(box[1], box[3])
        out.append(f'<i class="cf" style="left:{x}px;top:{y}px;width:{r}px;height:{r}px;background:{rnd.choice(cols)};opacity:{rnd.uniform(.55, .95):.2f}"></i>')
    return "".join(out)


BRAND = ["#FF8A5C", "#FDB15D", "#F7A7A1", "#7BA7B6", "#E6C89B"]
T = []
# 01 · hook ceria: afterglow jingga menyala + lampu gantung + tamu bersantai
T.append(f'''<div class="t" id="ceria-01" style="background:#2a160c">
  <img src="{P['hook']}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 58%" alt="">
  <div style="position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(180deg,rgba(40,18,8,.55),rgba(40,18,8,0))"></div>
  <div style="position:absolute;left:0;right:0;bottom:0;height:600px;background:linear-gradient(0deg,rgba(24,12,6,.85),rgba(24,12,6,.35) 60%,rgba(24,12,6,0))"></div>
  {confetti(7, 26, (40, 40, 1030, 300), ["#FDB15D", "#FBF4EC", "#F7A7A1", "#FFD9A0"], 6, 13)}
  <img src="{LOGO_D}" style="position:absolute;left:50%;transform:translateX(-50%);top:62px;width:210px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.45))" alt="">
  <div class="sh" style="position:absolute;left:60px;right:60px;top:170px;text-align:center;color:#FBF4EC">
    <div style="display:inline-block;background:#FBF4EC;color:#C0592C;font-weight:800;font-size:21px;letter-spacing:.26em;text-transform:uppercase;padding:12px 24px;border-radius:999px;text-shadow:none">BBQ Party · 31 Desember 🎉</div>
    <div style="font-family:'Playfair Display',serif;font-size:84px;line-height:1.05;margin-top:26px">Tahun baru,<br><em style="color:#FFE2B0;white-space:nowrap">ramai-ramai di pantai!</em></div></div>
  <div class="sh" style="position:absolute;left:80px;right:80px;bottom:150px;text-align:center;color:#FBF4EC;font-size:31px;line-height:1.5">Bakar ikan &amp; ayam, api unggun, lalu hitung mundur bareng orang-orang tersayang. Yuk, ikut seru-seruan bersama kami.</div>
  <div class="bt" style="color:#FBF4EC;border-top-color:rgba(251,244,236,.4)"><span>SunaRi · Selayar</span><span class="h" style="color:#FDB15D">Geser, ada kabar baik →</span><span>01 / {N:02d}</span></div></div>''')

# 02 · info + CTA, cream ceria dengan kolase foto lama
chips = [("🐟", "Ikan &amp; ayam bakar", "#FFE3D3"), ("💧", "Air mineral", "#DCEBF0"),
         ("🔥", "Api unggun", "#FFE9C9"), ("⏳", "Hitung mundur 2027", "#FBE0DD")]
T.append(f'''<div class="t" id="ceria-02">
  {confetti(3, 18, (30, 30, 1040, 70), BRAND)}{confetti(5, 10, (30, 1150, 1040, 1190), BRAND)}
  <div class="ph" style="left:60px;top:84px;width:600px;height:520px"><img src="{P['pesta']}" style="object-position:50% 52%" alt="">
    <img src="{LOGO_D}" style="position:absolute;left:24px;top:22px;width:170px;height:auto;filter:drop-shadow(0 2px 8px rgba(0,0,0,.55))" alt=""></div>
  <div class="ph" style="left:684px;top:84px;width:336px;height:248px"><img src="{P['teman']}" style="object-position:40% 70%" alt=""></div>
  <div class="ph" style="left:684px;top:356px;width:336px;height:248px"><img src="{P['ikan']}" style="object-position:50% 62%" alt=""></div>
  <div style="position:absolute;left:64px;right:64px;top:640px;font-weight:800;font-size:21px;letter-spacing:.3em;text-transform:uppercase;color:#C0592C">Ajak keluarga &amp; sahabatmu</div>
  <div class="emb" style="position:absolute;left:64px;right:64px;top:678px;font-family:'Playfair Display',serif;font-size:66px;line-height:1.08">Cukup Rp70.000,<br><em style="font-style:italic;color:#A0603E">sudah bisa ikut seru-seruan.</em></div>
  <div style="position:absolute;left:64px;right:64px;top:845px;display:flex;flex-wrap:wrap;gap:14px">{"".join(f'<span class="chip" style="background:{b}">{e} {t}</span>' for e, t, b in chips)}</div>
  <div style="position:absolute;left:64px;right:64px;top:1000px;font-size:25px;line-height:1.5;color:#4A3426">Kamis, 31 Desember · 20.00–01.00 WITA · dewasa &amp; anak harganya sama · terbuka untuk umum</div>
  <div style="position:absolute;left:64px;right:64px;top:1088px;display:flex;align-items:center;justify-content:space-between;background:#fff;border-radius:20px;padding:18px 26px;box-shadow:0 8px 22px rgba(90,62,49,.1);border-left:8px solid #FF8A5C">
    <div><div style="font-weight:800;font-size:17px;letter-spacing:.22em;text-transform:uppercase;color:#C0592C">Kabari kami lewat WhatsApp</div>
      <div style="font-size:19px;color:#7A5039;margin-top:4px;white-space:nowrap">DP 50%, sisa di lokasi · s.d. 29 Des · kuota 100 orang</div></div>
    <div style="font-family:'Playfair Display',serif;font-size:44px;white-space:nowrap">{WA}</div></div>
  <div class="bt"><span>SunaRi · Selayar</span><span class="h">Tag teman ngumpulmu 👥</span><span>02 / {N:02d}</span></div></div>''')

(H / "bbq_ceria.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T), "slides")
