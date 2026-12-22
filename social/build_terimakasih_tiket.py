"""Story terima kasih: dua tiket NYE (Jek & Ikal) dalam 1 gambar, 1080x1920 Full HD.
Run: python3 social/build_terimakasih_tiket.py && node social/render_terimakasih_tiket.js"""
import pathlib
H = pathlib.Path(__file__).parent
def page(eye, th, sub, ft, tickets=('tiket-jek.png','tiket-ikal.png'), extra=''):
  return '''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Josefin+Sans:wght@200;300&family=Montserrat:wght@500;600&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
#s{width:1080px;height:1920px;position:relative;overflow:hidden;color:#FBF4EC;font-family:Montserrat,sans-serif;
 background:radial-gradient(ellipse 900px 520px at 50% 0%,rgba(232,150,74,.38),rgba(201,79,79,.12) 55%,transparent 80%),
            radial-gradient(ellipse 800px 400px at 50% 100%,rgba(232,150,74,.18),transparent 70%),#0F0F0F}
.hd{position:absolute;left:0;right:0;top:150px;text-align:center}
.hd img{width:210px}
.eye{display:flex;align-items:center;justify-content:center;gap:22px;margin-top:22px;font-weight:600;font-size:22px;letter-spacing:.42em;color:#FDB15D;text-transform:uppercase}
.eye i{width:60px;height:2px;background:#FDB15D}
.th{font-family:'Josefin Sans',sans-serif;font-weight:200;font-size:104px;line-height:1;letter-spacing:.04em;text-transform:uppercase;margin-top:20px}
.sub{font-family:'Josefin Sans',sans-serif;font-weight:300;font-size:40px;letter-spacing:.08em;margin-top:10px;
 background:linear-gradient(90deg,#FDB15D,#F28B6B);-webkit-background-clip:text;color:transparent}
.tk{position:absolute;top:525px;left:0;right:0;display:flex;justify-content:center;align-items:flex-start;gap:44px}
.tk img{width:420px;border-radius:26px 26px 0 0;box-shadow:0 30px 60px rgba(0,0,0,.6),0 0 0 1px rgba(255,255,255,.04)}
.tk img:first-child{margin-top:0}.tk img:last-child{margin-top:14px}
.ft{position:absolute;left:0;right:0;top:1820px;text-align:center;font-weight:500;font-size:24px;letter-spacing:.28em;text-transform:uppercase;color:rgba(251,244,236,.85)}
'''+extra+'''</style></head><body><div id="s">
<div class="hd"><img src="../assets/logo-sunari-color-dark.png" alt="">
 <div class="eye"><i></i>'''+eye+'''<i></i></div>
 <div class="th">'''+th+'''</div>
 <div class="sub">'''+sub+'''</div></div>
<div class="tk">'''+"".join(f'<img src="story-terima-kasih/src/{t}" alt="">' for t in tickets)+'''</div>
<div class="ft">'''+ft+'''</div>
</div></body></html>'''
(H / "terimakasih_tiket.html").write_text(page("Reservasi diterima","Terima kasih","atas reservasinya, Jek &amp; Ikal","Sampai jumpa 31.12 · Pantai Sunari"))
(H / "terimakasih_tiket_en.html").write_text(page("Reservation confirmed","Thank you","for your reservation, Jek &amp; Ikal","See you on 31.12 · Sunari Beach"))
ONE = ".hd{top:130px}.hd img{width:190px}.tk{top:470px}.tk img{width:450px}.tk img:last-child{margin-top:0}.ft{top:1845px}"
(H / "terimakasih_yuli.html").write_text(page("Reservasi diterima","Terima kasih","atas reservasinya","Sampai jumpa 31.12 · Pantai Sunari",("tiket-yuli-blur.jpg",),ONE))
(H / "terimakasih_yuli_en.html").write_text(page("Reservation confirmed","Thank you","for your reservation","See you on 31.12 · Sunari Beach",("tiket-yuli-blur.jpg",),ONE))
(H / "terimakasih_sda.html").write_text(page("Reservasi diterima","Terima kasih","atas reservasinya","Sampai jumpa 31.12 · Pantai Sunari",("tiket-sda-blur.png",),ONE))
(H / "terimakasih_sda_en.html").write_text(page("Reservation confirmed","Thank you","for your reservation","See you on 31.12 · Sunari Beach",("tiket-sda-blur.png",),ONE))
print("ok")
