"""Feed carousel 10 slide: "Dua Puluh Menit Senja di Pantai Sunari" (foto senja terbaru 145-159, grade jernih).
Cerita berurutan sesuai jam foto (17.46 -> 18.07). Semua slide foto penuh, blok teks di langit (atas), seimbang.
Run: python3 social/build_senja_dua_puluh_menit.py && node social/render_ig.js social/senja-dua-puluh-menit.html social/senja-dua-puluh-menit
     python3 social/export_1080.py --tanggal senja-dua-puluh-menit social/senja-dua-puluh-menit/*.png"""
import pathlib, glob, os
from ig_kit import page, img, cta, LOGO_D
H = pathlib.Path(__file__).parent
N = 10; F = "Senja di Pantai Sunari"; D = "senja-jernih/"
def src(n): return D + os.path.basename(glob.glob(str(H.parent / f"assets/photos/senja-jernih/{n}-*.jpg"))[0])
X = """<style>
.nk{position:absolute;left:72px;top:206px;font-weight:600;font-size:24px;letter-spacing:.3em;text-transform:uppercase;color:#FDB15D;z-index:2}
.nh{position:absolute;left:72px;right:72px;top:250px;font-family:'Playfair Display',serif;font-size:76px;line-height:1.06;color:#FBF4EC;text-shadow:0 2px 18px rgba(30,18,10,.55);z-index:2}
.nh i{color:#FDB15D}
.nb{position:absolute;left:72px;right:150px;top:352px;font-size:30px;line-height:1.45;font-weight:500;color:#FBF4EC;text-shadow:0 1px 12px rgba(30,18,10,.7);z-index:2}
.nf{position:absolute;left:72px;right:72px;bottom:44px;display:flex;justify-content:space-between;align-items:center;padding-top:16px;border-top:1px solid rgba(251,244,236,.45);font-weight:600;font-size:20px;letter-spacing:.2em;text-transform:uppercase;color:#FBF4EC;z-index:2}
.np{position:absolute;right:72px;top:80px;font-weight:600;font-size:19px;letter-spacing:.2em;color:#FBF4EC;background:rgba(30,18,10,.45);padding:9px 16px;z-index:3}
</style>"""
SH = "background:linear-gradient(180deg,rgba(30,18,10,.7) 0%,rgba(30,18,10,.45) 30%,rgba(30,18,10,0) 46%,rgba(30,18,10,0) 82%,rgba(30,18,10,.55) 100%)"
def sl(n, photo, pos, kicker, title, body, sh=SH, bw=None):
    return f'''<div class="t" id="senja-20-menit-{n:02d}">{img(src(photo), pos, "bg")}<div class="sh" style="{sh}"></div>
  <img class="lg" src="{LOGO_D}" alt="" style="width:200px"><div class="np">{n:02d} / {N:02d}</div>
  <div class="nk">{kicker}</div><div class="nh">{title}</div><div class="nb" style="{f'right:{bw}px' if bw else ''}">{body}</div>
  <div class="nf"><span><span class="dot"></span>{F}</span><span>Geser →</span></div></div>'''
S = [f'''<div class="t" id="senja-20-menit-01">{img(src(147), "50% 62%", "bg")}<div class="sh" style="{SH}"></div>
  <img class="lg" src="{LOGO_D}" alt="" style="width:200px">
  <div class="nk">Pantai Sunari · Selayar</div><div class="nh" style="font-size:88px">Dua puluh menit<br><i>yang selalu kami tunggu.</i></div>
  <div class="nf"><span><span class="dot"></span>Cerita sore dari kami di Pantai Sunari</span><span>Geser →</span></div></div>''',
     sl(2, 150, "50% 62%", "Pukul 17.50", 'Meja pertama <i>terisi.</i>',
        "Sejak siang kami menata kursi menghadap barat. Kini tamu pertama datang, awan besar ikut menemani."),
     sl(3, 154, "50% 62%", "Pukul 17.51", 'Satu payung <i>masih kosong.</i>',
        "Selalu ada satu payung yang kami biarkan kosong, untuk tamu yang datang paling akhir."),
     sl(4, 156, "50% 64%", "Pukul 17.51", 'Tawa <i>dari meja sebelah.</i>',
        "Sekelompok sahabat memesan minuman hangat. Ceritanya panjang, dan kami senang mendengarnya."),
     sl(5, 155, "50% 76%", "Pukul 17.54", 'Hangat <i>di ujung meja.</i>',
        "Pesanan kami antar. Dua tamu di ujung meja enggan berpaling dari laut.", bw=300),
     sl(6, 153, "50% 58%", "Pukul 17.54", 'Menyentuh <i>cakrawala.</i>',
        "Momen favorit kami. Garis jingga memanjang di air, dan seluruh pantai mendadak hening."),
     sl(7, 145, "50% 82%", "Pukul 17.55", 'Semua <i>menoleh.</i>',
        "Ponsel terangkat, obrolan berhenti. Kami pun ikut berdiri di belakang mereka, menonton."),
     sl(8, 146, "50% 72%", "Pukul 17.56", 'Jalan pelan <i>di tepi air.</i>',
        "Sepasang tamu turun ke pasir basah. Air surut memantulkan langkah mereka dalam warna jingga."),
     sl(9, 148, "50% 62%", "Pukul 18.07", 'Langit belum <i>selesai.</i>',
        "Matahari sudah pergi, belum ada yang pulang. Lampu gantung pun kami nyalakan.", bw=330)]
S.append(cta("senja-20-menit-10", src(159), "50% 40%", "Untuk sore berikutnya",
             'Satu meja <i>kami siapkan.</i>',
             ["Tanyakan meja menghadap senja lewat WhatsApp", "Tandai teman yang selalu bilang ingin ke pantai"],
             wa_label="Info dan reservasi WA"))
(H / "senja-dua-puluh-menit.html").write_text(page(S).replace("</head>", X + "</head>", 1), encoding="utf-8")
print("ok", len(S))
