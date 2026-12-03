"""Persiapan 20 foto senja 3 Des 2026 (senja/85-102, aktivitas/09-10). Tidak membuat desain.
Langkah: luruskan horizon (yang miring) -> color grading SunaRi (sama dengan grade_senja_cerita.py)
-> simpan versi penuh + crop 4:5 (feed) dan 9:16 (story), subjek di tengah. Foto asli tidak diubah.
Hasil: assets/photos/graded/<folder>__<nama>.jpg, ...__4x5.jpg, ...__9x16.jpg
Sumber: file unggahan resolusi penuh (4000 px) agar crop 9:16 tetap >= 1080 px; tanpa itu dipakai file 2400 px di repo.
Run: python3 social/prep_foto_3des.py [folder_unggahan]"""
import math, pathlib, sys
from PIL import Image, ImageOps
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import grade_senja_cerita as g

R = g.R
# file: (derajat putar, kekuatan grading, pusat-x crop 4:5, pusat-x crop 9:16, batas bawah y (0-1) atau None)
# derajat + = berlawanan jarum jam (mengangkat sisi kanan yang turun)
JOBS = {
    "senja/85-meja-bundar-bingkai-pohon.jpg":   (0,     .55, .45, .46, None),
    "senja/86-kursi-santai-jalur-cahaya.jpg":   (0,     .60, .55, .62, None),
    "senja/87-bar-kayu-tamu-menghadap-laut.jpg":(-2.2,  .50, .58, .60, None),
    "senja/88-siluet-tamu-tirai-matahari.jpg":  (0,     .35, .55, .55, None),
    "senja/89-meja-bundar-tepi-pantai.jpg":     (0,     .65, .45, .45, None),
    "senja/90-kelapa-muda-dan-es-kopi.jpg":     (0,     .55, .62, .62, None),  # crop membuang bungkus rokok di kiri
    "senja/91-matahari-di-balik-awan.jpg":      (0,     .35, .45, .50, None),
    "senja/92-siluet-kayak-tepi-pantai.jpg":    (0,     .40, .60, .62, None),
    "senja/93-tamu-merekam-kayak-a.jpg":        (0,     .40, .48, .45, None),
    "senja/94-tamu-merekam-kayak-b.jpg":        (0,     .40, .52, .52, None),
    "senja/95-awan-jingga-a-frame-potret.jpg":  (0,     .50, .45, .45, None),
    "senja/96-awan-jingga-a-frame-kelapa.jpg":  (0,     .50, .48, .48, None),
    "senja/97-siluet-menarik-kayak.jpg":        (0,     .40, .55, .57, None),
    "senja/98-makan-senja-lampu-gantung-a.jpg": (1.45,  .40, .50, .47, None),
    "senja/99-makan-senja-taman-kelapa.jpg":    (0,     .40, .48, .45, None),
    "senja/100-bingkai-daun-afterglow.jpg":     (0,     .40, .50, .55, None),
    "senja/101-makan-senja-lampu-gantung-b.jpg":(1.25,  .40, .50, .50, None),
    "senja/102-kursi-santai-afterglow.jpg":     (1.4,   .55, .60, .65, None),
    "aktivitas/09-dayung-kayak-sore.jpg":       (0,     .80, .50, .50, None),
    "aktivitas/10-menarik-kayak-ke-laut.jpg":   (0,     .80, .62, .60, .83),   # buang sampah di garis pantai bawah
}

def level(im, deg):
    if not deg: return im
    W, H = im.size; t = math.radians(abs(deg))
    s = 1 / (math.cos(t) + max(W / H, H / W) * math.sin(t))          # crop terbesar tanpa sudut kosong
    r = im.rotate(deg, Image.BICUBIC, expand=False)
    w, h = int(W * s), int(H * s)
    return r.crop(((W - w) // 2, (H - h) // 2, (W - w) // 2 + w, (H - h) // 2 + h))

def crop(im, ratio, cx, ymax=None):
    W, H = im.size; H2 = int(H * ymax) if ymax else H
    if im.width / H2 > ratio: h = H2; w = int(h * ratio)
    else: w = W; h = int(w / ratio)
    x = int(min(max(cx * W - w / 2, 0), W - w)); y = (H2 - h) // 2 if not ymax else H2 - h
    if W < H and not ymax: y = int(min(max(.55 * H - h / 2, 0), H - h))   # potret: sedikit ke bawah (awan + bungalow)
    return im.crop((x, y, x + w, y + h))

SRC = {  # nama file unggahan 3 Des 2026
    "85": "9d44b98f", "86": "6ac7796e", "87": "ae9e7e6e", "88": "9ef0e1d8", "89": "7c417f25", "90": "31535f07",
    "91": "4dc00615", "09": "2ba279ef", "10": "406adfc3", "92": "4adcf53a", "93": "9dd772a4", "94": "936ec4a1",
    "95": "a9cfdf06", "96": "ed79b2a3", "97": "99eee489", "98": "c6484492", "99": "e20566cb", "100": "6e0c08e7",
    "101": "ef13cfa5", "102": "8668a57a"}

def source(f, src, up):
    if up:
        p = up / f"{src[f.split('/')[1].split('-')[0]]}-image.jpg"
        if p.exists(): return ImageOps.exif_transpose(Image.open(p)).convert("RGB")
    return Image.open(R / f).convert("RGB")

def fit(im, n=2400):
    im = im.copy(); im.thumbnail((n, n), Image.LANCZOS); return im

def run(jobs, src, up=None):
    for f, (deg, s, c45, c916, ymax) in jobs.items():
        tmp = R / "graded" / "_tmp_level.jpg"
        level(source(f, src, up), deg).save(tmp, quality=98)
        # grading memakai fungsi yang sama dengan seri senja sebelumnya, resolusi penuh
        a_name = g.grade(str(tmp.relative_to(R)), s, maxsz=4000)        # -> graded/senja___tmp_level.jpg
        graded = Image.open(R / "graded" / a_name)
        folder, name = f.split("/")
        base = R / "graded" / f"{folder}__{name[:-4]}"
        icc = Image.open(R / f).info.get("icc_profile")
        fit(graded).save(f"{base}.jpg", quality=95, icc_profile=icc)
        fit(crop(graded, 4 / 5, c45, ymax)).save(f"{base}__4x5.jpg", quality=95, icc_profile=icc)
        fit(crop(graded, 9 / 16, c916, ymax)).save(f"{base}__9x16.jpg", quality=95, icc_profile=icc)
        (R / "graded" / a_name).unlink(); tmp.unlink()
        print(base.name, graded.size, Image.open(f"{base}__9x16.jpg").size)

if __name__ == "__main__":
    run(JOBS, SRC, pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None)
