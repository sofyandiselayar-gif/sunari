"""Gambar katalog WhatsApp Business: Traditional Massage, 5 slide (1080x1080): sampul, kepala, tangan, kaki, detail paket, gaya Story v2 (palet SunaRi, foto grading SunaRi).
Run: python3 social/build_massage_wa.py && node social/render_massage_wa.js -> social/massage-wa/*.png
Caption: whatsapp/KATALOG_TRADITIONAL_MASSAGE.md"""
import pathlib
from build_massage_story import INCL, WA, IG, FONTS
H = pathlib.Path(__file__).parent
CREAM, SAND, CORAL, GOLD, DRIFT, DEEP = "#FBF4EC", "#E6C89B", "#FF8A5C", "#FDB15D", "#A67C64", "#5A3E31"
HFADE = "#000 0%,#000 55%,rgba(0,0,0,.9) 62%,rgba(0,0,0,.7) 70%,rgba(0,0,0,.45) 79%,rgba(0,0,0,.2) 88%,rgba(0,0,0,.05) 95%,transparent 100%"
FADE = "#000 0%,#000 66%,rgba(0,0,0,.92) 71%,rgba(0,0,0,.76) 76%,rgba(0,0,0,.55) 81%,rgba(0,0,0,.33) 86%,rgba(0,0,0,.15) 91%,rgba(0,0,0,.04) 96%,transparent 100%"
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#bbb;font-family:Montserrat,sans-serif;color:{DEEP}}}
.t{{width:1080px;height:1080px;position:relative;overflow:hidden;margin:30px auto;background:{CREAM}}}
.pf{{font-family:'Playfair Display',serif;font-weight:400}}
.caps{{font-weight:500;text-transform:uppercase;letter-spacing:.4em;color:{DRIFT}}}
.photo{{position:absolute;left:0;top:0;width:1080px;height:1000px;background:url(../assets/photos/graded/spa__02-pijat-punggung.jpg) 50% 42%/cover;
  -webkit-mask-image:linear-gradient(180deg,{FADE});mask-image:linear-gradient(180deg,{FADE})}}
