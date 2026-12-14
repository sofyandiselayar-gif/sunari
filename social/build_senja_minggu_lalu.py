"""Konten "Senja Minggu Lalu" · catatan tiga sore (Rabu 9, Kamis 10, Jumat 11 Des 2026) · 12 slide.
Hanya foto senja minggu lalu (senja/160-185, jam dari EXIF). Gaya sama dengan "Di Balik Atap":
foto penuh, catatan Playfair italic berpanah, kilau, bar bawah, baris ikon dan tombol DM di slide akhir.
Bedanya: label tiap slide memuat hari dan jam foto, foto 9:16 boleh berbeda dari feed (ssrc) bila foto
lanskap terlalu sempit, dan foto bisa di-zoom (fz / sz) supaya matahari tidak tertutup teks.
Run: python3 social/build_senja_minggu_lalu.py && node social/render_ig.js social/senja-minggu-lalu.html social/senja-minggu-lalu/render"""
from pathlib import Path
from PIL import Image
import math

ROOT = Path(__file__).resolve().parent.parent
P = "../assets/photos/"; LOGO = "../assets/logo-sunari-cream.png"
CREAM, GOLD, CORAL, DEEP = "#FBF4EC", "#FDB15D", "#FF8A5C", "#5A3E31"

IC = {
 "matahari": '<path d="M12 44 A20 20 0 0 1 52 44 M4 44 H60 M32 8 V16 M12 16 L18 22 M52 16 L46 22 M4 32 L12 34 M60 32 L52 34 M14 54 H50"/>',
 "ombak": '<path d="M4 30 C12 22 20 22 28 30 S44 38 52 30 S60 26 62 28 M4 46 C12 38 20 38 28 46 S44 54 52 46 S60 42 62 44"/>',
 "kayak": '<path d="M4 42 Q32 54 60 42 Q32 34 4 42 Z M18 20 L46 62 M14 14 L20 23 M44 59 L50 68"/>',
 "bale": '<path d="M4 26 L32 8 L60 26 Z M12 26 V58 M52 26 V58 M8 44 H56"/>',
 "rumah": '<path d="M32 4 L6 58 H58 Z M32 22 L18 50 H46 Z M32 4 V22 M4 58 H60"/>',
}
def kilau(x, y, s=46, rot=0):
    return (f'<svg class="ic" viewBox="0 0 40 40" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({rot}deg);stroke:{GOLD}">'
            '<path d="M20 4 V14 M6 12 L13 18 M34 12 L27 18"/></svg>')

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#bbb;font-family:Montserrat,sans-serif;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}}
.t{{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#2a1d15;color:{CREAM}}}
.t.s{{height:1920px}}
.bg{{position:absolute;max-width:none;image-rendering:high-quality}}
.sh{{position:absolute;inset:0}}
.lg{{position:absolute;left:50%;transform:translateX(-50%);width:220px;z-index:3}}
.tri{{position:absolute;left:0;right:0;text-align:center;font-weight:600;font-size:21px;letter-spacing:.32em;color:{CREAM};z-index:3;text-shadow:0 1px 3px rgba(30,18,10,.8)}}
.tri b{{color:{GOLD};font-weight:600;margin:0 14px}}
.hd{{position:absolute;left:90px;right:90px;text-align:center;z-index:3;text-shadow:0 2px 6px rgba(30,18,10,.55),0 0 24px rgba(30,18,10,.35)}}
.s .hd{{left:150px;right:150px}}
.hd .k{{font-weight:600;font-size:24px;letter-spacing:.28em;text-transform:uppercase;color:{GOLD};margin-bottom:18px}}
.hd h1{{font-family:'Playfair Display',serif;font-weight:400;font-size:88px;line-height:1.03}}
.s .hd h1{{font-size:84px}}
.hd h1 i{{color:{GOLD};font-weight:500}}
.hd p{{font-size:30px;line-height:1.42;font-weight:500;margin:22px auto 0;max-width:840px;text-wrap:balance}}
.ic{{position:absolute;fill:none;stroke:{CREAM};stroke-width:3;stroke-linecap:round;stroke-linejoin:round;z-index:2;
     filter:drop-shadow(0 1px 2px rgba(30,18,10,.85)) drop-shadow(0 0 3px rgba(253,177,93,.6))}}
.ar{{position:absolute;inset:0;width:100%;height:100%;z-index:2;fill:none;stroke:{CREAM};stroke-width:4;stroke-linecap:round;stroke-linejoin:round;
     filter:drop-shadow(0 1px 2px rgba(30,18,10,.9)) drop-shadow(0 0 3px rgba(253,177,93,.55))}}
.nt{{position:absolute;z-index:3;font-family:'Playfair Display',serif;font-style:italic;font-weight:600;font-size:42px;line-height:1.08;color:{CREAM};
     text-shadow:0 1px 2px rgba(30,18,10,.95),0 0 6px rgba(30,18,10,.85),0 0 16px rgba(30,18,10,.6);white-space:nowrap;text-align:center}}
.nt:after{{content:"";display:block;height:5px;width:70%;margin:8px auto 0;border-radius:4px;background:linear-gradient(90deg,{GOLD},{CORAL});box-shadow:0 1px 3px rgba(30,18,10,.6)}}
.bar{{position:absolute;left:72px;right:72px;z-index:3;display:flex;justify-content:space-between;align-items:center;padding-top:18px;
      border-top:2px solid rgba(251,244,236,.6);font-weight:600;font-size:22px;letter-spacing:.22em;text-transform:uppercase;text-shadow:0 1px 3px rgba(30,18,10,.7)}}
.s .bar{{left:150px;right:150px;font-size:21px;letter-spacing:.16em}}
.bar span:last-child{{color:{GOLD}}}
.row{{position:absolute;left:56px;right:56px;z-index:3;display:flex;justify-content:space-between;align-items:center}}
.row div{{flex:1;display:flex;align-items:center;justify-content:center;gap:12px;font-weight:600;font-size:17px;letter-spacing:.12em;line-height:1.25;text-transform:uppercase;text-shadow:0 1px 3px rgba(30,18,10,.7)}}
.row div+div{{border-left:2px solid rgba(251,244,236,.5)}}
.row svg{{width:48px;height:48px;flex:none;fill:none;stroke:{CREAM};stroke-width:3.2;stroke-linecap:round;stroke-linejoin:round;overflow:visible}}
.s .row{{left:150px;right:150px}}
.s .row div{{flex-direction:column;gap:10px;text-align:center;font-size:16px;letter-spacing:.1em}}
.cta{{position:absolute;left:72px;right:72px;z-index:3;display:flex;justify-content:space-between;align-items:center}}
.s .cta{{left:150px;right:150px;flex-direction:column;gap:30px}}
.tag{{font-family:'Playfair Display',serif;font-style:italic;font-weight:500;font-size:42px;text-shadow:0 1px 3px rgba(30,18,10,.7)}}
.tag:after{{content:"";display:block;height:5px;width:100%;margin-top:6px;border-radius:4px;background:linear-gradient(90deg,{GOLD},{CORAL})}}
.pill{{display:flex;align-items:center;gap:22px}}
.pill b{{display:flex;align-items:center;gap:12px;background:{GOLD};color:{DEEP};font-weight:600;font-size:26px;letter-spacing:.16em;padding:22px 38px;border-radius:60px}}
.pill small{{font-weight:600;font-size:18px;letter-spacing:.16em;line-height:1.4;text-shadow:0 1px 3px rgba(30,18,10,.7)}}
"""

def crop(src, W, H, pos, k=1):
    """Ukuran dan posisi foto (object-fit:cover + zoom k). pos = titik fokus relatif (0..1)."""
    w, h = Image.open(ROOT / "assets/photos" / src).size
    s = max(W / w, H / h) * k; dw, dh = w * s, h * s
    return dw, dh, (W - dw) * pos[0], (H - dh) * pos[1]

def notes(src, W, H, pos, anns, k=1, sparks=()):
    """anns: (teks, (fx,fy) catatan, (fx,fy) target, lengkung); koordinat relatif terhadap foto asli.
    9:16: catatan dijaga di area aman Story + TikTok (atas 270, kanan 150)."""
    dw, dh, ox, oy = crop(src, W, H, pos, k); out, paths = [], []
    tall = H > 1500; rmar = 150 if tall else 40
    for txt, n, t, bend in anns:
        nx, ny = ox + n[0] * dw, oy + n[1] * dh
        tx, ty = ox + t[0] * dw, oy + t[1] * dh
        nw = 30 * max(len(x) for x in txt.split("<br>")) * .74 + 24
        nx = min(max(nx, 50 + nw / 2), W - rmar - nw / 2)
        if tall: ny = max(ny, 270)
        lines = txt.count("<br>") + 1; nh = lines * 45 + 13
        out.append(f'<div class="nt" style="left:{nx - nw / 2:.0f}px;top:{ny:.0f}px;width:{nw:.0f}px">{txt}</div>')
        sy = ny + nh + 14 if ty > ny + nh else ny - 12
        sx = nx + (nw / 2 + 10 if tx > nx + nw / 2 else (-nw / 2 - 10 if tx < nx - nw / 2 else 0))
        if abs(tx - nx) > nw / 2: sy = ny + nh / 2
        d = math.hypot(tx - sx, ty - sy); ux, uy = (tx - sx) / d, (ty - sy) / d
        ex, ey = tx - ux * 24, ty - uy * 24
        cx, cy = (sx + ex) / 2 - uy * bend, (sy + ey) / 2 + ux * bend
        a = math.atan2(ey - cy, ex - cx)
        h1 = (ex - 24 * math.cos(a - .5), ey - 24 * math.sin(a - .5)); h2 = (ex - 24 * math.cos(a + .5), ey - 24 * math.sin(a + .5))
        paths.append(f'<path d="M{sx:.0f} {sy:.0f} Q{cx:.0f} {cy:.0f} {ex:.0f} {ey:.0f} M{h1[0]:.0f} {h1[1]:.0f} L{ex:.0f} {ey:.0f} L{h2[0]:.0f} {h2[1]:.0f}"/>')
    for fx, fy, rot in sparks:
        out.append(kilau(ox + fx * dw - 26, oy + fy * dh - 52, 52, rot))
    return "".join(out) + f'<svg class="ar" viewBox="0 0 {W} {H}">{"".join(paths)}</svg>'

ROW = [("matahari", "Senja<br>pantai"), ("ombak", "Laut<br>tenang"), ("kayak", "Kayak<br>sore"), ("bale", "Bale<br>tepi laut"), ("rumah", "Bungalow<br>A-frame")]
def row(top):
    return f'<div class="row" style="top:{top}px">' + "".join(
        f'<div><svg viewBox="0 0 64 64">{IC[i]}</svg><span>{l}</span></div>' for i, l in ROW) + "</div>"

def slide(i, d, story, N):
    """story=True: 1080x1920 yang aman sekaligus untuk IG Story dan TikTok (atas >= 250, bawah >= 420, kanan 150)."""
    W, H = 1080, (1920 if story else 1350)
    src = d.get("ssrc", d["src"]) if story else d["src"]
    pos = d.get("spos", d.get("pos", (.5, .5))) if story else d.get("pos", (.5, .5))
    z = d.get("sz", 1) if story else d.get("fz", 1)
    head = d.get("shead", "bottom") if story else d.get("head", "top")
    sh = d.get("sh", .62)
    end = i in (1, N)
    if head == "top" and story and end:
        shade = ("background:linear-gradient(180deg,rgba(30,18,10,.7) 0%,rgba(30,18,10,.45) 30%,rgba(30,18,10,0) 44%,"
                 "rgba(30,18,10,0) 56%,rgba(30,18,10,.72) 70%,rgba(30,18,10,.8) 100%)")
    elif head == "top" and story:
        shade = ("background:linear-gradient(180deg,rgba(30,18,10,.68) 0%,rgba(30,18,10,.46) 28%,rgba(30,18,10,.18) 40%,rgba(30,18,10,0) 50%,"
                 "rgba(30,18,10,0) 78%,rgba(30,18,10,.35) 100%)")
    elif head == "top":
        shade = (f"background:linear-gradient(180deg,rgba(30,18,10,{sh}) 0%,rgba(30,18,10,{sh*.55}) 28%,"
                 f"rgba(30,18,10,0) 46%,rgba(30,18,10,0) 76%,rgba(30,18,10,.6) 100%)")
    elif story:
        shade = ("background:linear-gradient(180deg,rgba(30,18,10,.45) 0%,rgba(30,18,10,0) 18%,rgba(30,18,10,0) 46%,"
                 "rgba(30,18,10,.72) 62%,rgba(30,18,10,.8) 80%,rgba(30,18,10,.7) 100%)")
    else:
        shade = "background:linear-gradient(180deg,rgba(30,18,10,.45) 0%,rgba(30,18,10,0) 16%,rgba(30,18,10,0) 50%,rgba(30,18,10,.78) 80%,rgba(30,18,10,.88) 100%)"
    bot = 440 if story else 44
    sub = f'<p>{d["sub"]}</p>' if d.get("sub") and (story or d.get("fsub", True)) else ""
    lg_top = 262 if story else 52
    if head == "top":
        top = (470 if end else d.get("stop", 360)) if story else d.get("top", 150)
        hd = f'<div class="hd" style="top:{top}px"><div class="k">{d["k"]}</div><h1>{d["h"]}</h1>{sub}</div>'
    else:
        if story: hb = bot + ((210 if i == 1 else 380) if end else 92)
        else: hb = bot + (300 if end else 90)
        hd = f'<div class="hd" style="bottom:{hb}px"><div class="k">{d["k"]}</div><h1>{d["h"]}</h1>{sub}</div>'
    logo = ""
    if end:
        logo = (f'<img class="lg" src="{LOGO}" style="top:{lg_top}px" alt="">'
                f'<div class="tri" style="top:{lg_top + 122}px">LAUT<b>|</b>LANGIT<b>|</b>SENJA</div>')
        rw = "" if (story and i == 1) else row(H - bot - (330 if story else 210))
        foot = (rw + f'<div class="cta" style="bottom:{bot}px"><div class="tag">Tempat senja pulang.</div>'
                f'<div class="pill"><b>DM KAMI <svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="{DEEP}" stroke-width="2.4" stroke-linejoin="round"><path d="M3 11 L21 3 L14 21 L11 13 Z M11 13 L21 3"/></svg></b>'
                f'<small>TANYA<br>TANGGAL KOSONG</small></div></div>')
    else:
        bpos = ("top:262px;padding:0 0 18px;border-top:0;border-bottom:2px solid rgba(251,244,236,.6)"
                if story and head == "top" else f"bottom:{bot}px")
        foot = f'<div class="bar" style="{bpos}"><span>Catatan senja minggu lalu</span><span>{i:02d} / {N} · Geser →</span></div>'
    if story: ann, sp = d.get("sann", d.get("ann", [])), d.get("ssp", d.get("sp", ()))
    else: ann, sp = d.get("ann", []), d.get("sp", ())
    dw, dh, ox, oy = crop(src, W, H, pos, z)
    sid = f'sml-{"story-" if story else ""}{i:02d}'
    return (f'<div class="t{" s" if story else ""}" id="{sid}"><img class="bg" src="{P}{src}" '
            f'style="left:{ox:.1f}px;top:{oy:.1f}px;width:{dw:.1f}px;height:{dh:.1f}px" alt="">'
            f'<div class="sh" style="{shade}"></div>{logo}{hd}{notes(src, W, H, pos, ann, z, sp)}{foot}</div>')

T = "sunari-tone/senja__"
S = [
 # 1 · hook (Rabu 18.02)
 dict(src=T + "184-matahari-menyentuh-cakrawala.jpg", pos=(.5, .8), spos=(.5, 1), sz=1.2, head="bottom",
      k="Catatan senja · 9–11 Desember", h='Jam berapa senja<br><i>paling cantik?</i>',
      sub="Minggu lalu kami mencatatnya dari Pantai Sunari, sore demi sore.",
      ann=[("Rabu, 18.02", (.8, .4), (.56, .48), 40)]),
 # 2 · Rabu 18.01
 dict(src=T + "185-berdua-menatap-matahari-dari-bale.jpg", pos=(.5, .35), head="top", shead="top",
      k="Rabu · 9 Des · 18.01", h='Duduk dulu,<br><i>senja dimulai.</i>',
      sub="Bale tepi pantai, kursi paling depan untuk menyambut senja.",
      ann=[("Sejengkal<br>lagi", (.78, .37), (.36, .44), -40)],
      sann=[("Sejengkal<br>lagi", (.78, .42), (.36, .445), -40)]),
 # 3 · Rabu 18.02
 dict(src=T + "182-tamu-berjalan-di-tepi-laut-senja.jpg", pos=(.5, .8), head="top", shead="top", fsub=False,
      k="Rabu · 18.02", h='Melangkah pelan<br><i>ke tepi laut.</i>',
      sub="Matahari mulai menyentuh garis laut.",
      ann=[("Jalur jingga<br>di air", (.16, .7), (.4, .61), -40)]),
 # 4 · Rabu 18.03
 dict(src=T + "176-tiga-tamu-menatap-matahari-terbenam.jpg", pos=(.125, .5), spos=(.35, .5), head="top", shead="top",
      k="Rabu · 18.03", h='Semua menoleh<br><i>ke arah yang sama.</i>',
      sub="Di Pantai Sunari, senja selalu jadi tontonan bersama.",
      ann=[("Detik<br>favorit", (.64, .56), (.545, .46), 40)]),
 # 5 · Rabu 18.04
 dict(src=T + "175-matahari-terbenam-di-bawah-daun-ketapang.jpg", pos=(.65, .5), spos=(.605, .5), head="bottom", shead="top",
      k="Rabu · 18.04", h='Daun ketapang<br><i>jadi bingkainya.</i>',
      sub="Matahari tinggal separuh, laut mulai berkilau.",
      ann=[("Separuh<br>lagi", (.8, .44), (.58, .54), -40)]),
 # 6 · Rabu 18.13
 dict(src=T + "173-awan-hujan-jingga-sisa-sore.jpg", pos=(.5, .5), head="bottom",
      k="Rabu · 18.13", h='Matahari pamit,<br><i>langit belum selesai.</i>',
      sub="Sembilan menit kemudian, awan sore berubah merah muda.",
      ann=[("Awan<br>merah muda", (.36, .42), (.5, .3), -40)]),
 # 7 · Rabu 18.14
 dict(src=T + "169-kayak-di-bawah-ketapang-senja.jpg", pos=(.2, .5), head="top", shead="top",
      ssrc=T + "170-kayak-di-bawah-ketapang-vertikal-a.jpg", spos=(.5, .5),
      k="Rabu · 18.14", h='Laut berubah<br><i>jadi emas.</i>',
      sub="Satu kayak masih menikmati sisa cahaya.",
      ann=[("Masih<br>mendayung", (.62, .58), (.37, .65), 40)],
      sann=[("Masih<br>mendayung", (.74, .56), (.44, .67), 40)]),
 # 8 · Rabu 18.20
 dict(src=T + "166-dua-kayak-saat-afterglow.jpg", pos=(.325, .5), spos=(.78, .5), head="bottom", shead="top",
      k="Rabu · 18.20", h='Waktunya<br><i>pulang ke pantai.</i>',
      sub="Dayung pelan, langit masih menyisakan warna.",
      ann=[("Pulang<br>ke pantai", (.44, .32), (.61, .51), 40)],
      sann=[("Pulang<br>ke pantai", (.74, .38), (.64, .51), -30)]),
 # 9 · Kamis 18.00
 dict(src=T + "164-kapal-di-cakrawala-awan-pecah.jpg", pos=(.5, .5), spos=(.5, 1), sz=1.12, head="bottom",
      k="Kamis · 10 Des · 18.00", h='Awan pecah<br><i>jadi keemasan.</i>',
      sub="Sebuah kapal melintas pelan di garis cakrawala.",
      ann=[("Kapal<br>melintas", (.66, .44), (.29, .52), -40)]),
 # 10 · Jumat 18.05
 dict(src=T + "163-tamu-bersantai-menatap-matahari-terbenam.jpg", pos=(.5, .4), head="top", shead="top",
      k="Jumat · 11 Des · 18.05", h='Satu meja,<br><i>satu senja.</i>',
      sub="Minuman dingin dan laut yang tenang. Cukup itu saja.",
      ann=[("Hampir<br>tenggelam", (.16, .4), (.4, .45), 40)],
      sann=[("Hampir<br>tenggelam", (.16, .42), (.4, .45), 40)]),
 # 11 · Jumat 18.09
 dict(src=T + "160-afterglow-merah-muda-dan-pohon-kelapa.jpg", pos=(.5, .3), head="top", shead="top",
      k="Jumat · 18.09", h='Lalu langit<br><i>jadi merah muda.</i>',
      sub="Afterglow, warna terakhir sebelum malam turun.",
      ann=[("Kelapa<br>jadi siluet", (.74, .44), (.6, .56), -40)]),
 # 12 · CTA (Jumat 18.07)
 dict(src=T + "161-matahari-tenggelam-di-balik-ketapang.jpg", pos=(.5, 1), head="bottom", shead="top",
      k="Senja minggu ini", h='Sore berikutnya,<br><i>giliranmu.</i>',
      sub="Kabari kami tanggalmu. Bale tepi pantai kami siapkan.",
      ann=[("Jumat, 18.07", (.3, .47), (.62, .52), 40)], sann=[]),
]

def build(story):
    return "".join(slide(i + 1, d, story, len(S)) for i, d in enumerate(S))

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;1,400;1,500;1,600&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">'
html = f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{build(False)}{build(True)}</body></html>'
(Path(__file__).parent / "senja-minggu-lalu.html").write_text(html); print("OK senja-minggu-lalu.html")
