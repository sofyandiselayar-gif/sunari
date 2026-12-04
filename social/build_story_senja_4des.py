"""Seri 6 story senja 4 Des 2026 (17.59 - 18.17 WITA), penempatan teks mengikuti referensi.
Run: python3 social/build_story_senja_4des.py && node social/render_story_senja_4des.js && python3 social/export_story_senja_4des.py"""
from PIL import Image, ImageEnhance, ImageOps
import numpy as np, pathlib, math, shutil
ROOT = pathlib.Path(__file__).resolve().parent.parent; P = ROOT / "assets/photos"; OUT = ROOT / "social"
# (id, foto, jam, putar derajat, pusat crop x, kicker, tebal, miring, kecil, top blok, warm)
S = [
 ("s1", "senja/92-gazebo-ayunan-kelapa-1759.jpg", "17.59", 0, .5, "Ide pose", "Mundur sedikit,", "jadi siluet.", "kamera dari rumput, lensa 1x", 640, 1.0),
 ("s2", "senja/93-matahari-bingkai-gazebo-1759.jpg", "17.59", 0, .5, "Ide pose", "Pakai tiang,", "jadi bingkai.", "matahari di tengah frame", 770, 0.6),
 ("s3", "senja/94-kursi-santai-gelas-matahari-1802.jpg", "18.02", 0, .60, "Ide pose", "Rebahan dulu,", "senja menyusul.", "kamera dari belakang kursi", 330, 1.0),
 ("s4", "senja/95-langit-jingga-daun-1810.jpg", "18.10", 0, .36, "Ide foto", "Langitnya saja,", "sudah cukup.", "kamera sejajar cakrawala", 1380, 0.6),
 ("s5", "senja/96-ayunan-siluet-dekat-1817.jpg", "18.17", 1.3, .45, "Ide pose", "Ayun pelan,", "tatap lautnya.", "kamera dari belakang, agak rendah", 470, 0.8),
 ("s6", "senja/97-ayunan-kelapa-blue-hour-1817.jpg", "18.17", 0.9, .5, "Ide pose", "Di tengah,", "kelapa membingkai.", "kamera rendah, lensa lebar", 720, 0.8),
]
TOP = 790  # posisi blok tengah sama di semua story (balance seri)
def grade(src, rot, cx, warm):
    im = ImageOps.exif_transpose(Image.open(P / src)).convert("RGB")
    if rot:
        W, H = im.size; t = math.radians(abs(rot)); s = 1 / (math.cos(t) + max(W/H, H/W) * math.sin(t))
        im = im.rotate(rot, resample=Image.BICUBIC); w, h = int(W*s), int(H*s)
        im = im.crop(((W-w)//2, (H-h)//2, (W-w)//2 + w, (H-h)//2 + h))
    W, H = im.size; tw = int(H * 9 / 16)
    if tw < W:                                                       # potong 9:16, tanpa memperbesar
        x0 = int(min(max(cx*W - tw/2, 0), W - tw)); im = im.crop((x0, 0, x0 + tw, H))
    else:
        th = int(W * 16 / 9); y0 = (H - th)//2; im = im.crop((0, y0, W, y0 + th))
    a = np.asarray(im, float) / 255
    L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
    a = a * (1 + warm*np.array([0.03, 0.0, -0.05]))                  # hangat SunaRi, ringan
    ws = np.clip((0.35-L)/0.35, 0, 1); wh = np.clip((L-0.75)/0.25, 0, 1)
    a = a + ws**1.5 * np.array([0.075, 0.055, 0.040])                # angkat bayangan, cokelat hangat
    a = a * (1 - 0.10*wh)                                             # tahan highlight
    a = np.clip(a, 0, 1) ** 0.95
    m = float((0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2]).mean())   # balance terang antar-story
    tgt = m + 0.6 * (0.31 - m); g = min(max(math.log(tgt) / math.log(m), 0.72), 1.25)
    a = np.clip(a, 0, 1) ** g
    a = np.clip((a - 0.025) / 0.975, 0, 1)                            # hitam tetap pekat, tidak abu-abu
    out = ImageEnhance.Color(Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))).enhance(0.9)
    return ImageEnhance.Contrast(out).enhance(1.03)
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;color:#FBF4EC;margin-bottom:20px}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vt{position:absolute;left:0;right:0;top:0;height:260px;background:linear-gradient(180deg,rgba(40,18,4,.45),rgba(40,18,4,0))}
.vb{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(0deg,rgba(40,18,4,.55),rgba(40,18,4,0))}
.sh{text-shadow:0 2px 14px rgba(40,18,4,.75),0 0 3px rgba(40,18,4,.35)}
.top{position:absolute;left:0;right:0;top:58px;text-align:center;font-size:28px;letter-spacing:.22em;font-weight:400}.top b{font-weight:700}
.rg{position:absolute;left:0;right:0;height:380px;background:radial-gradient(ellipse 60% 45% at 50% 50%,rgba(40,18,4,.42),rgba(40,18,4,0))}
.ref{position:absolute;left:50%;transform:translateX(-50%);white-space:nowrap}
.rk{font-weight:600;font-size:22px;letter-spacing:.5em;text-transform:uppercase;margin-bottom:14px}
.rh{font-family:'Playfair Display',serif;font-size:66px;line-height:1.05}.rh b{font-weight:600}.rh i{font-weight:400;color:#FFE2B8}
.rs{text-align:right;font-weight:400;font-size:28px;margin-top:10px;letter-spacing:.02em}
.ft{position:absolute;left:0;right:0;top:1822px;text-align:center;font-size:26px;font-weight:300;letter-spacing:.04em}.ft b{font-weight:600}
.ft i{font-style:normal;display:inline-block;width:6px;height:6px;border-radius:50%;background:#FDB15D;margin:0 16px 5px}"""
html = ['<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>' + CSS + '</style></head><body>']
for sid, src, jam, rot, cx, k, b, i, sm, top, warm in S:
    g = "graded/" + src.replace("/", "__").replace(".jpg", ".png"); grade(src, rot, cx, warm).save(P / g)
    top = TOP
    html.append(f'''<div class="s" id="{sid}"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg" style="top:{top-95}px"></div>
<div class="top sh">update <b>senja ini.</b></div>
<div class="ref sh" style="top:{top}px"><div class="rk">{k}</div><div class="rh"><b>{b}</b> <i>{i}</i></div><div class="rs">{sm}</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>{jam} WITA</div></div>''')
    print("graded", sid)
html.append('</body></html>'); (OUT / "story_senja_4des.html").write_text("\n".join(html))
