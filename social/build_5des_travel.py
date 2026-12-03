"""Feed 5 Des 2026: "First Time Traveling? Start Here" (10 slide), teks hanya dari gambar referensi pemilik.
Run: python3 social/build_5des_travel.py && node social/render_ig.js social/travel-guide.html social/travel-guide"""
import pathlib
from ig_kit import page, full, framed
H = pathlib.Path(__file__).parent
N = 10; K = "Beginner Travel Guide"; F = "Your Journey Starts Here"
TIPS = [("Choose a <i>safe destination</i>", "senja/113-dua-anak-berjalan-di-jalur-cahaya-1751.jpg", "50% 62%"),
        ("Plan your <i>budget</i>", "graded/senja__91-kopi-crop-feed.jpg", "50% 70%"),
        ("Book flights &amp; <i>stay early</i>", "vip-standard-bungalow/01-eksterior-rumah-panggung.jpg", "50% 50%"),
        ("Pack light <i>&amp; smart</i>", "graded/aktivitas__09-rak-alat-snorkeling-coco-bar-1016-feed.jpg", "50% 45%"),
        ("Keep documents <i>ready</i>", "family-superior-bungalow/08-lantai-atas-meja.jpg", "50% 50%"),
        ("Learn basic <i>local phrases</i>", "graded/baju-adat__01-bergandengan-di-tebing-karang-1722-feed.jpg", "50% 40%"),
        ("Download <i>maps &amp; apps</i>", "bahuluang/12-berjalan-di-pasir-timbul.jpg", "50% 55%"),
        ("Stay aware &amp; <i>trust your instincts</i>", "senja/122-siluet-tamu-dan-matahari-di-air-surut-1757.jpg", "50% 55%"),
        ("Don’t overplan, <i>enjoy the moment</i>", "senja/127-berdua-di-bawah-payung-matahari-bulat-1755.jpg", "50% 50%")]
S = [full("travel-01", "senja/144-pasangan-bergandengan-di-air-surut-1753.jpg", "50% 8%", K,
          'First time traveling?<br><i>Start here.</i>', F, "→", pw=500)]
for n, (t, src, pos) in enumerate(TIPS, start=2):
    S.append(framed(f"travel-{n:02d}", src, pos, f"{n:02d} / {N:02d}", f"{K} · {n - 1:02d}", t, "", K,
                    right=("→" if n < N else F)))
S = [x.replace('<div class="ph">', '<div class="ph" style="height:900px">').replace('top:878px', 'top:1020px').replace('top:918px', 'top:1060px') for x in S]
S = [x.replace('<div class="ph">', '<div class="ph" style="height:900px">').replace('top:878px', 'top:1020px').replace('top:918px', 'top:1060px') for x in S]
(H / "travel-guide.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
