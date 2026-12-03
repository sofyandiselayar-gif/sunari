"""Feed 5 Des 2026: "First Time Traveling? Start Here" (10 slide), teks hanya dari gambar referensi pemilik.
Run: python3 social/build_5des_travel.py && node social/render_ig.js social/travel-guide.html social/travel-guide"""
import pathlib
from ig_kit import page, full, framed
H = pathlib.Path(__file__).parent
N = 10; K = "Beginner Travel Guide"; F = "Your Journey Starts Here"
TIPS = [("Choose a <i>safe destination</i>", "senja/113-dua-anak-berjalan-di-jalur-cahaya-1751.jpg", "50% 62%"),
        ("Plan your <i>budget</i>", None, None),
        ("Book flights &amp; <i>stay early</i>", "vip-standard-bungalow/01-eksterior-rumah-panggung.jpg", "50% 50%"),
        ("Pack light <i>&amp; smart</i>", "graded/aktivitas__09-rak-alat-snorkeling-coco-bar-1016-feed.jpg", "50% 45%"),
        ("Keep documents <i>ready</i>", None, None),
        ("Learn basic <i>local phrases</i>", None, None),
        ("Download <i>maps &amp; apps</i>", None, None),
        ("Stay aware &amp; <i>trust your instincts</i>", None, None),
        ("Don’t overplan, <i>enjoy the moment</i>", "senja/127-berdua-di-bawah-payung-matahari-bulat-1755.jpg", "50% 50%")]
S = [full("travel-01", "senja/144-pasangan-bergandengan-di-air-surut-1753.jpg", "50% 8%", K,
          'First time traveling?<br><i>Start here.</i>', F, "→", pw=500)]
for n, (t, src, pos) in enumerate(TIPS, start=2):
    if src is None:   # tips yang tidak perlu gambar: slide teks
        S.append(f'''<div class="t" id="travel-{n:02d}">
  <div style="position:absolute;right:96px;top:96px;font-weight:600;font-size:19px;letter-spacing:.2em;color:#7A5039">{n:02d} / {N:02d}</div>
  <div style="position:absolute;left:0;right:0;top:390px;text-align:center">
    <div style="font-family:'Playfair Display',serif;font-style:italic;font-size:200px;line-height:1;background:linear-gradient(180deg,#FDB15D,#FF8A5C);-webkit-background-clip:text;background-clip:text;color:transparent">{n - 1:02d}</div>
    <div style="font-weight:600;font-size:22px;letter-spacing:.3em;text-transform:uppercase;color:#7A5039;margin-top:40px">{K}</div>
    <div style="display:flex;justify-content:center;align-items:center;gap:14px;margin:26px 0"><i style="width:70px;height:1px;background:#A67C64;opacity:.6"></i><b style="width:9px;height:9px;border-radius:50%;background:#FF8A5C"></b><i style="width:70px;height:1px;background:#A67C64;opacity:.6"></i></div>
    <div style="font-family:'Playfair Display',serif;font-size:82px;line-height:1.1;padding:0 110px">{t.replace("<i>", "<i style='color:#A67C64'>")}</div></div>
  <div class="bt"><span><span class="dot"></span>{K}</span><span>{"→" if n < N else F}</span></div></div>''')
    else:
        S.append(framed(f"travel-{n:02d}", src, pos, f"{n:02d} / {N:02d}", f"{K} · {n - 1:02d}", t, "", K,
                    right=("→" if n < N else F)))
S = [x.replace('<div class="ph">', '<div class="ph" style="height:900px">').replace('top:878px', 'top:1020px').replace('top:918px', 'top:1060px') for x in S]
S = [x.replace('<div class="ph">', '<div class="ph" style="height:900px">').replace('top:878px', 'top:1020px').replace('top:918px', 'top:1060px') for x in S]
(H / "travel-guide.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
