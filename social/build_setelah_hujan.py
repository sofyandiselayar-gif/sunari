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
S = [full("setelah-hujan-01", D + "07-bougenvil-dan-kamboja-di-antara-kelapa.jpg", "45% 50%", "Setelah hujan",
          'Hujan reda,<br><i>taman pun bernapas.</i>', "Pagi yang basah di Pantai Sunari, Selayar.", pw=560,
          shade="background:linear-gradient(180deg,rgba(30,18,10,.72) 0%,rgba(30,18,10,.4) 30%,rgba(30,18,10,0) 46%,rgba(30,18,10,0) 70%,rgba(30,18,10,.6) 100%)")]
A = [("Titik air di kelopak", 'Kamboja <i>yang berembun.</i>',
      "Sisa hujan masih menempel di kelopak. Warnanya lebih segar, wanginya lebih terasa.",
      "01-kamboja-merah-muda-berembun.jpg", "30% 55%"),
     ("Udara lebih segar", 'Daun basah, <i>napas lebih ringan.</i>',
      "Hijau daun tampak lebih terang. Di balik tirai pendopo, meja kayu menunggu dengan sabar.",
      "02-daun-basah-dan-pendopo-bertirai.jpg", "50% 60%"),
     ("Laut setelah hujan", 'Laut pun <i>ikut tenang.</i>',
      "Permukaannya datar dan keperakan, seolah ikut beristirahat. Waktu yang pas untuk duduk dan diam sejenak.",
      "03-ketapang-menaungi-laut-tenang.jpg", "50% 50%"),
     ("Taman SunaRi", 'Putih bersih, <i>baru dicuci hujan.</i>',
      "Bunga putih bermekaran di antara daun lebar. Hujan membuat semuanya tampak baru.",
      "04-bunga-putih-berembun.jpg", "55% 45%"),
     ("Berteduh", 'Menunggu reda <i>di pendopo.</i>',
      "Duduk di bawah atap, memandang ketapang dan laut di antara tiang kayu. Tidak ada yang perlu dikejar.",
      "05-pendopo-menghadap-ketapang-dan-laut.jpg", "50% 50%"),
     ("Dari dalam kamar", 'Buka pintu, <i>sapa lautnya.</i>',
      "Teras kayu yang masih basah dan laut tenang di ujung pandangan. Pagi seperti ini enak dinikmati pelan&#8209;pelan.",
      "09-pintu-kamar-menuju-teras-laut.jpg", "57% 50%"),
     ("Langit mulai terbuka", 'Meja basah, <i>pulau di seberang.</i>',
      "Bangku kayu masih basah, awan perlahan bergeser. Pulau di seberang terlihat makin jelas.",
      "08-meja-piknik-di-bawah-pandan-menghadap-pulau.jpg", "60% 60%"),
     ("Tepi pantai", 'Air jernih, <i>ombak kecil.</i>',
      "Kerikil terlihat dari permukaan, suara ombak terdengar lebih dekat. Hujan meninggalkan laut yang bening.",
      "10-air-jernih-dan-kerikil-tepi-pantai.jpg", "50% 70%")]
for n, a in enumerate(A, start=2):
    S.append(fr(n, *a))
S.append(cta("setelah-hujan-10", D + "12-meja-pendopo-menghadap-laut-dan-pulau.jpg", "50% 40%", "Sampai jumpa di Pantai Sunari",
             'Setelah hujan, <i>selalu ada teduh.</i>',
             ["Simpan untuk liburan di musim hujan", "Bagikan kepada teman yang butuh tenang"],
             wa_label="Info dan reservasi WA"))
(H / "setelah-hujan.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
