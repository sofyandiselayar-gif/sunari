"""Carousel feed "Sunset awal Desember" (20 slide, 1080x1350), foto 3 Des 2026 17.51-18.13 WITA.
Hook foto penuh + 18 slide cerita urut waktu + CTA. Render 2x lalu ekspor HD:
python3 social/build_sunset_desember.py && node social/render_sunset_desember.js && python3 social/export_sunset_desember.py"""
import pathlib
H = pathlib.Path(__file__).parent
LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"; G = "../assets/photos/graded/"
WA = "0821-8903-3044"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#FBF4EC}
.emb{text-shadow:0 1.5px 0 rgba(255,255,255,.85),0 2px 4px rgba(90,62,49,.22)}
.ph{position:absolute;left:60px;right:60px;top:60px;height:820px;border-radius:24px;overflow:hidden;box-shadow:0 14px 36px rgba(90,62,49,.18)}
.ph img{width:100%;height:100%;object-fit:cover}
.ph .lg{position:absolute;left:28px;top:26px;width:200px;height:auto;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}
.kick{position:absolute;left:64px;top:930px;font-weight:700;font-size:21px;letter-spacing:.32em;text-transform:uppercase;color:#C0592C}
.ttl{position:absolute;left:64px;right:64px;top:975px;font-family:'Playfair Display',serif;font-size:76px;line-height:1.1;color:#45301F}
.ttl em{font-style:italic;color:#A0603E}
.sub{position:absolute;left:64px;right:64px;top:1080px;font-size:31px;line-height:1.5;color:#4A3426}
.bt{position:absolute;left:64px;right:64px;bottom:56px;display:flex;justify-content:space-between;font-weight:700;font-size:18px;letter-spacing:.26em;text-transform:uppercase;color:#7A5039;padding-top:18px;border-top:1.5px solid rgba(138,95,72,.3)}
.bt .h{color:#C0592C;letter-spacing:.12em;text-transform:none}
.fc .bgf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.fc .vt{position:absolute;left:0;right:0;top:0;height:700px;background:linear-gradient(180deg,rgba(20,12,6,.6),rgba(20,12,6,0))}
.fc .vb{position:absolute;left:0;right:0;bottom:0;height:420px;background:linear-gradient(0deg,rgba(20,12,6,.65),rgba(20,12,6,0))}
.fc .fk{position:absolute;left:84px;top:110px;font-weight:600;font-size:22px;letter-spacing:.42em;text-transform:uppercase;color:#FBF4EC;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.fc .fh{position:absolute;left:80px;right:80px;top:160px;font-family:'Playfair Display',serif;font-size:104px;line-height:1.06;color:#FBF4EC;text-shadow:0 3px 18px rgba(0,0,0,.45)}
.fc .fh em{color:#FDB15D}
.fc .tm{position:absolute;left:84px;bottom:150px;color:#FBF4EC;text-shadow:0 2px 12px rgba(0,0,0,.5)}
.fc .tm b{font-family:'Playfair Display',serif;font-weight:400;font-size:120px;line-height:1}
.fc .tm span{font-weight:700;font-size:22px;letter-spacing:.3em;margin-left:14px}
.fc .fg{position:absolute;left:84px;bottom:76px;font-weight:600;font-size:20px;letter-spacing:.38em;text-transform:uppercase;color:#FBF4EC;opacity:.92}
.fc .fl{position:absolute;right:70px;bottom:56px;width:300px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.45))}
"""

# (foto, posisi, jam, judul, keterangan): urut jalannya sore 3 Des 2026
SL = [("senja__85-meja-bundar-bingkai-pohon.jpg", "50% 50%", "17.51", 'Satu meja, satu <em>matahari</em>', "Matahari masih di atas laut, meja bundar ini sudah menghadap ke arahnya."),
      ("senja__86-kursi-santai-jalur-cahaya.jpg", "60% 50%", "17.52", 'Kursi yang <em>tepat</em>', "Kursi santai dijajarkan ke barat. Jalur cahaya jatuh tepat di depannya."),
      ("senja__87-bar-kayu-tamu-menghadap-laut.jpg", "60% 50%", "17.53", 'Bar kayu di <em>tepi pantai</em>', "Tamu mulai duduk menghadap laut. Tidak ada yang buru-buru."),
      ("senja__90-kelapa-muda-dan-es-kopi.jpg", "100% 50%", "17.53", 'Kelapa muda, <em>es kopi</em>', "Pesan dari resto, diantar ke meja, lalu tinggal menunggu."),
      ("senja__89-meja-bundar-tepi-pantai.jpg", "45% 50%", "17.54", 'Beberapa langkah dari <em>air</em>', "Meja di bawah ketapang, ombak kecil terdengar dari kursi."),
      ("senja__88-siluet-tamu-tirai-matahari.jpg", "50% 50%", "17.55", 'Tinggal <em>sejengkal</em>', "Dari balik tirai, matahari hampir menyentuh cakrawala."),
      ("aktivitas__09-dayung-kayak-sore.jpg", "50% 50%", "17.56", 'Ada yang <em>mendayung</em>', "Kayak bisa disewa. Laut sore di Selayar tenang, pas untuk dayung pelan."),
      ("senja__93-tamu-merekam-kayak-a.jpg", "50% 50%", "18.01", 'Semua kamera <em>terangkat</em>', "Matahari tenggelam pukul 17.58. Tidak ada yang mau ketinggalan."),
      ("senja__97-siluet-menarik-kayak.jpg", "55% 50%", "18.01", 'Kayak ditarik <em>pulang</em>', "Putaran terakhir selesai, langit malah makin menyala."),
      ("senja__96-awan-jingga-a-frame-kelapa.jpg", "50% 50%", "18.02", 'Sementara di <em>taman</em>', "Awan di atas bungalow A-frame ikut berubah jingga."),
      ("senja__99-makan-senja-taman-kelapa.jpg", "50% 50%", "18.02", 'Makan di bawah <em>lampu</em>', "Lampu gantung menyala, meja di taman kelapa mulai ramai."),
      ("senja__100-bingkai-daun-afterglow.jpg", "50% 50%", "18.03", 'Afterglow <em>dimulai</em>', "Mataharinya sudah hilang, warnanya baru keluar sekarang."),
      ("senja__102-kursi-santai-afterglow.jpg", "60% 50%", "18.03", 'Belum mau <em>beranjak</em>', "Kursi santai masih menghadap laut. Lima menit lagi, katanya."),
      ("senja__104-pelampung-siluet-senja.jpg", "45% 50%", "18.10", 'Jingga makin <em>tebal</em>', "Pelampung di tepi pantai tinggal siluetnya saja."),
      ("senja__109-kayak-berjajar-langit-jingga.jpg", "50% 50%", "18.10", 'Kayak sudah <em>berjajar</em>', "Besok sore mereka turun ke air lagi."),
      ("senja__107-pandan-laut-bingkai-senja.jpg", "50% 50%", "18.12", 'Dibingkai <em>pandan laut</em>', "Pohon pandan di tepi pantai, langit di belakangnya seperti terbakar."),
      ("senja__110-langit-merah-tepi-pantai.jpg", "50% 50%", "18.12", 'Langit paling <em>merah</em>', "Empat belas menit setelah matahari hilang. Banyak yang sudah pulang duluan."),
      ("senja__114-teras-a-frame-meja-laut.jpg", "55% 50%", "18.13", 'Ditutup dari <em>teras</em>', "Pagar kayu, meja, dan laut merah di depan. Begini sore berakhir di SunaRi.")]
N = len(SL) + 2
T = [f'''<div class="t fc" id="sd-01"><img class="bgf" src="{G}senja__91-matahari-di-balik-awan__4x5.jpg" style="object-position:50% 50%" alt="">
  <div class="vt"></div><div class="vb"></div>
  <div class="fk">Awal Desember · Pantai Sunari</div>
  <div class="fh">24 menit yang<br>bikin orang<br><em>lupa pulang</em>.</div>
  <div class="tm"><b>17.58</b><span>WITA</span></div>
  <div class="fg">Geser untuk ceritanya &nbsp;→</div><img class="fl" src="{LOGO_D}" alt=""></div>''']
for k, (img, pos, jam, t, sub) in enumerate(SL, 2):
    T.append(f'''<div class="t" id="sd-{k:02d}"><div class="ph"><img src="{G}{img}" style="object-position:{pos}" alt=""><img class="lg" src="{LOGO_D}" alt=""></div>
  <div class="kick">{jam} WITA · 3 Desember</div><div class="ttl emb">{t}</div><div class="sub">{sub}</div>
  <div class="bt"><span>SunaRi · Selayar</span><span class="h">#sunarisunsetmoment</span><span>{k:02d} / {N:02d}</span></div></div>''')
TIPS = ["Awal Desember, matahari terbenam sekitar 17.58 WITA", "Datang 30 menit lebih awal, dapat golden hour-nya", "Tunggu 15 menit setelahnya, langit paling merah", "Kayak bisa disewa, ayunan raksasa gratis"]
T.append(f'''<div class="t" id="sd-{N:02d}"><div style="position:absolute;inset:36px;border:1.5px solid rgba(138,95,72,.4)"></div>
  <img src="{LOGO}" style="position:absolute;left:50%;transform:translateX(-50%);top:140px;width:330px" alt="">
  <div style="position:absolute;left:100px;right:100px;top:430px;text-align:center;color:#45301F">
    <div style="font-weight:700;font-size:21px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Senja Desember menunggu</div>
    <div class="emb" style="font-family:'Playfair Display',serif;font-size:78px;line-height:1.1;margin-top:14px">Simpan untuk <em style="color:#A0603E">liburanmu</em></div>
    <div style="font-size:29px;margin-top:18px;color:#4A3426">Tag orang yang mau kamu ajak ke sini.</div>
    <div style="margin-top:34px;border-top:1.5px solid rgba(138,95,72,.3)">{"".join(f'<div style="padding:18px 0;border-bottom:1.5px solid rgba(138,95,72,.3);font-size:27px">{x}</div>' for x in TIPS)}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:150px;text-align:center">
    <div style="font-weight:700;font-size:20px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Info &amp; reservasi</div>
    <div style="font-family:'Playfair Display',serif;font-size:58px;color:#45301F;margin-top:8px"><i style="color:#A0603E">WhatsApp</i> {WA}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:96px;text-align:center;font-weight:600;font-size:19px;letter-spacing:.38em;text-transform:uppercase;color:#7A5039">Pantai Sunari · Selayar</div>
  <div style="position:absolute;left:0;right:0;bottom:62px;text-align:center;font-weight:700;font-size:17px;letter-spacing:.2em;color:#C0592C">#sunarisunsetmoment</div></div>''')
(H / "sunset_desember.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
