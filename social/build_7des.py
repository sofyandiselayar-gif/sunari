"""Feed & story 7 Des 2026: "Kopi Menghadap Senja" (foto tunggal 4:5 + story 9:16), gaya carousel SunaRi.
Foto: graded/senja__91-meja-kopi-menghadap-senja-1757 (foto tim 29 Nov), di-crop agar tas & kabel di meja keluar frame.
Senja 7 Des ±18.04 WITA. Run: python3 social/build_7des.py && node social/render_ig.js social/kopi-senja.html social/kopi-senja"""
import pathlib
from PIL import Image
from ig_kit import page, img, LOGO_D, WA
H = pathlib.Path(__file__).parent
G = H.parent / "assets/photos/graded"
src = Image.open(G / "senja__91-meja-kopi-menghadap-senja-1757.jpg")
src.crop((0, 60, 1392, 1800)).save(G / "senja__91-kopi-crop-feed.jpg", quality=95)     # 4:5, tanpa tas
src.crop((345, 60, 1325, 1802)).save(G / "senja__91-kopi-crop-story.jpg", quality=95)  # 9:16, tanpa tas & daun gelap di atas
feed = f'''<div class="t" id="kopi-senja">{img("graded/senja__91-kopi-crop-feed.jpg", "50% 50%", "bg")}
  <div class="sh" style="background:linear-gradient(180deg,rgba(40,24,14,.62) 0%,rgba(40,24,14,.2) 32%,rgba(40,24,14,0) 48%,rgba(40,24,14,0) 80%,rgba(40,24,14,.45) 100%)"></div>
  <img class="lg" src="{LOGO_D}" alt=""><div class="fk" style="top:210px">Senin · Pantai Sunari</div>
  <div class="fh" style="top:254px;font-size:84px">Secangkir kopi,<br><i>menghadap senja.</i></div>
  <div style="position:absolute;left:72px;top:450px;font-size:30px;font-weight:500;color:#FBF4EC;text-shadow:0 1px 10px rgba(40,24,14,.6);z-index:2">Seduh pelan. Matahari turun sekitar 18.04 WITA.</div>
  <div style="position:absolute;right:72px;bottom:56px;font-weight:600;font-size:20px;letter-spacing:.24em;text-transform:uppercase;color:#FBF4EC;text-shadow:0 1px 8px rgba(40,24,14,.7);z-index:2">Sore di SunaRi</div></div>'''
story = f'''<div class="t s" id="story-kopi-senja">{img("graded/senja__91-kopi-crop-story.jpg", "50% 50%", "bg")}
  <div class="sh" style="background:linear-gradient(180deg,rgba(40,24,14,.6) 0%,rgba(40,24,14,.2) 34%,rgba(40,24,14,0) 52%)"></div>
  <img class="lg" src="{LOGO_D}" alt=""><div class="fk" style="top:300px">Senja hari ini · ±18.04</div>
  <div class="fh" style="top:344px;font-size:84px">Kopi atau teh,<br><i>saat senja?</i></div>
  <div style="position:absolute;left:72px;top:540px;font-size:28px;font-weight:500;color:#FBF4EC;text-shadow:0 1px 10px rgba(40,24,14,.6)">Pantai Sunari, Selayar · WA {WA}</div></div>'''
(H / "kopi-senja.html").write_text(page([feed, story]), encoding="utf-8")
print("ok")
