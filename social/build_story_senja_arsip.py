"""Story arsip senja: 4 Des 2026 18.01 (a1) & 3 Des 2026 18.14 (a2) & 5 Des 2026 18.06 (a3, kamera Nikon), gaya & balance sama dengan seri 5 Des.
Run: python3 social/build_story_senja_arsip.py && node social/render_story_senja_arsip.js && python3 social/export_story_senja_arsip.py"""
from PIL import Image, ImageEnhance, ImageOps
import numpy as np, pathlib, math, shutil
ROOT = pathlib.Path(__file__).resolve().parent.parent; P = ROOT / "assets/photos"; OUT = ROOT / "social"
# (id, foto, jam, putar derajat, pusat crop x, kicker, tebal, miring, kecil, top blok, warm)
S = [
 ("a1", "senja/106-tamu-topi-tirai-matahari-4des-1801.jpg", "18.01", 0, .50, "Ide pose", "Menyamping sedikit,", "jadi siluet.", "kamera dari belakang, matahari di kanan", 560, 0.5),
 ("a2", "senja/107-gazebo-kelapa-langit-merah-3des-1814.jpg", "18.14", 0, .55, "Ide foto", "Dari meja,", "pagar ikut masuk.", "lensa 0.6x, cakrawala lurus", None, 0.4),
 ("a3", "senja/108-siluet-bangku-lampu-bambu-5des-1806.jpg", "18.06", 0, .50, "Ide pose", "Duduk sendiri,", "lampu menyala.", "kamera rendah, langit jadi latar", None, 0.4),
 ("a4", "senja/109-dua-tamu-ngobrol-matahari-5des-1758.jpg", "17.58", 0, .52, "Ide pose", "Ngobrol saja,", "biar candid.", "foto dari samping, jangan lihat kamera", 720, 0.4),
]
LABEL = {"a1": ("senja <b>kemarin.</b>", "4 Des"), "a2": ("senja <b>3 Desember.</b>", "3 Des"), "a3": ("senja <b>kemarin.</b>", "5 Des"), "a4": ("senja <b>kemarin.</b>", "5 Des")}  # a1 dibuat 5 Des, a3 dibuat 6 Des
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
def grade_jernih(src, rot, cx, warm):
    """Versi jernih: hitam pekat (tanpa angkat bayangan), warna sedikit lebih hidup, clarity + ketajaman detail."""
    from PIL import ImageFilter
    im = ImageOps.exif_transpose(Image.open(P / src)).convert("RGB")
    W, H = im.size; tw = int(H * 9 / 16)
    if tw < W:
        x0 = int(min(max(cx*W - tw/2, 0), W - tw)); im = im.crop((x0, 0, x0 + tw, H))
    a = np.asarray(im, float) / 255
    a = a * (1 + warm*np.array([0.02, 0.0, -0.03]))
    lo, hi = np.percentile(a.mean(2), [0.5, 99.7]); a = np.clip((a - lo) / (hi - lo), 0, 1)   # hitam pekat, putih bersih
    out = Image.fromarray((a*255).astype(np.uint8))
    out = ImageEnhance.Color(out).enhance(1.06)
    out = out.filter(ImageFilter.UnsharpMask(radius=40, percent=18, threshold=0))   # clarity (kontras lokal)
    return out.filter(ImageFilter.UnsharpMask(radius=1.4, percent=70, threshold=3))  # detail tajam
JERNIH = {"a4"}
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
    g = "graded/" + src.replace("/", "__").replace(".jpg", ".png"); (grade_jernih if sid in JERNIH else grade)(src, rot, cx, warm).save(P / g)
    top = top or TOP  # None = 790; a1 dinaikkan agar matahari & kepala tamu tidak tertutup
    html.append(f'''<div class="s" id="{sid}"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg" style="top:{top-95}px"></div>
<div class="top sh">{LABEL[sid][0]}</div>
<div class="ref sh" style="top:{top}px"><div class="rk">{k}</div><div class="rh"><b>{b}</b> <i>{i}</i></div><div class="rs">{sm}</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>{LABEL[sid][1]} · {jam} WITA</div></div>''')
    print("graded", sid)
html.append('</body></html>'); (OUT / "story_senja_arsip.html").write_text("\n".join(html))
