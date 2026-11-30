"""Versi Story Instagram (1080x1920) dari carousel "Welcome Desember": 5 frame ringkas, foto sama dengan feed,
gaya story SunaRi (seperti senja-cerita-story), zona aman atas/bawah ±250 px.
Run: python3 social/build_welcome_desember.py && python3 social/build_welcome_desember_story.py && node social/render_welcome_desember_story.js
-> social/welcome-desember-story/"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
G = "../assets/photos/graded/"
LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"
WA = "0821-8903-3044"; TAG = "#sunarisunsetmoment"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = (H / "build_senja_cerita_story.py").read_text().split('CSS = """')[1].split('"""')[0]
N = 5
TOPV = '<div class="vt" style="height:1050px;background:linear-gradient(180deg,rgba(20,12,6,.72),rgba(20,12,6,.4) 50%,rgba(20,12,6,0))"></div>'
def frame(k, img, pos, kick, t, sub, top=False, top_px=400, bottom=None):
    shade = TOPV if top else '<div class="vt"></div><div class="vb"></div>'
    place = f' style="top:{top_px}px;bottom:auto"' if top else (f' style="bottom:{bottom}px"' if bottom else '')
    return f'''<div class="s" id="wds-{k:02d}"><img class="bg" src="{G}{img}" style="object-position:{pos}" alt="">
  {shade}<img class="lg" src="{LOGO_D}" alt=""><div class="no">{k:02d} / {N:02d}</div>
  <div class="tx"{place}><div class="kick">{kick}</div><div class="ttl">{t}</div><div class="sub">{sub}</div></div></div>'''

T = [f'''<div class="s" id="wds-01"><img class="bg" src="{G}senja__63-kayak-single-jalur-cahaya-1748.jpg" style="object-position:50% 50%" alt="">
  <div class="vt"></div><div class="vb"></div><img class="lg" src="{LOGO_D}" alt="">
  <div class="tx" style="top:860px;bottom:auto"><div class="kick" style="color:#FBF4EC">Halo Desember · Pantai Sunari</div>
    <div class="ttl" style="font-size:100px">Desember sudah <em>datang.</em><br>Mau ke mana?</div></div>
  <div class="tx"><div style="font-family:'Playfair Display',serif;font-size:170px;line-height:1">18.01<span style="font-family:Montserrat;font-weight:700;font-size:30px;letter-spacing:.3em;margin-left:18px">WITA · 1 DES</span></div>
    <div class="kick" style="color:#FBF4EC;margin-top:26px">Ketuk untuk idenya &nbsp;→</div></div></div>''',
     frame(2, "senja__67-matahari-setengah-kayak-b-1754.jpg", "50% 50%", "Jam senja Desember", 'Pukul <em>18.01–18.15</em>',
           "Matahari terbenam tepat di depan Pantai Sunari. Datanglah 30 menit lebih awal.", top=True),
     frame(3, "senja__61-berdua-bawah-payung-dekat-1753.jpg", "50% 50%", "Sore berdua", '<span style="font-size:76px">Satu payung, <em>dua cerita</em></span>', "", bottom=230),
     frame(4, "malam__17-tepi-pantai-lampu-gantung.jpg", "50% 50%", "Makan malam", 'Meja di tepi <em>pantai</em>',
           "Lampu gantung menyala, ombak menemani makan malam dari Bajoy Beach Resto.")]
TIPS = ["Senja Desember: 18.01–18.15 WITA", "Kayak bisa disewa di tepi pantai", "31 Des: senja terakhir 2026, pukul 18.15", "Tanya kamar &amp; jemputan lewat WhatsApp"]
T.append(f'''<div class="s" id="wds-05" style="background:#FBF4EC"><div style="position:absolute;left:40px;right:40px;top:200px;bottom:200px;border:1.5px solid rgba(138,95,72,.4)"></div>
  <img src="{LOGO}" style="position:absolute;left:50%;transform:translateX(-50%);top:290px;width:400px" alt="">
  <div style="position:absolute;left:100px;right:100px;top:620px;text-align:center;color:#45301F">
    <div style="font-weight:700;font-size:24px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Tutup tahun di tepi pantai</div>
    <div style="font-family:'Playfair Display',serif;font-size:96px;line-height:1.1;margin-top:16px;text-shadow:0 1.5px 0 #fff">Senja ini <em style="color:#A0603E">menunggumu</em></div>
    <div style="margin-top:44px;border-top:1.5px solid rgba(138,95,72,.3)">{"".join(f'<div style="padding:24px 0;border-bottom:1.5px solid rgba(138,95,72,.3);font-size:32px">{x}</div>' for x in TIPS)}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:330px;text-align:center">
    <div style="font-weight:700;font-size:22px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Info &amp; reservasi</div>
    <div style="font-family:'Playfair Display',serif;font-size:66px;color:#45301F;margin-top:10px"><i style="color:#A0603E">WhatsApp</i> {WA}</div>
    <div style="font-weight:700;font-size:20px;letter-spacing:.2em;color:#C0592C;margin-top:20px">{TAG}</div></div></div>''')
(H / "welcome_desember_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
