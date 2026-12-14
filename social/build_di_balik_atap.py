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
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#bbb;font-family:Montserrat,sans-serif}}
.t{{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#2a1d15;color:{CREAM}}}
.t.s{{height:1920px}}
.bg{{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}}
.sh{{position:absolute;inset:0}}
.lg{{position:absolute;left:50%;transform:translateX(-50%);width:210px;z-index:3}}
.tri{{position:absolute;left:0;right:0;text-align:center;font-weight:600;font-size:19px;letter-spacing:.34em;color:{CREAM};z-index:3}}
.tri b{{color:{GOLD};font-weight:600;margin:0 14px}}
.hd{{position:absolute;left:90px;right:90px;text-align:center;z-index:3;text-shadow:0 2px 22px rgba(30,18,10,.55)}}
.hd .k{{font-weight:600;font-size:22px;letter-spacing:.3em;text-transform:uppercase;color:{GOLD};margin-bottom:18px}}
.hd h1{{font-family:'Playfair Display',serif;font-weight:400;font-size:88px;line-height:1.02}}
.hd h1 i{{color:{GOLD}}}
.hd p{{font-size:29px;line-height:1.42;font-weight:500;margin:22px auto 0;max-width:820px}}
.ic{{position:absolute;fill:none;stroke:{CREAM};stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;z-index:2;
     filter:drop-shadow(0 0 6px rgba(253,177,93,.55)) drop-shadow(0 1px 3px rgba(30,18,10,.6))}}
.ar{{position:absolute;inset:0;width:100%;height:100%;z-index:2;fill:none;stroke:{CREAM};stroke-width:3.4;stroke-linecap:round;stroke-linejoin:round;
     filter:drop-shadow(0 0 5px rgba(253,177,93,.6)) drop-shadow(0 1px 3px rgba(30,18,10,.7))}}
.nt{{position:absolute;z-index:3;font-family:'Playfair Display',serif;font-style:italic;font-weight:500;font-size:40px;line-height:1.1;color:{CREAM};
     text-shadow:0 0 14px rgba(30,18,10,.9),0 0 4px rgba(30,18,10,.9),0 1px 3px rgba(30,18,10,.9);white-space:nowrap;text-align:center}}
.nt:after{{content:"";display:block;height:4px;width:70%;margin:8px auto 0;border-radius:4px;background:linear-gradient(90deg,{GOLD},{CORAL})}}
.bar{{position:absolute;left:72px;right:72px;z-index:3;display:flex;justify-content:space-between;align-items:center;padding-top:18px;
      border-top:1.5px solid rgba(251,244,236,.55);font-weight:600;font-size:20px;letter-spacing:.24em;text-transform:uppercase}}
.bar span:last-child{{color:{GOLD}}}
.row{{position:absolute;left:56px;right:56px;z-index:3;display:flex;justify-content:space-between;align-items:center}}
.row div{{flex:1;display:flex;align-items:center;justify-content:center;gap:12px;font-weight:600;font-size:16px;letter-spacing:.14em;line-height:1.25;text-transform:uppercase}}
.row div+div{{border-left:1.5px solid rgba(251,244,236,.45)}}
.row svg{{width:46px;height:46px;flex:none;fill:none;stroke:{CREAM};stroke-width:3;stroke-linecap:round;stroke-linejoin:round}}
.cta{{position:absolute;left:72px;right:72px;z-index:3;display:flex;justify-content:space-between;align-items:center}}
.tag{{font-family:'Playfair Display',serif;font-style:italic;font-size:40px}}
.tag:after{{content:"";display:block;height:4px;width:100%;margin-top:6px;border-radius:4px;background:linear-gradient(90deg,{GOLD},{CORAL})}}
.pill{{display:flex;align-items:center;gap:22px}}
.pill b{{display:flex;align-items:center;gap:12px;background:{GOLD};color:{DEEP};font-weight:600;font-size:24px;letter-spacing:.16em;padding:20px 34px;border-radius:60px}}
.pill small{{font-weight:600;font-size:17px;letter-spacing:.18em;line-height:1.4}}
"""

def crop(src, W, H, pos, k=1):
    w, h = Image.open(ROOT / "assets/photos" / src).size
    kW, kH = W * k, H * k; s = max(kW / w, kH / h); dw, dh = w * s, h * s
    return dw, dh, (W - kW) * pos[0] + (kW - dw) * pos[0], (H - kH) * pos[1] + (kH - dh) * pos[1]

def notes(src, W, H, pos, anns, k=1):
    """anns: (teks, (fx,fy) catatan, (fx,fy) target, lengkung). Koordinat relatif terhadap foto asli."""
    dw, dh, ox, oy = crop(src, W, H, pos, k); out, paths = [], []
    for txt, n, t, bend in anns:
        nx, ny = ox + n[0] * dw, oy + n[1] * dh
        tx, ty = ox + t[0] * dw, oy + t[1] * dh
        nw = 28 * max(len(x) for x in txt.split("<br>")) * .74 + 20
        nx = min(max(nx, 40 + nw / 2), W - 40 - nw / 2)
        lines = txt.count("<br>") + 1; nh = lines * 41 + 12
        out.append(f'<div class="nt" style="left:{nx - nw / 2:.0f}px;top:{ny:.0f}px;width:{nw:.0f}px">{txt}</div>')
        # panah: dari tepi catatan menuju target
        sy = ny + nh + 14 if ty > ny + nh else ny - 12
        sx = nx + (nw / 2 + 10 if tx > nx + nw / 2 else (-nw / 2 - 10 if tx < nx - nw / 2 else 0))
        if abs(tx - nx) > nw / 2: sy = ny + nh / 2
        d = math.hypot(tx - sx, ty - sy); ux, uy = (tx - sx) / d, (ty - sy) / d
        ex, ey = tx - ux * 22, ty - uy * 22
        cx, cy = (sx + ex) / 2 - uy * bend, (sy + ey) / 2 + ux * bend
        a = math.atan2(ey - cy, ex - cx)
        h1 = (ex - 22 * math.cos(a - .5), ey - 22 * math.sin(a - .5)); h2 = (ex - 22 * math.cos(a + .5), ey - 22 * math.sin(a + .5))
        paths.append(f'<path d="M{sx:.0f} {sy:.0f} Q{cx:.0f} {cy:.0f} {ex:.0f} {ey:.0f} M{h1[0]:.0f} {h1[1]:.0f} L{ex:.0f} {ey:.0f} L{h2[0]:.0f} {h2[1]:.0f}"/>')
    return "".join(out) + f'<svg class="ar" viewBox="0 0 {W} {H}">{"".join(paths)}</svg>'

ROW = [("rumbia", "Atap<br>rumbia"), ("rumah", "Bungalow<br>A-frame"), ("daun", "Taman<br>tropis"), ("ombak", "Teras<br>laut"), ("matahari", "Senja<br>pantai")]
def row(top):
    return f'<div class="row" style="top:{top}px">' + "".join(
        f'<div><svg viewBox="0 0 64 64">{IC[i]}</svg><span>{l}</span></div>' for i, l in ROW) + "</div>"

def slide(i, d, story):
    W, H = 1080, (1920 if story else 1350)
    pos = d.get("spos" if story else "pos", (.5, .5))
    top = (d.get("stop", 300) if story else d.get("top", 150))
    head = d.get("head", "top")
    sh = d.get("sh", .62)
    if head == "top":
        shade = (f"background:linear-gradient(180deg,rgba(30,18,10,{sh}) 0%,rgba(30,18,10,{sh*.55}) {28 if not story else 24}%,"
                 f"rgba(30,18,10,0) {46 if not story else 40}%,rgba(30,18,10,0) 70%,rgba(30,18,10,.72) 100%)")
    else:
        shade = "background:linear-gradient(180deg,rgba(30,18,10,.45) 0%,rgba(30,18,10,0) 16%,rgba(30,18,10,0) 42%,rgba(30,18,10,.8) 78%,rgba(30,18,10,.9) 100%)"
    bot = 380 if story else 44  # jarak bar dari bawah
    sub = f'<p>{d["sub"]}</p>' if d.get("sub") else ""
    if head == "top":
        hd = f'<div class="hd" style="top:{top}px"><div class="k">{d["k"]}</div><h1>{d["h"]}</h1>{sub}</div>'
    else:
        hb = bot + ((130 if story and i == 1 else 300) if i in (1, N) else 90)
        hd = f'<div class="hd" style="bottom:{hb}px"><div class="k">{d["k"]}</div><h1>{d["h"]}</h1>{sub}</div>'
    lg_top = 250 if story else 52
    logo = f'<img class="lg" src="{LOGO}" style="top:{lg_top}px" alt="">' if i in (1, N) else ""
    if i in (1, N):
        logo += f'<div class="tri" style="top:{lg_top + 118}px">RAWAT<b>|</b>RAJUT<b>|</b>RAPIKAN</div>'
        foot = (("" if story and i == 1 else row(H - bot - 210)) +
                f'<div class="cta" style="bottom:{bot}px"><div class="tag">Tempat senja pulang.</div>'
                f'<div class="pill"><b>DM KAMI <svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="{DEEP}" stroke-width="2.4" stroke-linejoin="round"><path d="M3 11 L21 3 L14 21 L11 13 Z M11 13 L21 3"/></svg></b>'
                f'<small>TANYA<br>TANGGAL KOSONG</small></div></div>')
    else:
        foot = f'<div class="bar" style="bottom:{bot}px"><span>Di balik layar SunaRi</span><span>{i:02d} / {N} · Geser →</span></div>'
    deco = "".join((icon(*a) if a[0] != "k" else kilau(*a[1:])) for a in d.get("story_ic" if story and "story_ic" in d else "ic", []))
    k = d.get("sz", 1) if story else 1
    ann = notes(d["src"], W, H, pos, d.get("ann", []), k)
    sid = f'dba-{"story-" if story else ""}{i:02d}'
    return (f'<div class="t{" s" if story else ""}" id="{sid}"><img class="bg" src="{P}{d["src"]}" style="object-position:{pos[0]*100:.0f}% {pos[1]*100:.0f}%;width:{k*100:.0f}%;height:{k*100:.0f}%;left:{(1-k)*W*pos[0]:.0f}px;top:{(1-k)*H*pos[1]:.0f}px" alt="">'
            f'<div class="sh" style="{shade}"></div>{logo}{hd}{deco}{ann}{foot}</div>')

T = "sunari-tone/perbaikan-bungalow__"
S = [
 dict(src=T + "01-bungalow-a-frame-dan-pekerja-di-puncak-atap.jpg", pos=(.5, .62), k="Di balik layar SunaRi", head="bottom",
      h='Ada orang<br><i>di atas atap?</i>', sub="Tenang, ini cara kami merawat rumah senjamu.",
      ann=[("Itu dia,<br>di puncak!", (.86, .25), (.63, .22), 50)], ic=[("tangga", 150, 330, 110, -8), ("k", 600, 236, 50, 20)]),
 dict(src=T + "04-bungalow-dan-pekerja-di-atap-dari-taman.jpg", pos=(.5, .55), k="Pagi ini", head="bottom",
      h='Satu bungalow<br><i>sedang dirawat.</i>', sub="Atap rumbia kami periksa rutin, lembar demi lembar.",
      ann=[("Atap rumbia<br>mulai dicek", (.12, .14), (.42, .3), 50)], ic=[("rumbia", 880, 250, 110, 6)]),
 dict(src=T + "02-menata-rumbia-di-puncak-atap.jpg", pos=(.5, .5), k="Langkah pertama", head="bottom",
      h='Lembar lama<br><i>dilepas pelan.</i>', sub="Rumbia yang mulai lelah diganti sebelum sempat merepotkan tamu.",
      ann=[("Rumbia yang<br>sudah lelah", (.72, .08), (.42, .4), -60)], ic=[("k", 230, 360, 52, -20)]),
 dict(src=T + "03-menarik-lembar-rumbia-lama.jpg", pos=(.5, .5), k="Tanpa mesin", head="bottom",
      h='Satu per satu,<br><i>dengan tangan.</i>', sub="Hanya tangan yang paham cara rumbia bekerja.",
      ann=[("Ditarik<br>pelan-pelan", (.73, .08), (.4, .53), -70)], ic=[("tangan", 120, 190, 96, -10)]),
 dict(src=T + "09-tangga-di-atap-rumbia.jpg", pos=(.5, .5), k="Menuju puncak", head="bottom",
      h='Tangga panjang,<br><i>pijakan tenang.</i>', sub="Atap A-frame kami tinggi dan curam, jadi setiap langkah dijaga.",
      ann=[("Sudah menunggu<br>di atas", (.2, .2), (.5, .37), 60), ("Naik<br>perlahan", (.82, .5), (.44, .55), -50)]),
 dict(src=T + "08-mengangkat-lembar-rumbia-baru.jpg", pos=(.5, .5), k="Bahan baru", head="bottom",
      h='Lembar baru<br><i>naik ke atas.</i>', sub="Rumbia yang masih terang dan rapat anyamannya.",
      ann=[("Rumbia<br>baru", (.78, .1), (.45, .2), -60)], ic=[("k", 120, 520, 54, -30)]),
 dict(src=T + "07-dua-pekerja-memasang-rumbia.jpg", pos=(.5, .62), k="Kerja sama", head="top",
      h='Kerja berdua,<br><i>saling menjaga.</i>', sub="Satu memegang, satu mengikat.",
      ann=[("Disisipkan di<br>antara lapisan", (.6, .43), (.72, .6), 50)]),
 dict(src=T + "05-menurunkan-ember-dengan-tali.jpg", pos=(.5, .58), k="Kurir di atap", head="top",
      h='Ember dan tali,<br><i>kurir paling setia.</i>', sub="Alat dan bahan naik turun lewat tali. Sederhana, tapi selalu berhasil.",
      ann=[("Kiriman<br>dari bawah", (.14, .55), (.38, .66), 50)], ic=[("ember", 120, 1000, 100, -10)]),
 dict(src=T + "10-pekerja-dan-tangga-di-lereng-atap.jpg", pos=(.5, .55), k="Lapis demi lapis", head="bottom",
      h='Disusun,<br><i>lalu dirapatkan.</i>', sub="Lembar demi lembar berlapis supaya air hujan mengalir ke bawah.",
      ann=[("Lembar<br>dipasang", (.74, .1), (.6, .3), -60)], ic=[("ombak", 110, 300, 100, 0, .8)]),
 dict(src=T + "13-tambalan-rumbia-baru-dan-tangga.jpg", pos=(.5, .5), k="Hasilnya", head="bottom",
      h='Ganti atap baru,<br><i>masih terang.</i>', sub="Seiring waktu, warnanya menyatu dengan rumbia lama.",
      ann=[("Lembar<br>yang baru", (.18, .2), (.33, .4), 60), ("Pekerja<br>di puncak", (.66, .04), (.43, .12), -40)]),
 dict(src=T + "11-naik-tangga-dekat-pohon-palem.jpg", pos=(.5, .4), k="Sampai ke tepi", head="bottom",
      h='Bagian bawah<br><i>ikut dirapikan.</i>', sub="Ujung rumbia di tepi atap ditata ulang supaya rapi dilihat dari taman.",
      ann=[("Ujung rumbia<br>ditata ulang", (.12, .05), (.18, .3), 40)], ic=[("daun", 870, 220, 110, 10, .85)]),
 dict(src=T + "19-pekerja-di-atap-di-balik-tanaman.jpg", pos=(.5, .35), k="Dari taman", head="bottom",
      h='Hampir<br><i>tak terdengar.</i>', sub="Pekerjaan berjalan tenang, tamu tetap bisa bersantai di sekitarnya.",
      ann=[("Masih<br>bekerja", (.2, .22), (.37, .38), 60)], ic=[("k", 520, 380, 50, 10)]),
 dict(src="sunari-tone/vip-superior-bungalow__21-kamar-a-frame-utuh.jpg", pos=(.5, .6), k="Kenapa rumbia", head="bottom",
      h='Atap alami,<br><i>kamar terasa sejuk.</i>', sub="Rumbia menahan panas siang, cocok untuk udara pantai.",
      ann=[("Rumbia di balik<br>langit-langit", (.5, .1), (.8, .24), -40)], sh=.5),
 dict(src="sunari-tone/perbaikan-bungalow__17-deretan-bungalow-di-balik-pohon-kelapa.jpg", pos=(.5, .7), k="Setiap bungalow", head="top", sh=.78,
      h='Semua atap<br><i>kami rawat begini.</i>', sub="Satu per satu, dengan perhatian yang sama.",
      ann=[("Rumah-rumah<br>senja kami", (.5, .74), (.42, .56), 50)], ic=[("rumah", 860, 560, 90, 0, .9)]),
 dict(src="sunari-tone/vip-superior-bungalow__01-eksterior-a-frame.jpg", pos=(.38, .5), k="Siap menyambutmu", head="bottom",
      h='Rumah senjamu<br><i>sudah siap.</i>', sub="Atap rapi, kamar sejuk, senja menunggu.",
      ann=[("Atap rumbia<br>yang terawat", (.8, .3), (.36, .34), 40)], ic=[("k", 600, 330, 52, 15)]),
]

def build(story):
    return "".join(slide(i + 1, d, story) for i, d in enumerate(S))

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;1,400;1,500&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">'
html = f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{build(False)}{build(True)}</body></html>'
(Path(__file__).parent / "di-balik-atap.html").write_text(html); print("OK di-balik-atap.html")
