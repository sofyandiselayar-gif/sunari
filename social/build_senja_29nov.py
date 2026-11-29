"""Story "Senja Tadi Sore" (Minggu, 29 Nov 2026), 5 frame 1080x1920 dari foto tim hari itu (senja/85–91, 17.50–17.57).
Run: python3 social/build_senja_29nov.py && node social/render_ig.js social/senja-29nov.html social/senja-29nov"""
import pathlib
from ig_kit import page, img, LOGO_D, WA
H = pathlib.Path(__file__).parent
DATE = "Minggu, 29 November 2026"
def photo_story(id, src, pos, time, line, extra=""):
    return f'''<div class="t s" id="{id}">{img(src, pos, "bg")}
  <div class="sh" style="background:linear-gradient(180deg,rgba(40,24,14,.5) 0%,rgba(40,24,14,0) 22%,rgba(40,24,14,0) 58%,rgba(40,24,14,.75) 86%)"></div>
  <img class="lg" src="{LOGO_D}" alt="">{extra}
  <div style="position:absolute;left:72px;right:72px;bottom:330px;color:#FBF4EC;text-shadow:0 2px 14px rgba(40,24,14,.6);z-index:2">
    <div style="font-family:'Playfair Display',serif;font-size:96px;line-height:1;color:#FDB15D">{time}</div>
    <div style="font-family:'Playfair Display',serif;font-size:52px;line-height:1.15;margin-top:12px">{line}</div></div></div>'''
S = [
 f'''<div class="t s" id="story-senja29-01">{img("senja/86-senja-dibingkai-ketapang-pasangan-1751.jpg", "33% 50%", "bg")}
  <div class="sh" style="background:linear-gradient(180deg,rgba(40,24,14,.55) 0%,rgba(40,24,14,.15) 30%,rgba(40,24,14,0) 50%,rgba(40,24,14,.7) 88%)"></div>
  <img class="lg" src="{LOGO_D}" alt=""><div class="fk" style="top:400px">{DATE}</div>
  <div class="fh" style="top:444px;font-size:96px">Senja<br><i>tadi sore.</i></div>
  <div class="fb" style="bottom:330px"><p>Lima menit di Pantai Sunari, 17.50–17.57 WITA.</p><span>Ketuk →</span></div></div>''',
 photo_story("story-senja29-02", "senja/85-dua-kursi-santai-bawah-ketapang-1750.jpg", "22% 50%", "17.50", 'Dua kursi santai,<br><i>satu senja.</i>'),
 photo_story("story-senja29-03", "senja/87-pasangan-kano-kelapa-muda-1751.jpg", "20% 50%", "17.51", 'Kano sudah menunggu<br><i>di pasir.</i>'),
 f'''<div class="t s" id="story-senja29-04" style="background:#FBF4EC">
  <img class="lg" src="../assets/logo-sunari-color.png" alt="" style="top:110px">
  <div class="ph" style="top:270px;height:620px">{img("senja/91-meja-kopi-menghadap-senja-1757.jpg", "50% 45%")}</div>
  <div class="ph" style="top:926px;height:620px">{img("senja/90-dua-pemuda-menatap-senja-1756.jpg", "50% 40%")}</div>
  <div style="position:absolute;left:72px;right:72px;top:1574px">
    <div style="font-family:'Playfair Display',serif;font-size:44px;line-height:1.15">17.56 · <i style="color:#A67C64">ada yang menunggu dengan kopi, ada yang cukup diam.</i></div></div></div>''',
 f'''<div class="t s" id="story-senja29-05">{img("senja/88-langit-luas-kano-di-air-1751.jpg", "58% 50%", "bg")}
  <div class="sh" style="background:linear-gradient(180deg,rgba(40,24,14,.5) 0%,rgba(40,24,14,.1) 34%,rgba(40,24,14,0) 52%,rgba(40,24,14,.72) 86%)"></div>
  <img class="lg" src="{LOGO_D}" alt=""><div class="fk" style="top:400px">Besok sore</div>
  <div class="fh" style="top:444px;font-size:88px">Senja turun ±18.00.<br><i>Giliranmu?</i></div>
  <div style="position:absolute;left:72px;right:72px;top:660px;font-size:30px;font-weight:500;line-height:1.45;color:#FBF4EC;text-shadow:0 1px 10px rgba(40,24,14,.6);z-index:2">Balas story ini, atau reservasi via<br>WhatsApp <b style="white-space:nowrap">{WA}</b></div></div>''',
]
(H / "senja-29nov.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
