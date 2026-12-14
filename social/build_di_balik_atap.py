"""Konten "Di Balik Atap" (behind the scene perbaikan atap rumbia) · 15 slide.
Gaya mengikuti referensi user (foto penuh + coretan garis putih, catatan & panah, bar ikon bawah, tombol DM),
tapi dengan tema SunaRi: Playfair Display + Montserrat (tanpa font script), palet Sunset Beach.
Catatan & panah memakai koordinat relatif foto -> otomatis pas untuk feed 4:5 dan story 9:16.
Run: python3 social/build_di_balik_atap.py && node social/render_ig.js social/di-balik-atap.html social/di-balik-atap/render"""
from pathlib import Path
from PIL import Image
import math

ROOT = Path(__file__).resolve().parent.parent
P = "../assets/photos/"; LOGO = "../assets/logo-sunari-cream.png"; N = 15
CREAM, GOLD, CORAL, DEEP = "#FBF4EC", "#FDB15D", "#FF8A5C", "#5A3E31"

# ---------- ikon garis (stroke putih, gaya sketsa) ----------
IC = {
 "tangga": '<path d="M20 4 L14 60 M44 4 L50 60 M18 16 H45 M17 28 H47 M16 40 H48 M15 52 H49"/>',
 "ember": '<path d="M14 22 H50 L45 58 H19 Z M14 22 C14 4 50 4 50 22 M24 34 H40 M32 58 C30 64 36 66 38 62"/>',
 "rumbia": '<path d="M6 14 H58 M10 14 L8 54 M16 14 L15 58 M22 14 L22 52 M28 14 L29 58 M34 14 L35 54 M40 14 L42 58 M46 14 L48 52 M52 14 L55 56"/>',
 "daun": '<path d="M6 58 C24 40 40 22 58 6 M18 46 L10 34 M18 46 L30 50 M28 36 L20 22 M28 36 L42 40 M38 26 L32 12 M38 26 L52 28 M48 16 L46 6"/>',
 "rumah": '<path d="M32 4 L6 58 H58 Z M32 22 L18 50 H46 Z M32 4 V22 M4 58 H60"/>',
 "ombak": '<path d="M4 30 C12 22 20 22 28 30 S44 38 52 30 S60 26 62 28 M4 46 C12 38 20 38 28 46 S44 54 52 46 S60 42 62 44"/>',
 "matahari": '<path d="M12 44 A20 20 0 0 1 52 44 M4 44 H60 M32 8 V16 M12 16 L18 22 M52 16 L46 22 M4 32 L12 34 M60 32 L52 34 M14 54 H50"/>',
 "kilau": '<path d="M32 6 V22 M32 42 V58 M6 32 H22 M42 32 H58"/>',
 "tangan": '<path d="M20 60 V30 C20 26 26 26 26 30 V14 C26 10 32 10 32 14 V28 V10 C32 6 38 6 38 10 V28 V14 C38 10 44 10 44 14 V40 C44 52 38 60 30 60 Z"/>',
}
def icon(name, x, y, s=96, rot=0, op=.95):
    return (f'<svg class="ic" viewBox="0 0 64 64" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;'
            f'transform:rotate({rot}deg);opacity:{op}">{IC[name]}</svg>')
