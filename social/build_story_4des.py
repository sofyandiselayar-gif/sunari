"""3 story tambahan 4 Des (kuis liburan), melengkapi Sunset Today & story polling jadi 5 story.
Run: python3 social/build_story_4des.py && node social/render_ig.js social/story-4des.html social/story-4des"""
import pathlib
from ig_kit import page, img, LOGO_D, LOGO, WA
H = pathlib.Path(__file__).parent
SH = "background:linear-gradient(180deg,rgba(40,24,14,.6) 0%,rgba(40,24,14,.15) 32%,rgba(40,24,14,0) 50%,rgba(40,24,14,.35) 100%)"
teaser = f'''<div class="t s" id="story-4des-teaser">{img("senja/114-matahari-merah-menyentuh-laut-1756.jpg", "50% 50%", "bg")}<div class="sh" style="{SH}"></div>
  <img class="lg" src="{LOGO_D}" alt=""><div class="fk" style="top:300px">Malam ini · 19.00</div>
  <div class="fh" style="top:344px;font-size:88px">Sebuah kuis kecil,<br><i>untuk liburanmu.</i></div>
  <div style="position:absolute;left:72px;right:72px;top:600px;font-size:30px;line-height:1.45;font-weight:500;color:#FBF4EC;text-shadow:0 1px 10px rgba(40,24,14,.6)">Lima pertanyaan sederhana untuk menemukan<br>liburan Desember yang paling kamu banget.</div></div>'''
def row(top, letter, name, line, src, pos):
    return f'''<div style="position:absolute;left:72px;right:72px;top:{top}px;display:flex;gap:34px;align-items:center">
    <div style="flex:none;width:400px;height:330px;overflow:hidden;outline:1.5px solid rgba(166,124,100,.6);outline-offset:8px">{img(src, pos)}</div>
    <div><div style="display:flex;align-items:center;gap:16px"><span style="width:64px;height:64px;border-radius:50%;background:linear-gradient(180deg,#FDB15D,#FF8A5C);display:flex;align-items:center;justify-content:center;font-family:'Playfair Display',serif;font-size:36px">{letter}</span>
      <span style="font-family:'Playfair Display',serif;font-size:44px;line-height:1.05">{name}</span></div>
      <div style="font-size:28px;line-height:1.4;margin-top:14px">{line}</div></div></div>'''
tipe = f'''<div class="t s" id="story-4des-tipe">
  <img src="{LOGO}" alt="" style="position:absolute;left:72px;top:110px;width:220px">
  <div class="kick" style="top:290px">Hasil kuis</div><div class="ttl" style="top:330px;font-size:72px">Kamu <i>yang mana?</i></div>
  {row(500, "A", "Si Penjelajah", "Harimu penuh cerita: pulau, kano, ikan bakar.", "bahuluang/12-berjalan-di-pasir-timbul.jpg", "50% 55%")}
  {row(880, "B", "Si Pencari Tawa", "Pantai landai, ayunan, dan meja yang ramai.", "senja/99-keluarga-dan-anak-di-tepi-laut-emas.jpg", "50% 88%")}
  {row(1260, "C", "Si Pelambat", "Kopi, teras, dan senja tanpa terburu&#8209;buru.", "senja/154-payung-dan-kursi-kosong-menghadap-matahari-1751.jpg", "50% 62%")}</div>'''
penutup = f'''<div class="t s" id="story-4des-penutup">{img("senja/130-dua-tamu-di-meja-langit-kuning-1744.jpg", "50% 50%", "bg")}<div class="sh" style="{SH}"></div><div class="sh" style="background:linear-gradient(180deg,rgba(40,24,14,0) 28%,rgba(40,24,14,.5) 40%,rgba(40,24,14,.5) 50%,rgba(40,24,14,0) 58%)"></div>
  <img class="lg" src="{LOGO_D}" alt=""><div class="fk" style="top:640px">Apa pun tipemu</div>
  <div class="fh" style="top:684px;font-size:84px">Senja ini<br><i>menunggumu.</i></div>
  <div style="position:absolute;left:72px;right:72px;top:880px;font-size:30px;line-height:1.45;font-weight:500;color:#FBF4EC;text-shadow:0 1px 10px rgba(40,24,14,.6)">Biar kami siapkan sisanya. Info &amp; reservasi:<br><b style="white-space:nowrap">WA {WA}</b></div></div>'''
(H / "story-4des.html").write_text(page([teaser, tipe, penutup]), encoding="utf-8")
print("ok")
