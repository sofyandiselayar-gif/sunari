"""Kit gaya Instagram SunaRi: satu sumber CSS & komponen agar semua feed (1080x1350) dan story (1080x1920) konsisten.
Dipakai oleh build_*.py baru. Render: node social/render_ig.js <file.html> <folder-output>
Aturan: objek utama besar & utuh, teks tidak menimpa objek, teks isi >= 26px, area aman story (atas 250px & bawah 300px tanpa teks penting)."""
P = "../assets/photos/"; LOGO_D = "../assets/logo-sunari-color-dark.png"; LOGO = "../assets/logo-sunari-color.png"
WA = "0821-8903-3044"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;1,400&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#FBF4EC;color:#5A3E31}
.t.s{height:1920px}
i{font-style:italic}
.dot{display:inline-block;width:16px;height:16px;border-radius:50%;background:linear-gradient(180deg,#FDB15D,#FF8A5C);margin-right:12px;vertical-align:-2px;flex:none}
/* framed slide */
.ph{position:absolute;left:72px;top:72px;width:936px;height:760px;overflow:hidden;outline:1.5px solid rgba(166,124,100,.6);outline-offset:10px}
.ph img,.cov{width:100%;height:100%;object-fit:cover;display:block}
.pg{position:absolute;right:96px;top:96px;font-weight:600;font-size:19px;letter-spacing:.2em;color:#FBF4EC;background:rgba(40,24,14,.5);padding:9px 16px;z-index:3}
.kick{position:absolute;left:72px;font-weight:600;font-size:22px;letter-spacing:.26em;text-transform:uppercase;color:#7A5039}
.ttl{position:absolute;left:72px;right:72px;font-family:'Playfair Display',serif;font-size:66px;line-height:1.08}
.ttl i{color:#A67C64}
.body{position:absolute;left:72px;right:72px;font-size:30px;line-height:1.45}
.bt{position:absolute;left:72px;right:72px;bottom:44px;display:flex;justify-content:space-between;align-items:center;padding-top:16px;border-top:1px solid rgba(166,124,100,.45);font-weight:600;font-size:20px;letter-spacing:.2em;text-transform:uppercase;color:#7A5039}
/* full-photo slide */
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,24,14,.62) 0%,rgba(40,24,14,.12) 38%,rgba(40,24,14,.1) 60%,rgba(40,24,14,.72) 100%)}
.lg{position:absolute;left:72px;top:72px;width:230px;z-index:2}
.s .lg{top:110px}
.fk{position:absolute;left:72px;font-weight:600;font-size:24px;letter-spacing:.3em;text-transform:uppercase;color:#FDB15D;z-index:2}
.fh{position:absolute;left:72px;right:72px;font-family:'Playfair Display',serif;font-size:82px;line-height:1.06;color:#FBF4EC;text-shadow:0 2px 18px rgba(40,24,14,.5);z-index:2}
.fh i{color:#FDB15D}
.fb{position:absolute;left:72px;right:72px;bottom:72px;display:flex;justify-content:space-between;align-items:flex-end;gap:30px;color:#FBF4EC;text-shadow:0 1px 10px rgba(40,24,14,.6);z-index:2}
.fb p{font-size:30px;line-height:1.45;font-weight:500}
.fb span{font-weight:600;font-size:22px;letter-spacing:.24em;text-transform:uppercase;white-space:nowrap}
/* CTA card */
.card{position:absolute;left:72px;right:72px;bottom:72px;background:rgba(251,244,236,.97);padding:44px 48px 40px;z-index:2}
.card .ct{font-family:'Playfair Display',serif;font-size:56px;line-height:1.08}
.card .ct i{color:#A67C64}
.card ul{list-style:none;margin-top:22px;border-top:1px solid rgba(166,124,100,.45)}
.card li{display:flex;align-items:center;font-size:28px;line-height:1.35;padding:15px 0;border-bottom:1px solid rgba(166,124,100,.3)}
.card li b{font-weight:600}
.card .note{font-size:26px;line-height:1.45;margin-top:18px}
.cta{margin-top:24px;height:88px;background:#FF8A5C;display:flex;align-items:center;justify-content:center;gap:18px;font-weight:600;font-size:23px;letter-spacing:.16em;text-transform:uppercase;color:#5A3E31}
.cta span{font-family:'Playfair Display',serif;font-weight:400;font-size:36px;letter-spacing:.02em;text-transform:none}
/* question slide (kuis) */
.opt{position:absolute;left:72px;right:72px;height:290px;display:flex;gap:40px;align-items:center}
.opt .im{flex:none;width:440px;height:290px;overflow:hidden;outline:1.5px solid rgba(166,124,100,.6);outline-offset:8px}
.opt .lt{display:flex;align-items:center;gap:18px}
.opt .let{width:62px;height:62px;border-radius:50%;background:linear-gradient(180deg,#FDB15D,#FF8A5C);display:flex;align-items:center;justify-content:center;font-family:'Playfair Display',serif;font-size:34px;color:#5A3E31;flex:none}
.opt h3{font-family:'Playfair Display',serif;font-weight:400;font-size:44px;line-height:1.05}
.opt p{font-size:26px;line-height:1.4;margin-top:14px}
/* checklist */
.chk{position:absolute;left:72px;right:72px;list-style:none;border-top:1px solid rgba(166,124,100,.45)}
.chk li{display:flex;align-items:center;font-size:29px;line-height:1.3;padding:13px 0;border-bottom:1px solid rgba(166,124,100,.3)}
/* phone mockup */
.phone{position:absolute;border:13px solid #1d1611;border-radius:64px;overflow:hidden;background:#1d1611;box-shadow:0 30px 60px rgba(90,62,49,.28)}
.phone img{width:100%;height:100%;object-fit:cover;display:block}
.phone .isl{position:absolute;left:50%;top:16px;transform:translateX(-50%);width:30%;height:5.2%;max-height:34px;background:#000;border-radius:20px}
.phone .lk{position:absolute;left:0;right:0;text-align:center;color:#fff;text-shadow:0 1px 8px rgba(0,0,0,.35)}
.phone .lk small{display:block;font-weight:500}
.phone .lk b{display:block;font-weight:500;line-height:1}
/* story sticker area */
.stk{position:absolute;left:190px;right:190px;height:250px;border:3px dashed rgba(251,244,236,.9);background:rgba(40,24,14,.25);display:flex;align-items:center;justify-content:center;text-align:center;font-weight:600;font-size:20px;letter-spacing:.22em;text-transform:uppercase;color:#FBF4EC;z-index:2}
.wm{position:absolute;left:0;right:0;bottom:330px;text-align:center;font-weight:600;font-size:20px;letter-spacing:.34em;text-transform:uppercase;color:rgba(251,244,236,.85);text-shadow:0 1px 8px rgba(0,0,0,.45)}
"""

def page(slides):
    return f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(slides)}</body></html>'

def img(src, pos="50% 50%", cls="cov", extra=""):
    return f'<img class="{cls}" src="{P}{src}" style="object-position:{pos};{extra}" alt="">'

def full(id, src, pos, kicker, title, foot, right="Geser →", story=False, top=None, shade="", pw=None):
    """Foto penuh + judul di atas + teks kecil di bawah. pw = lebar maks teks bawah (px) agar tidak menimpa objek."""
    k_top, h_top = (top or ((440, 484) if story else (210, 254)))
    return f'''<div class="t{' s' if story else ''}" id="{id}">{img(src, pos, "bg")}<div class="sh" style="{shade}"></div>
  <img class="lg" src="{LOGO_D}" alt=""><div class="fk" style="top:{k_top}px">{kicker}</div><div class="fh" style="top:{h_top}px">{title}</div>
  <div class="fb" style="{'bottom:330px' if story else ''}"><p style="{f'max-width:{pw}px' if pw else ''}">{foot}</p><span>{right}</span></div></div>'''

def framed(id, src, pos, page_no, kicker, title, body, footer, right="Geser →", extra="", two_line=True):
    return f'''<div class="t" id="{id}"><div class="ph">{img(src, pos)}</div>{extra}
  <div class="pg">{page_no}</div>
  <div class="kick" style="top:878px">{kicker}</div><div class="ttl" style="top:918px">{title}</div><div class="body" style="top:{1086 if two_line else 1010}px">{body}</div>
  <div class="bt"><span><span class="dot"></span>{footer}</span><span>{right}</span></div></div>'''

def cta(id, src, pos, kicker, title, bullets, wa_label="Info &amp; reservasi WA", note="", story=False, shade="background:linear-gradient(180deg,rgba(40,24,14,.55),rgba(40,24,14,.1) 40%)", top=False):
    """Slide ajakan. top=True: kartu di atas (untuk foto yang objeknya di bagian bawah, mis. matahari di cakrawala)."""
    lis = "".join(f'<li><span class="dot"></span><span>{b}</span></li>' for b in bullets)
    if top:
        kick = f'<div style="font-weight:600;font-size:21px;letter-spacing:.26em;text-transform:uppercase;color:#7A5039;margin-bottom:14px">{kicker}</div>'
        pos_card, kicker_html = f"top:{440 if story else 190}px;bottom:auto", ""
        shade = "background:linear-gradient(180deg,rgba(40,24,14,.35),rgba(40,24,14,0) 30%)"
    else:
        kick, pos_card = "", ("bottom:300px" if story else "")
        kicker_html = f'<div class="fk" style="top:{440 if story else 210}px">{kicker}</div>'
    return f'''<div class="t{' s' if story else ''}" id="{id}">{img(src, pos, "bg")}<div class="sh" style="{shade}"></div>
  <img class="lg" src="{LOGO_D}" alt="">{kicker_html}
  <div class="card" style="{pos_card}">{kick}<div class="ct">{title}</div><ul>{lis}</ul>{f'<div class="note">{note}</div>' if note else ''}
    <div class="cta">{wa_label} <span>{WA}</span></div></div></div>'''

def question(id, page_no, kicker, title, options, footer):
    rows = ""
    for n, (letter, label, detail, src, pos) in enumerate(options):
        rows += f'''<div class="opt" style="top:{300 + n * 316}px"><div class="im">{img(src, pos)}</div>
      <div><div class="lt"><span class="let">{letter}</span><h3>{label}</h3></div><p>{detail}</p></div></div>'''
    return f'''<div class="t" id="{id}"><div class="kick" style="top:80px">{kicker}</div>
  <div style="position:absolute;right:72px;top:76px;font-weight:600;font-size:20px;letter-spacing:.2em;color:#7A5039">{page_no}</div>
  <div class="ttl" style="top:120px">{title}</div>{rows}
  <div class="bt"><span><span class="dot"></span>{footer}</span><span>Geser →</span></div></div>'''

def phone(src, pos, left, top, h, clock="18.03", date="Minggu, 6 Desember", z=1):
    w = round(h * 9 / 19.5)
    return f'''<div class="phone" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;z-index:{z}">{img(src, pos)}<div class="isl"></div>
  <div class="lk" style="top:{round(h * .09)}px"><small style="font-size:{round(h * .022)}px">{date}</small><b style="font-size:{round(h * .095)}px;margin-top:{round(h * .006)}px">{clock}</b></div></div>'''
