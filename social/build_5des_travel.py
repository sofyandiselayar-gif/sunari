"""Feed 5 Des 2026: "First Time Traveling? Start Here" (5 slide), teks hanya dari gambar referensi pemilik.
Sampul, 3 slide daftar (3 tips per slide), penutup. Gaya carousel SunaRi.
Run: python3 social/build_5des_travel.py && node social/render_ig.js social/travel-guide.html social/travel-guide"""
import pathlib
from ig_kit import page, full, img, LOGO_D
H = pathlib.Path(__file__).parent
N = 5; K = "Panduan Wisata Perdana"; F = "Petualanganmu Dimulai di Sini"
GROUPS = [(["Pilih destinasi wisata <i>yang aman dan nyaman</i>", "Susun anggaran liburan <i>sejak awal</i>", "Pesan tiket dan akomodasi <i>lebih awal</i>"],
           "vip-standard-bungalow/01-eksterior-rumah-panggung.jpg", "50% 45%"),
          (["Bawa perlengkapan <i>secukupnya</i>", "Siapkan dokumen <i>perjalanan</i>", "Kenali sapaan <i>dan budaya lokal</i>"],
           "graded/aktivitas__09-rak-alat-snorkeling-coco-bar-1016-feed.jpg", "50% 42%"),
          (["Unduh peta dan <i>aplikasi perjalanan</i>", "Tetap waspada <i>selama berwisata</i>", "Nikmati setiap <i>momen liburanmu</i>"],
           "senja/127-berdua-di-bawah-payung-matahari-bulat-1755.jpg", "50% 50%")]
S = [f'''<div class="t" id="travel-01">{img("senja/129-berdua-di-bawah-payung-diapit-kelapa-1756.jpg", "50% 62%", "bg")}
  <div class="sh" style="background:linear-gradient(180deg,rgba(40,24,14,.55) 0%,rgba(40,24,14,.15) 30%,rgba(40,24,14,0) 45%,rgba(40,24,14,0) 75%,rgba(40,24,14,.35) 100%)"></div>
  <img src="{LOGO_D}" alt="" style="position:absolute;left:50%;transform:translateX(-50%);top:56px;width:170px;z-index:2">
  <div style="position:absolute;left:0;right:0;top:172px;text-align:center;color:#FBF4EC;text-shadow:0 2px 16px rgba(40,24,14,.5);z-index:2">
    <div style="font-weight:600;font-size:22px;letter-spacing:.32em;text-transform:uppercase;color:#FDB15D">{K}</div>
    <div style="font-family:'Playfair Display',serif;font-size:80px;line-height:1.06;margin-top:16px">Liburan pertama kali?<br><i style="color:#FDB15D">Awali dari sini.</i></div></div>
  <div style="position:absolute;left:0;right:0;bottom:56px;text-align:center;font-weight:600;font-size:20px;letter-spacing:.26em;text-transform:uppercase;color:#FBF4EC;text-shadow:0 1px 8px rgba(40,24,14,.7);z-index:2">Geser untuk panduannya →</div></div>''']
for g, (tips, src, pos) in enumerate(GROUPS):
    n = g + 2
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:26px;padding:20px 0;border-bottom:1px solid rgba(166,124,100,.35)">
      <span style="flex:none;width:78px;font-family:'Playfair Display',serif;font-style:italic;font-size:64px;line-height:1;background:linear-gradient(180deg,#FDB15D,#FF8A5C);-webkit-background-clip:text;background-clip:text;color:transparent">{g * 3 + k + 1:02d}</span>
      <span style="font-family:'Playfair Display',serif;font-size:44px;line-height:1.15">{t.replace("<i>", "<i style='color:#A67C64'>")}</span></div>''' for k, t in enumerate(tips))
    S.append(f'''<div class="t" id="travel-{n:02d}"><div class="ph" style="height:640px">{img(src, pos)}</div><div class="pg">{n:02d} / {N:02d}</div>
  <div class="kick" style="top:762px">{K}</div>
  <div style="position:absolute;left:72px;right:72px;top:800px;border-top:1px solid rgba(166,124,100,.35)">{rows}</div>
  <div class="bt"><span><span class="dot"></span>{K}</span><span>→</span></div></div>''')
S.append(f'''<div class="t" id="travel-05">{img("senja/114-matahari-merah-menyentuh-laut-1756.jpg", "50% 45%", "bg")}
  <div class="sh" style="background:linear-gradient(180deg,rgba(40,24,14,.55) 0%,rgba(40,24,14,.15) 30%,rgba(40,24,14,0) 45%,rgba(40,24,14,0) 75%,rgba(40,24,14,.45) 100%)"></div>
  <img src="{LOGO_D}" alt="" style="position:absolute;left:50%;transform:translateX(-50%);top:56px;width:170px;z-index:2">
  <div style="position:absolute;left:0;right:0;top:172px;text-align:center;color:#FBF4EC;text-shadow:0 2px 16px rgba(40,24,14,.5);z-index:2">
    <div style="font-weight:600;font-size:22px;letter-spacing:.32em;text-transform:uppercase;color:#FDB15D">{K}</div>
    <div style="font-family:'Playfair Display',serif;font-size:80px;line-height:1.06;margin-top:16px">Petualanganmu<br><i style="color:#FDB15D">dimulai di sini.</i></div></div>
  <div style="position:absolute;left:0;right:0;bottom:56px;text-align:center;font-weight:600;font-size:20px;letter-spacing:.26em;text-transform:uppercase;color:#FBF4EC;text-shadow:0 1px 8px rgba(40,24,14,.7);z-index:2">Selamat berlibur, selamat menjelajah</div></div>''')
(H / "travel-guide.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
