"""Menajamkan foto story di ukuran akhir (1080x1920): edit/NN.jpg -> edit-tajam/NN.jpg. Hanya kecerahan, warna tetap."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image
O = Path(__file__).resolve().parent.parent
def blur(y, r):  # Gauss terpisah dengan numpy, presisi desimal
    n = int(3 * r + 1); k = np.exp(-.5 * (np.arange(-n, n + 1) / r) ** 2).astype(np.float32); k /= k.sum()
    for ax in (0, 1):
        q = np.pad(y, [(n, n) if i == ax else (0, 0) for i in (0, 1)], mode="reflect"); L = y.shape[ax]
        y = sum(w * (q[i:i + L] if ax == 0 else q[:, i:i + L]) for i, w in enumerate(k))
    return y
def satu(p):
    im = Image.open(p); icc = im.info.get("icc_profile")
    y, cb, cr = im.convert("RGB").resize((1080, 1920), Image.LANCZOS).convert("YCbCr").split()
    y = np.asarray(y, np.float32); b1, b2, b30 = blur(y, 1.0), blur(y, 2.2), blur(y, 30)
    halus = blur(np.abs(y - b2), 4)                                   # kekuatan detail di sekitar titik
    m = np.clip((halus - 1.0) / 2.5, 0, 1) * np.clip((b2 - 10) / 45, .15, 1) * np.clip(1.25 - halus / 22, .45, 1)  # yang sudah tajam cukup sedikit; area polos/gelap: jangan tajamkan bintik
    d = 1.25 * (y - b1) + .55 * (y - b2)
    d = np.clip(d, -26, 22)                                          # cegah garis putih di tepi
    h = y * (1 - .35 * (1 - m)) + b1 * .35 * (1 - m) + d * m + np.clip(.16 * (b2 - b30), -14, 14)
    o = Image.merge("YCbCr", (Image.fromarray(np.clip(h, 0, 255).astype(np.uint8)), cb, cr)).convert("RGB")
    q = p.parent.parent / "edit-tajam" / p.name; q.parent.mkdir(exist_ok=True)
    o.save(q, quality=97, subsampling=0, **({"icc_profile": icc} if icc else {}))
if __name__ == "__main__":
    F = [p for n in ("suasana", "cerita", "semua-foto") for o in ("", "-orang") for p in sorted((O / f"2026-12-31-{n}-malam-tahun-baru-story{o}/edit").glob("*.jpg"))]
    with ProcessPoolExecutor(3) as e: list(e.map(satu, F))
    print(len(F), "foto ditajamkan")
