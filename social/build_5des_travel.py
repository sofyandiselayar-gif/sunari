"""Feed 5 Des 2026: "First Time Traveling? Start Here" (10 slide), teks hanya dari gambar referensi pemilik.
Run: python3 social/build_5des_travel.py && node social/render_ig.js social/travel-guide.html social/travel-guide"""
import pathlib
from ig_kit import page, full, framed
H = pathlib.Path(__file__).parent
N = 10; K = "Beginner Travel Guide"; F = "Your Journey Starts Here"
TIPS = [("Choose a <i>safe destination</i>", "pantai/03-pulau-di-seberang.jpg", "50% 60%"),
        ("Plan your <i>budget</i>", "taman/01-meja-di-taman.jpg", "50% 55%"),
        ("Book flights &amp; <i>stay early</i>", "vip-superior-bungalow/01-eksterior-a-frame.jpg", "50% 50%"),
        ("Pack light <i>&amp; smart</i>", "bahuluang/05-kapal-menuju-pulau.jpg", "50% 62%"),
        ("Keep documents <i>ready</i>", "superior-bungalow/06-meja-rias.jpg", "50% 50%"),
        ("Learn basic <i>local phrases</i>", "graded/baju-adat__02-salam-di-depan-tebing-karang-1723.jpg", "50% 45%"),
        ("Download <i>maps &amp; apps</i>", "polassi-tambolongan/07-punggung-bukit-nane-dan-teluk.jpg", "50% 50%"),
        ("Stay aware &amp; <i>trust your instincts</i>", "graded/bahuluang__19-memandang-laut-dari-bukit.jpg", "50% 50%"),
        ("Don’t overplan, <i>enjoy the moment</i>", "senja/148-afterglow-jingga-lampu-dan-kelapa-1807.jpg", "50% 62%")]
S = [full("travel-01", "senja/144-pasangan-bergandengan-di-air-surut-1753.jpg", "50% 8%", K,
          'First time traveling?<br><i>Start here.</i>', F, "→", pw=500)]
for n, (t, src, pos) in enumerate(TIPS, start=2):
    S.append(framed(f"travel-{n:02d}", src, pos, f"{n:02d} / {N:02d}", f"{K} · {n - 1:02d}", t, "", K,
                    right=("→" if n < N else F)))
S = [x.replace('<div class="ph">', '<div class="ph" style="height:900px">').replace('top:878px', 'top:1020px').replace('top:918px', 'top:1060px') for x in S]
(H / "travel-guide.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
