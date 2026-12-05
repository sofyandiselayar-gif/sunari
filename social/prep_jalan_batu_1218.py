"""Grading SunaRi (aturan balance seri) untuk taman/15-jalan-batu-titian-pondok-1218.jpg (5 Des 2026, 12.18 WITA).
Run: python3 social/prep_jalan_batu_1218.py"""
from PIL import Image, ImageEnhance, ImageOps, ImageCms
import numpy as np, pathlib, math
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"; P = R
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
g = grade("taman/15-jalan-batu-titian-pondok-1218.jpg", 0, 0.5, 1.0)
g.save(R / "graded/taman__15-jalan-batu-titian-pondok-1218.png")
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
g.resize((1080, 1920), Image.LANCZOS).save(R / "siap-pakai/taman15-jalan-batu-1218-story-9x16.jpg", quality=98, subsampling=0, icc_profile=icc)
print(g.size)
