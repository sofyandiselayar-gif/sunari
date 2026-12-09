"""Paket Dinner "Menu Komplit": 3 story 1080x1920, tema makan malam (gelap hangat), gaya SunaRi.
Tata letak frame 1 mengikuti referensi kolase lengkung. Kalimat soft selling (lihat social/ATURAN_CAROUSEL.md).
Foto diambil dari assets/photos/paket-makan/, dipotong + color grading hangat ke social/paket-dinner/src/.
python3 social/build_paket_dinner.py && node social/render_paket_dinner.js && python3 social/export_paket_dinner.py
"""
import math, pathlib
import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).parent
PHOTOS = HERE.parent / "assets/photos/paket-makan"
OUT = HERE / "paket-dinner/src"
SRC = "paket-dinner/src/"

# ---------------- CONTENT ----------------
HARGA = "Rp150.000"
MENU = [("Ikan bakar", "Udang krispi"), ("Sate ayam", "Cah kangkung"),
        ("Tahu &amp; tempe", "Nasi putih"), ("Air mineral", "Buah segar")]
TERMASUK = ["Ruang makan indoor yang nyaman", "Pas untuk acara kantor, arisan &amp; gathering",
            "Sudah termasuk pajak 10%", "Tiket masuk area gratis", "Parkir gratis",
            "Pelayanan hingga pukul 21.00 WITA"]
WA = "+62 821-8903-3044"
# -----------------------------------------

# Potongan foto: nama -> (file sumber, pusat x, pusat y, zoom). Satu foto hanya dipakai sekali dalam seri.
CROPS = {
    "ikan":       ("03-ikan-goreng-sambal-merah", .50, .66, 1.7),
    "udang":      ("07-udang-goreng-tepung", .48, .55, 1.5),
    "prasmanan":  ("01-prasmanan-meja-panjang", .47, .52, 1.25),
    "sate":       ("05-sate-bumbu-kacang", .45, .58, 1.5),
    "tahu":       ("08-tahu-tempe-bumbu-kecap", .36, .58, 1.6),
    "ikan-bakar": ("09-makan-siang-ikan-bakar-cumi-kangkung", .17, .70, 3.4),
    "kangkung":   ("09-makan-siang-ikan-bakar-cumi-kangkung", .64, .745, 4.6),
    "ikan-duo":   ("11-makan-malam-ikan-bakar-sayur-bening", .55, .69, 4.2),
}


def grade(im, s=1.0):
    """Grading hangat ala SunaRi: putih piring jadi krem, hijau taplak diredam ke zaitun, kontras lembut, matte tipis."""
    a = np.asarray(im.convert("RGB"), float) / 255
    a = a * (1 + s * np.array([0.05, 0.015, -0.07]))
    L = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2])[..., None]
    gr = np.clip((a[..., 1:2] - np.maximum(a[..., 0:1], a[..., 2:3])) * 4, 0, 1)
    a = a * (1 - 0.45 * s * gr) + (L * np.array([0.92, 0.95, 0.72])) * 0.45 * s * gr
    wh = np.clip((L - 0.62) / 0.38, 0, 1)
    a = a * (1 - 0.18 * s * wh) + np.array([1.0, 0.90, 0.76]) * 0.18 * s * wh
    a = np.clip(a, 0, 1)
    a = a + 0.10 * s * (a - 0.5) * (1 - np.abs(2 * a - 1))  # kurva S lembut
    a = 0.025 * s + np.clip(a, 0, 1) * (1 - 0.04 * s)
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def make_crop(key, aspect, gs=1.0, prefix=""):
    f, cx, cy, zoom = CROPS[key]
    im = Image.open(PHOTOS / f"{f}.jpg")
    W, H = im.size
    w, h = W / zoom, H / zoom
    if w / h > aspect: w = h * aspect
    else: h = w / aspect
    x0 = min(max(cx * W - w / 2, 0), W - w); y0 = min(max(cy * H - h / 2, 0), H - h)
    c = grade(im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))), gs)
    if c.width > 1400: c = c.resize((1400, int(1400 / aspect)), Image.LANCZOS)
    c.save(OUT / f"{prefix}{key}.jpg", quality=92)
    return f"{SRC}{prefix}{key}.jpg"


