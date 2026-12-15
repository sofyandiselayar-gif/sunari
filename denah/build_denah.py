"""Denah pembagian kamar – A4 hitam putih, gaya SunaRi.
Run: python3 denah/build_denah.py && node denah/render.js"""
import pathlib
H = pathlib.Path(__file__).parent
WA = "+62 821-8903-3044"

# ------------------------------------------------------------------ CONTENT
EVENT = "Wonderful Selayar"
BATCH = "Batch 1"
CHECKIN, CHECKOUT = "16 Desember 2026", "18 Desember 2026"
# kamar: (penghuni, jumlah orang, extrabed, catatan)
OCC = {
    1: ("Stdu", 3, True, ""),
    2: ("Pimpinan", 1, False, "Free upgrade"),
    6: ("Lumting", 3, True, ""),
    7: ("Lumcil", 3, True, ""),
    8: ("Tr 01", 3, True, ""),
    9: ("Tr 02", 3, True, ""),
    10: ("Tr 03", 3, True, ""),
    11: ("Tr 04", 3, True, ""),
    12: ("Tr 05", 3, True, ""),
    13: ("Tr 06", 3, True, ""),
    14: ("Tr 07", 3, True, ""),
    15: ("Tr 08", 3, True, ""),
    16: ("Tr 09", 2, False, ""),
    17: ("Tr 10", 2, False, ""),
}
# nama tamu per kamar (urutan mengikuti jumlah orang tiap kamar)
GUESTS = {
    1: ["Sahiron", "Cukup", "Usman U Goda"],
    2: ["Wanto"],
    6: ["Denny John", "Muhammad Alim", "Hendrik Laonda"],
    7: ["Ahmad Gasali", "Sani Hamzah", "Fitransyah"],
    8: ["Harisman", "Saparudin", "Riand Faiz"],
    9: ["Guntur Prakoso", "Irwan Wahyu", "Nur Apriyanto"],
    10: ["Hery Herman Tindas", "Abdul Malik Azis", "Armin"],
    11: ["Asman L", "Elman Panjaitan", "Rudi"],
    12: ["Matius K", "M. Elif Setiawan", "Abidin"],
    13: ["Wisnu Pradana", "Achmad Lufi", "Akmal"],
    14: ["Anwar", "Hadi Mansur", "Akbar Hadiraksa Usmaya"],
    15: ["Isnaini Paino", "Nita Bonita Rombe", "Astina"],
    16: ["Wendy Aden Saptutra", "Ramadona"],
    17: ["Ainun Mayasari", "Christina Angella Dian Kartika"],
}
VIP = {2}  # kamar dengan bingkai ganda (pimpinan)

TYPES = {1: "Standard", 2: "VIP Superior", 3: "Superior", 4: "Superior", 5: "Family Superior",
         6: "Standard", 7: "VIP Standard", 8: "Standard", 9: "Standard", 10: "VIP Standard",
         **{n: "Standard" for n in range(11, 25)}}
# posisi kamar pada denah skematik (viewBox 1120 x 1990)
POS = {1: (330, 80), 2: (500, 165), 3: (500, 265), 4: (500, 365), 5: (500, 490),
       6: (270, 800), 7: (265, 960), 8: (330, 1100), 9: (410, 1225), 10: (520, 1395),
       11: (390, 1580), 12: (340, 1820), 13: (650, 1800), 14: (650, 1655), 15: (790, 1655),
       16: (925, 1655), 17: (1055, 1655), 24: (770, 1385),
       20: (935, 1350), 21: (1015, 1350), 19: (935, 1425), 22: (1015, 1425), 18: (935, 1500), 23: (1015, 1500)}

