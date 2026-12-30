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
ganti('cx="770" cy="548"', 'cx="940" cy="548"'); ganti('translate(770 548)', 'translate(940 548)'); ganti('x="814" y="555"', 'x="984" y="555"')
if '6' in d['kamar']:  # label kamar 06 pindah ke bawah rumah, sisi kanan untuk nama tamu
    t, x, y, _ = b.KAMAR[6]
    o.clear(); b.nomor(6, t, x+73, y-10, 19); teks(x+56, y+30, b.TIPE[t][0], 20, anchor='start'); lama = ''.join(o)
    o.clear(); b.nomor(6, t, x-36, y-24, 18); teks(x, y+60, b.TIPE[t][0], 20); ganti(lama, ''.join(o))
    m, n = re.subn(r'<g transform="translate\(470 830\).*?</g>', '', m); assert n == 1
for n in d.get('tidak_tersedia', []):  # rumah dipudarkan, nomor abu-abu, tanda silang
    t, x, y, pos = b.KAMAR[n]
    o.clear(); b.gambar_kamar(n); lama = ''.join(o)
    cx, cy = map(float, re.search(r'<circle cx="([\d.]+)" cy="([\d.]+)"', lama).groups())
    o.clear(); a(f'<g opacity=".5">{lama}</g><circle cx="{cx}" cy="{cy}" r="18" fill="#7D7D7D" stroke="#FFF9F1" stroke-width="3"/>')
    teks(cx, cy+7, f'{n:02d}', 19, 700, fill='#fff')
    X = f'M{x-15} {y-13}L{x+15} {y+17}M{x+15} {y-13}L{x-15} {y+17}'
    a(f'<path d="{X}" stroke="#FFF9F1" stroke-width="13" stroke-linecap="round"/><path d="{X}" stroke="#B04A20" stroke-width="7" stroke-linecap="round"/>')
    ganti(lama, ''.join(o))
o.clear()
a('<rect width="1117" height="2226" fill="#FBF4EC"/>')
a('<image href="../../assets/logo-sunari-color.png" x="70" y="36" width="330" height="166.4"/>')
teks(1047, 108, 'Pembagian Kamar', 62, 400, 'end', extra='class="pf"')
teks(1047, 160, d['grup'], 31, 700, 'end', '#B04A20')
a('<svg y="240" width="1117" height="1986" viewBox="0 0 1117 1986">' + m)
for n, tamu in d['kamar'].items():
    t, x, y, _ = b.KAMAR[int(n)]; assert int(n) <= 6, 'baru mendukung kamar 01-06'
    h = 34*len(tamu)+20; c = b.TIPE[t][1]
    kx, kw = (346, 220) if n == '6' else (590, 296)
    a(f'<path d="M{x+58} {y}H{kx-4}" stroke="{c}" stroke-width="2.5" stroke-dasharray="2 7" stroke-linecap="round"/>')
    a(f'<rect x="{kx}" y="{y-h/2}" width="{kw}" height="{h}" rx="12" fill="#FFF9F1" stroke="{c}" stroke-width="2.5"/>')
    for i, (nama, ket) in enumerate(tamu):
        ty = y-h/2+36+34*i
        teks(kx+18, ty, nama, 26, 700, 'start')
        if ket: teks(kx+kw-14, ty, ket, 19, 500, 'end', b.DW)
if d.get('tidak_tersedia'):
    k = sorted(d['tidak_tersedia']); assert k == list(range(k[0], k[-1]+1)), 'keterangan hanya untuk nomor berurutan'
    a('<rect x="712" y="1757" width="356" height="46" rx="23" fill="#FFF9F1" stroke="#B04A20" stroke-width="2.5"/><path d="M735 1772l16 16m0 -16l-16 16" stroke="#B04A20" stroke-width="5" stroke-linecap="round"/>')
    teks(766, 1787, f'Kamar {k[0]:02d}–{k[-1]:02d} tidak tersedia', 20, 700, 'start')
a('</svg>')
svg = ''.join(o); bw = svg
for i, (t, v) in enumerate(b.TIPE.items()):
    o.clear(); b.rumah(t, 763, 912+i*35, .32)
    bw = bw.replace(f'<circle cx="763" cy="{912+i*35}" r="11" fill="{v[1]}"/>', ''.join(o))
for k, v in b.BW.items(): bw = bw.replace(k, v)
f = b.f.replace('../konten-system', '../../konten-system')
for nama, isi in (('_lengkap', svg), ('_lengkap_hitam_putih', bw)):
    open(src.replace('.json', f'{nama}.html'), 'w').write(f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{f}*{{margin:0}}svg{{display:block}}text{{font-family:Mont;font-variant-numeric:lining-nums}}.pf{{font-family:Play}}.it{{font-style:italic}}</style><svg width="1080" height="2152" viewBox="0 0 1117 2226">{isi}</svg></html>')
