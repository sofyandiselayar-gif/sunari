"""Gambar "Paket Prasmanan Komplit Seafood" (paket meeting & acara) untuk dikirim ke tamu lewat WhatsApp: 2 gambar 4:5 (1080x1350).
Foto acara asli dari pemilik hanya 720 px, jadi tiap foto ditampilkan <= 456 px lebar agar tetap tajam.
Run: python3 whatsapp/build_paket_seafood.py && node social/render_ig.js whatsapp/paket-seafood.html whatsapp/paket-seafood"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "social"))
from ig_kit import FONTS
H = pathlib.Path(__file__).parent
G = "../assets/photos/graded/acara__"
LOGO = "../assets/logo-sunari-color.png"; WA = "0821-8903-3044"
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#FBF4EC;color:#5A3E31}
.lg{position:absolute;left:60px;top:40px;width:190px}
.pg{position:absolute;right:60px;top:66px;font-weight:600;font-size:18px;letter-spacing:.24em;color:#7A5039}
.lab{font-weight:600;font-size:20px;letter-spacing:.24em;text-transform:uppercase;color:#7A5039}
.h{font-family:'Playfair Display',serif;font-size:62px;line-height:1.05}
.h i,.it{color:#A67C64;font-style:italic}
.sub{font-size:25px;line-height:1.4;margin-top:10px}
.ph{position:absolute;overflow:hidden;outline:1.5px solid rgba(166,124,100,.6);outline-offset:8px}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.cards{position:absolute;left:60px;right:60px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.c{background:#FFFDF9;border:1px solid rgba(166,124,100,.45);border-top:6px solid rgba(166,124,100,.3);padding:18px 20px 16px}
.c.hl{border-top-color:#FF8A5C}
.c small{display:block;font-weight:600;font-size:17px;letter-spacing:.16em;text-transform:uppercase;color:#7A5039}
.c b{display:block;font-family:'Playfair Display',serif;font-weight:400;font-size:46px;line-height:1;margin-top:10px}
.c span{display:block;font-size:19px;color:#7A5039;margin-top:6px}
.note{position:absolute;left:60px;right:60px;font-size:22px;font-style:italic;color:#7A5039}
.duo{position:absolute;left:60px;right:60px;display:grid;grid-template-columns:1fr 1fr;border-top:1px solid rgba(166,124,100,.45);border-bottom:1px solid rgba(166,124,100,.45)}
.duo div{padding:14px 0 14px 20px;border-left:1px solid rgba(166,124,100,.35)}
.duo div:first-child{border-left:none;padding-left:0}
.duo small{display:block;font-weight:600;font-size:17px;letter-spacing:.2em;text-transform:uppercase;color:#7A5039}
.duo b{display:block;font-family:'Playfair Display',serif;font-weight:400;font-size:32px;margin-top:4px}
ul.l{position:absolute;left:60px;right:60px;list-style:none;display:grid;grid-template-columns:1fr 1fr;column-gap:40px}
ul.l li{display:flex;align-items:center;gap:14px;font-size:26px;line-height:1.25;padding:9px 0;border-bottom:1px solid rgba(166,124,100,.28)}
.dot{flex:none;width:14px;height:14px;border-radius:50%;background:linear-gradient(180deg,#FDB15D,#FF8A5C)}
ol.s{position:absolute;left:60px;right:60px;list-style:none;counter-reset:k}
ol.s li{counter-increment:k;display:flex;gap:14px;font-size:23px;line-height:1.3;padding:6px 0}
ol.s li:before{content:counter(k);flex:none;width:30px;height:30px;border-radius:50%;background:linear-gradient(180deg,#FDB15D,#FF8A5C);font-family:'Playfair Display',serif;font-size:18px;display:flex;align-items:center;justify-content:center}
.ft{position:absolute;left:0;right:0;bottom:0;height:76px;background:#E6C89B;display:flex;align-items:center;justify-content:space-between;padding:0 60px;font-weight:600;font-size:20px;letter-spacing:.14em;text-transform:uppercase}
.ft span:last-child{font-family:'Playfair Display',serif;font-weight:400;font-size:32px;letter-spacing:.02em;text-transform:none}
"""
ph = lambda src, x, y, w, h, pos="50% 50%": f'<div class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img src="{G}{src}.jpg" style="object-position:{pos}" alt=""></div>'
li = lambda items: "".join(f'<li><span class="dot"></span><span>{x}</span></li>' for x in items)
FOOT = f'<div class="ft"><span>Info &amp; reservasi WhatsApp</span><span>{WA}</span></div>'

