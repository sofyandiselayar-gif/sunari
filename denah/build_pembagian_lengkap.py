"""Denah LENGKAP (24 kamar) + nama tamu kamar 01-06. Data tamu di denah/tamu/*.json, tidak masuk git.
Jalankan: python3 denah/build_pembagian_lengkap.py denah/tamu/<grup>.json && node denah/render_pembagian.js denah/tamu/<grup>_lengkap 2152"""
import json, re, sys
import build_denah as b
src = sys.argv[1]; d = json.load(open(src)); o, a, teks = b.o, b.o.append, b.teks
m = re.search(r'<svg[^>]*>(.*)</svg>', open(f'{b.D}/denah.html').read(), re.S).group(1)
def ganti(x, y):
    global m
    assert m.count(x) == 1, (x, m.count(x)); m = m.replace(x, y)
# judul pindah ke atas; pohon di jalur nama dibuang; kompas & dapur digeser memberi tempat
i, j = m.index('<image '), m.index('<g transform="translate(877 422)">'); m = m[:i] + m[j:]
ganti('translate(877 422)', 'translate(1010 130)')
for p in ('415 95', '585 205', '596 415'): m, n = re.subn(rf'<g transform="translate\({p}\).*?</g>', '', m); assert n == 1
ganti('cx="770" cy="548"', 'cx="962" cy="548"'); ganti('translate(770 548)', 'translate(962 548)'); ganti('x="814" y="555"', 'x="1006" y="555"')
for n in {6, 8} & set(map(int, d['kamar'])):  # label pindah ke bawah rumah, sisi kanan untuk nama tamu
    t, x, y, _ = b.KAMAR[n]
    o.clear(); b.nomor(n, t, x+73, y-10, 19); teks(x+56, y+30, b.TIPE[t][0], 20, anchor='start'); lama = ''.join(o)
    o.clear(); b.nomor(n, t, x-36, y-24, 18); teks(x, y+60, b.TIPE[t][0], 20); ganti(lama, ''.join(o))
    if n == 6: m, q = re.subn(r'<g transform="translate\(470 830\).*?</g>', '', m); assert q == 1
isi = {}
for n in map(int, d['kamar']):  # kamar terisi: bingkai sorot di belakang rumah
    t, x, y, _ = b.KAMAR[n]
    o.clear(); b.rumah(t, x, y, 1); r = ''.join(o)
    if t == 'F': o.clear(); b.rumah(t, x, y+2, .88); r0, r = r, ''.join(o)
    else: r0 = r
    ganti(r0, f'<rect x="{x-49}" y="{y-49}" width="98" height="91" rx="16" fill="#FFD79A" stroke="#FF8A5C" stroke-width="3.5"/>' + r)
    if b.KAMAR[n][3] == 'b' or n in (6, 8):
        L = f'<text x="{x}" y="{y+60}"'; ganti(L, L.replace(f'y="{y+60}"', f'y="{y+64}"'))
    if t == 'F':
        o.clear(); b.nomor(n, t, x-71, y-10, 19); isi[r] = r.replace('#FDB15D', '#4A4A4A'); k = ''.join(o)
        isi[k] = k.replace('#FDB15D', '#4A4A4A').replace('fill="#5A3E31"', 'fill="#fff"')
for n in d.get('tidak_tersedia', []):  # rumah dipudarkan, nomor abu-abu, tanda silang
    t, x, y, pos = b.KAMAR[n]
    o.clear(); b.gambar_kamar(n); lama = ''.join(o)
    cx, cy = map(float, re.search(r'<circle cx="([\d.]+)" cy="([\d.]+)"', lama).groups())
    o.clear(); a(f'<g opacity=".3" style="filter:grayscale(1)">{lama}</g><circle cx="{cx}" cy="{cy}" r="17" fill="#FFF9F1" stroke="#A8A8A8" stroke-width="2"/>')
    teks(cx, cy+7, f'{n:02d}', 18, 600, fill='#7D7D7D')
    X = f'M{x-15} {y-13}L{x+15} {y+17}M{x+15} {y-13}L{x-15} {y+17}'
    a(f'<path d="{X}" stroke="#FFF9F1" stroke-width="10" stroke-linecap="round"/><path d="{X}" stroke="#9A9A9A" stroke-width="5" stroke-linecap="round"/>')
    ganti(lama, ''.join(o))
