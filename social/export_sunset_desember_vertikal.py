"""Versi 9:16 dari carousel "Sunset awal Desember": Instagram Story + postingan foto TikTok (1080x1920).
Slide feed 2x (2160x2700) ditempel utuh di atas latar foto yang sama (blur, digelapkan). Disusun di 2x lalu
diperkecil: Lanczos, unsharp ringan, JPEG q98, 4:4:4, sRGB. Tidak ada pembesaran gambar.
Story : slide skala 1:1, di tengah (aman dari bilah atas/bawah IG).
TikTok: slide 86%, agak ke atas, sisa ruang bawah untuk caption & tombol TikTok.
Run: python3 social/build_sunset_desember.py && node social/render_sunset_desember.js && python3 social/export_sunset_desember_vertikal.py"""
import pathlib, shutil, sys
from PIL import Image, ImageFilter, ImageCms, ImageDraw, ImageEnhance, ImageOps
H = pathlib.Path(__file__).parent; sys.path.insert(0, str(H))
import build_sunset_desember as b
GR = H.parent / "assets/photos/graded"; SRC = H / "sunset-desember" / "_2x"
BG = ["senja__91-matahari-di-balik-awan__4x5.jpg"] + [s[0] for s in b.SL] + ["senja__110-langit-merah-tepi-pantai.jpg"]
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
W, Hh = 2160, 3840

def background(name):
    im = ImageOps.fit(Image.open(GR / name).convert("RGB"), (W // 4, Hh // 4), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(14)).resize((W, Hh), Image.LANCZOS)
    return ImageEnhance.Brightness(im).enhance(.62)

def card(slide, scale):
    if scale != 1: slide = slide.resize((round(2160 * scale), round(2700 * scale)), Image.LANCZOS)
    m = Image.new("L", slide.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *slide.size), radius=44, fill=255)
    return slide, m

def compose(bg, slide, scale, y):
    s, m = card(slide, scale); x = (W - s.width) // 2
    sh = Image.new("L", (W, Hh), 0); sh.paste(m, (x, y + 24)); sh = sh.filter(ImageFilter.GaussianBlur(40))
    out = Image.composite(Image.new("RGB", (W, Hh), (15, 8, 4)), bg, sh.point(lambda v: v * .55))
    out.paste(s, (x, y), m); return out

def save(im, p):
    im = im.resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
    im.save(p, quality=98, subsampling=0, icc_profile=icc, optimize=True)

for d in ("story", "tiktok"): (H / "sunset-desember" / d).mkdir(exist_ok=True)
for i, f in enumerate(sorted(SRC.glob("sd-*.png"))):
    sl = Image.open(f).convert("RGB"); assert sl.size == (2160, 2700); bg = background(BG[i]); n = f.stem[3:]
    save(compose(bg, sl, 1, (Hh - 2700) // 2), H / "sunset-desember" / "story" / f"story-sunset-desember-{n}.jpg")
    save(compose(bg, sl, .86, 440), H / "sunset-desember" / "tiktok" / f"tiktok-sunset-desember-{n}.jpg")
shutil.rmtree(SRC); print("ok", i + 1)
