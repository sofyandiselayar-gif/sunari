"""Feed 5 Des 2026: "Sudut Foto Terbaik di SunaRi" (10 slide), gaya carousel SunaRi, bahasa pariwisata santai & tenang.
Run: python3 social/build_5des_spotfoto.py && node social/render_ig.js social/spot-foto.html social/spot-foto"""
import pathlib
from ig_kit import page, full, framed, cta
H = pathlib.Path(__file__).parent
N = 10; F = "Sudut foto SunaRi"
S = [full("spot-01", "senja/128-berdua-di-bawah-payung-dan-kelapa-1756.jpg", "50% 30%", "Sudut foto terbaik di SunaRi",
          'Simpan dulu,<br><i>potret nanti.</i>', "Delapan sudut favorit untuk mengabadikan liburanmu di Pantai Sunari.", "Geser →", pw=560)]
SP = [("Ayunan raksasa", 'Melayang <i>di depan matahari.</i>', "Datang menjelang 17.30 WITA, saat matahari mulai rendah. Gaun atau kain berwarna terang akan tampak cantik berkibar.",
       "aktivitas/07-ayunan-gaun-merah-tengah.jpg", "50% 45%"),
      ("Payung dan lampu gantung", 'Duduk santai, <i>senja di latar.</i>', "Potret dari belakang kursi, biarkan matahari dan lampu gantung menjadi latarnya. Siluetnya selalu memesona.",
       "senja/134-tamu-di-bawah-payung-matahari-kanan-1749.jpg", "50% 60%"),
      ("Bibir pantai saat surut", 'Cermin <i>di air yang tenang.</i>', "Saat air surut, permukaan pantai memantulkan langit jingga seperti cermin.",
       "senja/122-siluet-tamu-dan-matahari-di-air-surut-1757.jpg", "50% 55%"),
      ("Bingkai ketapang", 'Senja <i>di balik dedaunan.</i>', "Berdiri di bawah pohon ketapang dan biarkan daunnya membingkai matahari di cakrawala.",
       "graded/senja__86-senja-dibingkai-ketapang-pasangan-1751-feed.jpg", "50% 50%"),
      ("Bungalow A-frame", 'Atap rumbia <i>dan langit biru.</i>', "Pagi hingga siang adalah waktu terbaik, saat cahaya lembut menyinari kayu dan taman tropis.",
       "vip-superior-bungalow/01-eksterior-a-frame.jpg", "50% 50%"),
      ("Taman bougenvil", 'Warna&#8209;warni <i>di setiap sudut.</i>', "Bunga bougenvil dan kamboja bermekaran di taman, cantik untuk potret pagi yang cerah.",
       "taman/16-bougenvil-ungu-dan-bungalow-a-frame.jpg", "50% 55%"),
      ("Kano di jalur cahaya", 'Mendayung <i>di atas cahaya.</i>', "Minta teman memotret dari bibir pantai saat kano berada tepat di jalur cahaya matahari.",
       "senja/105-kayak-dan-jalur-cahaya-matahari.jpg", "50% 82%"),
      ("Afterglow dan lampu taman", 'Saat langit <i>belum ingin gelap.</i>', "Tunggu sekitar 15 menit setelah matahari terbenam. Langit jingga bertemu lampu gantung yang mulai menyala.",
       "senja/53-afterglow-lampu-gantung-1807.jpg", "50% 50%")]
for n, (k, t, body, src, pos) in enumerate(SP, start=2):
    x = framed(f"spot-{n:02d}", src, pos, f"{n:02d} / {N:02d}", f"{n - 1:02d} · {k}", t, body, F)
    S.append(x.replace('<div class="ph">', '<div class="ph" style="height:820px">').replace('top:878px', 'top:940px')
              .replace('top:918px', 'top:980px').replace('top:1086px', 'top:1066px'))
S.append(cta("spot-10", "senja/104-matahari-di-cakrawala-dan-dua-pemuda.jpg", "50% 50%", "Bagikan momenmu",
             'Abadikan, lalu <i>bagikan ceritamu.</i>',
             ["Tandai @sunaribeachresortselayar di fotomu", "Gunakan tagar #sunarisunsetmoment", "Simpan untuk liburan berikutnya"],
             wa_label="Info dan reservasi WA", top=True))
(H / "spot-foto.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
