"""Feed 5 Des 2026: "First Time Traveling? Start Here" (10 slide), teks hanya dari gambar referensi pemilik.
Desain elegan: sampul foto penuh berbingkai garis tipis; tips bergantian A (foto penuh + teks di langit) & B (krem + foto lengkung).
Run: python3 social/build_5des_travel.py && node social/render_ig.js social/travel-guide.html social/travel-guide"""
import pathlib
from ig_kit import page, img, LOGO_D, LOGO
H = pathlib.Path(__file__).parent
N = 10; K = "Beginner Travel Guide"; F = "Your Journey Starts Here"
CSS = """<style>
.inset{position:absolute;inset:34px;border:1.5px solid rgba(251,244,236,.75);pointer-events:none;z-index:3}
.num{font-family:'Playfair Display',serif;font-style:italic;font-size:150px;line-height:1.15;background:linear-gradient(180deg,#FDB15D,#FF8A5C);-webkit-background-clip:text;background-clip:text;color:transparent}
.lbl{font-weight:600;font-size:21px;letter-spacing:.34em;text-transform:uppercase}
.tt{font-family:'Playfair Display',serif;font-size:72px;line-height:1.06}
.pgn{position:absolute;right:76px;bottom:70px;font-weight:600;font-size:19px;letter-spacing:.24em;z-index:4}
.arch{position:absolute;left:190px;width:700px;top:150px;height:760px;border-radius:350px 350px 0 0;overflow:hidden}
.arch-line{position:absolute;left:172px;width:736px;top:132px;height:778px;border-radius:368px 368px 0 0;border:1.5px solid rgba(166,124,100,.55)}
.dvd{display:flex;align-items:center;justify-content:center;gap:14px;margin:18px 0}
.dvd i{display:block;width:60px;height:1px;background:currentColor;opacity:.55}.dvd b{width:8px;height:8px;border-radius:50%;background:#FF8A5C}
</style>"""
def cover():
    return f'''<div class="t" id="travel-01">{img("senja/144-pasangan-bergandengan-di-air-surut-1753.jpg", "50% 0%", "bg")}
  <div class="sh" style="background:linear-gradient(180deg,rgba(40,24,14,.55) 0%,rgba(40,24,14,.1) 38%,rgba(40,24,14,0) 60%,rgba(40,24,14,.45) 100%)"></div><div class="inset"></div>
  <div style="position:absolute;left:0;right:0;top:160px;text-align:center;color:#FBF4EC;text-shadow:0 2px 16px rgba(40,24,14,.5);z-index:4">
    <div class="lbl" style="color:#FDB15D">{K}</div><div class="dvd" style="color:#FBF4EC"><i></i><b></b><i></i></div>
    <div class="tt" style="font-size:84px">First time traveling?<br><i style="color:#FDB15D">Start here.</i></div></div>
  <img src="{LOGO_D}" alt="" style="position:absolute;left:50%;transform:translateX(-50%);top:56px;width:170px;z-index:4">
  <div class="pgn" style="color:#FBF4EC;left:0;right:0;text-align:center;bottom:58px;display:none"></div></div>'''
def a(n, title, src, pos):
    return f'''<div class="t" id="travel-{n:02d}">{img(src, pos, "bg")}
  <div class="sh" style="background:linear-gradient(180deg,rgba(40,24,14,.8) 0%,rgba(40,24,14,.5) 30%,rgba(40,24,14,0) 55%,rgba(40,24,14,0) 82%,rgba(40,24,14,.45) 100%)"></div><div class="inset"></div>
  <div style="position:absolute;left:84px;right:84px;top:92px;color:#FBF4EC;text-shadow:0 2px 16px rgba(40,24,14,.5);z-index:4">
    <div class="num">{n - 1:02d}</div><div class="lbl" style="margin-top:6px;color:#FDB15D">{K}</div>
    <div class="tt" style="margin-top:12px">{title}</div></div>
  <div class="pgn" style="color:#FBF4EC;text-shadow:0 1px 8px rgba(40,24,14,.7)">{n:02d} / {N}</div>
  <div style="position:absolute;left:84px;bottom:70px;font-weight:600;font-size:19px;letter-spacing:.24em;text-transform:uppercase;color:#FBF4EC;text-shadow:0 1px 8px rgba(40,24,14,.7);z-index:4">{F if n == N else "SunaRi · Selayar"}</div></div>'''
def b(n, title, src, pos):
    return f'''<div class="t" id="travel-{n:02d}"><div class="arch-line"></div><div class="arch">{img(src, pos)}</div>
  <div style="position:absolute;left:96px;top:96px" class="num">{n - 1:02d}</div>
  <div style="position:absolute;left:80px;right:80px;top:956px;text-align:center">
    <div class="lbl" style="color:#7A5039">{K}</div><div class="dvd" style="color:#A67C64"><i></i><b></b><i></i></div>
    <div class="tt" style="font-size:68px">{title}</div></div>
  <img src="{LOGO}" alt="" style="position:absolute;left:84px;bottom:52px;width:150px">
  <div class="pgn" style="color:#7A5039">{n:02d} / {N}</div></div>'''
TIPS = [(a, "Choose a <i style='color:#FDB15D'>safe destination</i>", "pantai/03-pulau-di-seberang.jpg", "50% 70%"),
        (b, "Plan your <i>budget</i>", "taman/01-meja-di-taman.jpg", "50% 55%"),
        (a, "Book flights &amp;<br><i style='color:#FDB15D'>stay early</i>", "vip-superior-bungalow/01-eksterior-a-frame.jpg", "60% 60%"),
        (b, "Pack light <i>&amp; smart</i>", "bahuluang/05-kapal-menuju-pulau.jpg", "50% 62%"),
        (a, "Keep documents<br><i style='color:#FDB15D'>ready</i>", "superior-bungalow/06-meja-rias.jpg", "50% 70%"),
        (b, "Learn basic <i>local phrases</i>", "graded/baju-adat__02-salam-di-depan-tebing-karang-1723.jpg", "50% 40%"),
        (a, "Download<br><i style='color:#FDB15D'>maps &amp; apps</i>", "polassi-tambolongan/07-punggung-bukit-nane-dan-teluk.jpg", "60% 50%"),
        (b, "Stay aware &amp; <i>trust your instincts</i>", "graded/bahuluang__19-memandang-laut-dari-bukit.jpg", "48% 50%"),
        (a, "Don’t overplan,<br><i style='color:#FDB15D'>enjoy the moment</i>", "senja/148-afterglow-jingga-lampu-dan-kelapa-1807.jpg", "50% 55%")]
S = [cover()] + [f(n, t, s_, p) for n, (f, t, s_, p) in enumerate(TIPS, start=2)]
(H / "travel-guide.html").write_text(page(S).replace("</head>", CSS + "</head>"), encoding="utf-8")
print("ok", len(S))
