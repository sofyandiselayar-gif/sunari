"""Feed carousel menyambung 6 slide: "Geser Pelan-pelan" tema senja (ide no. 1, daftar ide baru), jam dari data kamera.
Latar: kanvas foto 2x dari social/siapkan_geser_pelan.py (foto grade SunaRi di atas krem), digeser per slide supaya menyambung.
Teks hanya di ruang krem (slide 6: di atas langit & pasir dengan bayangan lembut), tidak menimpa subjek.
Run: python3 social/siapkan_geser_pelan.py && python3 social/build_geser_pelan.py
     node social/render_ig.js social/geser-pelan.html social/geser-pelan/render
     python3 social/export_1080.py --tanggal geser-pelan social/geser-pelan/render/*.png"""
import pathlib
from ig_kit import FONTS, LOGO_D, WA
H = pathlib.Path(__file__).parent
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#F7EFE6;color:#5A3E31}
.kv{position:absolute;top:0;height:1350px;width:6480px;max-width:none}
.k{position:absolute;font-weight:600;font-size:22px;letter-spacing:.26em;text-transform:uppercase;color:#A0623F}
.h{position:absolute;font-family:'Playfair Display',serif;line-height:1.08;color:#4A3226}.h i{color:#B0704B}
.b{position:absolute;font-size:27px;line-height:1.45;color:#5A3E31}
.gs{position:absolute;font-weight:600;font-size:20px;letter-spacing:.24em;text-transform:uppercase;color:#A0623F}
.jam{position:absolute;text-align:center;width:230px}
.jam b{display:block;font-family:'Playfair Display',serif;font-weight:400;font-size:76px;color:#B0704B;line-height:1}
.jam span{display:block;margin-top:10px;font-weight:600;font-size:18px;letter-spacing:.3em;color:#A0623F}
.jam em{display:block;margin-top:26px;font-family:'Playfair Display',serif;font-size:30px;line-height:1.3;color:#5A3E31}
.sh6{position:absolute;inset:0;background:linear-gradient(180deg,rgba(30,18,10,.62) 0%,rgba(30,18,10,.42) 28%,rgba(30,18,10,.12) 44%,rgba(30,18,10,0) 56%)}
.w{color:#FBF4EC;text-shadow:0 2px 14px rgba(30,18,10,.55)}.w.k{color:#FDB15D}.w i{color:#FDB15D}
.lg{position:absolute;width:230px;filter:drop-shadow(0 2px 10px rgba(30,18,10,.8))}
.wa{position:absolute;display:inline-block;padding:14px 30px;border-radius:40px;background:linear-gradient(90deg,#FDB15D,#FF8A5C);color:#3A2418;font-weight:600;font-size:26px;letter-spacing:.04em}"""
KV = "../social/geser-pelan/kanvas-2x.jpg"
def sl(i, isi):
    return f'<div class="t" id="geser-pelan-0{i}"><img class="kv" src="geser-pelan/kanvas-2x.jpg" style="left:{-(i-1)*1080}px" alt="">{isi}</div>'
S = [
 sl(1, '''<div class="k" style="left:72px;top:84px">Pantai Sunari · Selayar</div>
  <div class="h" style="left:72px;top:126px;font-size:66px">Geser pelan-pelan,<br><i>ikuti senjanya.</i></div>
  <div class="gs" style="left:72px;top:1300px">17.44 · Dari teras kamar &rarr;</div>'''),
 sl(2, '''<div class="k" style="left:250px;top:1030px">17.48</div>
  <div class="h" style="left:250px;right:72px;top:1070px;font-size:52px">Taman ikut <i>berwarna jingga.</i></div>
  <div class="b" style="left:250px;right:72px;top:1150px">Bougenvil, deretan kelapa, dan matahari<br>di ujung jalan.</div>'''),
 sl(3, '''<div class="k" style="left:280px;top:150px">17.49</div>
  <div class="h" style="left:280px;right:72px;top:190px;font-size:52px">Jalur cahaya <i>di atas laut.</i></div>
  <div class="b" style="left:280px;right:72px;top:262px">Payung dan kursi kayu menunggu di tepi pantai.</div>'''),
 sl(4, '''<div class="k" style="left:160px;top:1150px">17.52</div>
  <div class="h" style="left:160px;top:1190px;font-size:50px">Dua gelas teh, <i>matahari merah.</i></div>'''),
 sl(5, '''<div class="jam" style="left:760px;top:470px"><b>17.53</b><span>WITA</span><em>Setengah matahari sudah di balik cakrawala.</em></div>'''),
 sl(6, f'''<div class="sh6"></div><img class="lg" src="{LOGO_D}" style="left:72px;top:72px" alt="">
  <div class="k w" style="left:72px;top:250px">18.07 · Afterglow</div>
  <div class="h w" style="left:72px;top:292px;font-size:64px">Langit belum<br><i>selesai bercerita.</i></div>
  <div class="wa" style="left:72px;top:460px">WhatsApp {WA}</div>'''),
]
html = f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(S)}</body></html>'
(H / "geser-pelan.html").write_text(html, encoding="utf-8"); print("ok", len(S))
