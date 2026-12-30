"""Denah LENGKAP (24 kamar) + nama tamu kamar 01-05. Data tamu di denah/tamu/*.json, tidak masuk git.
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
o.clear()
a('<rect width="1117" height="2226" fill="#FBF4EC"/>')
a('<image href="../../assets/logo-sunari-color.png" x="70" y="36" width="330" height="166.4"/>')
teks(1047, 108, 'Pembagian Kamar', 62, 400, 'end', extra='class="pf"')
teks(1047, 160, d['grup'], 31, 700, 'end', '#B04A20')
a('<svg y="240" width="1117" height="1986" viewBox="0 0 1117 1986">' + m)
for n, tamu in d['kamar'].items():
    t, x, y, _ = b.KAMAR[int(n)]; assert int(n) <= 5, 'baru mendukung kamar 01-05'
    h = 34*len(tamu)+20; c = b.TIPE[t][1]
    a(f'<path d="M{x+58} {y}H586" stroke="{c}" stroke-width="2.5" stroke-dasharray="2 7" stroke-linecap="round"/>')
    a(f'<rect x="590" y="{y-h/2}" width="296" height="{h}" rx="12" fill="#FFF9F1" stroke="{c}" stroke-width="2.5"/>')
    for i, (nama, ket) in enumerate(tamu):
        ty = y-h/2+36+34*i
        teks(608, ty, nama, 26, 700, 'start')
        if ket: teks(872, ty, ket, 19, 500, 'end', b.DW)
a('</svg>')
svg = ''.join(o); bw = svg
for i, (t, v) in enumerate(b.TIPE.items()):
    o.clear(); b.rumah(t, 763, 912+i*35, .32)
    bw = bw.replace(f'<circle cx="763" cy="{912+i*35}" r="11" fill="{v[1]}"/>', ''.join(o))
for k, v in b.BW.items(): bw = bw.replace(k, v)
f = b.f.replace('../konten-system', '../../konten-system')
for nama, isi in (('_lengkap', svg), ('_lengkap_hitam_putih', bw)):
    open(src.replace('.json', f'{nama}.html'), 'w').write(f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{f}*{{margin:0}}svg{{display:block}}text{{font-family:Mont;font-variant-numeric:lining-nums}}.pf{{font-family:Play}}.it{{font-style:italic}}</style><svg width="1080" height="2152" viewBox="0 0 1117 2226">{isi}</svg></html>')
