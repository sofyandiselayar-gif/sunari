"""Feed carousel 10 slide: "Surat untuk Kamu yang Sedang Lelah dengan Kota" (ide no. 7).
Gaya bingkai SunaRi: sampul foto penuh, slide surat berbingkai di atas krem, kartu ajakan di akhir. Foto grade jernih.
Run: python3 social/build_surat_untuk_kamu.py && node social/render_ig.js social/surat-untuk-kamu.html social/surat-untuk-kamu
     python3 social/export_1080.py --tanggal surat-untuk-kamu social/surat-untuk-kamu/*.png"""
import pathlib, glob, os
from ig_kit import page, full, framed, cta
H = pathlib.Path(__file__).parent
N = 10; F = "Surat dari Pantai Sunari"
def src(n): return "surat-jernih/" + os.path.basename(glob.glob(str(H.parent / f"assets/photos/surat-jernih/{n}-*.jpg"))[0])
def fr(n, kicker, title, body, photo, pos):
    """Slide berbingkai dengan margin krem tipis: foto 1000 x 890, teks rapat di bawahnya."""
    x = framed(f"surat-untuk-kamu-{n:02d}", src(photo), pos, f"{n:02d} / {N:02d}", kicker, title, body, F)
    return x.replace('top:878px', 'top:966px').replace('top:918px', 'top:1000px').replace('top:1086px', 'top:1080px')
TIPIS = """<style>
.ph{left:40px;top:40px;width:1000px;height:890px;outline-offset:8px}
.pg{right:64px;top:64px}
.kick,.ttl,.body{left:48px;right:48px}
.bt{left:48px;right:48px;bottom:30px}
</style>"""
S = [full("surat-untuk-kamu-01", src(102), "40% 50%", "Sepucuk surat dari Pantai Sunari",
          'Untuk kamu<br><i>yang rindu cakrawala.</i>', "Baca sampai akhir, ya.",
          shade="background:linear-gradient(180deg,rgba(30,18,10,.72) 0%,rgba(30,18,10,.4) 30%,rgba(30,18,10,0) 46%,rgba(30,18,10,0) 75%,rgba(30,18,10,.6) 100%)"),
     fr(2, "Hai, kamu", 'Apa kabar <i>kotamu?</i>',
        "Kami dengar jalanan makin macet, pesan masuk tanpa henti, dan langit hanya terlihat dari sela gedung.", 104, "50% 66%"),
     fr(3, "Di sini", 'Pagi datang <i>pelan.</i>',
        "Tidak ada bunyi alarm. Yang membangunkanmu hanya cahaya matahari yang jatuh di taman depan teras.", "03", "50% 50%"),
     fr(4, "Setelah sarapan", 'Jalan kaki <i>tanpa tujuan.</i>',
        "Jalan setapak di taman kami tidak menuju ke tempat penting. Justru di situ serunya.", "06", "50% 55%"),
     fr(5, "Sudut favorit", 'Bawa buku <i>yang tertunda.</i>',
        "Jembatan kayu kecil dan payung bali di sudut taman. Tempat yang pas untuk halaman yang lama tak terbaca.", 27, "50% 55%"),
     fr(6, "Kalau ingin bergerak", 'Dayung pelan <i>ke tengah laut.</i>',
        "Kayak menunggu di tepi pantai. Menjelang sore, laut berubah jadi kaca berwarna jingga.", 58, "50% 62%"),
     fr(7, "Lalu", 'Senja <i>datang.</i>',
        "Setiap sore, langit di ujung selatan Sulawesi melukis dirinya sendiri. Kamu cukup menyaksikan.", 67, "50% 72%"),
     fr(8, "Sebenarnya", 'Duduk saja <i>sudah cukup.</i>',
        "Tidak perlu daftar kegiatan. Secangkir teh, kursi kayu, dan matahari yang turun perlahan.", 111, "50% 70%"),
     fr(9, "Malamnya", 'Sunyi yang <i>hangat.</i>',
        "Lampu taman menyala redup. Yang terdengar hanya serangga malam dan ombak dari kejauhan.", "08", "50% 55%"),
     cta("surat-untuk-kamu-10", src(133), "50% 45%", "Salam hangat, dari kami", 'Pintu kami <i>selalu terbuka.</i>',
         ["Kirim surat ini ke teman yang butuh istirahat", "Balas lewat WhatsApp, kami bantu rencanakan"],
         wa_label="Info dan reservasi WA")]
(H / "surat-untuk-kamu.html").write_text(page(S).replace("</head>", TIPIS + "</head>", 1), encoding="utf-8")
print("ok", len(S))
