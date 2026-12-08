"""Versi HD untuk dikirim lewat WhatsApp (dari render 2x, tidak diperbesar).
WhatsApp mengubah PNG jadi JPG dan memperkecil foto biasa; maka file dibuat JPG q95, 4:4:4, sRGB,
sisi panjang <= 4096 px (batas foto HD WhatsApp): feed 2160x2700 (4:5), story/TikTok 2160x3840 (9:16).
Run: python3 social/export_wa_hd.py <paket> <jenis: feed|story|tiktok> <render 2x .png ...>"""
import sys, pathlib
from PIL import Image, ImageCms
OUT = pathlib.Path(__file__).parent / "upload"
SRGB = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
SZ = {"feed": ((2160, 2700), "4:5"), "story": ((2160, 3840), "9:16"), "tiktok": ((2160, 3840), "9:16")}
pkg, kind, files = sys.argv[1], sys.argv[2], sys.argv[3:]
size, ratio = SZ[kind]; gagal = 0
for f in map(pathlib.Path, files):
    im = Image.open(f).convert("RGB")
    if im.size != size: print("GAGAL ukuran", f, im.size); gagal += 1; continue
    dst = OUT / pkg / "whatsapp-hd" / kind / f"{f.stem}-wa-hd.jpg"; dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, "JPEG", quality=95, subsampling=0, optimize=True, progressive=True, icc_profile=SRGB)
    print(f"OK {dst.relative_to(OUT.parent)}  {size[0]}x{size[1]} px · {ratio} · JPG q95 sRGB · {dst.stat().st_size // 1024} KB")
sys.exit(1 if gagal else 0)
