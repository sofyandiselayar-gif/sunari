"""Pembagian kamar rombongan (kamar 01-05) di atas denah. Data tamu di denah/tamu/*.json, tidak masuk git (repo publik).
Jalankan: python3 denah/build_pembagian.py denah/tamu/<grup>.json && node denah/render_pembagian.js denah/tamu/<grup>"""
import json, sys
import build_denah as b
src = sys.argv[1]; d = json.load(open(src)); o, a, teks = b.o, b.o.append, b.teks
o.clear()
assert all(int(n) <= 5 for n in d['kamar']), 'hanya kamar 01-05; pakai build_pembagian_lengkap.py'
a('<rect width="1117" height="1396" fill="#FBF4EC"/>')
a('<image href="../../assets/logo-sunari-color.png" x="70" y="52" width="330" height="166.4"/>')
teks(1047, 122, 'Pembagian Kamar', 62, 400, 'end', extra='class="pf"')
teks(1047, 172, d['grup'], 31, 700, 'end', '#B04A20')
a('<svg x="0" y="262" width="1117" height="1000" viewBox="0 -28 893.6 800" preserveAspectRatio="xMinYMin slice">')
b.tepi(66, '#F6E6CC'); b.tepi(26, '#EFD6AE'); b.tepi(4, '#FFFFFF'); b.tepi(-10, '#A9CAD3'); b.tepi(-44, '#7BA7B6'); b.tepi(-92, '#5F90A1')
b.tempat('panggung', 262, 292, 'Panggung'); b.tempat('bar', 248, 474, 'Bar'); b.tempat('beach', 248, 620, 'Beach Club'); b.tempat('rapat', 404, 620, 'Ruang Rapat')
a('<path d="M350 735H893.6" stroke="#D9BE96" stroke-width="32"/><path d="M350 735H893.6" stroke="#fff" stroke-width="2.5" stroke-dasharray="13 11"/>')
teks(864, 700, 'Dari Pintu Masuk 1', 19, 700, 'end', '#B04A20')
a('<path d="M650 694h-52m10 -7l-10 7l10 7" fill="none" stroke="#B04A20" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
for n in range(1, 6):
    t, x, y, _ = b.KAMAR[n]
    b.rumah(t, x, y); b.nomor(n, t, x-71, y-10, 19)
    teks(x-54, y+30, b.TIPE[t][0], 19, anchor='end')
    tamu = d['kamar'].get(str(n), [])
    if not tamu: continue
    h = 34*len(tamu)+22; c = b.TIPE[t][1]
    a(f'<path d="M{x+58} {y}H596" stroke="{c}" stroke-width="2.5" stroke-dasharray="2 7" stroke-linecap="round"/>')
    a(f'<rect x="600" y="{y-h/2}" width="268" height="{h}" rx="12" fill="#FFF9F1" stroke="{c}" stroke-width="2.5"/>')
    for i, (nama, ket) in enumerate(tamu):
        ty = y-h/2+36+34*i
        teks(616, ty, nama, 24, 700, 'start')
        if ket: teks(854, ty, ket, 17, 500, 'end', b.DW)
a('</svg>')
a('<rect y="1262" width="1117" height="134" fill="#FBF4EC"/><path d="M70 1262H1047" stroke="#E6C89B" stroke-width="2"/>')
teks(70, 1322, 'Selamat datang di SunaRi', 34, 400, 'start', extra='class="pf it"')
teks(1047, 1308, 'Butuh bantuan? WhatsApp', 20, 500, 'end', b.DW)
teks(1047, 1345, '+62 821-8903-3044', 28, 700, 'end')
svg = ''.join(o); bw = svg
for k, v in b.BW.items(): bw = bw.replace(k, v)
f = b.f.replace('../konten-system', '../../konten-system')
for nama, isi in (('', svg), ('_hitam_putih', bw)):
    open(src.replace('.json', f'{nama}.html'), 'w').write(f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{f}*{{margin:0}}svg{{display:block}}text{{font-family:Mont;font-variant-numeric:lining-nums}}.pf{{font-family:Play}}.it{{font-style:italic}}</style><svg width="1080" height="1350" viewBox="0 0 1117 1396">{isi}</svg></html>')