ganti('Reservasi WhatsApp', 'Info WhatsApp')
o.clear()
a('<rect width="1117" height="2226" fill="#FBF4EC"/>')
a('<image href="../../assets/logo-sunari-color.png" x="70" y="36" width="330" height="166.4"/>')
teks(1047, 94, 'Pembagian Kamar', 60, 400, 'end', extra='class="pf"')
teks(1047, 148, d['grup'], 31, 700, 'end', '#B04A20')
# nomor WhatsApp di kepala denah
a(f'<rect x="607" y="180" width="440" height="50" rx="25" fill="{b.INK}"/><g transform="translate(640 205)"><path d="M-17 17L-13.500 6A15.500 15.500 0 1 1 -6 13.800Z" fill="#fff"/><path transform="translate(-9.200 -10.200) scale(.8)" fill="{b.INK}" d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></g>')
teks(668, 215, 'Info', 27, 600, 'start', '#FFE2B8')
teks(1025, 215, '+62 821-8903-3044', 29, 700, 'end', '#fff')
a('<svg y="240" width="1117" height="1986" viewBox="0 0 1117 1986">' + m)
for n, tamu in d['kamar'].items():
    t, x, y, _ = b.KAMAR[int(n)]; assert int(n) in (1, 2, 3, 4, 5, 6, 8), 'baru mendukung kamar 01-06 dan 08'
    h = 40*len(tamu)+18
    kx, kw = {'6': (346, 230), '8': (388, 172)}.get(n, (590, 316)); uk = 24 if n == '8' else 31
    a(f'<path d="M{x+49} {y}H{kx-4}" stroke="{b.INK}" stroke-width="4" stroke-linecap="round"/>')
    a(f'<rect x="{kx}" y="{y-h/2}" width="{kw}" height="{h}" rx="14" fill="{b.INK}"/>')
    for i, (nama, ket) in enumerate(tamu):
        ty = y-h/2+40+40*i
        teks(kx+(10 if n == '8' else 16), ty-(3 if n == '8' else 0), nama, 26 if ket else uk, 700, 'start', '#fff')
        if ket: teks(kx+kw-14, ty, ket, 20, 600, 'end', '#FFE2B8')
if d.get('tidak_tersedia'):
    a('<rect x="700" y="1757" width="392" height="46" rx="23" fill="#FFF9F1" stroke="#A8A8A8" stroke-width="2"/><path d="M720 1772l16 16m0 -16l-16 16" stroke="#9A9A9A" stroke-width="5" stroke-linecap="round"/>')
    teks(748, 1786, f'Kamar {b.rentang(d["tidak_tersedia"])} tidak tersedia', 18, 600, 'start', '#666666')
a('</svg>')
svg = ''.join(o); bw = svg
for i, (t, v) in enumerate(b.TIPE.items()):
    o.clear(); b.rumah(t, 763, 912+i*35, .32)
    bw = bw.replace(f'<circle cx="763" cy="{912+i*35}" r="11" fill="{v[1]}"/>', ''.join(o).replace('#FDB15D', '#4A4A4A'))
for k, v in isi.items(): assert k in bw; bw = bw.replace(k, v)
bw = bw.replace('#FFD79A', '#DDDDDD').replace('stroke="#FF8A5C" stroke-width="3.5"', 'stroke="#111111" stroke-width="3.5"').replace('#FFE2B8', '#FFFFFF')
for k, v in b.BW.items(): bw = bw.replace(k, v)
f = b.f.replace('../konten-system', '../../konten-system')
for nama, isi in (('_lengkap', svg), ('_lengkap_hitam_putih', bw)):
    open(src.replace('.json', f'{nama}.html'), 'w').write(f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{f}*{{margin:0}}svg{{display:block}}text{{font-family:Mont;font-variant-numeric:lining-nums}}.pf{{font-family:Play}}.it{{font-style:italic}}</style><svg width="1080" height="2152" viewBox="0 0 1117 2226">{isi}</svg></html>')