P1 = f'''<div class="t" id="paket-seafood-1"><img class="lg" src="{LOGO}" alt=""><div class="pg">1 / 2</div>
  <div style="position:absolute;left:60px;right:60px;top:150px"><div class="lab">Paket meeting &amp; acara</div>
    <div class="h" style="margin-top:10px">Prasmanan komplit <i>seafood.</i></div>
    <div class="sub">Untuk acara kantor, gathering, arisan, hingga perayaan keluarga.</div></div>
  {ph("04-pendopo-penuh-tamu-prasmanan", 60, 388, 456, 420, "50% 55%")}{ph("03-pendopo-meja-tertata-acara-kantor", 564, 388, 456, 420, "55% 50%")}
  <div class="lab" style="position:absolute;left:60px;top:850px">Pilihan harga · per orang</div>
  <div class="cards" style="top:892px">
    <div class="c"><small>30 orang</small><b>Rp170.000</b><span>per orang</span></div>
    <div class="c"><small>31 – 50 orang</small><b>Rp160.000</b><span>per orang</span></div>
    <div class="c hl"><small>Di atas 50 orang</small><b>Rp150.000</b><span>per orang</span></div></div>
  <div class="note" style="top:1068px">Harga nett, sudah termasuk pajak 10% dan sewa tempat.</div>
  <div class="duo" style="top:1124px"><div><small>Konsep</small><b>Indoor · <span class="it">prasmanan</span></b></div><div><small>Waktu acara</small><b>19.00 – 22.00 <span class="it">WITA</span></b></div></div>
  {FOOT}</div>'''

P2 = f'''<div class="t" id="paket-seafood-2"><div class="pg" style="top:44px">2 / 2</div>
  {ph("05-makan-bersama-menghadap-laut", 60, 92, 456, 300, "50% 40%")}{ph("06-rapat-di-pendopo", 564, 92, 456, 300, "50% 45%")}
  <div class="lab" style="position:absolute;left:60px;top:438px">Susunan menu</div>
  <ul class="l" style="top:470px">{li(["Ikan bakar", "Udang krispi", "Sate ayam", "Cah kangkung", "Tahu &amp; tempe", "Nasi putih", "Buah semangka", "Air mineral"])}</ul>
  <div class="lab" style="position:absolute;left:60px;top:726px">Fasilitas</div>
  <ul class="l" style="top:758px">{li(["Sewa tempat termasuk", "Area makan indoor", "Tiket masuk <b>gratis</b>", "Parkir <b>gratis</b>", "Pelayanan s.d. 22.00 WITA"])}</ul>
  <div class="lab" style="position:absolute;left:60px;top:968px">Syarat &amp; ketentuan</div>
  <ol class="s" style="top:1002px">
    <li><span>Minimum pemesanan <b>30 orang</b>, paling lambat <b>H-1</b>.</span></li>
    <li><span><b>DP 50%</b> sebagai tanda jadi, pelunasan setelah acara selesai.</span></li>
    <li><span>Reschedule dalam <b>6 bulan</b>; dana tidak dapat dikembalikan.</span></li></ol>
  <div style="position:absolute;left:60px;right:60px;top:1196px;font-family:'Playfair Display',serif;font-size:28px;line-height:1.3">Menu &amp; kebutuhan acara <i class="it">dapat disesuaikan.</i></div>
  {FOOT}</div>'''
(H / "paket-seafood.html").write_text(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{P1}{P2}</body></html>', encoding="utf-8")
print("ok")
