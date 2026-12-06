"""Feed carousel 10 slide "Dua Puluh Menit Senja" versi gaya bingkai (seperti carousel Setelah Hujan):
sampul foto penuh, slide foto berbingkai di atas krem, kartu CTA di akhir. Narasi tuan rumah ("kami"), foto senja-jernih.
Run: python3 social/build_senja_20_menit_bingkai.py && node social/render_ig.js social/senja-20-menit-bingkai.html social/senja-20-menit-bingkai
     python3 social/export_1080.py --tanggal senja-dua-puluh-menit social/senja-20-menit-bingkai/*.png"""
import pathlib, glob, os
from ig_kit import page, full, framed, cta
H = pathlib.Path(__file__).parent
N = 10; F = "Senja di Pantai Sunari"
def src(n): return "senja-jernih/" + os.path.basename(glob.glob(str(H.parent / f"assets/photos/senja-jernih/{n}-*.jpg"))[0])
def fr(n, kicker, title, body, photo, pos):
    x = framed(f"senja-20-menit-{n:02d}", src(photo), pos, f"{n:02d} / {N:02d}", kicker, title, body, F)
    return (x.replace('<div class="ph">', '<div class="ph" style="height:820px">').replace('top:878px', 'top:940px')
             .replace('top:918px', 'top:980px').replace('top:1086px', 'top:1066px'))
S = [full("senja-20-menit-01", src(147), "50% 62%", "Pantai Sunari · Selayar",
          'Dua puluh menit<br><i>yang selalu kami tunggu.</i>', "Cerita sore dari kami.",
          shade="background:linear-gradient(180deg,rgba(30,18,10,.72) 0%,rgba(30,18,10,.4) 30%,rgba(30,18,10,0) 46%,rgba(30,18,10,0) 75%,rgba(30,18,10,.6) 100%)"),
     fr(2, "Pukul 17.50", 'Meja pertama <i>terisi.</i>',
        "Sejak siang kami menata kursi menghadap barat. Kini tamu pertama datang, awan besar ikut menemani.", 150, "50% 72%"),
     fr(3, "Pukul 17.51", 'Satu payung <i>masih kosong.</i>',
        "Selalu ada satu payung yang kami biarkan kosong, untuk tamu yang datang paling akhir.", 154, "50% 54%"),
     fr(4, "Pukul 17.51", 'Tawa <i>dari meja sebelah.</i>',
        "Sekelompok sahabat memesan minuman hangat. Ceritanya panjang, dan kami senang mendengarnya.", 156, "50% 72%"),
     fr(5, "Pukul 17.54", 'Hangat <i>di ujung meja.</i>',
        "Pesanan kami antar. Dua tamu di ujung meja enggan berpaling dari laut, sampai matahari turun.", 155, "50% 84%"),
     fr(6, "Pukul 17.54", 'Menyentuh <i>cakrawala.</i>',
        "Momen favorit kami. Garis jingga memanjang di air, dan seluruh pantai mendadak hening.", 153, "50% 66%"),
     fr(7, "Pukul 17.55", 'Semua <i>menoleh.</i>',
        "Ponsel terangkat, obrolan berhenti. Kami pun ikut berdiri di belakang para tamu, menonton.", 145, "50% 84%"),
     fr(8, "Pukul 17.56", 'Jalan pelan <i>di tepi air.</i>',
        "Sepasang tamu turun ke pasir basah. Air surut memantulkan langkah mereka dalam warna jingga.", 146, "50% 78%"),
     fr(9, "Pukul 18.07", 'Langit belum <i>selesai.</i>',
        "Matahari sudah pergi, tapi belum ada yang pulang. Lampu gantung pun kami nyalakan satu per satu.", 148, "50% 70%"),
     cta("senja-20-menit-10", src(159), "50% 40%", "Untuk sore berikutnya", 'Satu meja <i>kami siapkan.</i>',
         ["Tanyakan meja menghadap senja lewat WhatsApp", "Tandai teman yang selalu bilang ingin ke pantai"],
         wa_label="Info dan reservasi WA")]
(H / "senja-20-menit-bingkai.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
