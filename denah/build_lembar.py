"""Lembar A4 hitam putih: denah kotak di kiri, daftar tamu di kanan. Data di denah/tamu/*.json (tidak masuk git).
Kunci opsional di JSON: "info" (teks kecil di bawah judul, mis. tanggal check-in).
Jalankan: python3 denah/build_lembar.py denah/tamu/<grup>.json && node denah/render_lembar.js denah/tamu/<grup>_lembar"""
import json, sys
import build_denah as b
src = sys.argv[1]; d = json.load(open(src)); isi = {int(k): v for k, v in d['kamar'].items()}
W, H = 904, 1278.5
o = []; a = o.append
def t(x, y, s, size, w=500, anc='middle', cls='', fill='#000', ls=0):
    a(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{anc}" fill="{fill}" letter-spacing="{ls}" class="{cls}">{s}</text>')
POS = {1:(192,245), 2:(290,286), 3:(290,337), 4:(290,388), 5:(290,439), 6:(177,568), 7:(175,639), 8:(204,702), 9:(240,758), 10:(289,834), 11:(231,917),
 12:(209,1025), 13:(347,1016), 14:(347,951), 15:(410,951), 16:(471,951), 17:(530,951), 18:(475,882), 19:(475,848), 20:(475,814), 21:(511,814), 22:(511,848), 23:(511,882), 24:(401,830)}
PENDEK = {'S':'Standard', 'VS':'VIP Standard', 'U':'Superior', 'VU':'VIP Superior', 'F':'Family Superior'}
a(f'<rect width="{W}" height="{H}" fill="#fff"/><g fill="none" stroke="#000"><rect x="20.5" y="20.5" width="863" height="1237.500"/><rect x="27.500" y="27.500" width="849" height="1223.500"/></g>')
a('<image href="../../assets/logo-sunari-color.png" x="387" y="42" width="130" height="65.6" style="filter:brightness(0)"/>')
a('<path d="M321 121H424M480 121H583" stroke="#000"/><path d="M439 126a13 13 0 0 1 26 0ZM434 126h36" stroke="#000"/>')
t(452, 143, 'SUNARI BEACH RESORT SELAYAR · DENAH KAMAR', 11.5, 600, ls=2.4)
t(452, 177, f'Pembagian Kamar <tspan font-style="italic">{d["grup"]}</tspan>', 30, 400, cls='pf')
sub = f'<tspan font-weight="700">{len(isi)} kamar terisi</tspan>'
t(452, 202, (d['info'] + ' · ' if d.get('info') else '') + sub, 13.5)
# laut
for i in range(8):
    x = 124-9*i
    a(f'<path d="M{x} 222C{x-9} 280 {x-6} 320 {x+4} 390S{x-4} 500 {x+4} 580S{x+8} 700 {x+4} 790S{x+10} 960 {x+4} 1101" fill="none" stroke="#000" stroke-width="{1.6 if i == 0 else .6}" opacity="{1 if i == 0 else .75-.07*i}"/>')
a('<rect x="60" y="535" width="20" height="246" fill="#fff"/>'); a('<g transform="translate(74 658) rotate(-90)">'); t(0, 0, 'LAUT · PANTAI SUNARI', 11, 600, ls=4); a('</g>')
# jalan
J = 'M211 525H554M366 525V917M285 729H554M491 917H325Q307 917 307 935V1101'
a(f'<g fill="none"><path d="{J}" stroke="#000" stroke-width="10"/><path d="{J}" stroke="#fff" stroke-width="1.3" stroke-dasharray="8 6"/></g>')
a('<defs><pattern id="p" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V8" stroke="#777" stroke-width="1"/></pattern></defs>')
def parkir(x, y, w, h, tegak=0):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#p)" stroke="#555"/><g transform="translate({x+w/2} {y+h/2}) rotate({-90 if tegak else 0})"><rect x="-29" y="-9" width="58" height="18" fill="#fff"/>'); t(0, 4, 'PARKIR', 11.5, 700, ls=.4); a('</g>')
parkir(375, 535, 161, 47); parkir(310, 599, 48, 121, 1); parkir(375, 740, 140, 46)
def pil(x, y, s):
    w = len(s)*8.3+20; a(f'<rect x="{x-w/2}" y="{y-10}" width="{w}" height="20" rx="10" fill="#fff" stroke="#000" stroke-width="1.2"/>'); t(x, y+4, s, 11, 700, ls=.5)
for x, y, s in ((172,344,'PANGGUNG'), (215,478,'BAR · BEACH CLUB'), (254,505,'RUANG RAPAT'), (424,465,'DAPUR'), (404,497,'POS JAGA'), (325,566,'MUSALA'), (414,880,'BARUGA')): pil(x, y, s)
for y, n in ((509, 1), (713, 2)):
    t(549, y, f'PINTU MASUK {n}', 11, 700, 'end', ls=.4); a(f'<path d="M549 {y+5}H503" stroke="#000" stroke-dasharray="4 2.500"/><path d="M498 {y+5}l7 -3.500v7z"/>')
a('<circle cx="522" cy="250" r="18" fill="#fff" stroke="#000" stroke-width="1.2"/><path d="M522 235l5 15h-10z"/><path d="M522 265l5 -15h-10z" fill="#fff" stroke="#000"/>'); t(522, 227, 'U', 11, 700)
# kotak kamar
def silang(x, y, w, h):
    a(f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="1.500" fill="#fff" stroke="#000"/><path d="M{x-w/2} {y-h/2}L{x+w/2} {y+h/2}M{x+w/2} {y-h/2}L{x-w/2} {y+h/2}" stroke="#777" stroke-width=".8"/>')
for n, (x, y) in POS.items():
    if n in isi:
        s = PENDEK[b.KAMAR[n][0]]; w = max(56, len(s)*6.8+10)
        a(f'<rect x="{x-w/2}" y="{y-22.500}" width="{w}" height="45" rx="2.500"/>'); t(x, y+2, f'{n:02d}', 21, 700, fill='#fff'); t(x, y+16, s, 11, 600, fill='#fff')
    else:
        silang(x, y, 30, 24); a(f'<rect x="{x-9.500}" y="{y-7.500}" width="19" height="15" fill="#fff"/>'); t(x, y+4.500, f'{n:02d}', 12.5, 700)
# tabel
X0, XM, X1, y = 577, 672, 848, 222
R = min(130, 790/len(isi)); a(f'<path d="M{X0} {y}H{X1}" stroke="#000" stroke-width="1.2"/>')
for n in sorted(isi):
    c = y+R/2; nm = b.TIPE[b.KAMAR[n][0]][0].upper().split(' ')
    ln = [nm[0], nm[1]] if len(nm) > 1 else nm
    top = c-(6 if len(ln) > 1 else 0)
    t((X0+XM)/2, top+6, f'{n:02d}', 34, 700)
    for i, s in enumerate(ln): t((X0+XM)/2, top+24+14*i, s, 11.5, 700, ls=.3)
    baris = [(s, z) for nama, ket in isi[n] for s, z in ([(nama, 0), (ket.upper(), 1)] if ket else [(nama, 0)])]
    tinggi = sum(16 if z else 25 for _, z in baris); yy = c-tinggi/2
    for i, (s, z) in enumerate(baris):
        yy += 16 if z else 25
        t(XM+14, yy-(4 if z else 5), s, 11.5 if z else 20, 500 if z else 600, 'start', ls=.8 if z else 0)
    y += R; a(f'<path d="M{X0} {y}H{X1}" stroke="#000" stroke-width="1.2"/>')
a(f'<path d="M{XM} 222V{y}" stroke="#000"/>')
# keterangan
y += 28
a(f'<rect x="577" y="{y-12}" width="23" height="15"/>'); t(608, y, 'Kamar terisi', 13, 500, 'start')
a(f'<rect x="717" y="{y-12}" width="23" height="15" fill="url(#p)" stroke="#000"/>'); t(748, y, 'Parkir', 13, 500, 'start')
kosong = [n for n in POS if n not in isi]
if kosong:
    silang(588.5, y+18.5, 23, 15); t(608, y+24, 'Tidak tersedia', 13, 500, 'start')
    r = f'{kosong[0]:02d}–{kosong[-1]:02d}' if kosong == list(range(kosong[0], kosong[-1]+1)) else ', '.join(f'{n:02d}' for n in kosong)
    t(577, y+52, f'<tspan font-weight="700">Tidak tersedia:</tspan> kamar {r}', 13, 500, 'start')
# kaki
a('<path d="M57 1202H848" stroke="#000"/>')
t(57, 1221, 'INFORMASI', 11, 600, 'start', ls=2); t(57, 1241, '<tspan font-style="italic">WhatsApp</tspan> +62 821-8903-3044', 18, 400, 'start', 'pf')
t(848, 1224, 'SUNARI BEACH RESORT SELAYAR', 10.5, 600, 'end', ls=1.4); t(848, 1241, 'KEPULAUAN SELAYAR, SULAWESI SELATAN', 10.5, 600, 'end', ls=1.4)
f = b.f.replace('../konten-system', '../../konten-system')
open(src.replace('.json', '_lembar.html'), 'w').write(f'<!doctype html><html lang="id"><meta charset="utf-8"><title>Pembagian Kamar</title><style>{f}@page{{size:A4;margin:0}}*{{margin:0}}svg{{display:block;width:210mm;height:297mm}}text{{font-family:Mont;font-variant-numeric:lining-nums}}.pf{{font-family:Play}}</style><svg viewBox="0 0 {W} {H}">{"".join(o)}</svg></html>')
