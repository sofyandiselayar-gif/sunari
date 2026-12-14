"""TikTok 9:16 "Senja minggu lalu, jam demi jam" dari foto asli 7–12 Des 2026 (jam dari EXIF).
Jalankan dari konten-system/:
  python3 output/2026-12-14-senja-minggu-lalu-tiktok/build.py      # siapkan foto + overlay.html
  node    output/2026-12-14-senja-minggu-lalu-tiktok/render.js     # overlay PNG transparan
  python3 output/2026-12-14-senja-minggu-lalu-tiktok/video.py      # rakit tiktok.mp4 + cover.jpg
Zona aman TikTok: teks di luar ±150 px atas, ±440 px bawah, ±150 px kanan (tombol).
Tanpa musik: pilih suara di aplikasi TikTok.
"""
import sys, json, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
sys.path.insert(0, str(KS / "scripts"))
import warna
M = KS / "mentah/2026-12-senja-minggu-lalu"
ED = H / "edit"; ED.mkdir(exist_ok=True)

def foto(nama, fx=.5, fy=.5):
    out = ED / f"{nama}.jpg"
    if not out.exists():
        im = warna.buka_srgb(M / f"{nama}.jpg")
        warna.simpan(warna.jernihkan(warna.perkecil(im, (2160, 3840), (fx, fy)), 0.3), out, 92)
    return out.name

# (foto, fx, fy, durasi, jam, hari, teks)
SHOT = [
 ('09des-1802-matahari-besar', .5, .5, 2.8, None, None, None),
 ('12des-1735-pohon-kayak', .45, .6, 2.2, '17.35', 'Sabtu, 12 Des', 'golden hour dimulai'),
 ('07des-1747-ayunan-raksasa', .45, .55, 2.2, '17.47', 'Senin, 7 Des', 'berayun dulu'),
 ('07des-1759-daun-kayak-merah-muda', .5, .5, 2.2, '17.59', 'Senin, 7 Des', 'mendayung pelan'),
 ('07des-1800-tamu-memotret-matahari', .45, .7, 2.2, '18.00', 'Senin, 7 Des', 'semua ingin menyimpannya'),
 ('09des-1802-berdua-bawah-tirai', .5, .55, 2.2, '18.02', 'Rabu, 9 Des', 'berdua, menghadap laut'),
 ('09des-1803-tiga-kayak-matahari', .8, .5, 2.2, '18.03', 'Rabu, 9 Des', 'masih sempat mendayung'),
 ('11des-1805-tamu-resto-tirai', .5, .5, 2.4, '18.05', 'Jumat, 11 Des', 'matahari menyentuh laut'),
 ('09des-1814-awan-pulau', .55, .5, 2.4, '18.13', 'Rabu, 9 Des', 'jangan pulang dulu'),
 ('09des-1820-dua-kayak', .55, .5, 2.2, '18.20', 'Rabu, 9 Des', 'pulang pelan-pelan'),
 ('09des-1829-blue-hour-gazebo', .5, .5, 2.6, '18.29', 'Rabu, 9 Des', 'lampu menyala, langit masih berwarna'),
 (None, 0, 0, 3.6, None, None, None),
]
CSS = (H / "gaya.css").read_text()
html, plan = [], []
for i, (f, fx, fy, d, jam, hari, t) in enumerate(SHOT, 1):
    if i == 1:
        body = '''<div class="hook sh"><div class="kick">Pantai SunaRi · Selayar</div>
<h1>Senja<br>minggu lalu,</h1><h2>jam demi jam</h2><p>Foto asli 7–12 Des.<br>Jamnya dari kamera.</p></div>'''
    elif f is None:
        body = '''<div class="end"><img class="logo" src="../../../assets/logo-sunari-color-dark.png" alt="">
<h1>Minggu ini,</h1><h2>giliranmu?</h2>
<p>Senja 14–20 Des sekitar<br><b>18.07–18.10 WITA</b></p>
<p class="sm">Simpan dulu, lalu tag orang<br>yang mau kamu ajak.</p>
<div class="btn">WhatsApp 0821-8903-3044</div></div>'''
    else:
        body = f'''<div class="cap sh"><div class="jam">{jam}<span>WITA</span></div><div class="hari">{hari}</div>
<div class="line"></div><h3>{t}</h3></div>'''
    cls = "o cr" if f is None else "o"
    html.append(f'<div class="{cls}" id="o{i:02d}">{body}</div>')
    plan.append({"foto": foto(f, fx, fy) if f else None, "durasi": d})
(H / "overlay.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{CSS}</style></head><body>\n' + "\n".join(html) + "\n</body></html>")
(H / "plan.json").write_text(json.dumps(plan, indent=1))
print(len(SHOT), "potongan,", round(sum(s[3] for s in SHOT), 1), "detik sebelum transisi")
