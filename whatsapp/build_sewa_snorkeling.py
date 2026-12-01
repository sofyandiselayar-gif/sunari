"""Gambar daftar harga "Sewa Alat Snorkeling" untuk dikirim ke tamu lewat WhatsApp (4:5, 1080x1350).
Foto: assets/photos/graded/aktivitas__09-rak-alat-snorkeling-coco-bar-1016.jpg (belum dipakai di konten lain).
Run: python3 whatsapp/build_sewa_snorkeling.py && node social/render_ig.js whatsapp/sewa-snorkeling.html whatsapp/sewa-snorkeling
     && python3 social/export_1080.py --tanggal ../../whatsapp/sewa-snorkeling-jpg whatsapp/sewa-snorkeling/*.png"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "social"))
from ig_kit import FONTS
H = pathlib.Path(__file__).parent
P = "../assets/photos/graded/aktivitas__09-rak-alat-snorkeling-coco-bar-1016.jpg"
LOGO = "../assets/logo-sunari-color.png"
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#FBF4EC;color:#5A3E31}
.ph{position:absolute;left:0;top:0;width:1080px;height:560px;overflow:hidden}
.ph img{position:absolute;left:0;top:-830px;width:1080px}
.lg{position:absolute;left:60px;top:44px;width:200px;z-index:2}
.lab{font-weight:600;font-size:20px;letter-spacing:.26em;text-transform:uppercase;color:#7A5039}
.h{font-family:'Playfair Display',serif;font-size:62px;line-height:1.05}
.h i{color:#A67C64}
.spec{position:absolute;left:60px;right:60px;top:716px;display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid rgba(166,124,100,.45);border-bottom:1px solid rgba(166,124,100,.45)}
.spec div{padding:14px 0 14px 16px;border-left:1px solid rgba(166,124,100,.35)}
.spec div:first-child{border-left:none;padding-left:0}
.spec small{display:block;font-weight:600;font-size:17px;letter-spacing:.2em;text-transform:uppercase;color:#7A5039}
.spec b{display:block;font-family:'Playfair Display',serif;font-weight:400;font-size:27px;line-height:1.15;margin-top:4px}
.pk{position:absolute;top:842px;width:468px;height:186px;background:#FFFDF9;border:1px solid rgba(166,124,100,.45);border-top:6px solid rgba(166,124,100,.3);padding:20px 24px}
.pk.hl{border-top-color:#FF8A5C}
.pk h3{font-family:'Playfair Display',serif;font-weight:400;font-size:34px;line-height:1}
.pk h3 i{color:#A67C64}
.pk p{font-size:21px;line-height:1.3;margin-top:8px}
.pk .pr{position:absolute;left:24px;bottom:14px;font-family:'Playfair Display',serif;font-size:48px;line-height:1}
.pk .pr span{font-family:Montserrat;font-size:19px;font-weight:500;color:#7A5039;margin-left:8px}
.row{position:absolute;left:60px;right:60px;top:1046px;display:flex;align-items:baseline;gap:16px;padding:12px 0;border-bottom:1px solid rgba(166,124,100,.45)}
.row .n{font-family:'Playfair Display',serif;font-size:30px}
.row .d{font-size:20px;color:#7A5039}
.row .dots{flex:1;border-bottom:2px dotted rgba(166,124,100,.45);transform:translateY(-7px)}
.row .p{font-family:'Playfair Display',serif;font-size:36px}
.syr{position:absolute;left:60px;right:60px;top:1128px;display:grid;grid-template-columns:1fr 1fr;gap:12px 28px;list-style:none;counter-reset:k}
.syr li{counter-increment:k;display:flex;gap:12px;font-size:20px;line-height:1.3}
.syr li:before{content:counter(k);flex:none;width:28px;height:28px;border-radius:50%;background:linear-gradient(180deg,#FDB15D,#FF8A5C);font-family:'Playfair Display',serif;font-size:17px;display:flex;align-items:center;justify-content:center;margin-top:-1px}
.ft{position:absolute;left:0;right:0;bottom:0;height:72px;background:#E6C89B;display:flex;align-items:center;justify-content:space-between;padding:0 60px;font-weight:600;font-size:20px;letter-spacing:.14em;text-transform:uppercase}
.ft span:last-child{font-family:'Playfair Display',serif;font-weight:400;font-size:30px;letter-spacing:.02em;text-transform:none}
"""
HTML = f'''<div class="t" id="sewa-snorkeling">
  <div class="ph"><img src="{P}" alt=""></div><img src="{LOGO}" alt="" style="position:absolute;right:60px;top:600px;width:210px">
  <div style="position:absolute;left:60px;right:60px;top:590px"><div class="lab">Sewa alat · Pantai Sunari</div>
    <div class="h" style="margin-top:10px">Sewa alat <i>snorkeling.</i></div></div>
  <div class="spec"><div><small>Snorkel</small><b>TUSA Hyperdry</b></div><div><small>Masker</small><b>TUSA Splash</b></div>
    <div><small>Fins</small><b>Cowfish / Alba</b></div><div><small>Pelampung</small><b>Life jacket</b></div></div>
  <div class="pk hl" style="left:60px"><h3>Paket <i>lengkap</i></h3><p>Snorkel, masker, fins &amp; life jacket</p><div class="pr">Rp50.000<span>/ set / hari</span></div></div>
  <div class="pk" style="left:552px"><h3>Tanpa <i>life jacket</i></h3><p>Snorkel, masker &amp; fins</p><div class="pr">Rp40.000<span>/ set / hari</span></div></div>
  <div class="row"><span class="n">Sewa satuan</span><span class="d">snorkel · masker · fins · life jacket</span><span class="dots"></span><span class="p">Rp15.000</span><span class="d">/ hari</span></div>
  <ol class="syr"><li>Pembayaran di awal, sebelum alat digunakan.</li><li>Alat rusak/hilang dikenakan biaya penggantian.</li>
    <li>Life jacket wajib bagi yang belum mahir berenang.</li><li>Sewa sesuai ketersediaan stok alat.</li></ol>
  <div class="ft"><span>Info &amp; pemesanan WhatsApp</span><span>0821-8903-3044</span></div>
</div>'''
(H / "sewa-snorkeling.html").write_text(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{HTML}</body></html>', encoding="utf-8")
print("ok")
