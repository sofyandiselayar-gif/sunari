"""Denah kamar SunaRi. Jalankan: python3 denah/build_denah.py && node denah/render.js
Koordinat mengikuti denah asli (denah-asli.jpg, kanvas 1117 x 1986). Ubah tipe/posisi kamar di KAMAR."""
import os
D = os.path.dirname(os.path.abspath(__file__))
TIPE = {  # nama, warna, warna teks nomor
 'S':  ('Standard', '#A67C64', '#fff'), 'VS': ('VIP Standard', '#5A3E31', '#fff'),
 'U':  ('Superior', '#4B7C8D', '#fff'), 'VU': ('VIP Superior', '#C0592C', '#fff'),
 'F':  ('Family Superior', '#FDB15D', '#5A3E31')}
# nomor: (tipe, x tengah, y tengah, posisi label: b=bawah, l=kiri, r=kanan, -=tanpa)
KAMAR = {1:('S',325,80,'b'), 2:('VU',490,160,'l'), 3:('U',496,262,'l'), 4:('U',504,364,'l'), 5:('F',500,492,'l'),
 6:('S',262,800,'r'), 7:('VS',246,938,'r'), 8:('S',326,1072,'r'), 9:('S',407,1204,'b'), 10:('VS',517,1376,'b'),
 11:('S',390,1560,'b'), 12:('S',337,1800,'b'), 13:('S',640,1822,'b'), 14:('S',640,1674,'b'),
 15:('S',772,1674,'b'), 16:('S',888,1674,'b'), 17:('S',1025,1674,'b'), 18:('S',942,1502,'-'), 19:('S',942,1425,'-'),
 20:('S',942,1346,'-'), 21:('S',1030,1346,'-'), 22:('S',1030,1425,'-'), 23:('S',1030,1502,'-'), 24:('S',772,1334,'b')}
