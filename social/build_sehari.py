"""Carousel feed "Sehari di SunaRi" (10 slide, 1080x1350): hook foto penuh + 8 slide pagi→malam + penutup CTA.
Teks di tengah (balance), ukuran & posisi sama di setiap slide.
Run: python3 social/grade_satu_hari.py && python3 social/build_sehari.py && node social/render_sehari.js -> social/sehari/"""
import pathlib
H = pathlib.Path(__file__).parent
LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"; P = "../assets/photos/graded/"
WA = "0821-8903-3044"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#FBF4EC}
.emb{text-shadow:0 1.5px 0 rgba(255,255,255,.85),0 2px 4px rgba(90,62,49,.22)}
.ph{position:absolute;left:60px;right:60px;top:60px;height:820px;border-radius:24px;overflow:hidden;box-shadow:0 14px 36px rgba(90,62,49,.18)}
.ph img{width:100%;height:100%;object-fit:cover}
.ph .lg{position:absolute;left:28px;top:26px;width:200px;height:auto;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}
.kick{position:absolute;left:0;right:0;top:928px;text-align:center;font-weight:700;font-size:21px;letter-spacing:.32em;text-transform:uppercase;color:#C0592C}
.kick i{display:inline-block;width:6px;height:6px;border-radius:50%;background:#C0592C;vertical-align:middle;margin:0 18px 4px}
.ttl{position:absolute;left:64px;right:64px;top:970px;text-align:center;font-family:'Playfair Display',serif;font-size:74px;line-height:1.1;color:#45301F}
.ttl em{font-style:italic;color:#A0603E}
.sub{position:absolute;left:90px;right:90px;top:1074px;text-align:center;font-size:30px;line-height:1.5;color:#4A3426}
.bt{position:absolute;left:64px;right:64px;bottom:56px;display:flex;justify-content:space-between;font-weight:700;font-size:18px;letter-spacing:.26em;text-transform:uppercase;color:#7A5039;padding-top:18px;border-top:1.5px solid rgba(138,95,72,.3)}
.bt .h{color:#C0592C;letter-spacing:.12em;text-transform:none}
.fc .bgf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.fc .vt{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,rgba(20,12,6,.55),rgba(20,12,6,0))}
.fc .vb{position:absolute;left:0;right:0;bottom:0;height:380px;background:linear-gradient(0deg,rgba(20,12,6,.6),rgba(20,12,6,0))}
.fc .fk{position:absolute;left:0;right:0;top:120px;text-align:center;font-weight:600;font-size:22px;letter-spacing:.42em;text-transform:uppercase;color:#FBF4EC;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.fc .fh{position:absolute;left:70px;right:70px;top:176px;text-align:center;font-family:'Playfair Display',serif;font-size:98px;line-height:1.08;color:#FBF4EC;text-shadow:0 3px 18px rgba(0,0,0,.45)}
.fc .fh em{color:#FDB15D}
.fc .fg{position:absolute;left:0;right:0;bottom:262px;text-align:center;font-weight:600;font-size:21px;letter-spacing:.38em;text-transform:uppercase;color:#FBF4EC;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.fc .fl{position:absolute;left:50%;transform:translateX(-50%);bottom:60px;width:300px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.45))}
"""
# (foto, posisi, waktu, judul, keterangan) — urut jalannya hari
SL = [("hari__02-perahu-nelayan-biru.jpg", "50% 62%", "Pagi", 'Laut masih <em>tenang</em>', "Perahu nelayan lewat pelan, angin belum ramai."),
      ("hari__03-taman-dari-teras-bungalow.jpg", "50% 50%", "Pagi", 'Turun dari <em>teras</em>', "Jalan batu di antara bougenvil, laut di ujungnya."),
      ("hari__06-jalan-setapak-kamboja.jpg", "50% 50%", "Pagi", 'Lewat bawah <em>kamboja</em>', "Jalan setapak yang teduh, langsung ke pantai."),
      ("hari__03-pulau-di-seberang.jpg", "50% 58%", "Siang", 'Pulau Gusung di <em>seberang</em>', "Pulau kecil ini kelihatan jelas dari pantai saat langit cerah."),
      ("hari__04-kursi-santai-bawah-pohon.jpg", "50% 62%", "Siang", 'Rebahan di bawah <em>ketapang</em>', "Kursi kayu dan angin laut. Tidur siang pun boleh."),
      ("hari__44-dua-kayak-emas-1743.jpg", "50% 70%", "Sore", 'Kayak di air <em>keemasan</em>', "Kayak bisa disewa. Dayung pelan ke arah matahari."),
      ("hari__77-ayunan-siluet-dekat.jpg", "50% 45%", "Senja", 'Berayun menyambut <em>senja</em>', "Ayunan raksasa, gratis dicoba."),
      ("malam__20-gazebo-berlampu-kelapa.jpg", "50% 55%", "Malam", 'Lampu mulai <em>menyala</em>', "Gazebo bambu di bawah kelapa mulai terang.")]
N = len(SL) + 2
T = [f'''<div class="t fc" id="sehari-01"><img class="bgf" src="{P}hari__74-matahari-menyentuh-laut-kapal.jpg" style="object-position:50% 50%" alt="">
  <div class="vt"></div><div class="vb"></div>
  <div class="fk">Pantai Sunari · Selayar</div>
  <div class="fh">Sehari di sini,<br>dari pagi sampai <em>malam.</em></div>
  <div class="fg">Geser pelan-pelan &nbsp;→</div><img class="fl" src="{LOGO_D}" alt=""></div>''']
for k, (img, pos, kick, t, sub) in enumerate(SL, 2):
    T.append(f'''<div class="t" id="sehari-{k:02d}"><div class="ph"><img src="{P}{img}" style="object-position:{pos}" alt=""><img class="lg" src="{LOGO_D}" alt=""></div>
  <div class="kick">{kick}</div><div class="ttl emb">{t}</div><div class="sub">{sub}</div>
  <div class="bt"><span>SunaRi · Selayar</span><span class="h">#sunarisunsetmoment</span><span>{k:02d} / {N:02d}</span></div></div>''')
DAY = [("Pagi", "laut tenang, taman berbunga"), ("Siang", "santai di bawah ketapang"), ("Sore", "kayak di air keemasan"), ("Malam", "lampu di bawah kelapa")]
T.append(f'''<div class="t" id="sehari-{N:02d}"><div style="position:absolute;inset:36px;border:1.5px solid rgba(138,95,72,.4)"></div>
  <img src="{LOGO}" style="position:absolute;left:50%;transform:translateX(-50%);top:120px;width:340px" alt="">
  <div style="position:absolute;left:110px;right:110px;top:410px;text-align:center;color:#45301F">
    <div style="font-weight:700;font-size:21px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Sampai jumpa besok pagi</div>
    <div class="emb" style="font-family:'Playfair Display',serif;font-size:80px;line-height:1.1;margin-top:14px">Hari yang <em style="color:#A0603E">pelan.</em></div>
    <div style="margin-top:40px;border-top:1.5px solid rgba(138,95,72,.3)">{"".join(f'<div style="padding:19px 0;border-bottom:1.5px solid rgba(138,95,72,.3);font-size:28px"><b style="font-weight:700;font-size:20px;letter-spacing:.28em;text-transform:uppercase;color:#C0592C;margin-right:16px">{a}</b>{b}</div>' for a, b in DAY)}</div>
    <div style="margin-top:34px;font-size:27px;line-height:1.5;color:#4A3426">Simpan untuk liburanmu, tag orang yang mau kamu ajak.</div></div>
  <div style="position:absolute;left:0;right:0;bottom:150px;text-align:center">
    <div style="font-weight:700;font-size:20px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Info &amp; reservasi</div>
    <div style="font-family:'Playfair Display',serif;font-size:56px;color:#45301F;margin-top:8px"><i style="color:#A0603E">WhatsApp</i> {WA}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:96px;text-align:center;font-weight:600;font-size:19px;letter-spacing:.38em;text-transform:uppercase;color:#7A5039">Pantai Sunari · Selayar</div>
  <div style="position:absolute;left:0;right:0;bottom:62px;text-align:center;font-weight:700;font-size:17px;letter-spacing:.2em;color:#C0592C">#sunarisunsetmoment</div></div>''')
(H / "sehari.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
