"""Sampul kolase malam tahun baru. Versi aman (12 foto tanpa wajah) -> folder ini; versi semua (36 foto) -> <folder>-orang (lokal)."""
from pathlib import Path
from PIL import Image, ImageFilter
H = Path(__file__).resolve().parent; O = H.parent
f = lambda n, o="": O / f"2026-12-31-{n}-malam-tahun-baru-story{o}/edit"
# (slide, pusat x, pusat y, lebar) sebagai bagian dari foto
AMAN = [(f("suasana"), *a) for a in ((1, .42, .68, .8), (2, .5, .6, .9), (3, .5, .47, 1), (4, .55, .68, .75))] + \
       [(f("cerita"), *a) for a in ((1, .5, .6, .9), (2, .5, .58, .95), (3, .5, .36, .85), (4, .5, .52, .98), (5, .5, .52, .98))] + \
       [(f("semua-foto"), *a) for a in ((1, .52, .62, .9), (2, .55, .55, .9), (3, .5, .5, .98))]
ORANG = [(f("suasana", "-orang"), *a) for a in ((1, .55, .47, .85), (2, .5, .58, .9), (3, .42, .46, .84), (4, .62, .62, .66), (5, .4, .65, .76))] + \
        [(f("cerita", "-orang"), *a) for a in ((1, .42, .53, .8), (2, .52, .57, .9), (3, .5, .5, .98), (4, .5, .6, .98))] + \
        [(f("semua-foto", "-orang"), *a) for a in ((1, .55, .57, .9), (2, .5, .53, .9), (3, .58, .52, .8), (4, .5, .55, .85),
         (5, .62, .26, .62),  # hanya tirai gazebo; anak-anak di foto ini sengaja tidak masuk
         (6, .5, .72, .98), (7, .4, .53, .7), (8, .4, .5, .75), (9, .52, .36, .94), (10, .5, .5, .85), (11, .5, .46, .98),
         (12, .5, .52, .98), (13, .5, .53, .98), (14, .6, .58, .8), (15, .5, .7, .98))]
def ubin(p, no, cx, cy, w, tw, th):
    im = Image.open(p / f"{no:02d}.jpg").convert("RGB"); W, T = im.size
    a = w * W; b = a * th / tw; x = min(max(cx * W - a / 2, 0), W - a); y = min(max(cy * T - b / 2, 0), T - b)
    return im.resize((tw, th), Image.LANCZOS, (x, y, x + a, y + b)).filter(ImageFilter.UnsharpMask(1, 60, 2))
def kolase(isi, kol, bar, kosong, folder):
    G = 6; kv = Image.new("RGB", (1080, 1920), "#140A16"); sel = [(b, k) for b in range(bar) for k in range(kol) if (b, k) not in kosong]
    assert len(sel) == len(isi), (len(sel), len(isi))
    X = [round(i * (1080 + G) / kol) for i in range(kol + 1)]; Y = [round(i * (1920 + G) / bar) for i in range(bar + 1)]
    for (b, k), t in zip(sel, isi): kv.paste(ubin(*t, X[k + 1] - X[k] - G, Y[b + 1] - Y[b] - G), (X[k], Y[b]))
    folder.mkdir(exist_ok=True); (folder / "edit").mkdir(exist_ok=True); kv.save(folder / "edit/kolase.jpg", quality=97, subsampling=0)
A = AMAN; urut = [A[0], A[8], A[4], A[11], A[2], A[10], A[3], A[7], A[5], A[1], A[6], A[9]]
kolase(urut, 3, 5, {(2, k) for k in range(3)}, H)
semua, a, o = [], list(urut), [ORANG[i] for i in (4, 9, 5, 10, 0, 14, 7, 18, 1, 11, 16, 3, 20, 6, 17, 12, 2, 21, 8, 15, 22, 19, 13, 23)]
while a or o:
    semua += o[:1] + a[:1] + o[1:2]; o = o[2:]; a = a[1:]
kolase(semua, 5, 9, {(b, k) for b in (3, 4, 5) for k in (1, 2, 3)}, H.parent / (H.name + "-orang"))
