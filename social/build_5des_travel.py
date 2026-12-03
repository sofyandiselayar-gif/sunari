"""Feed 5 Des 2026: "First Time Traveling? Start Here" (5 slide), teks hanya dari gambar referensi pemilik.
Sampul, 3 slide daftar (3 tips per slide), penutup. Gaya carousel SunaRi.
Run: python3 social/build_5des_travel.py && node social/render_ig.js social/travel-guide.html social/travel-guide"""
import pathlib
from ig_kit import page, full, img
H = pathlib.Path(__file__).parent
N = 5; K = "Panduan Perjalanan untuk Pemula"; F = "Perjalananmu Dimulai dari Sini"
GROUPS = [(["Pilih <i>destinasi yang aman</i>", "Rencanakan <i>anggaran perjalananmu</i>", "Pesan tiket pesawat dan <i>penginapan lebih awal</i>"],
           "vip-standard-bungalow/01-eksterior-rumah-panggung.jpg", "50% 45%"),
          (["Berkemas <i>ringan dan cerdas</i>", "Siapkan <i>dokumen penting</i>", "Pelajari kalimat dasar <i>bahasa setempat</i>"],
           "graded/aktivitas__09-rak-alat-snorkeling-coco-bar-1016-feed.jpg", "50% 42%"),
          (["Unduh <i>peta dan aplikasi</i>", "Tetap waspada dan <i>percayai instingmu</i>", "Jangan terlalu banyak rencana, <i>nikmati momennya</i>"],
           "senja/127-berdua-di-bawah-payung-matahari-bulat-1755.jpg", "50% 50%")]
S = [full("travel-01", "senja/144-pasangan-bergandengan-di-air-surut-1753.jpg", "50% 0%", K,
          'Pertama kali bepergian?<br><i>Mulai dari sini.</i>', F, "→", pw=500)]
for g, (tips, src, pos) in enumerate(GROUPS):
    n = g + 2
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:26px;padding:20px 0;border-bottom:1px solid rgba(166,124,100,.35)">
      <span style="flex:none;width:78px;font-family:'Playfair Display',serif;font-style:italic;font-size:64px;line-height:1;background:linear-gradient(180deg,#FDB15D,#FF8A5C);-webkit-background-clip:text;background-clip:text;color:transparent">{g * 3 + k + 1:02d}</span>
      <span style="font-family:'Playfair Display',serif;font-size:44px;line-height:1.15">{t.replace("<i>", "<i style='color:#A67C64'>")}</span></div>''' for k, t in enumerate(tips))
    S.append(f'''<div class="t" id="travel-{n:02d}"><div class="ph" style="height:640px">{img(src, pos)}</div><div class="pg">{n:02d} / {N:02d}</div>
  <div class="kick" style="top:762px">{K}</div>
  <div style="position:absolute;left:72px;right:72px;top:800px;border-top:1px solid rgba(166,124,100,.35)">{rows}</div>
  <div class="bt"><span><span class="dot"></span>{K}</span><span>→</span></div></div>''')
S.append(full("travel-05", "senja/113-dua-anak-berjalan-di-jalur-cahaya-1751.jpg", "50% 48%", K,
              f'Perjalananmu<br><i>dimulai dari sini.</i>', "Pertama kali bepergian? Mulai dari sini.", f"{N:02d} / {N:02d}", pw=600))
(H / "travel-guide.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
