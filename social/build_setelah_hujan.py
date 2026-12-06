"""Feed carousel 10 slide: "Setelah Hujan di SunaRi" (foto baru 6 Des 2026, assets/photos/hujan/).
Gaya carousel SunaRi: sampul foto penuh, slide berbingkai, CTA di akhir. Bahasa pariwisata, tenang.
Run: python3 social/build_setelah_hujan.py && node social/render_ig.js social/setelah-hujan.html social/setelah-hujan
     python3 social/export_1080.py --tanggal setelah-hujan social/setelah-hujan/*.png"""
import pathlib
from ig_kit import page, full, framed, cta
H = pathlib.Path(__file__).parent
N = 10; F = "Setelah Hujan di SunaRi"; D = "hujan/"
def fr(n, kicker, title, body, src, pos):
    x = framed(f"setelah-hujan-{n:02d}", D + src, pos, f"{n:02d} / {N:02d}", kicker, title, body, F)
    return (x.replace('<div class="ph">', '<div class="ph" style="height:820px">').replace('top:878px', 'top:940px')
             .replace('top:918px', 'top:980px').replace('top:1086px', 'top:1066px'))
S = [full("setelah-hujan-01", D + "07-bougenvil-dan-kamboja-di-antara-kelapa.jpg", "45% 50%", "Sebuah pagi di Pantai Sunari",
          'Semalam hujan,<br><i>pagi ini tenang.</i>', "Ikuti pagi yang tenang ini.", pw=560,
          shade="background:linear-gradient(180deg,rgba(30,18,10,.72) 0%,rgba(30,18,10,.4) 30%,rgba(30,18,10,0) 46%,rgba(30,18,10,0) 70%,rgba(30,18,10,.6) 100%)")]
# urutan cerita: bangun di kamar -> teras -> taman -> bungalow -> pantai -> langit terbuka
A = [("Bangun tanpa alarm", 'Buka pintu, <i>laut sudah di sana.</i>',
      "Semalam hujan turun pelan di atap. Di ujung selatan Pulau Sulawesi ini, kamu bangun tanpa alarm, membuka pintu, dan laut menyambut dengan tenang.",
      "09-pintu-kamar-menuju-teras-laut.jpg", "57% 50%"),
     ("Langkah pertama", 'Kamboja <i>masih berembun.</i>',
      "Di depan teras, kamboja masih menyimpan sisa hujan di kelopaknya. Kamu berhenti sebentar. Tidak ada yang perlu buru&#8209;buru.",
      "01-kamboja-merah-muda-berembun.jpg", "30% 55%"),
     ("Menyusuri taman", 'Daun basah, <i>udara segar.</i>',
      "Jalan pelan melewati taman. Hijaunya lebih terang, udaranya lebih bersih. Di ujung sana, bungalow sudah menunggu.",
      "02-daun-basah-dan-pendopo-bertirai.jpg", "50% 60%"),
     ("Sebelum sarapan", 'Mendongak <i>sejenak.</i>',
      "Bunga putih bermekaran di atas kepala, masih bertitik air. Hal kecil seperti ini yang sering terlewat di kota.",
      "04-bunga-putih-berembun.jpg", "55% 45%"),
     ("Di bungalow", 'Duduk, <i>lalu diam.</i>',
      "Secangkir kopi hangat, tiang kayu, dan ketapang yang bergoyang pelan di depan laut. Rasanya ingin berlama&#8209;lama di sini.",
      "05-pendopo-menghadap-ketapang-dan-laut.jpg", "50% 50%"),
     ("Turun ke pantai", 'Laut pun <i>ikut beristirahat.</i>',
      "Laut datar dan keperakan. Jauh dari hiruk pikuk kota, yang terdengar hanya ombak kecil dan napasmu sendiri.",
      "03-ketapang-menaungi-laut-tenang.jpg", "50% 50%"),
     ("Di tepi air", 'Sebening <i>ini.</i>',
      "Kerikil terlihat jelas dari permukaan. Ombak kecil datang dan pergi, membasuh kaki dengan pelan.",
      "10-air-jernih-dan-kerikil-tepi-pantai.jpg", "50% 70%"),
     ("Langit mulai terbuka", 'Awan bergeser, <i>pulau terlihat.</i>',
      "Dari meja kayu di tepi pantai, pulau di seberang makin jelas. Resort kecil ini memang dibuat untuk pagi seperti ini.",
      "08-meja-piknik-di-bawah-pandan-menghadap-pulau.jpg", "60% 60%")]
for n, a in enumerate(A, start=2):
    S.append(fr(n, *a))
S.append(cta("setelah-hujan-10", D + "12-meja-pendopo-menghadap-laut-dan-pulau.jpg", "50% 40%", "Pagi seperti ini menunggumu",
             'Kamu juga <i>butuh pagi ini.</i>',
             ["Simpan untuk liburan di musim hujan", "Kirim ke orang yang ingin kamu ajak"],
             wa_label="Info dan reservasi WA"))
(H / "setelah-hujan.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
