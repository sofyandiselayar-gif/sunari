"""Konten "Hujan Siang, Senja Lebih Berwarna": feed carousel 7 slide (1080x1350) + story 3 frame (1080x1920).
Cerita: hujan siang menyapu debu -> langit sore lebih jernih -> awan pecah -> afterglow -> nikmati dari tepi pantai.
Foto: assets/photos/sunari-tone/ (lihat siapkan_foto_hujan_senja.py). Gaya bingkai TIPIS seperti feed sebelumnya.
Run: python3 social/build_hujan_senja.py && node social/render_ig.js social/hujan-senja.html social/hujan-senja/render
     python3 social/export_1080.py --tanggal hujan-senja social/hujan-senja/render/*.png"""
import pathlib
from ig_kit import page, full, framed, cta
H = pathlib.Path(__file__).parent
N = 7; F = "Pantai SunaRi · Selayar"; ID = "hujan-senja"
FT = {75: "senja__75-afterglow-dua-sahabat.jpg", 3: "hujan__03-ketapang-menaungi-laut-tenang.jpg",
      60: "senja__60-berdua-bawah-payung-kelapa-1753.jpg", 37: "senja__37-afterglow-kayak-pelampung-1814.jpg",
      148: "senja__148-afterglow-jingga-lampu-dan-kelapa-1807.jpg", 151: "senja__151-matahari-di-cakrawala-dan-awan-kecil-1754.jpg",
      150: "senja__150-tamu-di-meja-payung-dan-awan-besar-1750.jpg", 159: "senja__159-meja-gazebo-menghadap-senja.jpg",
      154: "senja__154-payung-dan-kursi-kosong-menghadap-matahari-1751.jpg", 156: "senja__156-empat-tamu-bawah-payung-matahari-setengah-1751.jpg"}
def src(n): return "sunari-tone/" + FT[n]
def fr(n, kicker, title, body, photo, pos):
    x = framed(f"{ID}-{n:02d}", src(photo), pos, f"{n:02d} / {N:02d}", kicker, title, body, F)
    return x.replace('top:878px', 'top:966px').replace('top:918px', 'top:1000px').replace('top:1086px', 'top:1080px')
TIPIS = """<style>
.ph{left:40px;top:40px;width:1000px;height:890px;outline-offset:8px}
.pg{right:64px;top:64px}
.kick,.ttl,.body{left:48px;right:48px}
.bt{left:48px;right:48px;bottom:30px}
</style>"""
GELAP_ATAS = "background:linear-gradient(180deg,rgba(30,18,10,.7) 0%,rgba(30,18,10,.35) 28%,rgba(30,18,10,0) 45%)"
S = [full(f"{ID}-01", src(148), "50% 40%", "Catatan senja SunaRi",
          'Hujan siang ini?<br><i>Tunggu senjanya.</i>', "", top=(230, 274), shade=GELAP_ATAS),
     fr(2, "Siang · hujan turun", 'Hujan menyapu <i>debu di udara.</i>',
        "Butiran hujan membawa turun debu dan polusi. Udara sore jadi lebih bersih.", 3, "50% 50%"),
     fr(3, "Sore · langit membersih", 'Langit jadi <i>lebih jernih.</i>',
        "Cahaya matahari menembus celah awan tanpa banyak penghalang di udara.", 151, "50% 62%"),
     fr(4, "Menjelang senja · awan pecah", 'Celah awan, <i>panggung cahaya.</i>',
        "Saat awan mulai pecah dan matahari turun, warnanya biasanya makin menyala.", 150, "50% 40%"),
     fr(5, "Setelah matahari tenggelam", 'Inilah <i>afterglow.</i>',
        "Sisa kelembapan membiaskan cahaya jadi jingga, ungu, dan merah muda. Biasanya muncul beberapa menit setelah matahari hilang.", 159, "50% 55%"),
     fr(6, "Cara menikmatinya", 'Dari tepi pantai, <i>sambil bersantai.</i>',
        "Pesan minuman hangat, duduk di bawah payung, dan biarkan langit berganti warna.", 154, "50% 45%"),
     cta(f"{ID}-07", src(156), "50% 40%", "Simpan untuk liburanmu", 'Hujan reda, <i>senja menunggu.</i>',
         ["Hujan siang sering jadi tanda senja yang indah", "Tanyakan tanggal kosong lewat WhatsApp"],
         wa_label="Info dan reservasi WA",
         shade="background:linear-gradient(180deg,rgba(30,18,10,.78),rgba(30,18,10,.3) 30%,rgba(30,18,10,0) 45%)")]
# Story 9:16: teks di antara area aman (atas 250, bawah 350)
ST = [full(f"{ID}-story-01", src(75), "50% 50%", "Catatan senja SunaRi",
           'Hujan siang ini?<br><i>Tunggu senjanya.</i>', "", right="", story=True, top=(440, 484), shade=GELAP_ATAS),
      full(f"{ID}-story-02", src(37), "85% 50%", "Afterglow",
           'Sudah tenggelam?<br><i>Tetap duduk dulu.</i>',
           "", right="", story=True, top=(440, 484), shade=GELAP_ATAS),
      cta(f"{ID}-story-03", src(60), "50% 50%", "Senja di Pantai SunaRi", 'Hujan reda, <i>senja menunggu.</i>',
          ["Warna terbaik biasanya muncul setelah matahari hilang", "Tanyakan tanggal kosong lewat WhatsApp"],
          wa_label="Info dan reservasi WA", story=True, top=True)]
(H / f"{ID}.html").write_text(page(S + ST).replace("</head>", TIPIS + "</head>", 1), encoding="utf-8")
print("ok", len(S), len(ST))
