"""Carousel cerita "Welcome Desember" (9 slide, 1080x1350), soft selling.
Run: python3 social/build_welcome_desember.py && node social/render_welcome_desember.js -> social/welcome-desember/"""
import pathlib
H = pathlib.Path(__file__).parent
P = "../assets/photos/"; LOGO_D = "../assets/logo-sunari-color-dark.png"; WA = "0821-8903-3044"
N = 9
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;1,400&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#FBF4EC;color:#5A3E31}
.ph{position:absolute;left:72px;top:72px;width:936px;height:760px;overflow:hidden;outline:1.5px solid rgba(166,124,100,.6);outline-offset:10px}
.ph img{width:100%;height:100%;object-fit:cover}
.pg{position:absolute;right:96px;top:96px;font-weight:600;font-size:19px;letter-spacing:.2em;color:#FBF4EC;background:rgba(40,24,14,.45);padding:9px 16px}
.kick{position:absolute;left:72px;top:878px;font-weight:600;font-size:22px;letter-spacing:.26em;text-transform:uppercase;color:#7A5039}
.ttl{position:absolute;left:72px;right:72px;top:918px;font-family:'Playfair Display',serif;font-size:66px;line-height:1.08}
.ttl i{color:#A67C64}
.body{position:absolute;left:72px;right:72px;top:1086px;font-size:30px;line-height:1.45}
.bt{position:absolute;left:72px;right:72px;bottom:44px;display:flex;justify-content:space-between;align-items:center;padding-top:16px;border-top:1px solid rgba(166,124,100,.45);font-weight:600;font-size:20px;letter-spacing:.2em;text-transform:uppercase;color:#7A5039}
.dot{display:inline-block;width:16px;height:16px;border-radius:50%;background:linear-gradient(180deg,#FDB15D,#FF8A5C);margin-right:12px;vertical-align:-2px}
.full .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.full .sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,24,14,.6) 0%,rgba(40,24,14,.1) 40%,rgba(40,24,14,.1) 62%,rgba(40,24,14,.7) 100%)}
.full .lg{position:absolute;left:72px;top:72px;width:230px}
.full .fk{position:absolute;left:72px;top:210px;font-weight:600;font-size:24px;letter-spacing:.32em;text-transform:uppercase;color:#FDB15D}
.full .fh{position:absolute;left:72px;right:72px;top:254px;font-family:'Playfair Display',serif;font-size:82px;line-height:1.06;color:#FBF4EC;text-shadow:0 2px 18px rgba(40,24,14,.5)}
.full .fh i{color:#FDB15D}
.full .fb{position:absolute;left:72px;right:72px;bottom:72px;display:flex;justify-content:space-between;align-items:flex-end;color:#FBF4EC;text-shadow:0 1px 10px rgba(40,24,14,.6)}
.full .fb p{font-size:30px;line-height:1.45;max-width:640px}
.full .fb span{font-weight:600;font-size:22px;letter-spacing:.24em;text-transform:uppercase;white-space:nowrap}
.card{position:absolute;left:72px;right:72px;bottom:72px;background:rgba(251,244,236,.97);padding:44px 48px 40px}
.card .ttl{position:static;font-size:58px}
.card ul{list-style:none;margin-top:22px;border-top:1px solid rgba(166,124,100,.45)}
.card li{display:flex;align-items:center;gap:18px;font-size:29px;padding:16px 0;border-bottom:1px solid rgba(166,124,100,.3)}
.card li b{font-weight:600}
.cta{margin-top:26px;height:88px;background:#FF8A5C;display:flex;align-items:center;justify-content:center;gap:18px;font-weight:600;font-size:23px;letter-spacing:.16em;text-transform:uppercase;color:#5A3E31}
.cta span{font-family:'Playfair Display',serif;font-weight:400;font-size:36px;letter-spacing:.02em;text-transform:none}
"""
T = []
# 01 hook
T.append(f'''<div class="t full" id="desember-01"><img class="bg" src="{P}senja/28-matahari-di-bawah-daun.jpg" style="object-position:50% 45%" alt=""><div class="sh"></div>
  <img class="lg" src="{LOGO_D}" alt="">
  <div class="fk">Welcome Desember</div>
  <div class="fh">Baca pelan&#8209;pelan.<br><i>Cerita ini tentang kamu.</i></div>
  <div class="fb"><p>Tarik napas sebentar. Biarkan bahumu turun. Lalu geser.</p><span>Geser pelan →</span></div></div>''')
# (foto, posisi, kicker, judul, isi)
S = [("senja/23-pohon-meranggas-senja.jpg", "50% 62%", "Januari sampai November", "Kamu sudah berjalan <i>sejauh ini.</i>",
      "Sebelas bulan, ribuan notifikasi, dan malam-malam yang selalu terasa terlalu pendek. Tapi kamu tetap bertahan."),
     ("senja/21-siluet-tamu-tepi-pantai.jpg", "50% 60%", "Sekarang, bayangkan", "Ponselmu diam. <i>Angin laut menyentuh pipi.</i>",
      "Pasir hangat di telapak kaki. Matahari turun pelan, seolah sengaja menunggumu sempat melihatnya."),
     ("graded/senja__70-perahu-nelayan-daun-kelapa.jpg", "50% 55%", "Perhatikan perahu itu", "Ia pulang tanpa <i>terburu&#8209;buru.</i>",
      "Membawa secukupnya, tanpa menyesali apa pun yang tertinggal di laut. Mungkin itu yang sejak lama kamu cari."),
     ("graded/malam__22-jalan-setapak-ke-pantai.jpg", "50% 55%", "Desember berbisik", "Sudah waktunya <i>pulang.</i>",
      "Bukan hanya ke rumah. Pulang ke dirimu yang dulu bisa tertawa lepas, sebelum semuanya terasa mendesak."),
     ("senja/33-payung-kelapa-senja-1749.jpg", "50% 55%", "Catat jamnya · Pantai Sunari", "Senja Desember turun sekitar <i>18.07 WITA.</i>",
      "Langit menyala antara 18.01–18.13. Datanglah setengah jam lebih awal, dan tinggallah sedikit lebih lama."),
     ("graded/senja__75-afterglow-dua-sahabat.jpg", "50% 55%", "Lalu kamu menoleh", "Ada yang berdiri <i>di sampingmu.</i>",
      "Orang-orang yang menemanimu melewati tahun ini. Senja tak pernah terasa sama, jika dilihat bersama mereka."),
     ("graded/senja__59-makan-senja-payung-1810.jpg", "40% 55%", "Dan meja ini", "Sudah lama <i>menunggu namamu.</i>",
      "Lampu temaram, ikan bakar, laut tepat di depan mata. Senja Dinner bisa dipesan sehari sebelumnya.")]
for i, (img, pos, k, ttl, body) in enumerate(S, start=2):
    T.append(f'''<div class="t" id="desember-{i:02d}"><div class="ph"><img src="{P}{img}" style="object-position:{pos}" alt=""></div>
  <div class="pg">{i:02d} / {N:02d}</div>
  <div class="kick">{k}</div><div class="ttl">{ttl}</div><div class="body">{body}</div>
  <div class="bt"><span><span class="dot"></span>Welcome Desember · SunaRi</span><span>Geser →</span></div></div>''')
# 09 CTA
T.append(f'''<div class="t full" id="desember-09"><img class="bg" src="{P}graded/malam__18-kelapa-dan-bintang.jpg" style="object-position:50% 40%" alt=""><div class="sh" style="background:linear-gradient(180deg,rgba(10,16,30,.55),rgba(10,16,30,.1) 40%)"></div>
  <img class="lg" src="{LOGO_D}" alt="">
  <div class="fk">Selamat datang, Desember</div>
  <div class="card"><div class="ttl">Cerita ini tentang kamu.<br><i>Biar senja yang menulis akhirnya.</i></div>
    <ul><li><span class="dot"></span><span><b>Simpan</b> cerita ini untuk Desembermu</span></li>
        <li><span class="dot"></span><span><b>Tag</b> dia yang ingin kamu ajak pulang ke senja</span></li></ul>
    <div class="cta">Info &amp; reservasi WA <span>{WA}</span></div></div></div>''')
(H / "welcome_desember.html").write_text(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>', encoding="utf-8")
print(len(T), "slides")