.veil{{position:absolute;left:0;top:660px;width:1080px;height:360px;background:linear-gradient(180deg,rgba(230,200,155,0) 0%,rgba(230,200,155,.22) 45%,rgba(251,244,236,.55) 80%,{CREAM} 100%)}}
.lgd{{position:absolute;left:48px;top:40px;width:240px;filter:drop-shadow(0 2px 10px rgba(20,10,5,.55))}}
.c1{{position:absolute;left:0;right:0;bottom:62px;text-align:center}}
.c1 .k{{font-size:19px;color:{DEEP}}}
.c1 h1{{font-size:96px;line-height:1.05;margin-top:8px;white-space:nowrap}} .c1 h1 i{{color:{DRIFT}}}
.c1 p{{font-size:25px;margin-top:10px}} .c1 p b{{font-weight:600}}
.lgc{{position:absolute;left:50%;transform:translateX(-50%);top:48px;width:250px}}
.t2h{{position:absolute;left:0;right:0;top:200px;text-align:center}}
.t2h .k{{font-size:18px}} .t2h h2{{font-size:64px;margin-top:6px;white-space:nowrap}} .t2h h2 i{{color:{DRIFT}}}
.card{{position:absolute;left:64px;right:64px;top:340px;height:170px;background:{SAND};border-radius:26px;display:grid;grid-template-columns:1fr 1fr 1.05fr;overflow:hidden}}
.card>div{{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.card>div+div{{border-left:2px solid rgba(90,62,49,.18)}}
.card .k{{font-size:16px;color:{DEEP};letter-spacing:.3em}}
.card .v{{font-size:37px;font-weight:600;margin-top:8px;white-space:nowrap}} .card .u{{font-size:20px;margin-top:2px}}
.card .price{{background:{CORAL};border-left:none}} .card .p{{font-family:'Playfair Display',serif;font-size:62px;line-height:1;margin-top:4px}}
.inc{{position:absolute;left:64px;right:64px;top:552px;text-align:center}}
.inc .k{{font-size:17px}}
.inc ul{{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:12px 30px;margin:18px auto 0;width:760px;text-align:left;font-size:27px}}
.inc li::before{{content:"";display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:13px;position:relative;top:-2px;background:radial-gradient(circle at 35% 30%,{GOLD},{CORAL} 70%)}}
.note{{position:absolute;left:0;right:0;top:732px;text-align:center;font-size:24px}} .note b{{font-weight:600}} .note span{{font-style:italic;color:{DRIFT}}}
.sun{{position:absolute;left:0;right:0;top:800px;display:flex;align-items:center;justify-content:center;gap:16px}}
.sun i{{width:120px;height:2px;background:{DRIFT};opacity:.45}}
.ft{{position:absolute;left:0;right:0;bottom:62px;display:flex;flex-direction:column;align-items:center;gap:18px}}
.btn{{display:flex;align-items:center;gap:12px;background:{CORAL};color:{DEEP};font-weight:600;font-size:27px;padding:18px 38px;border-radius:60px}}
.ig{{display:flex;align-items:center;gap:10px;font-size:23px;font-weight:500;color:{DRIFT}}}
.ph{{position:absolute;left:0;top:0;width:600px;height:1080px;-webkit-mask-image:linear-gradient(90deg,{HFADE});mask-image:linear-gradient(90deg,{HFADE})}}
.tx{{position:absolute;left:612px;right:56px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}}
.tx .lgs{{width:200px;margin-bottom:46px}}
.tx .n{{font-size:15px;letter-spacing:.24em;white-space:nowrap}}
.tx h2{{font-size:62px;line-height:1.08;margin-top:12px}} .tx h2 i{{color:{DRIFT}}}
.tx .ln{{width:70px;height:3px;border-radius:2px;background:linear-gradient(90deg,{GOLD},{CORAL});margin:26px 0 24px}}
.tx p{{font-size:24px;line-height:1.6}}
.tx ul{{list-style:none;margin-top:24px;font-size:24px;line-height:1.5}}
.tx li{{padding:6px 0}}
.tx li::before{{content:"";display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:13px;position:relative;top:-2px;background:radial-gradient(circle at 35% 30%,{GOLD},{CORAL} 70%)}}
.tx .ftr{{position:absolute;left:0;right:0;bottom:56px;font-size:19px;color:{DRIFT}}}
"""
SUN = f'''<svg viewBox="0 0 200 200" width="36" height="36"><defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="{CORAL}"/></linearGradient>
<mask id="sm"><rect width="200" height="200" fill="white"/><rect y="112" width="200" height="6"/><rect y="128" width="200" height="8"/><rect y="146" width="200" height="10"/><rect y="166" width="200" height="12"/></mask></defs>
<circle cx="100" cy="100" r="96" fill="url(#sg)" mask="url(#sm)"/></svg>'''
PHONE = f'<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{DEEP}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
INSTA = f'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{DRIFT}" stroke-width="1.9"><rect x="2.5" y="2.5" width="19" height="19" rx="5"/><circle cx="12" cy="12" r="4.3"/><circle cx="17.6" cy="6.4" r="1.1" fill="{DRIFT}" stroke="none"/></svg>'
s1 = f'''<div class="t" id="wa-massage-01"><div class="photo"></div><div class="veil"></div>
<img class="lgd" src="../assets/logo-sunari-color-dark.png" alt="">
<div class="c1"><div class="caps k">Spa &amp; Wellness</div><h1 class="pf">Traditional <i>Massage</i></h1>
<p><b>60–90 menit</b> · full body · khusus tamu menginap</p></div></div>'''
s5 = f'''<div class="t" id="wa-massage-05"><img class="lgc" src="../assets/logo-sunari-color.png" alt="">
<div class="t2h"><div class="caps k">Detail paket</div><h2 class="pf">Traditional <i>Massage</i></h2></div>
<div class="card">
 <div><div class="caps k">Jam layanan</div><div class="v">15.00–21.00</div><div class="u">WITA</div></div>
 <div><div class="caps k">Durasi</div><div class="v">60–90 menit</div><div class="u">per sesi</div></div>
 <div class="price"><div class="caps k">Layanan</div><div class="p" style="font-size:52px">Full body</div><div class="u">massage</div></div></div>
<div class="inc"><div class="caps k">Termasuk</div><ul>{"".join(f"<li>{x}</li>" for x in INCL)}</ul></div>
<div class="note"><b>Khusus tamu menginap</b> · <span>sebutkan nomor kamar saat reservasi</span></div>
<div class="sun"><i></i>{SUN}<i></i></div>
<div class="ft"><div class="btn">{PHONE}WhatsApp {WA}</div><div class="ig">{INSTA}{IG}</div></div></div>'''
DETAIL = [
 ("02", "04-pijat-kepala.jpg", "50% 50%", 'Kepala &amp; <i>wajah</i>',
  "Pijatan lembut di kulit kepala, pelipis, dan wajah membantu pikiran lebih tenang setelah hari yang panjang.",
  ["Kulit kepala &amp; pelipis", "Wajah &amp; dahi", "Gerakan lembut dan perlahan"]),
 ("03", "05-pijat-tangan.jpg", "100% 50%", 'Tangan &amp; <i>lengan</i>',
  "Telapak tangan, jari, dan lengan dipijat dengan minyak untuk meredakan pegal setelah mendayung kayak atau berenang.",
  ["Telapak tangan &amp; jari", "Pergelangan tangan", "Lengan bawah hingga atas"]),
 ("04", "03-pijat-kaki.jpg", "50% 50%", 'Telapak <i>kaki</i>',
  "Seharian berjalan di pasir pantai, kaki pantas dimanjakan. Pijatan di telapak kaki membuat langkah terasa ringan kembali.",
  ["Telapak kaki &amp; tumit", "Jari kaki", "Tekanan sesuai keinginan"]),
]
def detail(n, img, pos, title, text, pts):
    return f'''<div class="t" id="wa-massage-{n}"><div class="ph" style="background:url(../assets/photos/graded/spa__{img}) {pos}/cover"></div>
<div class="tx"><img class="lgs" src="../assets/logo-sunari-color.png" alt="">
<div class="caps n">Traditional Massage · {n}/05</div><h2 class="pf">{title}</h2><div class="ln"></div>
<p>{text}</p><ul>{"".join(f"<li>{x}</li>" for x in pts)}</ul>
<div class="ftr">60–90 menit · 15.00–21.00 WITA</div></div></div>'''

FT = FONTS.replace("Montserrat:wght@400;500;600;700", "Montserrat:ital,wght@0,400;0,500;0,600;0,700;1,400")
(H / "massage_wa.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FT}<style>{CSS}</style></head><body>{s1}{"".join(detail(*d) for d in DETAIL)}{s5}</body></html>')
print("ok wa")
