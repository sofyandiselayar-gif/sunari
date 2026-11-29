"""Menyiapkan 20 foto resort Oktober 2026 (Galaxy S24 Ultra, 21–31 Okt) sebagai bahan konten (TANPA desain/teks).
  1. Salinan repo (maks. 2400 px, tanpa EXIF) ke folder kategori. Foto asli memuat cap "Sunari Beach Resort Selayar
     + tanggal" di kanan bawah (y 3711–3841 dari 4000 px): semua crop feed/story dijaga di atas cap ini.
  2. Cakrawala diluruskan bila miring >= 0,3° (diukur pada garis laut; foto interior dicek lewat tiang tegak).
  3. Grading SunaRi: siang dilembutkan & dihangatkan, sore keemasan dibuat ringan, kayu jati tidak dibuat makin oranye.
  4. Crop feed 4:5 (1620x2025) & story 9:16 (1440x2560) dari file asli 2252x4000, objek utama diutamakan.
Hasil -> assets/photos/graded/<folder>__<nama>{,-feed,-story}.jpg. Run: python3 social/siapkan_foto_oktober.py"""
import math, pathlib
import numpy as np
from PIL import Image
from siapkan_foto_29nov import grade
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"
ASLI = pathlib.Path("/root/.claude/uploads/e742c1fe-1dd5-51bc-b4d0-e841196f6d48")
STAMP_TOP = 3711                                  # tepi atas cap tanggal pada file asli 4000 px

# id asli, file repo (None = sudah ada), sudut (+ = putar berlawanan jarum jam), (s, warm, osat), feed cy, simpan versi utuh?
SIANG, SORE, KAYU = (.60, .6, 1.0), (.40, .3, 0.0), (.50, .4, -1.0)
JOBS = [
 ("3b1c350c", "aktivitas/09-rak-alat-snorkeling-coco-bar-1016", 0.0, SIANG, .57),
 ("dae57f7f", "pantai/08-dua-kursi-meja-bawah-ketapang-1015", 0.76, SIANG, .57),
 ("9528b638", "resto/06-meja-bar-coco-bar-1017", 0.0, KAYU, .57),
 ("c0570343", "taman/13-pohon-kelapa-dari-bawah-1018", 0.0, SIANG, .50),
 ("7009fa1e", "pantai/09-meja-kursi-kano-pelampung-1015", 0.64, SIANG, .57),
 ("7ac40887", "pantai/10-kursi-santai-dan-resto-tepi-pantai-1014", 0.65, SIANG, .55),
 ("ae1f54a8", "senja/92-matahari-di-balik-ketapang-dayung-1649", 0.50, SORE, .45),
 ("a4b4c86a", "senja/93-kelapa-muda-dan-ayunan-1649", 0.82, SORE, .45),
 ("dfb2a3ab", "senja/94-ketapang-dayung-pelampung-kano-1649", -0.39, SORE, .45),
 ("7677b940", "senja/95-meja-kursi-kano-matahari-1650", 0.49, SORE, .55),
 ("b00ff380", "senja/96-dua-kursi-santai-menghadap-matahari-1650", 0.0, SORE, .53),
 ("3023acfe", "resto/07-kursi-santai-dan-pendopo-tirai-1507", 0.0, KAYU, .55),
 ("829916d8", "pantai/05-kursi-santai-dan-kayak", 0.0, SIANG, .57),       # sama dengan pantai/05 yang sudah ada
 ("b2470cbf", "resto/08-pendopo-atap-rumbia-meja-kayu-1452", 0.0, KAYU, .45),
 ("a8d232d2", "resto/09-jalan-bintang-dan-meja-tepi-laut-1454", 0.0, KAYU, .57),
 ("a14e663d", "pantai/11-meja-bundar-dan-palem-tepi-pantai-1549", -0.57, SORE, .57),
 ("bb349f1e", "pantai/12-teras-coco-bar-menghadap-laut-1548", -0.81, SORE, .57),
 ("87964603", "pantai/13-pantai-pasir-dan-kelapa-muda-1548", 0.77, SORE, .50),
 ("ad0fe046", "resto/10-meja-panjang-tirai-menghadap-laut-1638", 0.52, KAYU, .55),
 ("d2758b81", "resto/11-meja-panjang-kayu-menuju-laut-1637", 0.0, SORE, .57),
]

def straighten(im, deg):
    """Putar & potong tepi miring. Mengembalikan gambar + offset/skala untuk memetakan posisi cap tanggal."""
    W, H = im.size
    if not deg: return im, 0, 0
    t = math.radians(abs(deg)); k = min(W / (W * math.cos(t) + H * math.sin(t)), H / (W * math.sin(t) + H * math.cos(t)))
    w, h = int(W * k), int(H * k); x, y = (W - w) // 2, (H - h) // 2
    return im.rotate(deg, resample=Image.BICUBIC).crop((x, y, x + w, y + h)), x, y

def run():
    for orig, name, deg, (s, warm, osat), fcy in JOBS:
        src = Image.open(ASLI / f"{orig}-image.jpg").convert("RGB"); W0, H0 = src.size
        master = R / f"{name}.jpg"
        if not master.exists():
            m = src.copy(); m.thumbnail((2400, 2400), Image.LANCZOS); m.save(master, quality=92, optimize=True)
        im, ox, oy = straighten(src, deg)
        g = Image.fromarray((np.clip(grade(np.asarray(im, float) / 255, s, 0.0, warm, osat), 0, 1) * 255).astype(np.uint8))
        W, H = g.size
        # batas bawah aman: tepi atas cap, digeser offset crop & pergeseran rotasi (<= jarak ke pusat x sin(sudut)), + margin 30 px
        limit = STAMP_TOP - oy - abs(math.sin(math.radians(deg))) * 2300 - 30
        fh = round(W * 5 / 4); ft = min(max(round(fcy * H - fh / 2), 0), round(limit - fh))
        feed = g.crop((0, ft, W, ft + fh))
        sh = min(H, round(limit)); sw = round(sh * 9 / 16)
        if sw > W: sw = W; sh = round(sw * 16 / 9)
        sx = (W - sw) // 2; story = g.crop((sx, 0, sx + sw, sh))
        base = R / "graded" / name.replace("/", "__")
        if name != "pantai/05-kursi-santai-dan-kayak":          # versi utuh lama dipakai desain lain: jangan ditimpa
            full = g.crop((0, 0, W, round(limit))); full.thumbnail((2400, 2400), Image.LANCZOS)
            full.save(f"{base}.jpg", quality=94, optimize=True)
        feed.resize((1620, 2025), Image.LANCZOS).save(f"{base}-feed.jpg", quality=94, optimize=True)
        story.resize((1440, 2560), Image.LANCZOS).save(f"{base}-story.jpg", quality=94, optimize=True)
        print(f"{name.split('/')[-1][:46]:46s} lurus {deg:+.2f}°  feed y{ft}-{ft + fh}  story {sw}x{sh}  batas {limit:.0f}")

if __name__ == "__main__":
    run()
