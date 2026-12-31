"""Story malam tahun baru untuk semua foto yang tersisa, gaya simpel. Dari konten-system/: python3 <folder>/build.py && node <folder>/render.js
Foto berwajah ditulis ke folder "-orang" (lokal, JANGAN di-commit sebelum ada izin di data/izin.md)."""
import math, random, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter, ImageOps
H = Path(__file__).resolve().parent; K = H.parents[1]; sys.path.insert(0, str(K / "scripts"))
from edit_foto import PRESET, koreksi
from warna import ke_srgb, simpan
M = K / "mentah/2026-12-malam-tahun-baru-2"
# nama, (x, y, lebar) potongan 9:16 dalam pecahan foto, posisi teks, baris 1, baris 2
AMAN = [("1919-ikan-segar", (.2, .12, .66), "atas", "Ikannya dulu,", "baru apinya."),
        ("1924-bakaran-dekat", (0, 0, 1), "atas", "Sebentar lagi", "matang."),
        ("2101-ikan-bakar", (0, 0, 1), "atas", "Hangat", "dari panggangan.")]
F = (0, 0, 1)
ORANG = [("2006-prasmanan-kaos-biru", F, "atas", "Ada sayur,", "ada ikan bakar."),
         ("2006-panggangan-siluet", F, "atas", "Asapnya naik,", "piringnya siap."),
         ("2008-gazebo-dari-taman", F, "atas", "Cahayanya hangat", "dari kejauhan."),
         ("2010-prasmanan-asap", F, "atas", "Ramai-ramai", "di satu meja."),
         ("2030-anak-makan-bersama", F, "atas", "Yang kecil", "makan lahap."),
         ("2031-obrolan-tepi-pantai", (.15, 0, .81), "atas", "Selalu ada", "yang diceritakan."),
         ("2033-berdua-dari-belakang", F, "atas", "Mengintip", "menu malam ini."),
         ("2033-berdua-meja-air", F, "atas", "Ngobrol dulu,", "makan kemudian."),
         ("2034-kaos-oranye-sajikan", F, "bawah", "Baru diangkat,", "langsung disajikan."),
         ("2043-gazebo-hijab-pink", F, "atas", "Lampunya hangat,", "malamnya tenang."),
         ("2101-makan-berdua", (.27, .14, .73), "atas", "Suapan-suapan", "terakhir 2026."),
         ("2111-ambil-makan-berempat", F, "atas", "Kumpul dulu", "di meja ini."),
         ("2111-meja-prasmanan-lebar", F, "atas", "Meja panjang,", "malam panjang."),
         ("2112-ambil-makan-kaos-hitam", F, "atas", "Piring pertama,", "belum terakhir."),
         ("2112-meja-bar-panggangan", F, "atas", "Kembang apinya", "sudah curi start.")]

def bara(im):  # bara terekam magenta oleh sensor HP: geser rona ke jingga, isi foto tetap
    h = np.array(im.convert("HSV")).astype(float); r = h[..., 0] * 360 / 255
    m = np.clip((h[..., 1] - 100) / 35, 0, 1) * np.clip((h[..., 2] - 22) / 22, 0, 1) * np.clip((r - 262) / 12, 0, 1) * np.clip((352 - r) / 8, 0, 1)
    m = Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(2)); h[..., 0] = 20 * 255 / 360
    return Image.composite(Image.fromarray(h.astype("uint8"), "HSV").convert("RGB"), im, m)

R = random.Random(27); g = []
for n, k in ((18, 1), (9, .56)):  # satu kembang api tipis (ilustrasi grafis)
    for i in range(n):
        a = 2 * math.pi * i / n + R.uniform(-.06, .06); r = 128 * k * R.uniform(.9, 1.06); c, s = math.cos(a), math.sin(a)
        g.append(f'<path d="M{905+c*r*.2:.1f} {165+s*r*.2:.1f}L{905+c*r:.1f} {165+s*r:.1f}" stroke="#FFC65C" stroke-width="2.4" stroke-linecap="round"/><circle cx="{905+c*r:.1f}" cy="{165+s*r:.1f}" r="3.6" fill="#FFF0CF"/>')
SVG = f'<svg class="a" viewBox="0 0 1080 1920" style="filter:drop-shadow(0 0 7px rgba(255,180,80,.75))">{"".join(g)}</svg>'
f = "../../brand/fonts/montserrat-latin-"
CSS = f"@font-face{{font-family:MS;font-weight:700;src:url({f}700-normal.woff2)}}" + """
@font-face{font-family:PO;src:url(../2026-12-31-malam-tahun-baru-kamar-countdown/font/poiret-one-latin-400-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;color:#FFF3E2}
.bg,.v,.a{position:absolute;inset:0;width:1080px;height:1920px}
.t{position:absolute;left:72px;white-space:nowrap;text-shadow:0 2px 16px rgba(20,8,10,.75),0 0 4px rgba(20,8,10,.45)}
.k{font:700 27px MS;letter-spacing:.14em;color:#FFD36E}
.p{font:96px/1.12 PO;-webkit-text-stroke:2.6px currentColor}.p b{font-weight:400;color:#FFC65C}
"""
for folder, isi in ((H, AMAN), (H.parent / (H.name + "-orang"), ORANG)):
    x = ""
    for i, (nama, (cx, cy, w), pos, b1, b2) in enumerate(isi, 1):
        im = Image.open(next((K / "mentah").glob(f"2026-12-malam-tahun-baru*/31des-{nama}.jpg"))); im = ke_srgb(ImageOps.exif_transpose(im).convert("RGB"), im.info.get("icc_profile"))
        W, T = im.size; im = im.crop((int(cx * W), int(cy * T), int((cx + w) * W), int(cy * T + w * W * 16 / 9)))
        if nama.startswith("1924") or "membalik" in nama: im = bara(im)
        if "membalik" in nama: im = im.point(lambda v: round(255 * (v / 255) ** .72))  # foto gelap, diterangkan
        simpan(koreksi(ImageOps.fit(im, (2160, 3840), Image.LANCZOS), PRESET["sunset"], .35), folder / f"edit/{i:02d}.jpg")
        v = "180deg,rgba(18,10,20,.82) 0%,rgba(18,10,20,.7) 20%,rgba(18,10,20,.3) 31%,rgba(18,10,20,0) 40%" if pos == "atas" else \
            "0deg,rgba(18,10,20,.93) 0%,rgba(18,10,20,.84) 24%,rgba(18,10,20,.4) 35%,rgba(18,10,20,0) 44%),linear-gradient(180deg,rgba(18,10,20,.62) 0%,rgba(18,10,20,0) 20%"
        # digeser dan dikecilkan agar tidak menutupi kepala orang di belakang
        kf = SVG.replace('style="', 'style="transform-origin:0 0;transform:translate(26px,40px) scale(.75);') if "oranye" in nama else SVG
        y = 262 if pos == "atas" else 1290
        x += f'<div class="s" id="s{i:02d}"><img class="bg" src="edit/{i:02d}.jpg"><div class="v" style="background:linear-gradient({v})"></div>{kf}<div class="t k" style="top:{y}px">MALAM TAHUN BARU DI SUNARI</div><div class="t p" style="top:{y+48}px">{b1}<br><b>{b2}</b></div></div>'
    (folder / "story.html").write_text(f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{CSS}</style><body>{x}</body></html>')
