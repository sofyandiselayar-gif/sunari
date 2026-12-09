"""Paket Dinner "Menu Komplit": 2 story 1080x1920 (sampul lengkung foto + rincian paket).
Tata letak mengikuti referensi kolase lengkung, gaya SunaRi (Shell Cream, Playfair + Montserrat, satu aksen Coral).
python3 social/build_paket_dinner.py && node social/render_paket_dinner.js && python3 social/export_paket_dinner.py
"""
import math, pathlib

HERE = pathlib.Path(__file__).parent
SRC = "paket-dinner/src/"

# ---------------- CONTENT ----------------
HARGA = "Rp150.000"
MENU = ["Ikan bakar", "Udang krispi", "Sate ayam", "Cah kangkung", "Tahu &amp; tempe",
        "Nasi putih", "Air mineral", "Buah segar"]
TERMASUK = ["Area makan indoor yang nyaman", "Cocok untuk acara kantor, arisan &amp; gathering",
            "Sudah termasuk pajak 10%", "Tiket masuk area gratis", "Gratis parkir",
            "Pelayanan hingga 21.00 WITA"]
WA = "+62 821-8903-3044"
# Foto lengkung (atas ke bawah / kiri ke kanan)
TILES_COVER = ["ikan.jpg", "udang.jpg", "ikan-bakar.jpg", "sate.jpg", "tahu-tempe.jpg"]
TILES_BAND = ["tahu-tempe.jpg", "ikan.jpg", "prasmanan-samping.jpg", "udang.jpg", "ikan-bakar-kangkung.jpg"]
# -----------------------------------------


def sector(cx, cy, r1, r2, a1, a2):
    """Path cincin (annular sector), sudut dalam derajat, 0 = kanan, searah jarum jam (y ke bawah)."""
    p = lambda r, a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    (x1, y1), (x2, y2) = p(r2, a1), p(r2, a2)
    (x3, y3), (x4, y4) = p(r1, a2), p(r1, a1)
    pts = [p(r, a1 + (a2 - a1) * t / 8) for r in (r1, r2) for t in range(9)]
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    bbox = (min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))
    d = (f"M{x1:.1f},{y1:.1f} A{r2},{r2} 0 0 1 {x2:.1f},{y2:.1f} "
         f"L{x3:.1f},{y3:.1f} A{r1},{r1} 0 0 0 {x4:.1f},{y4:.1f} Z")
    return d, bbox


def fan(tiles, cx, cy, r1, r2, a_start, a_end, gap, idp):
    n = len(tiles)
    w = (a_end - a_start - gap * (n - 1)) / n
    defs, imgs = [], []
    for i, f in enumerate(tiles):
        a1 = a_start + i * (w + gap)
        d, (x, y, bw, bh) = sector(cx, cy, r1, r2, a1, a1 + w)
        defs.append(f'<clipPath id="{idp}{i}"><path d="{d}"/></clipPath>')
        imgs.append(f'<image href="{SRC}{f}" x="{x:.0f}" y="{y:.0f}" width="{bw:.0f}" height="{bh:.0f}" '
                    f'preserveAspectRatio="xMidYMid slice" clip-path="url(#{idp}{i})"/>')
        imgs.append(f'<path d="{d}" fill="none" stroke="rgba(166,124,100,.35)" stroke-width="1"/>')
    return (f'<svg class="fan" width="1080" height="1920" viewBox="0 0 1080 1920">'
            f'<defs>{"".join(defs)}</defs>{"".join(imgs)}</svg>')


CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;background:#FBF4EC;color:#5A3E31;margin-bottom:40px}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:grayscale(1) sepia(.35);opacity:.13}
.wash{position:absolute;inset:0;background:linear-gradient(90deg,#FBF4EC 0%,rgba(251,244,236,.92) 38%,rgba(251,244,236,.55) 100%)}
.fan{position:absolute;inset:0}
.kick{font-weight:500;font-size:20px;letter-spacing:.4em;text-transform:uppercase;color:#A67C64}
.pf{font-family:'Playfair Display',serif;font-weight:400;font-variant-numeric:lining-nums}
.it{font-family:'Playfair Display',serif;font-style:italic;font-weight:400;color:#A67C64}
.hr{height:1px;background:rgba(166,124,100,.45)}
.sun{flex:none;display:inline-block;width:26px;height:26px;border-radius:50%;background:linear-gradient(180deg,#FDB15D,#FF8A5C);vertical-align:middle}
/* sampul */
.c-logo{position:absolute;right:72px;top:84px;width:290px}
.c-tx{position:absolute;left:72px;top:600px;width:360px}
.c-tx .hr{width:150px}
.c-tx .kick{margin:34px 0 26px}
.c-h1{font-size:104px;line-height:1}
.c-h2{font-size:104px;line-height:1.05;margin-bottom:30px}
.c-menu{font-size:40px;line-height:1.1}
.c-price{display:flex;align-items:center;gap:16px;margin:34px 0 4px}
.c-price b{font-size:62px;font-weight:400}
.c-per{font-size:20px;font-weight:500;color:#A67C64;letter-spacing:.3em;text-transform:uppercase;margin:0 0 34px 42px}
.c-note{font-size:21px;line-height:1.6;font-weight:500;color:#A67C64;letter-spacing:.04em;margin-top:30px}
.c-res{position:absolute;right:72px;bottom:96px;text-align:right}
.c-res .kick{font-size:19px;margin-bottom:12px}
.c-res .pf{font-size:40px}
.c-res .sm{font-size:19px;font-weight:500;letter-spacing:.3em;color:#A67C64;margin-top:12px;text-transform:uppercase}
/* rincian */
.d-body{position:absolute;left:72px;right:72px;top:470px;text-align:center}
.d-h1{font-size:96px;line-height:1.05;margin:22px 0 10px}
.d-price{display:flex;align-items:center;justify-content:center;gap:16px;margin:8px 0 40px}
.d-price b{font-size:64px;font-weight:400}
.d-price span{font-size:22px;font-weight:500;color:#A67C64;letter-spacing:.06em;margin-top:20px}
.cols{display:grid;grid-template-columns:400px 1fr;gap:0 52px;text-align:left;margin-top:44px}
.cols .kick{font-size:19px;margin-bottom:22px}
.cols ul{list-style:none}
.cols li{font-size:28px;line-height:1.3;padding:11px 0;border-bottom:1px solid rgba(166,124,100,.28)}
.cols li:last-child{border-bottom:0}
.mn li::before{content:"";display:inline-block;width:7px;height:7px;transform:rotate(45deg);border:1px solid #A67C64;margin:0 18px 5px 2px}
.tm li{padding-left:40px;text-indent:-40px}
.tm li::before{content:"✓";display:inline-block;width:40px;text-indent:0;color:#A67C64;font-size:24px}
.notes{display:flex;justify-content:center;gap:0;margin-top:46px;padding:26px 0;border-top:1px solid rgba(166,124,100,.45);border-bottom:1px solid rgba(166,124,100,.45)}
.notes div{flex:1;font-size:28px}
.notes div+div{border-left:1px solid rgba(166,124,100,.45)}
.notes small{display:block;font-size:18px;font-weight:500;letter-spacing:.35em;text-transform:uppercase;color:#A67C64;margin-bottom:8px}
.cta{margin-top:44px}
.cta .kick{font-size:19px;margin-bottom:10px}
.cta .pf{font-size:54px}
.d-logo{position:absolute;left:50%;transform:translateX(-50%);bottom:118px;width:230px}
.foot{position:absolute;left:72px;right:72px;bottom:56px;display:flex;justify-content:space-between;font-size:18px;font-weight:500;letter-spacing:.35em;color:#A67C64}
"""

cover = f"""<div class="s" id="paket-dinner-1">
<img class="bg" src="{SRC}prasmanan-samping.jpg" alt=""><div class="wash"></div>
{fan(TILES_COVER, -760, 960, 1220, 1580, -54, 54, 1.4, 'c')}
<img class="c-logo" src="../assets/logo-sunari-color.png" alt="SunaRi">
<div class="c-tx">
 <div class="hr"></div>
 <div class="kick">Set up indoor</div>
 <div class="pf c-h1">Paket</div><div class="it c-h2">Dinner</div>
 <div class="pf c-menu">Menu Komplit<br><span style="font-size:30px;color:#A67C64">· prasmanan ·</span></div>
 <div class="c-price"><i class="sun"></i><b class="pf">{HARGA}</b></div>
 <div class="c-per">per orang</div>
 <div class="hr"></div>
 <div class="c-note">Min. 20 pax<br>Pesan paling lambat H-1</div>
</div>
<div class="c-res"><div class="kick">Reservasi</div><div class="pf">{WA}</div><div class="sm">WhatsApp · Selayar</div></div>
</div>"""

li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
detail = f"""<div class="s" id="paket-dinner-2">
{fan(TILES_BAND, 540, 2400, 2060, 2400, -90 - 16.8, -90 + 16.8, 0.7, 'b')}
<div class="d-body">
 <div class="kick">Paket Dinner · Set up indoor</div>
 <div class="d-h1"><span class="pf">Menu</span> <span class="it">Komplit</span></div>
 <div class="d-price"><i class="sun"></i><b class="pf">{HARGA}</b><span>/orang · prasmanan</span></div>
 <div class="hr"></div>
 <div class="cols">
  <div><div class="kick">Menu</div><ul class="mn">{li(MENU)}</ul></div>
  <div><div class="kick">Sudah termasuk</div><ul class="tm">{li(TERMASUK)}</ul></div>
 </div>
 <div class="notes"><div><small>Minimum</small>20 pax</div><div><small>Pemesanan</small>Paling lambat H-1</div></div>
 <div class="cta"><div class="kick">Reservasi via WhatsApp</div><div class="pf">{WA}</div></div>
</div>
<img class="d-logo" src="../assets/logo-sunari-color.png" alt="SunaRi">
<div class="foot"><span>SUNARI · SELAYAR</span><span>02 — 02</span></div>
</div>"""

html = f"""<!doctype html><html lang="id"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{cover}{detail}</body></html>"""
(HERE / "paket_dinner.html").write_text(html, encoding="utf-8")
print("ok")
