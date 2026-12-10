"""Konten "Hujan Siang, Senja Lebih Berwarna": feed carousel 7 slide (1080x1350) + story 3 frame (1080x1920).
Cerita: hujan siang menyapu debu -> langit sore lebih jernih -> awan pecah -> afterglow -> nikmati dari tepi pantai.
Foto: assets/photos/sunari-tone/ (lihat siapkan_foto_hujan_senja.py). Gaya bingkai TIPIS seperti feed sebelumnya.
Run: python3 social/build_hujan_senja.py && node social/render_ig.js social/hujan-senja.html social/hujan-senja/render
     python3 social/export_1080.py --tanggal hujan-senja social/hujan-senja/render/*.png"""
import pathlib
from ig_kit import page, full, framed, cta
H = pathlib.Path(__file__).parent
N = 7; F = "Pantai SunaRi · Selayar"; ID = "hujan-senja"
FT = {128: "senja__128-berdua-di-bawah-payung-dan-kelapa-1756.jpg", 103: "senja__103-dua-orang-di-air-surut-berpantulan.jpg",
      146: "senja__146-pasangan-berjalan-di-tepi-pantai-1756.jpg", 145: "senja__145-rombongan-di-meja-bawah-payung-1755.jpg",
      11: "hujan__11-meja-kursi-kayu-menghadap-pulau.jpg", 123: "senja__123-dua-orang-dan-kayak-di-air-surut-1754.jpg",
      134: "senja__134-tamu-di-bawah-payung-matahari-kanan-1749.jpg", 120: "senja__120-kayak-di-laut-merah-muda-1822.jpg",
      155: "senja__155-dua-tamu-di-meja-lampu-gantung-matahari-kanan-1754.jpg", 133: "senja__133-deretan-kelapa-ayunan-dan-matahari-b-1748.jpg"}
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
S = [full(f"{ID}-01", src(145), "50% 50%", "Catatan senja SunaRi",
          'Hujan di siang hari?<br><i>Senjanya bisa lebih indah.</i>', "", top=(230, 274), shade=GELAP_ATAS),
     fr(2, "Siang · hujan turun", 'Jangan <i>batal dulu.</i>',
        "Hujan membersihkan udara dari debu. Sorenya, langit sering tampil lebih bersih dan jernih.", 11, "50% 55%"),
     fr(3, "Sore · langit membersih", 'Langit jadi <i>lebih jernih.</i>',
        "Udara yang bersih membuat cahaya matahari sore lebih mudah menembus. Warnanya terasa lebih hidup.", 123, "50% 45%"),
     fr(4, "Menjelang senja · awan pecah", 'Awan pecah, <i>warna menyala.</i>',
        "Celah di antara awan sering jadi panggung terbaik matahari. Jingga, merah, dan emas tampil bergantian.", 134, "50% 55%"),
     fr(5, "Setelah matahari tenggelam", 'Lalu datang <i>afterglow.</i>',
        "Beberapa menit setelah matahari hilang, langit bisa berubah merah muda dan ungu. Jangan pulang dulu.", 120, "50% 60%"),
     fr(6, "Cara menikmatinya", 'Nikmati dari <i>tepi pantai.</i>',
        "Duduk santai, pesan minuman hangat, dan lihat langit berganti warna bersama orang tersayang.", 155, "50% 60%"),
     cta(f"{ID}-07", src(133), "50% 55%", "Rencanakan senjamu", 'Hujan reda, <i>senja menunggu.</i>',
         ["Senja sehabis hujan sering jadi yang paling berkesan", "Tanyakan tanggal kosong lewat WhatsApp"],
         wa_label="Info dan reservasi WA",
         shade="background:linear-gradient(180deg,rgba(30,18,10,.78),rgba(30,18,10,.3) 30%,rgba(30,18,10,0) 45%)")]
# Story 9:16: teks di antara area aman (atas 250, bawah 350)
ST = [full(f"{ID}-story-01", src(128), "50% 50%", "Catatan senja SunaRi",
           'Hujan siang ini?<br><i>Senjamu menunggu.</i>', "", right="", story=True, top=(440, 484), shade=GELAP_ATAS),
      full(f"{ID}-story-02", src(103), "50% 50%", "Afterglow",
           'Matahari sudah hilang?<br><i>Belum selesai, tunggu.</i>',
           "", right="", story=True, top=(440, 484), shade=GELAP_ATAS),
      cta(f"{ID}-story-03", src(146), "50% 50%", "Senja di Pantai SunaRi", 'Datang, dan <i>lihat sendiri.</i>',
          ["Hujan siang sering mengantar senja yang lebih berwarna", "Tanyakan tanggal kosong lewat WhatsApp"],
          wa_label="Info dan reservasi WA", story=True, top=True)]
(H / f"{ID}.html").write_text(page(S + ST).replace("</head>", TIPIS + "</head>", 1), encoding="utf-8")
print("ok", len(S), len(ST))