def kilau(x, y, s=46, rot=0):  # tiga garis kecil seperti referensi
    return (f'<svg class="ic" viewBox="0 0 40 40" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({rot}deg);stroke:{GOLD}">'
            '<path d="M20 4 V14 M6 12 L13 18 M34 12 L27 18"/></svg>')

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#bbb;font-family:Montserrat,sans-serif;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}}
.t{{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#2a1d15;color:{CREAM}}}
.t.s{{height:1920px}}
.bg{{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;image-rendering:high-quality}}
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
.row div{{flex:1;display:flex;align-items:center;justify-content:center;gap:12px;font-weight:600;font-size:17px;letter-spacing:.12em;line-height:1.25;text-transform:uppercase}}
.row div+div{{border-left:2px solid rgba(251,244,236,.5)}}
.row svg{{width:48px;height:48px;flex:none;fill:none;stroke:{CREAM};stroke-width:3.2;stroke-linecap:round;stroke-linejoin:round}}
.s .row{{left:150px;right:150px}}
.s .row div{{flex-direction:column;gap:10px;text-align:center;font-size:16px;letter-spacing:.1em}}
.cta{{position:absolute;left:72px;right:72px;z-index:3;display:flex;justify-content:space-between;align-items:center}}
.s .cta{{left:150px;right:150px;flex-direction:column;gap:30px}}
.tag{{font-family:'Playfair Display',serif;font-style:italic;font-weight:500;font-size:42px}}
.tag:after{{content:"";display:block;height:5px;width:100%;margin-top:6px;border-radius:4px;background:linear-gradient(90deg,{GOLD},{CORAL})}}
.pill{{display:flex;align-items:center;gap:22px}}
.pill b{{display:flex;align-items:center;gap:12px;background:{GOLD};color:{DEEP};font-weight:600;font-size:26px;letter-spacing:.16em;padding:22px 38px;border-radius:60px}}
.pill small{{font-weight:600;font-size:18px;letter-spacing:.16em;line-height:1.4;text-shadow:0 1px 3px rgba(30,18,10,.7)}}
"""

def crop(src, W, H, pos, k=1):
    w, h = Image.open(ROOT / "assets/photos" / src).size
    kW, kH = W * k, H * k; s = max(kW / w, kH / h); dw, dh = w * s, h * s
    return dw, dh, (W - kW) * pos[0] + (kW - dw) * pos[0], (H - kH) * pos[1] + (kH - dh) * pos[1]

def notes(src, W, H, pos, anns, k=1, sparks=()):
    """anns: (teks, (fx,fy) catatan, (fx,fy) target, lengkung); sparks: (fx,fy,rot) kilau di titik aksi.
    Koordinat relatif terhadap foto asli. 9:16: catatan dijaga di area aman Story + TikTok (atas 260, kanan 150)."""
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

ROW = [("rumbia", "Atap<br>rumbia"), ("rumah", "Bungalow<br>A-frame"), ("daun", "Taman<br>tropis"), ("ombak", "Teras<br>laut"), ("matahari", "Senja<br>pantai")]
def row(top):
    return f'<div class="row" style="top:{top}px">' + "".join(
        f'<div><svg viewBox="0 0 64 64">{IC[i]}</svg><span>{l}</span></div>' for i, l in ROW) + "</div>"

def slide(i, d, story):
    """story=True: 1080x1920 yang aman sekaligus untuk IG Story dan TikTok
    (atas >= 250, bawah >= 420, kanan 150 bebas; blok teks simetris 150 kiri-kanan)."""
    W, H = 1080, (1920 if story else 1350)
    pos = d.get("spos" if story else "pos", (.5, .5))
    head = d.get("shead", "bottom") if story else d.get("head", "top")
    sh = d.get("sh", .62)
    if head == "top" and story:
        shade = ("background:linear-gradient(180deg,rgba(30,18,10,.66) 0%,rgba(30,18,10,.4) 26%,rgba(30,18,10,0) 40%,"
                 "rgba(30,18,10,0) 58%,rgba(30,18,10,.72) 74%,rgba(30,18,10,.78) 100%)")
    elif head == "top":
        shade = (f"background:linear-gradient(180deg,rgba(30,18,10,{sh}) 0%,rgba(30,18,10,{sh*.55}) 28%,"
                 f"rgba(30,18,10,0) 46%,rgba(30,18,10,0) 70%,rgba(30,18,10,.72) 100%)")
    elif story:
        shade = ("background:linear-gradient(180deg,rgba(30,18,10,.45) 0%,rgba(30,18,10,0) 18%,rgba(30,18,10,0) 38%,"
                 "rgba(30,18,10,.78) 62%,rgba(30,18,10,.82) 80%,rgba(30,18,10,.7) 100%)")
    else:
        shade = "background:linear-gradient(180deg,rgba(30,18,10,.45) 0%,rgba(30,18,10,0) 16%,rgba(30,18,10,0) 42%,rgba(30,18,10,.8) 78%,rgba(30,18,10,.9) 100%)"
    bot = 440 if story else 44  # jarak bar dari bawah (9:16: di atas area keterangan TikTok 420 px)
    sub = f'<p>{d["sub"]}</p>' if d.get("sub") else ""
    end = i in (1, N)
    if head == "top":
        hd = f'<div class="hd" style="top:{d.get("stop", 360) if story else d.get("top", 150)}px"><div class="k">{d["k"]}</div><h1>{d["h"]}</h1>{sub}</div>'
    else:
        if story: hb = bot + ((210 if i == 1 else 380) if end else 92)
        else: hb = bot + (300 if end else 90)
        hd = f'<div class="hd" style="bottom:{hb}px"><div class="k">{d["k"]}</div><h1>{d["h"]}</h1>{sub}</div>'
    lg_top = 262 if story else 52
    logo = ""
    if end:
        logo = (f'<img class="lg" src="{LOGO}" style="top:{lg_top}px" alt="">'
                f'<div class="tri" style="top:{lg_top + 122}px">RAWAT<b>|</b>RAJUT<b>|</b>RAPIKAN</div>')
        rw = "" if (story and i == 1) else row(H - bot - (330 if story else 210))
        foot = (rw + f'<div class="cta" style="bottom:{bot}px"><div class="tag">Tempat senja pulang.</div>'
                f'<div class="pill"><b>DM KAMI <svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="{DEEP}" stroke-width="2.4" stroke-linejoin="round"><path d="M3 11 L21 3 L14 21 L11 13 Z M11 13 L21 3"/></svg></b>'
                f'<small>TANYA<br>TANGGAL KOSONG</small></div></div>')
    else:
        bpos = ("top:262px;padding:0 0 18px;border-top:0;border-bottom:2px solid rgba(251,244,236,.6)"
                if story and head == "top" else f"bottom:{bot}px")  # 9:16 dgn objek di bawah: bar pindah ke atas
        foot = f'<div class="bar" style="{bpos}"><span>Di balik layar SunaRi</span><span>{i:02d} / {N} · Geser →</span></div>'
    ann = notes(d["src"], W, H, pos, d.get("sann" if story and "sann" in d else "ann", []), 1, d.get("sp", ()))
    sid = f'dba-{"story-" if story else ""}{i:02d}'
    return (f'<div class="t{" s" if story else ""}" id="{sid}"><img class="bg" src="{P}{d["src"]}" style="object-position:{pos[0]*100:.0f}% {pos[1]*100:.0f}%" alt="">'
            f'<div class="sh" style="{shade}"></div>{logo}{hd}{ann}{foot}</div>')

T = "sunari-tone/perbaikan-bungalow__"
S = [
 dict(src=T + "01-bungalow-a-frame-dan-pekerja-di-puncak-atap.jpg", pos=(.5, .62), k="Di balik layar SunaRi", head="bottom",
      h='Ada orang<br><i>di atas atap?</i>', sub="Tenang, ini cara kami merawat rumah senjamu.",
      ann=[("Itu dia,<br>di puncak!", (.86, .25), (.63, .22), 50)], sp=[(.57, .2, -25)]),
 dict(src=T + "04-bungalow-dan-pekerja-di-atap-dari-taman.jpg", pos=(.5, .55), k="Pagi ini", head="bottom",
      h='Satu bungalow<br><i>sedang dirawat.</i>', sub="Atap rumbia kami periksa rutin, lembar demi lembar.",
      ann=[("Atap rumbia<br>mulai dicek", (.14, .16), (.43, .27), 50)], sp=[(.5, .24, 20)]),
 dict(src=T + "02-menata-rumbia-di-puncak-atap.jpg", pos=(.5, .5), k="Langkah pertama", head="bottom",
      h='Lembar lama<br><i>dilepas pelan.</i>', sub="Rumbia yang mulai lelah diganti sebelum sempat merepotkan tamu.",
      ann=[("Rumbia yang<br>sudah lelah", (.74, .08), (.43, .4), -60)], sp=[(.44, .33, -20)]),
 dict(src=T + "03-menarik-lembar-rumbia-lama.jpg", pos=(.5, .5), k="Tanpa mesin", head="bottom",
      h='Satu per satu,<br><i>dengan tangan.</i>', sub="Hanya tangan yang paham cara rumbia bekerja.",
      ann=[("Ditarik<br>pelan-pelan", (.74, .08), (.4, .53), -70)], sp=[(.36, .5, -25)]),
 dict(src=T + "09-tangga-di-atap-rumbia.jpg", pos=(.5, .5), k="Menuju puncak", head="bottom",
      h='Tangga panjang,<br><i>pijakan tenang.</i>', sub="Atap A-frame kami tinggi dan curam, jadi setiap langkah dijaga.",
      ann=[("Sudah menunggu<br>di atas", (.24, .2), (.5, .37), 60), ("Naik<br>perlahan", (.8, .42), (.47, .49), -50)]),
 dict(src=T + "08-mengangkat-lembar-rumbia-baru.jpg", pos=(.5, .5), k="Bahan baru", head="bottom",
      h='Lembar baru<br><i>naik ke atas.</i>', sub="Rumbia yang masih terang dan rapat anyamannya.",
      ann=[("Rumbia<br>baru", (.78, .1), (.45, .2), -60)], sp=[(.42, .45, -20)]),
 dict(src=T + "07-dua-pekerja-memasang-rumbia.jpg", pos=(.5, .62), k="Kerja sama", head="top", shead="top", spos=(.5, .5),
      h='Kerja berdua,<br><i>saling menjaga.</i>', sub="Satu memegang, satu mengikat.",
      ann=[("Disisipkan di<br>antara lapisan", (.6, .4), (.72, .6), 50)]),
 dict(src=T + "05-menurunkan-ember-dengan-tali.jpg", pos=(.5, .58), k="Kurir di atap", head="top", shead="top",
      h='Ember dan tali,<br><i>kurir paling setia.</i>', sub="Alat dan bahan naik turun lewat tali. Sederhana, tapi selalu berhasil.",
      ann=[("Kiriman<br>dari bawah", (.2, .5), (.38, .64), 50)], sp=[(.47, .66, 25)]),
 dict(src=T + "10-pekerja-dan-tangga-di-lereng-atap.jpg", pos=(.5, .55), k="Lapis demi lapis", head="bottom",
      h='Disusun,<br><i>lalu dirapatkan.</i>', sub="Lembar demi lembar berlapis supaya air hujan mengalir ke bawah.",
      ann=[("Lembar<br>dipasang", (.78, .12), (.53, .41), -50)], sp=[(.63, .39, -20)]),
 dict(src=T + "13-tambalan-rumbia-baru-dan-tangga.jpg", pos=(.5, .5), k="Hasilnya", head="bottom",
      h='Ganti atap baru,<br><i>masih terang.</i>', sub="Seiring waktu, warnanya menyatu dengan rumbia lama.",
      ann=[("Lembar<br>yang baru", (.18, .2), (.33, .4), 60), ("Pekerja<br>di puncak", (.66, .04), (.43, .12), -40)]),
 dict(src=T + "11-naik-tangga-dekat-pohon-palem.jpg", pos=(.5, .4), k="Sampai ke tepi", head="bottom",
      h='Bagian bawah<br><i>ikut dirapikan.</i>', sub="Ujung rumbia di tepi atap ditata ulang supaya rapi dilihat dari taman.",
      ann=[("Ujung rumbia<br>ditata ulang", (.14, .05), (.2, .3), 40)], sp=[(.3, .5, -20)]),
 dict(src=T + "19-pekerja-di-atap-di-balik-tanaman.jpg", pos=(.5, .35), k="Dari taman", head="bottom",
      h='Hampir<br><i>tak terdengar.</i>', sub="Pekerjaan berjalan tenang, tamu tetap bisa bersantai di sekitarnya.",
      ann=[("Masih<br>bekerja", (.18, .2), (.39, .4), 60)]),
 dict(src="sunari-tone/vip-superior-bungalow__21-kamar-a-frame-utuh.jpg", pos=(.5, .6), k="Kenapa rumbia", head="bottom",
      h='Atap alami,<br><i>kamar terasa sejuk.</i>', sub="Rumbia menahan panas siang, cocok untuk udara pantai.",
      ann=[("Rumbia di balik<br>langit-langit", (.5, .1), (.8, .24), -40)], sh=.5),
 dict(src="sunari-tone/perbaikan-bungalow__17-deretan-bungalow-di-balik-pohon-kelapa.jpg", pos=(.5, .7), k="Setiap bungalow", head="top", shead="top", sh=.78,
      sann=[("Rumah-rumah<br>senja kami", (.5, .4), (.47, .555), 40)],
      h='Semua atap<br><i>kami rawat begini.</i>', sub="Satu per satu, dengan perhatian yang sama.",
      ann=[("Rumah-rumah<br>senja kami", (.5, .74), (.42, .56), 50)]),
 dict(src="sunari-tone/vip-superior-bungalow__01-eksterior-a-frame.jpg", pos=(.38, .5), k="Siap menyambutmu", head="bottom",
      h='Rumah senjamu<br><i>sudah siap.</i>', sub="Atap rapi, kamar sejuk, senja menunggu.",
      ann=[("Atap rumbia<br>yang terawat", (.8, .3), (.36, .34), 40)]),
]

def build(story):
    return "".join(slide(i + 1, d, story) for i, d in enumerate(S))

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;1,400;1,500;1,600&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">'
html = f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{build(False)}{build(True)}</body></html>'
(Path(__file__).parent / "di-balik-atap.html").write_text(html); print("OK di-balik-atap.html")
