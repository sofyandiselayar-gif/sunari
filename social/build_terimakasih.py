"""Story "Terima kasih reservasi" Countdown by the Sea 2027 (1080x1920), gaya tiket NYE.
Run: python3 social/build_terimakasih.py && node social/render_terimakasih.js  -> social/story-terima-kasih/*.png"""
import pathlib
H = pathlib.Path(__file__).parent
P = "../assets/photos/senja/"
LOGO = "../assets/logo-sunari-color.png"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Josefin+Sans:wght@200;300;400&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#bbb;font-family:Montserrat,sans-serif;color:#2A1D12}
.s{width:1080px;height:1920px;background:#FBF7F0;position:relative;overflow:hidden;margin:30px auto}
.ph{position:absolute;left:56px;right:56px;top:150px;height:700px;border-radius:56px;overflow:hidden}
.ph img{width:100%;height:100%;object-fit:cover}
.ph:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(30,20,14,.35),rgba(30,20,14,0) 30%)}
.logo{position:absolute;left:50%;transform:translateX(-50%);top:176px;width:250px;z-index:2}
.top{position:absolute;left:0;right:0;top:905px;text-align:center}
.eye{display:flex;align-items:center;justify-content:center;gap:26px;font-weight:600;font-size:25px;letter-spacing:.42em;color:#B26A2E;text-transform:uppercase}
.eye i{width:70px;height:2px;background:#B26A2E}
.th{font-family:'Josefin Sans',sans-serif;font-weight:200;font-size:118px;line-height:1.05;letter-spacing:.03em;margin-top:26px;text-transform:uppercase}
.nm{font-family:'Josefin Sans',sans-serif;font-weight:300;font-size:118px;line-height:1.05;letter-spacing:.03em;text-transform:uppercase;background:linear-gradient(90deg,#E8964A,#C94F4F);-webkit-background-clip:text;color:transparent}
.msg{font-size:34px;line-height:1.5;margin:28px 110px 0}
.msg b{font-weight:600}
.pn{position:absolute;left:0;right:0;bottom:0;height:540px;background:var(--c);}
.pn:before{content:"";position:absolute;left:36px;right:36px;top:-2px;border-top:7px dotted rgba(20,14,8,.75)}
.pn .n1,.pn .n2{position:absolute;top:-54px;width:108px;height:108px;border-radius:50%;background:#111}
.pn .n1{left:-54px}.pn .n2{right:-54px}
.pn .in{position:absolute;left:72px;right:72px;top:64px}
.tk{display:flex;align-items:center;gap:20px;font-weight:700;font-size:38px;letter-spacing:.2em}
.tk i{width:30px;height:30px;border-radius:50%;background:#2A1D12}
.rows{margin-top:34px;display:grid;grid-template-columns:200px 1fr;row-gap:20px;font-size:31px;align-items:baseline}
.rows span{font-weight:400;letter-spacing:.08em;text-transform:uppercase;opacity:.8}
.rows b{font-weight:700}
.chip{position:absolute;right:72px;top:182px;background:var(--d);color:#FBF4EC;border-radius:24px;padding:20px 34px;display:flex;align-items:baseline;gap:14px}
.chip em{font-family:'Josefin Sans',sans-serif;font-style:normal;font-weight:300;font-size:60px;line-height:1}
.chip span{font-weight:700;font-size:23px;letter-spacing:.2em}
.ft{position:absolute;left:72px;right:72px;bottom:244px;display:flex;justify-content:space-between;font-weight:600;font-size:21px;letter-spacing:.22em;text-transform:uppercase;color:rgba(30,20,10,.75)}
.dots{position:absolute;left:0;right:0;bottom:0;height:34px;display:flex;justify-content:space-around;overflow:hidden}
.dots i{width:32px;height:32px;border-radius:50%;background:#111;margin-top:6px}
"""
def card(id_, photo, pos, c, d, name, n, wait_msg):
    sal = f'<div class="nm">{name}</div>' if name else '<div class="nm" style="font-size:96px;padding-top:12px">Sahabat SunaRi</div>'
    peserta = f'<div class="chip"><em>{n}</em><span>PESERTA</span></div>' if n else ''
    rows = f'<span>Nama</span><b>{name}</b>' if name else ''
    return f'''<div class="s" id="{id_}" style="--c:{c};--d:{d}">
<div class="ph"><img src="{P}{photo}" style="object-position:{pos}" alt=""></div>
<img class="logo" src="../assets/logo-sunari-color-dark.png" alt="">
<div class="top">
 <div class="eye"><i></i>Reservasi diterima<i></i></div>
 <div class="th">Terima kasih</div>{sal}
 <div class="msg">{wait_msg}</div></div>
<div class="pn"><div class="n1"></div><div class="n2"></div>
 <div class="in"><div class="tk"><i></i>DETAIL RESERVASI</div>
 <div class="rows"><span>Acara</span><b>Countdown by the Sea 2027</b>
 <span>Tanggal</span><b>31 Desember 2026</b>
 <span>Waktu</span><b>20.00 WITA – Selesai</b>
 <span>Tempat</span><b>Sunari Beach Resort, Selayar</b></div></div>
 {peserta}</div>
<div class="dots">{"<i></i>"*16}</div>
</div>'''
G = "#E3B964"; GD = "#2A1D12"; B = "#7F9DCE"; BD = "#141C2E"
html = f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>'
html += card("terimakasih-jek", "57-matahari-cakrawala-emas-1753.jpg", "50% 60%", G, GD, "Jek", 2,
  "Sampai jumpa 31 Desember. Mari <b>sambut 2027 bersama</b> di tepi laut Selayar.")
html += card("terimakasih-ikal", "54-payung-lampu-matahari-1751.jpg", "50% 60%", B, BD, "Ikal", 4,
  "Sampai jumpa 31 Desember. Mari <b>sambut 2027 bersama</b> di tepi laut Selayar.")
html += card("terimakasih-umum", "54-payung-lampu-matahari-1751.jpg", "50% 60%", G, GD, None, None,
  "Sampai jumpa 31 Desember. Mari <b>sambut 2027 bersama</b> di tepi laut Selayar.")
html += '</body></html>'
(H / "terimakasih.html").write_text(html)
print("ok")
