"""Feed 5 Des 2026: "Sudut Foto Terbaik di SunaRi" (10 slide), gaya carousel SunaRi, bahasa pariwisata santai & tenang.
Run: python3 social/build_5des_spotfoto.py && node social/render_ig.js social/spot-foto.html social/spot-foto"""
import pathlib
from ig_kit import page, full, framed, cta
H = pathlib.Path(__file__).parent
N = 10; F = "Sudut foto SunaRi"
S = [full("spot-01", "senja/110-deretan-kelapa-dan-matahari-terbenam-1752.jpg", "50% 35%", "Sudut foto terbaik di SunaRi",
          'Simpan dulu,<br><i>potret nanti.</i>', "Delapan sudut favorit untuk mengabadikan liburanmu di Pantai Sunari.", "Geser →", pw=560)]
SP = [("Pergola bambu", 'Senja <i>dalam bingkai pergola.</i>', "Duduk di meja panjang di bawah pergola, ayunan dan matahari terbenam menjadi latarnya. Paling cantik menjelang 17.30 WITA.",
       "senja/107-meja-kayu-dan-ayunan-menghadap-senja.jpg", "62% 50%"),
      ("Payung dan lampu gantung", 'Duduk santai, <i>senja di latar.</i>', "Potret dari belakang kursi, biarkan matahari dan lampu gantung menjadi latarnya. Siluetnya selalu memesona.",
       "senja/156-empat-tamu-bawah-payung-matahari-setengah-1751.jpg", "50% 62%"),
      ("Bibir pantai saat surut", 'Cermin <i>di air yang tenang.</i>', "Saat air surut, permukaan pantai memantulkan langit jingga seperti cermin.",
       "senja/103-dua-orang-di-air-surut-berpantulan.jpg", "50% 55%"),
      ("Bingkai ketapang", 'Senja <i>di balik dedaunan.</i>', "Berdiri di bawah pohon ketapang dan biarkan daunnya membingkai matahari di cakrawala.",
       "senja/158-tamu-duduk-di-bawah-payung-bali-dan-ketapang-1746.jpg", "50% 30%"),
      ("Bungalow A-frame", 'Atap rumbia <i>dan langit biru.</i>', "Pagi hingga siang adalah waktu terbaik, saat cahaya lembut menyinari kayu dan taman tropis.",
       "taman/02-bungalow-bougainvillea.jpg", "50% 45%"),
      ("Taman bougenvil", 'Warna&#8209;warni <i>di setiap sudut.</i>', "Bunga bougenvil dan kamboja bermekaran di taman, cantik untuk potret pagi yang cerah.",
       "taman/20-deretan-bougenvil-dan-payung-bali-merah.jpg", "50% 55%"),
      ("Kano di jalur cahaya", 'Mendayung <i>di atas cahaya.</i>', "Minta teman memotret dari bibir pantai saat kano berada tepat di jalur cahaya matahari.",
       "senja/63-kayak-single-jalur-cahaya-1748.jpg", "50% 60%"),
      ("Afterglow dan lampu taman", 'Saat langit <i>belum ingin gelap.</i>', "Tunggu sekitar 15 menit setelah matahari terbenam. Langit jingga bertemu lampu gantung yang mulai menyala.",
       "senja/101-payung-dan-lampu-gantung-afterglow.jpg", "50% 50%")]
for n, (k, t, body, src, pos) in enumerate(SP, start=2):
    x = framed(f"spot-{n:02d}", src, pos, f"{n:02d} / {N:02d}", f"{n - 1:02d} · {k}", t, body, F)
    S.append(x.replace('<div class="ph">', '<div class="ph" style="height:820px">').replace('top:878px', 'top:940px')
              .replace('top:918px', 'top:980px').replace('top:1086px', 'top:1066px'))
S.append(cta("spot-10", "senja/147-matahari-merah-menyentuh-laut-dan-perahu-1757.jpg", "50% 60%", "Bagikan momenmu",
             'Abadikan, lalu <i>bagikan ceritamu.</i>',
             ["Tandai @sunaribeachresortselayar di fotomu", "Gunakan tagar #sunarisunsetmoment", "Simpan untuk liburan berikutnya"],
             wa_label="Info dan reservasi WA", top=True))
(H / "spot-foto.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
