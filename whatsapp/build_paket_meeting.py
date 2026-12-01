"""Gambar "Paket Meeting" (Half Day, Full Day, Full Day + Dinner) untuk dikirim ke tamu lewat WhatsApp (4:5, 1080x1350).
Data dari dokumen paket meeting milik pemilik (DOC-20261004-WA0003). Foto acara asli 720 px: tiap foto ditampilkan <= 312 px lebar.
Run: python3 whatsapp/build_paket_meeting.py && node social/render_ig.js whatsapp/paket-meeting.html whatsapp/paket-meeting"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "social"))
from ig_kit import FONTS
H = pathlib.Path(__file__).parent
G = "../assets/photos/graded/acara__"
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#FBF4EC;color:#5A3E31}
.lg{position:absolute;right:60px;top:44px;width:190px}
.lab{font-weight:600;font-size:19px;letter-spacing:.24em;text-transform:uppercase;color:#7A5039}
.h{font-family:'Playfair Display',serif;font-size:66px;line-height:1}
.h i,.it{color:#A67C64;font-style:italic}
.sub{font-size:23px;line-height:1.4;margin-top:12px}
.ph{position:absolute;top:246px;width:300px;height:232px;overflow:hidden;outline:1.5px solid rgba(166,124,100,.6);outline-offset:7px}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.cards{position:absolute;left:60px;right:60px;top:550px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.c{position:relative;height:404px;background:#FFFDF9;border:1px solid rgba(166,124,100,.45);border-top:6px solid #FF8A5C;padding:18px 20px}
.c small{display:block;font-weight:600;font-size:16px;letter-spacing:.2em;text-transform:uppercase;color:#7A5039}
.c h3{font-family:'Playfair Display',serif;font-weight:400;font-size:33px;line-height:1.05;margin-top:6px;height:78px}
.c h3 i{color:#A67C64}
.c .tm{display:inline-block;font-size:18px;font-weight:600;background:#F3E6D3;padding:5px 10px;margin-top:2px}
.c .pr{font-family:'Playfair Display',serif;font-size:42px;line-height:1;margin-top:14px}
.c .pr span{display:block;font-family:Montserrat;font-size:18px;font-weight:500;color:#7A5039;margin-top:6px}
.c ul{list-style:none;margin-top:12px;padding-top:10px;border-top:1px dotted rgba(166,124,100,.6)}
.c li{display:flex;align-items:center;gap:10px;font-size:20px;line-height:1.5}
.dot{flex:none;width:11px;height:11px;border-radius:50%;background:linear-gradient(180deg,#FDB15D,#FF8A5C)}
.inc{position:absolute;left:60px;right:60px;top:1012px;display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.inc div{background:#E6C89B;padding:12px 8px;text-align:center;font-size:18px;font-weight:600;line-height:1.25;display:flex;align-items:center;justify-content:center;min-height:68px}
.ket{position:absolute;left:60px;right:60px;top:1108px;display:grid;grid-template-columns:1fr 1fr;gap:10px 34px}
.ket div{border-left:4px solid #FDB15D;padding:2px 0 2px 14px;font-size:19px;line-height:1.3}
.ket b{display:block;font-family:'Playfair Display',serif;font-weight:400;font-size:25px}
.ft{position:absolute;left:0;right:0;bottom:0;height:84px;background:#5A3E31;color:#FBF4EC;display:flex;align-items:center;justify-content:space-between;padding:0 60px}
.ft small{display:block;font-weight:600;font-size:16px;letter-spacing:.2em;text-transform:uppercase;color:#E6C89B}
.ft em{display:block;font-style:normal;font-size:17px;margin-top:4px;opacity:.9}
.ft b{font-family:'Playfair Display',serif;font-weight:400;font-size:34px;color:#FDB15D}
"""
def card(no, name, time, price, items):
    lis = "".join(f'<li><span class="dot"></span>{x}</li>' for x in items)
    return f'''<div class="c"><small>Paket {no}</small><h3>{name}</h3><div class="tm">{time} WITA</div>
    <div class="pr">Rp{price}<span>/ orang</span></div><ul>{lis}</ul></div>'''
HTML = f'''<div class="t" id="paket-meeting"><img class="lg" src="../assets/logo-sunari-color.png" alt="">
  <div style="position:absolute;left:60px;right:300px;top:52px"><div class="lab">SunaRi Beach Resort Selayar</div>
    <div class="h" style="margin-top:12px">Paket <i>meeting.</i></div></div>
  <div class="sub" style="position:absolute;left:60px;right:60px;top:166px;margin:0">Rapat, pelatihan, atau gathering kantor di tepi pantai. Konsumsi, perlengkapan &amp; tempat dalam satu harga per orang.</div>
  <div class="ph" style="left:60px"><img src="{G}06-rapat-di-pendopo.jpg" style="object-position:62% 50%" alt=""></div>
  <div class="ph" style="left:390px"><img src="{G}03-pendopo-meja-tertata-acara-kantor.jpg" style="object-position:40% 50%" alt=""></div>
  <div class="ph" style="left:720px"><img src="{G}05-makan-bersama-menghadap-laut.jpg" style="object-position:55% 45%" alt=""></div>
  <div class="lab" style="position:absolute;left:60px;top:514px">Pilihan paket</div>
  <div class="cards">
    {card("01", "Half <i>Day</i>", "08.00 – 13.00", "185.000", ["Snack 1x", "Makan siang 1x"])}
    {card("02", "Full <i>Day</i>", "08.00 – 17.00", "215.000", ["Snack pagi 1x", "Makan siang 1x", "Snack sore 1x"])}
    {card("03", "Full Day +<br><i>Dinner</i>", "08.00 – 21.00", "300.000", ["Snack pagi 1x", "Makan siang 1x", "Snack sore 1x", "Makan malam 1x"])}
  </div>
  <div class="lab" style="position:absolute;left:60px;top:978px">Termasuk di semua paket</div>
  <div class="inc"><div>Tempat meeting</div><div>Speaker &amp; mic</div><div>Proyektor &amp; screen</div><div>Tiket masuk lokasi</div><div>Service selama acara</div></div>
  <div class="ket">
    <div><b>Min. 30 orang</b>peserta per acara</div>
    <div><b>Sudah termasuk</b>pajak &amp; service, tanpa biaya tambahan</div>
    <div><b>DP 50%</b>pelunasan setelah acara selesai</div>
    <div><b>Rundown fleksibel</b>disesuaikan dengan kebutuhan acara</div>
  </div>
  <div class="ft"><div><small>Reservasi &amp; informasi · Sofyan</small><em>sunariresortselayar@gmail.com</em></div><b>0821-8903-3044</b></div>
</div>'''
(H / "paket-meeting.html").write_text(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{HTML}</body></html>', encoding="utf-8")
print("ok")