INK, DW = '#5A3E31', '#7A5039'
o = []
a = o.append
def teks(x, y, s, size=20, w=600, anchor='middle', fill=INK, extra=''):
    a(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{anchor}" fill="{fill}" {extra}>{s}</text>')
def rumah(t, x, y, s=1.0):
    c = TIPE[t][1]
    a(f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="36" rx="46" ry="7" fill="#5A3E31" opacity=".13"/>')
    if t in ('S', 'VS'):
        a(f'<path d="M-28 24V36M-10 24V36M10 24V36M28 24V36" stroke="{INK}" stroke-width="4"/>'
          f'<rect x="-31" y="-6" width="62" height="28" fill="#FFF9F1"/><rect x="-24" y="0" width="26" height="15" rx="1.5" fill="#BFD8DF"/><path d="M-11 0V15" stroke="#FFF9F1" stroke-width="2"/><rect x="10" y="-1" width="14" height="23" fill="{c}"/>'
          f'<rect x="-38" y="21" width="76" height="5" rx="2" fill="{INK}"/>'
          f'<path d="M0 -40C-12 -27-30 -12-44 -4Q0 3 44 -4C30 -12 12 -27 0 -40Z" fill="{c}"/><path d="M-10 -24L-20 -5M0 -30V-3M10 -24L20 -5" stroke="#fff" stroke-opacity=".32" stroke-width="2"/>')
    elif t in ('U', 'VU'):
        a(f'<path d="M0 -44L38 32H-38Z" fill="{c}"/><path d="M0 -24L25 30H-25Z" fill="#FFF9F1"/><path d="M0 -17L8 1H-8Z" fill="#BFD8DF"/><rect x="-8" y="8" width="16" height="22" fill="{c}"/><rect x="-42" y="30" width="84" height="5" rx="2" fill="{INK}"/>')
    else:
        a(f'<rect x="-40" y="6" width="80" height="28" fill="#FFF9F1"/><rect x="-27" y="-24" width="54" height="22" fill="#FFF9F1"/>'
          f'<rect x="-20" y="-18" width="16" height="12" fill="#BFD8DF"/><rect x="4" y="-18" width="16" height="12" fill="#BFD8DF"/><rect x="-32" y="12" width="20" height="14" fill="#BFD8DF"/><rect x="12" y="12" width="20" height="14" fill="#BFD8DF"/><rect x="-7" y="11" width="14" height="23" fill="{INK}"/>'
          f'<path d="M0 -52L38 -22H-38Z" fill="{c}"/><path d="M-32 -5H32L52 9H-52Z" fill="{c}"/><rect x="-46" y="33" width="92" height="5" rx="2" fill="{INK}"/>')
    a('</g>')
def nomor(n, t, x, y, r=17):
    _, c, tx = TIPE[t]
    a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#FFF9F1" stroke-width="3"/>')
    teks(x, y+7, f'{n:02d}', 19, 700, fill=tx)
def palem(x, y, s=1):
    a(f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke-linecap="round"><path d="M0 0Q6 -28 1 -52" stroke="#A67C64" stroke-width="5"/><path d="M1 -52Q-16 -66 -28 -48M1 -52Q-10 -76 -26 -70M1 -52Q10 -78 25 -69M1 -52Q19 -64 29 -46M1 -52Q-8 -44 -12 -32M1 -52Q12 -44 15 -32" stroke="#8FA57C" stroke-width="6"/></g>')
IK = {  # ikon garis 40x40, pusat 0,0
 'panggung': '<path d="M-20 16V-18H20V16M-20 -18Q-18 2 -8 6M20 -18Q18 2 8 6M-26 17H26"/>',
 'bar': '<path d="M-15 -14H15L0 3ZM0 3V17M-9 17H9M6 -14L12 -22"/>',
 'beach': '<path d="M-20 -2Q-16 -20 0 -20T20 -2ZM0 -20V18M-12 18H18"/>',
 'rapat': '<rect x="-15" y="-7" width="30" height="14" rx="3"/><path d="M-9 -14V-15M0 -14V-15M9 -14V-15M-9 14V15M0 14V15M9 14V15" stroke-width="7"/>',
 'dapur': '<path d="M-10 -18V18M-16 -18V-8Q-16 -3 -10 -3T-4 -8V-18M10 18V-18Q19 -10 17 2H10"/>',
 'pos': '<path d="M-19 0L0 -17L19 0M-13 -4V17H13V-4M-4 17V5H4V17"/>',
 'musala': '<path d="M-17 18V0H17V18ZM-12 0Q-13 -9 0 -17Q13 -9 12 0M0 -17V-23M-5 18V11Q0 5 5 11V18"/>',
 'baruga': '<path d="M-24 -3L-12 -17H12L24 -3ZM-17 -3V16M17 -3V16M-6 -3V16M6 -3V16M-22 17H22"/>'}
def tempat(k, x, y, label, pos='b'):
    a(f'<circle cx="{x}" cy="{y}" r="33" fill="#FFF9F1" stroke="#E6C89B" stroke-width="2"/><g transform="translate({x} {y}) scale(.92)" fill="none" stroke="{DW}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{IK[k]}</g>')
    if pos == 'b': teks(x, y+56, label, 20)
    else: teks(x+44, y+7, label, 20, anchor='start')

# --- laut & pantai ---
G = 'C150 90 128 170 142 250S196 360 190 460S158 590 166 690S172 860 176 960S232 1150 230 1290S202 1500 200 1640S206 1850 222 1990'
def tepi(dx, fill, op=1):
    a(f'<g transform="translate({dx} 0)" opacity="{op}"><path d="M-400 -10H160 {G} H-400Z" fill="{fill}"/></g>')
a('<rect width="1117" height="1986" fill="#FBF4EC"/>')
tepi(66, '#F6E6CC'); tepi(26, '#EFD6AE'); tepi(4, '#FFFFFF')
tepi(-10, '#A9CAD3'); tepi(-44, '#7BA7B6'); tepi(-92, '#5F90A1')
# matahari terbenam (barat)
a('<g transform="translate(0 1000)"><circle r="78" fill="#FDB15D" opacity=".28"/><circle r="61" fill="#FDB15D" opacity=".55"/><circle r="45" fill="#FF8A5C"/></g>')
teks(0, 0, 'Arah matahari terbenam', 25, 400, fill='#fff', extra='class="pf it" transform="translate(48 760) rotate(-90)"')
teks(0, 0, 'Pantai Sunari', 34, 400, fill='#fff', extra='class="pf it" transform="translate(62 1510) rotate(-90)"')
# --- jalan ---
JL = 'M350 705H1117M690 690V1577M512 1157H1117M957 1577H600Q556 1577 556 1621V1986'
a(f'<g fill="none"><path d="{JL}" stroke="#D9BE96" stroke-width="32"/><path d="{JL}" stroke="#fff" stroke-width="2.5" stroke-dasharray="13 11"/></g>')
def parkir(x, y, w, h, tegak=False):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#EADBC6"/>')
    g = ''.join(f'M{x} {q}h24' for q in range(y+24, y+h-8, 24)) if tegak else ''.join(f'M{q} {y+h}v-24' for q in range(x+24, x+w-8, 24))
    a(f'<path d="{g}" stroke="#fff" stroke-width="3"/>')
    cx, cy = (x+w/2+10, y+h/2) if tegak else (x+w/2, y+h/2-10)
    a(f'<g transform="translate({cx} {cy}){" rotate(-90)" if tegak else ""}"><rect x="-74" y="-17" width="34" height="34" rx="7" fill="{DW}"/>')
    teks(-57, 9, 'P', 25, 700, fill='#fff'); teks(-28, 8, 'Area Parkir', 22, anchor='start'); a('</g>')
parkir(716, 728, 340, 92); parkir(566, 880, 100, 254, True); parkir(716, 1180, 300, 80)
for y, n in ((660, 1), (1112, 2)):
    teks(1086, y, f'Pintu Masuk {n}', 23, 700, 'end', '#B04A20')
    a(f'<path d="M1086 {y+14}H920m11 -7l-11 7l11 7" fill="none" stroke="#B04A20" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
# --- fasilitas ---
tempat('panggung', 262, 292, 'Panggung')
tempat('bar', 248, 474, 'Bar'); tempat('beach', 248, 598, 'Beach Club'); tempat('rapat', 404, 598, 'Ruang Rapat')
tempat('dapur', 770, 548, 'Dapur', 'r'); tempat('pos', 770, 640, 'Pos Jaga', 'r')
tempat('musala', 620, 774, 'Musala'); tempat('baruga', 772, 1466, 'Baruga')
for p in ((415,95,.9),(585,205,1),(596,415,1.05),(470,830,1),(500,1010,.9),(300,1330,.9),(290,1470,.8),(470,1730,1),(450,1930,1),(1070,1090,.0)):
    if p[2]: palem(*p)
# --- kamar ---
def rentang(ns):  # [6,7,9,10] -> '06–07, 09–10'
    g = []
    for n in sorted(ns):
        if g and n == g[-1][1]+1: g[-1][1] = n
        else: g.append([n, n])
    return ', '.join(f'{p:02d}' if p == q else f'{p:02d}–{q:02d}' for p, q in g)
def gambar_kamar(n):
    t, x, y, pos = KAMAR[n]
    s = 1 if n < 13 else (.86 if n >= 18 and n < 24 else .92)
    rumah(t, x, y, s)
    nama = TIPE[t][0]
    if pos == 'l':
        tx = x-54; nomor(n, t, tx-17, y-10, 19); teks(tx, y+30, nama, 20, anchor='end')
    elif pos == 'r':
        tx = x+56; nomor(n, t, tx+17, y-10, 19); teks(tx, y+30, nama, 20, anchor='start')
    else:
        nomor(n, t, x-36*s, y-24*s, 18)
        if pos == 'b': teks(x, y+60, nama, 20)
for n in KAMAR: gambar_kamar(n)
teks(986, 1290, 'Standard 18–23', 20)
# --- judul ---
a('<image href="../assets/logo-sunari-color.png" x="712" y="40" width="330" height="166.4"/>')
a('<path d="M842 232H912" stroke="#FF8A5C" stroke-width="3"/>')
teks(877, 298, 'Denah Kamar', 58, 400, extra='class="pf"')
teks(877, 340, '24 bungalow di Pantai Sunari, Selayar', 20, 500, fill=DW)
a('<g transform="translate(877 422)"><circle r="40" fill="#FFF9F1" stroke="#E6C89B" stroke-width="2"/><path d="M0 -32L9 0H-9Z" fill="#C0592C"/><path d="M0 32L9 0H-9Z" fill="#D8B48A"/>')
for x, y, s in ((0,-47,'U'),(0,62,'S'),(-55,7,'B'),(55,7,'T')): teks(x, y, s, 20, 700)
a('</g>')
# --- keterangan tipe ---
a('<rect x="730" y="846" width="326" height="232" rx="18" fill="#FFF9F1" stroke="#E6C89B" stroke-width="2"/>')
teks(752, 882, 'Tipe kamar', 27, 400, 'start', extra='class="pf"')
for i, t in enumerate(TIPE):
    y = 912+i*35; nm, c, _ = TIPE[t]; jml = sum(v[0] == t for v in KAMAR.values())
    a(f'<circle cx="763" cy="{y}" r="11" fill="{c}"/>')
    teks(786, y+7, nm, 20, 600, 'start'); teks(1034, y+7, f'{jml} unit', 20, 500, 'end', DW)
# --- kontak ---
teks(890, 1838, 'Reservasi WhatsApp', 20, 500, fill=DW)
teks(890, 1876, '+62 821-8903-3044', 31, 700)
teks(890, 1918, 'Denah ilustrasi, tidak berskala', 20, 500, fill=DW)

f = ''.join(f"@font-face{{font-family:{n};font-weight:{w};font-style:{s};src:url(../konten-system/brand/fonts/{p}-latin-{w}-{s}.woff2)}}"
  for n, p, w, s in [('Mont','montserrat',500,'normal'),('Mont','montserrat',600,'normal'),('Mont','montserrat',700,'normal'),('Play','playfair-display',400,'normal'),('Play','playfair-display',400,'italic')])
def simpan(nama, isi): open(f'{D}/{nama}', 'w').write(f'<!doctype html><html lang="id"><meta charset="utf-8"><title>Denah Kamar SunaRi</title><style>{f}@page{{size:1080px 1920px;margin:0}}*{{margin:0}}svg{{display:block;width:1080px;height:1920px}}text{{font-family:Mont,sans-serif;font-variant-numeric:lining-nums}}.pf{{font-family:Play,serif}}.it{{font-style:italic}}</style><svg viewBox="0 0 1117 1986" preserveAspectRatio="none">{isi}</svg></html>')
svg = "".join(o)
simpan('denah.html', svg)
# --- versi hitam putih: VIP hitam, tipe biasa abu-abu; keterangan memakai bentuk rumah, bukan titik warna ---
for i, (t, v) in enumerate(TIPE.items()):
    o.clear(); rumah(t, 763, 912+i*35, .32)
    svg = svg.replace(f'<circle cx="763" cy="{912+i*35}" r="11" fill="{v[1]}"/>', o[0]+''.join(o[1:]))
BW = {'stroke="#FF8A5C"': 'stroke="#111111"', '#FF8A5C': '#FFFFFF', '#FBF4EC': '#FFFFFF', '#FFF9F1': '#FFFFFF', '#F6E6CC': '#F3F3F3', '#EFD6AE': '#E4E4E4',
 '#A9CAD3': '#C6C6C6', '#7BA7B6': '#8E8E8E', '#5F90A1': '#5C5C5C', '#D9BE96': '#BDBDBD', '#EADBC6': '#E2E2E2', '#E6C89B': '#8A8A8A',
 '#5A3E31': '#111111', '#7A5039': '#333333', '#B04A20': '#111111', '#C0592C': '#111111', '#A67C64': '#707070', '#4B7C8D': '#707070',
 '#FDB15D': '#CFCFCF', '#BFD8DF': '#D6D6D6', '#8FA57C': '#A3A3A3', '#D8B48A': '#BBBBBB', '<image ': '<image style="filter:brightness(0)" '}
for k, v in BW.items(): svg = svg.replace(k, v)
simpan('denah_hitam_putih.html', svg)
