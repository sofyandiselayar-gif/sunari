"""Feed carousel 8 slide: "Lima Detik Pertama Setelah Pintu Dibuka" (ide minggu ini no. 1).
Sudut pandang tamu yang baru tiba di VIP Superior Bungalow. Gaya bingkai SunaRi dengan margin krem tipis,
sampul foto penuh, kartu ajakan di akhir. Foto grade tema SunaRi (grade_sunari) dari assets/photos/sunari-tone/.
Run: python3 social/build_lima_detik_pertama.py && node social/render_ig.js social/lima-detik-pertama.html social/lima-detik-pertama
     python3 social/export_1080.py --tanggal lima-detik-pertama social/lima-detik-pertama/*.png"""
import pathlib, glob, os
from ig_kit import page, full, framed, cta
H = pathlib.Path(__file__).parent
N = 8; F = "VIP Superior Bungalow · SunaRi"
def src(n):
    f = [p for p in glob.glob(str(H.parent / f"assets/photos/sunari-tone/vip-superior-bungalow__{n}-*.jpg")) if not p.endswith(("-story.jpg", "-feed.jpg"))][0]
    return "sunari-tone/" + os.path.basename(f)
def fr(n, kicker, title, body, photo, pos):
    x = framed(f"lima-detik-pertama-{n:02d}", src(photo), pos, f"{n:02d} / {N:02d}", kicker, title, body, F)
    return x.replace('top:878px', 'top:966px').replace('top:918px', 'top:1000px').replace('top:1086px', 'top:1080px')
TIPIS = """<style>
.ph{left:40px;top:40px;width:1000px;height:890px;outline-offset:8px}
.pg{right:64px;top:64px}
.kick,.ttl,.body{left:48px;right:48px}
.bt{left:48px;right:48px;bottom:30px}
</style>"""
S = [full("lima-detik-pertama-01", src(19), "50% 50%", "VIP Superior Bungalow",
          'Lima detik pertama<br><i>setelah pintu dibuka.</i>', "Begini rasanya tiba di bungalow kami.",
          shade="background:linear-gradient(180deg,rgba(30,18,10,.74) 0%,rgba(30,18,10,.42) 30%,rgba(30,18,10,0) 46%,rgba(30,18,10,0) 75%,rgba(30,18,10,.6) 100%)"),
     fr(2, "Detik pertama", 'Tiga anak tangga, <i>lalu teras.</i>',
        "Palem dan tanaman tropis menyambut lebih dulu, bahkan sebelum kunci kamar sempat kamu putar.", 13, "50% 62%"),
     fr(3, "Detik kedua", 'Dua kursi <i>sudah menunggu.</i>',
        "Meja kecil dan dua kursi kayu di teras. Nanti jadi tempat kopi pagi dan obrolan sore.", 18, "50% 58%"),
     fr(4, "Detik ketiga", 'Atap tinggi, <i>napas panjang.</i>',
        "Rangka kayu menjulang membentuk huruf A. Loteng kecil di atas, tempat tidur lebar di bawah.", 21, "50% 55%"),
     fr(5, "Detik keempat", 'Hal kecil yang <i>kami siapkan.</i>',
        "Ketel dan cangkir untuk teh pertama, kulkas mini, pendingin ruangan, dan gantungan baju dari kayu.", 22, "58% 66%"),
     fr(6, "Detik kelima", 'Langit di atas <i>kamar mandi.</i>',
        "Atap kaca, daun kelapa, dan bathtub di bawahnya. Berendam sambil melihat awan lewat.", 26, "50% 58%"),
     fr(7, "Lalu kamu menoleh", 'Laut, di ujung <i>pintu kamar.</i>',
        "Lewat teras dan taman, laut biru sudah terlihat dari dalam kamar. Sisa liburanmu dimulai dari situ.", 24, "50% 58%"),
     cta("lima-detik-pertama-08", src(23), "55% 50%", "Kapan giliranmu?", 'Pintunya <i>kami bukakan.</i>',
         ["Tanyakan tanggal kosong lewat WhatsApp", "Simpan, buka lagi saat kamu butuh libur"],
         wa_label="Info dan reservasi WA",
         shade="background:linear-gradient(180deg,rgba(30,18,10,.72),rgba(30,18,10,.25) 32%,rgba(30,18,10,0) 50%)")]
(H / "lima-detik-pertama.html").write_text(page(S).replace("</head>", TIPIS + "</head>", 1), encoding="utf-8")
print("ok", len(S))