# ------------------------------------------------------------------ MAP (SVG)
def svg_map():
    s = []
    a = s.append
    a('<svg viewBox="0 0 1120 1990" class="map" xmlns="http://www.w3.org/2000/svg">')
    a('<defs><pattern id="hatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
      '<line x1="0" y1="0" x2="0" y2="14" stroke="#000" stroke-width="2" opacity=".35"/></pattern></defs>')
    # laut: garis ombak
    shore = "M150,0 C110,200 190,380 150,560 C110,760 200,980 160,1200 C120,1420 200,1640 160,1990"
    a(f'<path d="{shore} L0,1990 L0,0 Z" fill="#fff"/>')
    for i, dx in enumerate((0, -26, -52, -78, -104, -130)):
        a(f'<path d="{shore}" transform="translate({dx},0)" fill="none" stroke="#000" '
          f'stroke-width="{3 if i == 0 else 1.4}" opacity="{1 if i == 0 else .55 - i * .07}"/>')
    a('<text x="40" y="1000" transform="rotate(-90 40 1000)" class="sea">L A U T  ·  P A N T A I   S U N A R I</text>')
    # jalan
    road = lambda d: (a(f'<path d="{d}" fill="none" stroke="#000" stroke-width="22" stroke-linecap="square"/>'),
                      a(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="14 12"/>'))
    road("M355,705 H1100"); road("M690,705 V1585"); road("M520,1160 H1100")
    road("M960,1580 H600 Q560,1580 560,1620 V1990")
    # parkir
    for x, y, w, h, vert in [(710, 728, 360, 105, False), (565, 870, 108, 270, True), (712, 1183, 310, 105, False)]:
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#hatch)" stroke="#000" stroke-width="2"/>')
        cx, cy = x + w / 2, y + h / 2
        rot = f' transform="rotate(-90 {cx} {cy})"' if vert else ""
        a(f'<rect x="{cx - 62}" y="{cy - 18}" width="124" height="36" fill="#fff"{rot}/>')
        a(f'<text x="{cx}" y="{cy + 8}" class="fac" text-anchor="middle"{rot}>PARKIR</text>')
    # pintu masuk
    for y, t in [(678, "ENTRANCE 01"), (1133, "ENTRANCE 02")]:
        a(f'<text x="1100" y="{y - 8}" class="fac b" text-anchor="end">{t}</text>')
        a(f'<path d="M1100,{y + 2} H985" stroke="#000" stroke-width="2.5" stroke-dasharray="7 6"/>'
          f'<path d="M985,{y + 2} l14,-8 v16 z" fill="#000"/>')
    # fasilitas
    def fac(x, y, label, w=None):
        w = w or (len(label) * 15 + 30)
        a(f'<rect x="{x - w / 2}" y="{y - 20}" width="{w}" height="40" rx="20" fill="#fff" stroke="#000" stroke-width="2"/>'
          f'<text x="{x}" y="{y + 7}" class="fac" text-anchor="middle">{label}</text>')
    fac(255, 300, "STAGE"); fac(225, 610, "BAR · REACH CLUB", 230); fac(400, 660, "MEETING ROOM", 200)
    fac(860, 585, "KITCHEN"); fac(860, 650, "POS JAGA"); fac(610, 795, "MUSALA")
    fac(770, 1500, "BARUGA")
    # kompas
    a('<g transform="translate(1040,90)"><circle r="40" fill="#fff" stroke="#000" stroke-width="2"/>'
      '<path d="M0,-34 L11,6 L0,0 L-11,6 Z" fill="#000"/><path d="M0,34 L11,-6 L0,0 L-11,-6 Z" fill="none" stroke="#000" stroke-width="2"/>'
      '<text y="-50" class="fac b" text-anchor="middle">U</text></g>')
    # kamar tidak tersedia (di luar rombongan)
    for n, (x, y) in POS.items():
        if n in OCC: continue
        w, h = 66, 54; l, t = x - w / 2, y - h / 2
        a(f'<rect x="{l}" y="{t}" width="{w}" height="{h}" rx="3" fill="#fff" stroke="#000" stroke-width="2"/>'
          f'<path d="M{l},{t} L{l + w},{t + h} M{l + w},{t} L{l},{t + h}" stroke="#000" stroke-width="1.3" opacity=".55"/>'
          f'<rect x="{x - 21}" y="{y - 15}" width="42" height="30" fill="#fff"/>'
          f'<text x="{x}" y="{y + 8}" class="en" text-anchor="middle">{n:02d}</text>')
    # kamar terisi
    for n, (name, pax, eb, note) in OCC.items():
        x, y = POS[n]; w, h = 128, 96
        a(f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="5" fill="#000"/>')
        if n in VIP:
            a(f'<rect x="{x - w / 2 + 6}" y="{y - h / 2 + 6}" width="{w - 12}" height="{h - 12}" rx="3" fill="none" stroke="#fff" stroke-width="2"/>')
        a(f'<text x="{x}" y="{y - 13}" class="rn" text-anchor="middle">{n:02d}</text>'
          f'<text x="{x}" y="{y + 15}" class="rp" text-anchor="middle">{name}</text>'
          f'<text x="{x}" y="{y + 36}" class="rx" text-anchor="middle">{pax} ORG{" · +EB" if eb else ""}</text>')
    a('</svg>')
    return "".join(s)

SUN = '''<svg viewBox="0 0 200 120" width="26" height="16"><path d="M30,100 A70,70 0 0 1 170,100 Z" fill="#000"/>
<rect x="10" y="106" width="180" height="5" fill="#000"/></svg>'''

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#ddd;font-family:Montserrat,sans-serif;color:#000;font-variant-numeric:lining-nums;-webkit-font-smoothing:antialiased}
.page{width:794px;height:1123px;background:#fff;position:relative;overflow:hidden;margin:20px auto;padding:40px 50px 80px}
.page>.frame{position:absolute;inset:18px;border:1.5px solid #000;pointer-events:none}
.page>.frame2{position:absolute;inset:24px;border:.6px solid #000;pointer-events:none}
.it{font-style:italic}
.caps{font-weight:600;text-transform:uppercase;letter-spacing:.24em}
.hd{text-align:center;position:relative}
.hd img{width:150px;display:block;margin:0 auto;filter:brightness(0)}
.rule{display:flex;align-items:center;justify-content:center;gap:12px;margin:6px 0 6px}
.rule i{width:90px;height:0;border-top:1px solid #000;display:block}
.hd h1{font-family:'Playfair Display',serif;font-weight:500;font-size:32px;line-height:1.12;margin-top:4px}
.hd p{font-size:12px;margin-top:6px}
.wrap{display:flex;gap:22px;margin-top:16px}
.map{width:420px;height:746px;display:block}
.map .sea{font-family:Montserrat;font-weight:600;font-size:22px;letter-spacing:4px;fill:#000;text-anchor:middle}
.map .fac{font-family:Montserrat;font-weight:600;font-size:19px;letter-spacing:1.5px;fill:#000}
.map .fac.b{font-weight:700}
.map .en{font-family:Montserrat;font-weight:600;font-size:22px;fill:#000}
.map .rn{font-family:'Playfair Display',serif;font-weight:500;font-size:34px;fill:#fff}
.map .rp{font-family:Montserrat;font-weight:700;font-size:21px;fill:#fff}
.map .rx{font-family:Montserrat;font-weight:500;font-size:15px;letter-spacing:1px;fill:#fff}
.side{flex:1;min-width:0}
h2{font-family:'Playfair Display',serif;font-weight:500;font-size:20px;display:flex;align-items:center;gap:10px;margin:0 0 6px}
h2::after{content:"";flex:1;border-top:1px solid #000}
h2 .n{font-family:Montserrat;font-weight:700;font-size:10px;letter-spacing:.18em}
table{width:100%;border-collapse:collapse;font-size:11.5px}
th{font-weight:700;font-size:8.5px;letter-spacing:.14em;text-transform:uppercase;text-align:left;padding:6px 4px;border-bottom:1.2px solid #000}
td{padding:5.4px 4px;border-bottom:.6px solid #999;vertical-align:middle}
tr:last-child td{border-bottom:1.2px solid #000}
td.no{font-family:'Playfair Display',serif;font-size:15px;width:30px}
td.r,th.r{text-align:right} td.b{font-weight:700}
.sm{font-size:9px;letter-spacing:.06em;text-transform:uppercase}
.stats{display:flex;gap:8px;margin:12px 0 14px}
.stat{flex:1;border:1px solid #000;text-align:center;padding:8px 4px}
.stat .v{font-family:'Playfair Display',serif;font-size:24px;line-height:1.1}
.stat .k{font-size:8px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;margin-top:2px}
.lg{font-size:11px;line-height:1.35}
.lg div{display:flex;align-items:center;gap:9px;margin-bottom:6px}
.sw{width:26px;height:18px;border-radius:2px;flex:none}
.note{font-size:10.5px;line-height:1.5;margin-top:4px}
.ft{position:absolute;left:50px;right:50px;bottom:34px;display:flex;justify-content:space-between;align-items:flex-end;padding-top:8px;border-top:1px solid #000}
.ft .wa{font-family:'Playfair Display',serif;font-weight:500;font-size:17px} .ft .wa span{font-style:italic}
.ft .r{text-align:right;font-size:8.5px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;line-height:1.7}
.gl td{padding:2.2px 6px;font-size:11px;line-height:1.3;border-bottom:.5px solid #bbb;vertical-align:middle}
.gl tr.first td{border-top:1.2px solid #000}
.gl td.room{text-align:center;width:92px;border-right:.6px solid #000;vertical-align:middle}
.gl td.room .v{font-family:'Playfair Display',serif;font-size:21px;line-height:1}
.gl td.room .t{font-size:8px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;margin-top:2px}
.gl td.grp{width:84px;font-weight:600;border-right:.6px solid #bbb}
.gl td.i{width:26px;text-align:center;color:#555}
.gl td.k{width:150px;font-size:10px;border-left:.6px solid #bbb}
.gl tr:last-child td{border-bottom:1.2px solid #000}
.hd.small img{width:95px} .hd.small h1{font-size:24px} .hd.small .rule{margin:2px 0 4px}
@page{size:210mm 297mm;margin:0} @media print{body{background:none}.page{margin:0}}
"""

def footer(n, total):
    return f'''<div class="ft"><div><div class="caps" style="font-size:8.5px">Informasi &amp; reservasi</div><div class="wa"><span>WhatsApp</span> {WA}</div></div>
<div class="r">SunaRi Beach Resort Selayar<br>Kepulauan Selayar, Sulawesi Selatan · {n}/{total}</div></div>'''

def guest_page(pax, eb):
    g = ""
    for n, (grp, cnt, extra, note) in OCC.items():
        names = GUESTS[n]
        ket = "Pimpinan · free upgrade" if n in VIP else ("Kamar + extrabed" if extra else "")
        for i, nm in enumerate(names):
            lead = (f'<td class="room" rowspan="{cnt}"><div class="v">{n:02d}</div><div class="t">{TYPES[n]}</div></td>'
                    f'<td class="grp" rowspan="{cnt}">{grp}<br><span class="sm" style="font-weight:500">{cnt} orang</span></td>') if i == 0 else ""
            k = f'<td class="k" rowspan="{cnt}">{ket}</td>' if i == 0 else ""
            g += (f'<tr class="{"first" if i == 0 else ""}">{lead}<td class="i">{i + 1}</td>'
                  f'<td class="{"b" if n in VIP else ""}">{nm}</td>{k}</tr>')
    return f'''<div class="page"><div class="frame"></div><div class="frame2"></div>
<div class="hd small"><img src="../assets/logo-sunari-driftwood.png"><div class="rule"><i></i>{SUN}<i></i></div>
<div class="caps" style="font-size:10px">SunaRi Beach Resort Selayar · Daftar Tamu</div>
<h1>Daftar Tamu <span class="it">per Kamar</span></h1>
<p><b>{EVENT} · {BATCH}</b> &nbsp;·&nbsp; Check-in {CHECKIN} (14.00) &nbsp;·&nbsp; Check-out {CHECKOUT} (12.00)</p></div>
<table class="gl" style="margin-top:16px"><tr><th style="text-align:center">Kamar</th><th>Rombongan</th><th style="text-align:center">#</th><th>Nama tamu</th><th>Keterangan</th></tr>{g}</table>
<div class="note" style="margin-top:8px"><b>Total:</b> {len(OCC)} kamar · {pax} tamu · {eb} extrabed</div>
{footer(2, 2)}</div>'''

def build():
    assert all(len(GUESTS[n]) == OCC[n][1] for n in OCC), "jumlah nama tidak sesuai jumlah orang"
    rows = "".join(
        f'<tr><td class="no">{n:02d}</td><td>{TYPES[n]}{f"<br><span class=sm>{note}</span>" if note else ""}</td>'
        f'<td class="{"b" if n in VIP else ""}">{name}</td><td class="r">{pax}{" +EB" if eb else ""}</td></tr>'
        for n, (name, pax, eb, note) in OCC.items())
    pax = sum(v[1] for v in OCC.values()); eb = sum(1 for v in OCC.values() if v[2])
    empty = ", ".join(f"{n:02d}" for n in sorted(POS) if n not in OCC)
    html = f'''<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><title>Denah Kamar {EVENT} {BATCH}</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="page"><div class="frame"></div><div class="frame2"></div>
<div class="hd"><img src="../assets/logo-sunari-driftwood.png"><div class="rule"><i></i>{SUN}<i></i></div>
<div class="caps" style="font-size:10px">SunaRi Beach Resort Selayar · Denah Kamar</div>
<h1>Pembagian Kamar <span class="it">{EVENT}</span></h1>
<p><b>{BATCH}</b> &nbsp;·&nbsp; Check-in {CHECKIN} (14.00) &nbsp;·&nbsp; Check-out {CHECKOUT} (12.00)</p></div>
<div class="wrap">{svg_map()}
<div class="side"><h2><span class="n">01</span>Daftar <span class="it">kamar</span></h2>
<table><tr><th>No</th><th>Tipe</th><th>Penghuni</th><th class="r">Org</th></tr>{rows}</table>
<div class="stats"><div class="stat"><div class="v">{len(OCC)}</div><div class="k">Kamar</div></div>
<div class="stat"><div class="v">{pax}</div><div class="k">Tamu</div></div>
<div class="stat"><div class="v">{eb}</div><div class="k">Extrabed</div></div></div>
<h2><span class="n">02</span>Keterangan</h2>
<div class="lg"><div><span class="sw" style="background:#000;box-shadow:inset 0 0 0 3px #000,inset 0 0 0 5px #fff"></span>Pimpinan · VIP Superior (free upgrade)</div>
<div><span class="sw" style="background:#000"></span>Kamar terisi</div>
<div><span class="sw" style="border:1.5px solid #000;background:linear-gradient(to top right,transparent calc(50% - .7px),#777 calc(50% - .7px),#777 calc(50% + .7px),transparent calc(50% + .7px)),linear-gradient(to bottom right,transparent calc(50% - .7px),#777 calc(50% - .7px),#777 calc(50% + .7px),transparent calc(50% + .7px))"></span>Tidak tersedia (not available)</div>
<div><span class="sw" style="background:repeating-linear-gradient(45deg,#fff 0 3px,#999 3px 4.5px);border:1px solid #000"></span>Area parkir</div></div>
<div class="note"><b>+EB</b> = dengan extrabed<br><b>Tidak tersedia:</b> kamar {empty}<br><b>Nama tamu lengkap:</b> lihat halaman 2</div>
</div></div>
{footer(1, 2)}
</div>{guest_page(pax, eb)}</body></html>'''
    (H / "Denah_Kamar_Wonderful_Selayar_Batch1.html").write_text(html)

build()
