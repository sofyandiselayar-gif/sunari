"""Konten "Hujan Siang, Senja Lebih Berwarna" versi 2 (foto unggahan 14 Des 2026): feed carousel 10 slide (1080x1350) + story 5 frame (1080x1920).
Cerita: hujan siang menyapu debu -> langit sore lebih jernih -> awan pecah -> afterglow -> nikmati dari tepi pantai.
Foto: assets/photos/sunari-tone/ (lihat siapkan_foto_hujan_senja_v2.py). Gaya bingkai TIPIS seperti feed sebelumnya.
Run: python3 social/build_hujan_senja_v2.py && node social/render_ig.js social/hujan-senja-v2.html social/hujan-senja-v2/render
     python3 social/export_1080.py --tanggal hujan-senja-v2 social/hujan-senja-v2/render/*.png"""
import pathlib
from ig_kit import page, full, framed, cta
H = pathlib.Path(__file__).parent
N = 10; F = "Pantai SunaRi · Selayar"; ID = "hujan-senja-v2"
FT = {75: "senja__75-afterglow-dua-sahabat.jpg", 3: "hujan__03-ketapang-menaungi-laut-tenang.jpg",
      100: "senja__100-dua-kursi-dan-sinar-matahari.jpg", 60: "senja__60-berdua-bawah-payung-kelapa-1753.jpg",
      37: "senja__37-afterglow-kayak-pelampung-1814.jpg", 14: "pantai__14-awan-merah-muda-dan-perahu-nelayan.jpg",
      59: "senja__59-makan-senja-payung-1810.jpg", 160: "senja__160-afterglow-merah-muda-dan-pohon-kelapa.jpg",
      163: "senja__163-tamu-bersantai-menatap-matahari-terbenam.jpg", 164: "senja__164-kapal-di-cakrawala-awan-pecah.jpg",
      165: "senja__165-lampu-taman-setelah-senja.jpg", 166: "senja__166-dua-kayak-saat-afterglow.jpg",
      171: "senja__171-kayak-di-bawah-ketapang-vertikal-b.jpg", 173: "senja__173-awan-hujan-jingga-sisa-sore.jpg",
      184: "senja__184-matahari-menyentuh-cakrawala.jpg", 186: "senja__186-awan-jingga-di-atas-bungalow.jpg",
      188: "senja__188-afterglow-dari-teras-bungalow.jpg"}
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
S = [full(f"{ID}-01", src(75), "50% 50%", "Catatan senja SunaRi",
          'Hujan siang ini?<br><i>Tunggu senjanya.</i>', "", top=(230, 274), shade=GELAP_ATAS),
     fr(2, "Siang · hujan turun", 'Hujan menyapu <i>debu di udara.</i>',
        "Butiran hujan membawa turun debu dan polusi. Udara sore jadi lebih bersih.", 3, "50% 50%"),
     fr(3, "Sore · langit membersih", 'Langit jadi <i>lebih jernih.</i>',
        "Cahaya matahari menembus celah awan tanpa banyak penghalang di udara.", 100, "50% 78%"),
     fr(4, "Menjelang senja · awan pecah", 'Celah awan, <i>panggung cahaya.</i>',
        "Saat awan mulai pecah dan matahari turun, warnanya biasanya makin menyala.", 164, "50% 52%"),
     fr(5, "Matahari menyentuh laut", 'Jangan beranjak <i>dulu.</i>',
        "Pesan minuman dingin dan pilih kursi menghadap laut. Babak terbaiknya justru baru dimulai.", 163, "50% 40%"),
     fr(6, "Setelah matahari tenggelam", 'Inilah <i>afterglow.</i>',
        "Sisa kelembapan dan awan bekas hujan membiaskan cahaya, langit pun menyala jingga dan merah muda.", 173, "50% 50%"),
     fr(7, "Beberapa menit kemudian", 'Jingga, ungu, <i>merah muda.</i>',
        "Langit terus berganti warna, dan laut yang tenang ikut memantulkannya.", 166, "50% 50%"),
     fr(8, "Cara menikmatinya", 'Dari teras, <i>sambil bersantai.</i>',
        "Duduk di teras kayu menghadap laut, lalu biarkan langit berganti warna di depan mata.", 188, "62% 50%"),
     fr(9, "Saat warna memudar", 'Lampu taman <i>mulai menyala.</i>',
        "Angin laut makin sejuk, dan malam di tepi pantai dimulai dengan tenang.", 165, "50% 38%"),
     cta(f"{ID}-10", src(14), "50% 30%", "Simpan untuk liburanmu", 'Hujan reda, <i>senja menunggu.</i>',
         ["Hujan siang sering jadi tanda senja yang indah", "Tanyakan tanggal kosong lewat WhatsApp"],
         wa_label="Info dan reservasi WA",
         shade="background:linear-gradient(180deg,rgba(30,18,10,.78),rgba(30,18,10,.3) 30%,rgba(30,18,10,0) 45%)")]
# Story 9:16: teks di antara area aman (atas 250, bawah 350)
ST = [full(f"{ID}-story-01", src(75), "50% 50%", "Catatan senja SunaRi",
           'Hujan siang ini?<br><i>Tunggu senjanya.</i>', "", right="", story=True, top=(440, 484), shade=GELAP_ATAS),
      full(f"{ID}-story-02", src(186), "50% 50%", "Setelah hujan reda",
           'Awan sisa hujan?<br><i>Tunggu warnanya.</i>', "", right="", story=True, top=(290, 334), shade=GELAP_ATAS),
      full(f"{ID}-story-03", src(37), "85% 50%", "Afterglow",
           'Sudah tenggelam?<br><i>Tetap duduk dulu.</i>',
           "", right="", story=True, top=(440, 484), shade=GELAP_ATAS),
      full(f"{ID}-story-04", src(184), "50% 50%", "Pantai SunaRi",
           'Detik matahari<br><i>menyentuh laut.</i>', "", right="", story=True, top=(440, 484), shade=GELAP_ATAS),
      cta(f"{ID}-story-05", src(60), "50% 50%", "Senja di Pantai SunaRi", 'Hujan reda, <i>senja menunggu.</i>',
          ["Warna terbaik biasanya muncul setelah matahari hilang", "Tanyakan tanggal kosong lewat WhatsApp"],
          wa_label="Info dan reservasi WA", story=True, top=True)]
(H / f"{ID}.html").write_text(page(S + ST).replace("</head>", TIPIS + "</head>", 1), encoding="utf-8")
print("ok", len(S), len(ST))
