"""Versi 3:4 (1080x1440) story senja 5 Des s3, 18.05 WITA.
Run: python3 social/build_senja_5des_s3_3x4.py && node social/render_senja_5des_s3_3x4.js && python3 social/export_senja_5des_s3_3x4.py"""
from PIL import Image, ImageEnhance, ImageOps
import numpy as np, pathlib, math, re
ROOT = pathlib.Path(__file__).resolve().parent.parent; P = ROOT / "assets/photos"; D = pathlib.Path(__file__).resolve().parent
def grade(src, rot, cx, warm):
    im = ImageOps.exif_transpose(Image.open(P / src)).convert("RGB")
    if rot:
        W, H = im.size; t = math.radians(abs(rot)); s = 1 / (math.cos(t) + max(W/H, H/W) * math.sin(t))
        im = im.rotate(rot, resample=Image.BICUBIC); w, h = int(W*s), int(H*s)
        im = im.crop(((W-w)//2, (H-h)//2, (W-w)//2 + w, (H-h)//2 + h))
    W, H = im.size; tw = int(H * 3 / 4)
    if tw < W:                                                       # potong 3:4, tanpa memperbesar
        x0 = int(min(max(cx*W - tw/2, 0), W - tw)); im = im.crop((x0, 0, x0 + tw, H))
    else:
        th = int(W * 4 / 3); y0 = (H - th)//2; im = im.crop((0, y0, W, y0 + th))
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
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
CSS = CSS.replace("height:1920px", "height:1440px").replace("top:1822px", "top:1342px")
gp = "graded/senja__100-tamu-siluet-kapal-sunset-1805-3x4.png"
grade("senja/100-tamu-siluet-kapal-sunset-1805.jpg", -0.35, 0.55, 0.6).save(P / gp)
TOP = int(__import__("sys").argv[1]) if len(__import__("sys").argv) > 1 else 330
html = f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<div class="s" id="s3"><img class="bg" src="../assets/photos/{gp}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg" style="top:{TOP-95}px"></div>
<div class="top sh">update <b>senja ini.</b></div>
<div class="ref sh" style="top:{TOP}px"><div class="rk">Ide pose</div><div class="rh"><b>Duduk santai,</b> <i>hadap kapalnya.</i></div><div class="rs">foto dari belakang kursi, jadi siluet</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>18.05 WITA</div></div></body></html>'''
(D / "senja_5des_s3_3x4.html").write_text(html); print("top", TOP)
