"""Carousel "Berdua atau Sekeluarga?" (9 slide, 1080x1350), gaya carousel SunaRi (seperti "Senja Hari Ini"):
bantu memilih kamar libur akhir tahun: Family Superior vs VIP Standard. Foto kamar terbaik (foto kamar boleh dipakai ulang, izin pemilik akun 30 Nov 2026).
Fakta dari ota/DESKRIPSI_OTA_GOOGLE.md. Tanpa harga (aturan media sosial).
Run: python3 social/build_pilih_kamar.py && node social/render_pilih_kamar.js -> social/pilih-kamar/"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
G = "../assets/photos/graded/"

# --- color grading look SunaRi (fungsi dari grade_senja_cerita.py, resolusi lebih besar untuk render 2x) ---
src = (H / "grade_senja_cerita.py").read_text().split("# kekuatan per foto")[0]
src = src.replace("im.thumbnail((1800, 1800))", "im.thumbnail((2600, 2600))")
ns = {"__file__": str(H / "grade_senja_cerita.py")}; exec(src, ns)
PH = {"vip-standard-bungalow/02-teras-view-pantai.jpg": .35, "family-superior-bungalow/01-eksterior-taman.jpg": .45,
      "family-superior-bungalow/05-kamar-bawah-depan.jpg": .4, "family-superior-bungalow/09-lantai-atas-4-kasur.jpg": .4,
      "family-superior-bungalow/03-teras-sofa.jpg": .4, "vip-standard-bungalow/01-eksterior-rumah-panggung.jpg": .45,
      "vip-standard-bungalow/06-kamar-depan.jpg": .4, "vip-standard-bungalow/04-teras-view-laut.jpg": .35}
for f, st in PH.items(): ns["grade"](f, st)   # -> graded/senja__<nama>

LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"
WA = "0821-8903-3044"; TAG = "#sunarisunsetmoment"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = (H / "build_senja_cerita.py").read_text().split('CSS = """')[1].split('"""')[0]
SL = [("senja__01-eksterior-taman.jpg", "50% 55%", "Sekeluarga · Family Superior", 'Satu rumah, <em>dua lantai</em>',
       "Bungalow terbesar di SunaRi, di tengah taman tropis. Untuk 6 orang, maksimal 8 dengan 2 extra bed."),
      ("senja__05-kamar-bawah-depan.jpg", "50% 60%", "Sekeluarga · Lantai 1", 'Tempat tidur <em>besar</em>',
       "Untuk 2–3 orang, dengan kamar mandi sendiri. Cocok untuk orang tua atau pasangan."),
      ("senja__09-lantai-atas-4-kasur.jpg", "50% 55%", "Sekeluarga · Lantai 2", 'Empat kasur, <em>satu atap</em>',
       "Untuk 4–5 orang di bawah atap kayu yang tinggi. Ada kamar mandi juga, jadi tidak perlu antre."),
      ("senja__03-teras-sofa.jpg", "50% 60%", "Sekeluarga · Teras", 'Tempat <em>berkumpul</em>',
       "Teras pribadi dengan kursi santai, pas untuk berkumpul sebelum senja."),
      ("senja__01-eksterior-rumah-panggung.jpg", "50% 55%", "Berdua · VIP Standard", 'Rumah <em>panggung</em>',
       "Beratap rumbia di tepi Pantai Sunari, lebih luas dari Standard. Untuk 2 dewasa, maksimal 3."),
      ("senja__06-kamar-depan.jpg", "50% 60%", "Berdua · VIP Standard", 'King bed, <em>lampu temaram</em>',
       "Kamar bernuansa kayu, tirai blackout, AC, dan set kopi/teh. Tidur nyenyak setelah seharian di pantai."),
      ("senja__04-teras-view-laut.jpg", "50% 55%", "Berdua · VIP Standard", 'Senja dari <em>teras</em>',
       "Di unit tepi pantai, matahari terbenam tepat di depan mata. Cukup duduk, tidak perlu ke mana-mana.")]
N = len(SL) + 2
T = [f'''<div class="t fc" id="pk-01"><img class="bgf" src="{G}senja__02-teras-view-pantai.jpg" style="object-position:50% 50%" alt="">
  <div class="vt"></div><div class="vb"></div>
  <div class="fk">Libur akhir tahun · SunaRi</div>
  <div class="fh">Berdua atau <em>sekeluarga?</em></div>
  <div class="tm"><b>2</b><span>CARA BERLIBUR</span></div>
  <div class="fg">Geser, kami bantu pilih &nbsp;→</div><img class="fl" src="{LOGO_D}" alt=""></div>''']
for k, (img, pos, kick, t, sub) in enumerate(SL, 2):
    T.append(f'''<div class="t" id="pk-{k:02d}"><div class="ph"><img src="{G}{img}" style="object-position:{pos}" alt=""><img class="lg" src="{LOGO_D}" alt=""></div>
  <div class="kick">{kick}</div><div class="ttl emb">{t}</div><div class="sub">{sub}</div>
  <div class="bt"><span>SunaRi · Selayar</span><span class="h">{TAG}</span><span>{k:02d} / {N:02d}</span></div></div>''')
TIPS = ["Berdua: VIP Standard · 2 dewasa (maks. 3)", "Sekeluarga: Family Superior · 6 orang (maks. 8)", "Sarapan termasuk di semua kamar", "Simpan &amp; tag teman liburanmu"]
T.append(f'''<div class="t" id="pk-{N:02d}"><div style="position:absolute;inset:36px;border:1.5px solid rgba(138,95,72,.4)"></div>
  <img src="{LOGO}" style="position:absolute;left:50%;transform:translateX(-50%);top:120px;width:360px" alt="">
  <div style="position:absolute;left:100px;right:100px;top:420px;text-align:center;color:#45301F">
    <div style="font-weight:700;font-size:21px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Sudah tahu pilihanmu?</div>
    <div class="emb" style="font-family:'Playfair Display',serif;font-size:80px;line-height:1.1;margin-top:14px">Kamarmu <em style="color:#A0603E">menunggu</em></div>
    <div style="margin-top:40px;border-top:1.5px solid rgba(138,95,72,.3)">{"".join(f'<div style="padding:20px 0;border-bottom:1.5px solid rgba(138,95,72,.3);font-size:28px">{x}</div>' for x in TIPS)}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:150px;text-align:center">
    <div style="font-weight:700;font-size:20px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Info &amp; reservasi</div>
    <div style="font-family:'Playfair Display',serif;font-size:58px;color:#45301F;margin-top:8px"><i style="color:#A0603E">WhatsApp</i> {WA}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:96px;text-align:center;font-weight:600;font-size:19px;letter-spacing:.38em;text-transform:uppercase;color:#7A5039">Pantai Sunari · Selayar</div>
  <div style="position:absolute;left:0;right:0;bottom:62px;text-align:center;font-weight:700;font-size:17px;letter-spacing:.2em;color:#C0592C">{TAG}</div></div>''')
(H / "pilih_kamar.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
