"""Feed carousel 4 slide: "Mandi di Bawah Langit" (ide minggu ini no. 2).
Kamar mandi semi-outdoor VIP Superior Bungalow. Gaya sama dengan "Lima Detik Pertama": sampul foto penuh,
bingkai SunaRi margin krem tipis, kartu ajakan di akhir. Foto grade SunaRi (assets/photos/sunari-tone/*-feed.jpg).
Run: python3 social/build_mandi_di_bawah_langit.py && node social/render_ig.js social/mandi-di-bawah-langit.html social/mandi-di-bawah-langit
     python3 social/export_1080.py --tanggal mandi-di-bawah-langit social/mandi-di-bawah-langit/*.png"""
import pathlib, glob, os
from ig_kit import page, full, framed, cta
H = pathlib.Path(__file__).parent
N = 4; F = "VIP Superior Bungalow · SunaRi"; ID = "mandi-di-bawah-langit"
def src(n): return "sunari-tone/" + os.path.basename(glob.glob(str(H.parent / f"assets/photos/sunari-tone/vip-superior-bungalow__{n}-*-feed.jpg"))[0])
def fr(n, kicker, title, body, photo, pos):
    x = framed(f"{ID}-{n:02d}", src(photo), pos, f"{n:02d} / {N:02d}", kicker, title, body, F)
    return x.replace('top:878px', 'top:966px').replace('top:918px', 'top:1000px').replace('top:1086px', 'top:1080px')
TIPIS = """<style>
.ph{left:40px;top:40px;width:1000px;height:890px;outline-offset:8px}
.pg{right:64px;top:64px}
.kick,.ttl,.body{left:48px;right:48px}
.bt{left:48px;right:48px;bottom:30px}
</style>"""
S = [full(f"{ID}-01", src(26), "50% 50%", "Kamar mandi VIP Superior Bungalow",
          'Mandi<br><i>di bawah langit.</i>', "Pernah berendam sambil melihat daun kelapa bergoyang?",
          shade="background:linear-gradient(180deg,rgba(30,18,10,.82) 0%,rgba(30,18,10,.6) 30%,rgba(30,18,10,0) 50%,rgba(30,18,10,0) 75%,rgba(30,18,10,.6) 100%)"),
     fr(2, "Pagi hari", 'Cuci muka, <i>lalu mendongak.</i>',
        "Wastafel keramik di atas meja kayu jati. Di cermin, atap kaca dan langit ikut terpantul.", 28, "50% 55%"),
     fr(3, "Satu langkah dari kamar", 'Taman terlihat <i>dari wastafel.</i>',
        "Pintu kayu menghubungkan kamar mandi dan kamar. Di ujungnya, taman hijau dan pohon kelapa.", 27, "50% 55%"),
     cta(f"{ID}-04", src("26c"), "50% 50%", "Kirim ke orang yang tepat", 'Langitnya <i>sudah kami siapkan.</i>',
         ["Kirim ke orang yang ingin kamu ajak ke sini", "Tanyakan tanggal kosong lewat WhatsApp"],
         wa_label="Info dan reservasi WA",
         shade="background:linear-gradient(180deg,rgba(30,18,10,.72),rgba(30,18,10,.25) 32%,rgba(30,18,10,0) 50%)")]
(H / f"{ID}.html").write_text(page(S).replace("</head>", TIPIS + "</head>", 1), encoding="utf-8")
print("ok", len(S))