def sector(cx, cy, r1, r2, a1, a2):
    p = lambda r, a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    (x1, y1), (x2, y2) = p(r2, a1), p(r2, a2)
    (x3, y3), (x4, y4) = p(r1, a2), p(r1, a1)
    pts = [p(r, a1 + (a2 - a1) * t / 12) for r in (r1, r2) for t in range(13)]
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    d = (f"M{x1:.1f},{y1:.1f} A{r2},{r2} 0 0 1 {x2:.1f},{y2:.1f} "
         f"L{x3:.1f},{y3:.1f} A{r1},{r1} 0 0 0 {x4:.1f},{y4:.1f} Z")
    return d, (min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))


def fan(tiles, cx, cy, r1, r2, a_start, a_end, gap, idp, rings=(), prefix=""):
    n = len(tiles)
    w = (a_end - a_start - gap * (n - 1)) / n
    defs, imgs = [], []
    for r in rings:  # garis rambut keemasan sejajar lengkung
        imgs.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="rgba(230,200,155,.32)" stroke-width="1.2"/>')
    for i, (key, gs) in enumerate(tiles):
        a1 = a_start + i * (w + gap)
        d, (x, y, bw, bh) = sector(cx, cy, r1, r2, a1, a1 + w)
        href = make_crop(key, bw / bh, gs, prefix)
        defs.append(f'<clipPath id="{idp}{i}"><path d="{d}"/></clipPath>')
        imgs.append(f'<image href="{href}" x="{x:.0f}" y="{y:.0f}" width="{bw:.0f}" height="{bh:.0f}" '
                    f'preserveAspectRatio="xMidYMid slice" clip-path="url(#{idp}{i})"/>')
        imgs.append(f'<path d="{d}" fill="none" stroke="rgba(230,200,155,.55)" stroke-width="1.2"/>')
    return (f'<svg class="fan" width="1080" height="1920" viewBox="0 0 1080 1920">'
            f'<defs>{"".join(defs)}</defs>{"".join(imgs)}</svg>')


def bg_blur(name="bg-prasmanan.jpg"):
    im = Image.open(PHOTOS / "02-prasmanan-sudut-samping.jpg").convert("RGB")
    W, H = im.size; w = H * 1080 / 1920
    im = im.crop((int(W * .30), 0, int(W * .30 + w), H)).resize((540, 960), Image.LANCZOS)
    im = grade(im, 1.0).filter(ImageFilter.GaussianBlur(6))
    im.save(OUT / name, quality=88)
    return f"{SRC}{name}"


OUT.mkdir(parents=True, exist_ok=True)

CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#777;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;background:#17110D;color:#FBF4EC;margin-bottom:40px}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:saturate(.4) brightness(.38)}
.wash{position:absolute;inset:0;background:linear-gradient(90deg,rgba(23,17,13,.92) 0%,rgba(23,17,13,.72) 42%,rgba(23,17,13,.45) 100%)}
.fan{position:absolute;inset:0}
.kick{font-weight:500;font-size:20px;letter-spacing:.42em;text-transform:uppercase;color:#E6C89B}
.pf{font-family:'Playfair Display',serif;font-weight:400;font-variant-numeric:lining-nums}
.it{font-family:'Playfair Display',serif;font-style:italic;font-weight:400;color:#FDB15D}
.orn{display:flex;align-items:center;gap:16px}
.orn i{display:block;width:84px;height:1px;background:linear-gradient(90deg,rgba(230,200,155,0),#E6C89B)}
.orn i.r{transform:scaleX(-1)}
.orn b{flex:none;width:8px;height:8px;transform:rotate(45deg);border:1px solid #E6C89B}
.orn.c{justify-content:center}
.body{font-size:28px;line-height:1.5;color:rgba(251,244,236,.86)}
.sun{flex:none;display:inline-block;width:22px;height:22px;border-radius:50%;background:linear-gradient(180deg,#FDB15D,#FF8A5C)}
.foot{position:absolute;left:72px;right:72px;bottom:60px;display:flex;justify-content:space-between;font-size:18px;font-weight:500;letter-spacing:.35em;color:rgba(230,200,155,.8)}
/* frame 1 */
.c-logo{position:absolute;right:64px;top:92px;width:300px}
.c-tx{position:absolute;left:72px;top:560px;width:430px}
.c-tx .kick{margin:30px 0 30px}
.c-h1{font-size:72px;line-height:1.05}
.c-h2{font-size:72px;line-height:1.12;margin-bottom:34px;white-space:nowrap}
.c-tx .body{width:400px}
.c-price{margin-top:40px;padding-top:28px;border-top:1px solid rgba(230,200,155,.45);width:380px}
.c-price .pf{font-size:40px;line-height:1.2}
.c-price .kick{font-size:18px;margin-top:10px}
.c-next{position:absolute;right:72px;bottom:92px;text-align:right}
.c-next .it{font-size:40px}
.c-next .kick{font-size:18px;margin-top:12px}
/* frame 2 */
.d-body{position:absolute;left:72px;right:72px;top:520px;text-align:center}
.d-h1{font-size:84px;line-height:1.08;margin:30px 0 0}
.d-h2{font-size:84px;line-height:1.1;margin-bottom:44px}
.menu{margin:46px 0 50px}
.menu div{display:flex;justify-content:center;align-items:center;gap:30px;font-size:42px;line-height:1;padding:19px 0}
.menu span{width:360px}
.menu span:first-child{text-align:right}.menu span:last-child{text-align:left}
.menu b{flex:none;width:7px;height:7px;transform:rotate(45deg);background:#E6C89B}
.price{display:flex;align-items:center;justify-content:center;gap:20px;margin-top:52px}
.price .pf{font-size:96px;line-height:1}
.d-sub{margin-top:18px}
.d-end{position:absolute;left:72px;right:72px;top:1600px;text-align:center}
.d-end .it{font-size:44px;margin-top:26px}
/* frame 3 */
.e-logo{position:absolute;left:50%;transform:translateX(-50%);top:150px;width:340px}
.e-body{position:absolute;left:72px;right:72px;top:560px;text-align:center}
.list{width:760px;margin:44px auto 0;text-align:left;list-style:none}
.list li{display:flex;align-items:center;gap:26px;font-size:30px;padding:17px 0;border-bottom:1px solid rgba(230,200,155,.22);color:rgba(251,244,236,.92)}
.list li:last-child{border-bottom:0}
.list li b{flex:none;width:8px;height:8px;transform:rotate(45deg);border:1px solid #FDB15D}
.notes{display:flex;width:760px;margin:40px auto 0;border-top:1px solid rgba(230,200,155,.45);border-bottom:1px solid rgba(230,200,155,.45)}
.notes div{flex:1;padding:24px 0;font-size:30px}
.notes div+div{border-left:1px solid rgba(230,200,155,.45)}
.notes small{display:block;font-size:17px;font-weight:500;letter-spacing:.38em;text-transform:uppercase;color:#E6C89B;margin-bottom:10px}
.cta{margin-top:58px}
.cta .pf{font-size:46px;line-height:1.25}
.cta .it{font-size:46px;line-height:1.25}
.wa{margin-top:36px;display:inline-block;padding:22px 52px;border:1px solid #E6C89B}
.wa .kick{font-size:17px;margin-bottom:8px}
.wa .pf{font-size:50px;color:#FBF4EC}
"""

ORN = '<div class="orn{c}"><i></i><b></b><i class="r"></i></div>'

if __name__ == "__main__":

    f1 = f"""<div class="s" id="paket-dinner-1">
    <img class="bg" src="{bg_blur()}" alt=""><div class="wash"></div>
    {fan([("ikan", 1.0), ("udang", 1.0), ("prasmanan", .9), ("sate", 1.0), ("tahu", 1.0)],
         -900, 960, 1400, 1720, -46, 46, 1.3, 'c', rings=(1370, 1750))}
    <img class="c-logo" src="../assets/logo-sunari-color-dark.png" alt="SunaRi">
    <div class="c-tx">
     {ORN.format(c='')}
     <div class="kick">Paket Dinner</div>
     <div class="pf c-h1">Satu meja,</div><div class="it c-h2">banyak tawa.</div>
     <div class="body">Makan malam prasmanan untuk kantor, arisan, dan keluarga.</div>
     <div class="c-price"><div class="pf">Menu Komplit</div><div class="kick">{HARGA} / orang</div></div>
    </div>
    <div class="c-next"><div class="it">Intip menunya</div><div class="kick">Ketuk &nbsp;→</div></div>
    </div>"""

    menu = "".join(f"<div><span>{a}</span><b></b><span>{b}</span></div>" for a, b in MENU)
    f2 = f"""<div class="s" id="paket-dinner-2">
    {fan([("ikan-bakar", 1.0), ("ikan-duo", .9), ("kangkung", .55)], 540, 2500, 2110, 2500, -90 - 14.6, -90 + 14.6, .9, 'b', rings=(2085,))}
    <div class="d-body">
     <div class="kick">Menu Komplit · Prasmanan</div>
     <div class="pf d-h1">Hangat dari dapur,</div><div class="it d-h2">langsung ke meja.</div>
     {ORN.format(c=' c')}
     <div class="menu pf">{menu}</div>
     {ORN.format(c=' c')}
     <div class="price"><i class="sun"></i><span class="pf">{HARGA}</span></div>
     <div class="kick d-sub">per orang · sudah termasuk pajak</div>
    </div>
    <div class="d-end">{ORN.format(c=" c")}<div class="it">Makan bersama, pulang membawa cerita.</div></div>
    <div class="foot"><span>SUNARI · SELAYAR</span><span>02 — 03</span></div>
    </div>"""

    li = "".join(f"<li><b></b>{x}</li>" for x in TERMASUK)
    f3 = f"""<div class="s" id="paket-dinner-3">
    <svg class="fan" width="1080" height="1920" viewBox="0 0 1080 1920">
     <circle cx="540" cy="-1180" r="1560" fill="none" stroke="rgba(230,200,155,.30)" stroke-width="1.2"/>
     <circle cx="540" cy="-1180" r="1600" fill="none" stroke="rgba(230,200,155,.18)" stroke-width="1.2"/>
    </svg>
    <img class="e-logo" src="../assets/logo-sunari-color-dark.png" alt="SunaRi">
    <div class="e-body">
     <div class="kick">Sudah termasuk</div>
     <div class="pf d-h1" style="font-size:78px">Kamu cukup datang,</div><div class="it d-h2" style="font-size:78px;margin-bottom:0">sisanya biar kami.</div>
     <ul class="list">{li}</ul>
     <div class="notes"><div><small>Minimal</small>20 orang</div><div><small>Pesan</small>Paling lambat H-1</div></div>
     <div class="cta"><div class="pf">Ceritakan rencana acaramu,</div><div class="it">kami bantu siapkan.</div>
      <div class="wa"><div class="kick">Reservasi via WhatsApp</div><div class="pf">{WA}</div></div></div>
    </div>
    <div class="foot"><span>SUNARI · SELAYAR</span><span>03 — 03</span></div>
    </div>"""

    html = f"""<!doctype html><html lang="id"><head><meta charset="utf-8">
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">
    <style>{CSS}</style></head><body>{f1}{f2}{f3}</body></html>"""
    (HERE / "paket_dinner.html").write_text(html, encoding="utf-8")
    print("ok")
