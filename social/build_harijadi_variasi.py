"""10 variasi story 1 foto "Selamat Hari Jadi Selayar" (foto senja/60), tema SunaRi.
Run: python3 social/build_harijadi_variasi.py && node social/render_harijadi_variasi.js && python3 social/export_harijadi_ig.py variasi
-> social/harijadi-story/variasi/v01.jpg ... v10.jpg (1080x1920, siap upload IG)"""
import pathlib
H = pathlib.Path(__file__).parent
IMG = "../assets/photos/senja/60-tamu-meja-bawah-daun-1742.jpg"
LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"
BADGE = "../assets/logo-v2/logo-sunari-badge-driftwood.png"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#FBF4EC;color:#45301F}
.abs{position:absolute}.c{text-align:center}
.full{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.1);transform-origin:50% 0}
.ph{position:absolute;object-fit:cover}
.k{font-weight:600;font-size:22px;letter-spacing:.42em;text-transform:uppercase;color:#7A5039}
.kl{font-weight:600;font-size:22px;letter-spacing:.42em;text-transform:uppercase;color:#FDB15D}
.pf{font-family:'Playfair Display',serif;font-weight:400}
.it{font-family:'Playfair Display',serif;font-style:italic}
.dot{display:inline-block;width:12px;height:12px;border-radius:50%;background:linear-gradient(90deg,#FDB15D,#FF8A5C);margin-right:16px;vertical-align:middle}
.tag{font-weight:700;font-size:20px;letter-spacing:.2em;color:#C0592C}
.sh{text-shadow:0 2px 14px rgba(0,0,0,.55)}
.rule{width:120px;border-top:1.5px solid rgba(138,95,72,.45)}
"""
TT = 'Selamat Hari Jadi'
V = []
# 01 Pita senja: foto atas, gradasi langit senja di bawah
V.append(f'''<img class="ph" src="{IMG}" style="left:0;top:0;width:1080px;height:1300px;object-position:50% 32%">
<img class="abs" src="{LOGO_D}" style="left:76px;top:250px;width:230px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))">
<div class="abs" style="left:0;right:0;top:1300px;bottom:0;background:linear-gradient(180deg,#FBF4EC 0%,#F7A7A1 60%,#FF8A5C 100%)"></div>
<div class="abs c" style="left:72px;right:72px;top:1350px"><div class="k"><span class="dot"></span>29 November</div>
<div class="pf" style="font-size:84px;line-height:1.05;margin-top:16px">{TT}<br><i style="color:#8A4A2C">Selayar</i></div>
<div class="tag" style="margin-top:24px;color:#5A3E31">#HariJadiSelayar &nbsp; #SunaRiSelayar</div></div>''')
# 02 Jendela lengkung
V.append(f'''<img class="ph" src="{IMG}" style="left:112px;top:250px;width:856px;height:1060px;border-radius:428px 428px 0 0;object-position:50% 60%">
<div class="abs c" style="left:72px;right:72px;top:1350px"><div class="k"><span class="dot"></span>29 November</div>
<div class="pf" style="font-size:80px;line-height:1.05;margin-top:16px">{TT} <i style="color:#A0603E">Selayar</i></div></div>
<img class="abs" src="{LOGO}" style="left:50%;transform:translateX(-50%);top:1550px;width:250px">''')
# 03 Lingkaran matahari
V.append(f'''<img class="abs" src="{LOGO}" style="left:50%;transform:translateX(-50%);top:250px;width:280px">
<div class="abs" style="left:100px;top:450px;width:880px;height:880px;border-radius:50%;border:1.5px solid rgba(138,95,72,.45)"></div>
<img class="ph" src="{IMG}" style="left:120px;top:470px;width:840px;height:840px;border-radius:50%;object-position:50% 46%">
<div class="abs c" style="left:72px;right:72px;top:1380px"><div class="k">29 November</div>
<div class="pf" style="font-size:82px;line-height:1.05;margin-top:16px">{TT}<br><i style="color:#A0603E">Selayar</i></div></div>''')
# 04 Polaroid di atas Sandy Shore
V.append(f'''<div class="abs" style="inset:0;background:#E6C89B"></div>
<div class="abs" style="left:110px;top:290px;width:860px;height:1180px;background:#FBF4EC;padding:36px 36px 0;transform:rotate(-2.5deg);box-shadow:0 18px 40px rgba(90,62,49,.25)">
<img src="{IMG}" style="width:788px;height:930px;object-fit:cover;object-position:50% 42%;display:block">
<div class="it c" style="font-size:58px;margin-top:40px;color:#5A3E31">{TT} Selayar</div>
<div class="k c" style="margin-top:14px;font-size:20px">29 · 11 · Pantai SunaRi</div></div>
<div class="abs c" style="left:72px;right:72px;top:1560px"><div class="it" style="font-size:38px;color:#5A3E31">Dari SunaRi, untuk Selayar</div>
<div class="tag" style="margin-top:14px;color:#5A3E31">#HariJadiSelayar</div></div>''')
# 05 Angka besar 29
V.append(f'''<img class="full" src="{IMG}">
<div class="abs" style="left:0;right:0;bottom:0;height:1050px;background:linear-gradient(0deg,rgba(14,8,4,.92),rgba(14,8,4,.6) 55%,rgba(14,8,4,0))"></div>
<img class="abs" src="{LOGO_D}" style="left:76px;top:250px;width:230px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))">
<div class="abs sh" style="left:70px;right:76px;bottom:300px;display:flex;align-items:flex-end;gap:36px;color:#FBF4EC">
<div class="pf" style="font-size:330px;line-height:.78;color:#FDB15D">29</div>
<div style="padding-bottom:8px"><div class="kl">November</div><div class="pf" style="font-size:64px;line-height:1.08;margin-top:14px">{TT}<br><i style="color:#FDB15D">Selayar</i></div></div></div>''')
# 06 Split: judul di krem, foto di bawah
V.append(f'''<img class="abs" src="{LOGO}" style="left:50%;transform:translateX(-50%);top:240px;width:260px">
<div class="abs c" style="left:72px;right:72px;top:430px"><div class="k"><span class="dot"></span>29 November</div>
<div class="pf" style="font-size:86px;line-height:1.04;margin-top:14px">{TT} <i style="color:#A0603E">Selayar</i></div></div>
<img class="ph" src="{IMG}" style="left:0;top:760px;width:1080px;height:1160px;object-position:50% 57%">
<div class="abs" style="left:0;right:0;bottom:0;height:520px;background:linear-gradient(0deg,rgba(14,8,4,.75),rgba(14,8,4,0))"></div>
<div class="abs c it" style="left:0;right:0;bottom:300px;font-size:40px;color:#FBF4EC">Dari SunaRi, untuk Selayar</div>''')
# 07 Bingkai garis tipis, teks di atas daun
V.append(f'''<img class="full" src="{IMG}">
<div class="abs" style="left:0;right:0;top:0;height:900px;background:linear-gradient(180deg,rgba(14,8,4,.8),rgba(14,8,4,.45) 60%,rgba(14,8,4,0))"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:700px;background:linear-gradient(0deg,rgba(14,8,4,.85),rgba(14,8,4,0))"></div>
<div class="abs" style="inset:40px;border:1.5px solid rgba(251,244,236,.55)"></div>
<div class="abs c sh" style="left:90px;right:90px;top:280px;color:#FBF4EC"><div class="kl">29 November</div>
<div class="pf" style="font-size:100px;line-height:1.04;margin-top:18px">{TT}<br><i style="color:#FDB15D">Selayar</i></div></div>
<img class="abs" src="{LOGO_D}" style="left:50%;transform:translateX(-50%);bottom:290px;width:260px">''')
# 08 Kartu pos dengan badge
V.append(f'''<img class="ph" src="{IMG}" style="left:72px;top:250px;width:936px;height:1050px;object-position:50% 13%">
<div class="abs" style="right:56px;top:1150px;width:250px;height:250px;border-radius:50%;background:#FBF4EC;padding:14px;transform:rotate(-8deg)"><img src="{BADGE}" style="width:100%;height:100%"></div>
<div class="abs" style="left:72px;right:330px;top:1350px"><div class="k">Kartu pos dari Selayar</div>
<div class="pf" style="font-size:76px;line-height:1.05;margin-top:16px">{TT} <i style="color:#A0603E">Selayar</i></div>
<div style="font-size:26px;margin-top:20px;color:#5A3E31">29 November · Pantai SunaRi</div></div>''')
# 09 Langit senja, teks bertumpuk di kiri, foto tegak di kanan
V.append(f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,#FBF4EC 0%,#FBF4EC 25%,#F7A7A1 70%,#FF8A5C 100%)"></div>
<div class="abs" style="left:470px;top:250px;width:538px;height:1130px;overflow:hidden"><img src="{IMG}" style="position:absolute;left:50%;top:0;height:1260px;transform:translateX(-50%)"></div>
<div class="abs" style="left:72px;top:290px;width:380px"><div class="k" style="font-size:20px">29 Nov</div>
<div class="pf" style="font-size:94px;line-height:1.08;margin-top:22px">Selamat<br>Hari<br>Jadi<br><i style="color:#A0603E">Selayar</i></div>
<div class="rule" style="margin-top:36px"></div><div class="it" style="font-size:32px;margin-top:26px;line-height:1.35">Tempat senja pulang.</div></div>
<div class="abs" style="left:72px;right:72px;top:1450px;display:flex;justify-content:space-between;align-items:center">
<img src="{LOGO}" style="width:250px"><div class="tag" style="color:#5A3E31">#HariJadiSelayar</div></div>''')
# 10 Kartu krem di atas foto penuh
V.append(f'''<img class="full" src="{IMG}">
<img class="abs" src="{LOGO_D}" style="left:76px;top:250px;width:230px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))">
<div class="abs c" style="left:72px;right:72px;top:1270px;background:rgba(251,244,236,.93);padding:44px 40px 40px">
<div class="k"><span class="dot"></span>29 November</div>
<div class="pf" style="font-size:74px;line-height:1.05;margin-top:14px">{TT} <i style="color:#A0603E">Selayar</i></div>
<div class="it" style="font-size:32px;margin-top:18px;color:#7A5039">Dari SunaRi, untuk Selayar</div></div>''')
# 11 Hari Jadi ke-421 + tema (mengikuti desain kiriman pemilik)
V.append(f'''<img class="full" src="{IMG}" style="transform:scale(1.22)">
<div class="abs" style="inset:0;background:rgba(255,130,60,.10)"></div>
<div class="abs" style="left:0;right:0;top:0;height:820px;background:linear-gradient(180deg,rgba(20,9,3,.62),rgba(20,9,3,.3) 60%,rgba(20,9,3,0))"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:900px;background:linear-gradient(0deg,rgba(20,9,3,.85),rgba(20,9,3,.55) 50%,rgba(20,9,3,0))"></div>
<img class="abs" src="{LOGO_D}" style="left:50%;transform:translateX(-50%);top:200px;width:230px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))">
<div class="abs c sh" style="left:40px;right:40px;top:345px;color:#FBF4EC">
<div style="font-weight:700;font-size:26px;letter-spacing:.34em">29 NOVEMBER 1605 — 2026</div>
<div class="pf" style="font-size:74px;line-height:1.1;margin-top:12px">Selamat Hari Jadi</div>
<div class="pf" style="font-size:210px;line-height:.92;font-weight:500">ke-<span style="color:#FDB15D">421</span></div>
<div class="pf" style="font-size:54px;line-height:1.15;margin-top:4px">Kabupaten Kepulauan <i style="color:#FDB15D">Selayar</i></div></div>
<div class="abs c sh" style="left:76px;right:76px;top:1230px;color:#FBF4EC">
<div class="kl" style="font-size:24px">Tema</div>
<div class="pf" style="font-size:54px;line-height:1.16;margin-top:14px">“Pangan Lokal Mendukung<br>Ketahanan Pangan Nasional”</div>
<div style="font-size:30px;line-height:1.5;margin-top:22px;opacity:.95">Dari tepi Pantai SunaRi, kami turut merayakan 421 tahun Selayar. Semoga laut dan tanahnya terus memberi berkah untuk kita semua.</div>
<div style="font-weight:700;font-size:20px;letter-spacing:.14em;color:#FDB15D;margin-top:30px">#sunarisunsetmoment · #HariJadiSelayar421</div></div>''')
html = "".join(f'<div class="s" id="v{i:02d}">{b}</div>' for i, b in enumerate(V, 1))
(H / "harijadi_variasi.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{html}</body></html>')
print(len(V))
