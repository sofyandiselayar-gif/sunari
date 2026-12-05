"""Feed carousel 15 slide: "Senja di Ujung Selatan Sulawesi" (resort dengan pemandangan matahari terbenam).
Gaya carousel SunaRi: sampul foto penuh, slide berbingkai, satu slide teks (rute), CTA di akhir. Bahasa pariwisata, tenang.
Run: python3 social/build_senja_selatan_sulawesi.py && node social/render_ig.js social/senja-selatan.html social/senja-selatan
     python3 social/export_1080.py --tanggal 2026-12-05 social/senja-selatan/*.png"""
import pathlib
from ig_kit import page, full, framed, cta, LOGO
H = pathlib.Path(__file__).parent
N = 15; F = "Senja di Selatan Sulawesi"

def fr(n, kicker, title, body, src, pos):
    x = framed(f"senja-selatan-{n:02d}", src, pos, f"{n:02d} / {N:02d}", kicker, title, body, F)
    return (x.replace('<div class="ph">', '<div class="ph" style="height:820px">').replace('top:878px', 'top:940px')
             .replace('top:918px', 'top:980px').replace('top:1086px', 'top:1066px'))

S = [full("senja-selatan-01", "senja/136-matahari-setengah-dibingkai-daun-1758.jpg", "50% 50%", "Ujung selatan Sulawesi",
          'Resort tepi pantai,<br><i>menghadap senja.</i>', "Pantai Sunari, Kepulauan Selayar. Matahari terbenam tepat di depan mata.", pw=560)]
A = [("Lokasi", 'Di ujung selatan <i>Sulawesi.</i>',
      "Kepulauan Selayar berada di Laut Flores, di seberang Tanjung Bira. Lautnya jernih, pantainya tenang, jauh dari keramaian kota.",
      "pantai/14-awan-merah-muda-dan-perahu-nelayan.jpg", "50% 50%"),
     ("Pesisir barat", 'Matahari turun <i>tepat di depan.</i>',
      "Pantai Sunari menghadap ke barat. Setiap sore, matahari tenggelam lurus ke laut, tanpa terhalang apa pun.",
      "senja/151-matahari-di-cakrawala-dan-awan-kecil-1754.jpg", "50% 60%"),
     None,  # slide 04: rute perjalanan (teks)
     ("Taman tropis", 'Bungalow <i>di tengah bunga.</i>',
      "Bungalow A-frame dikelilingi bougenvil, kamboja, dan kelapa. Hanya beberapa langkah menuju pantai.",
      "taman/16-bougenvil-ungu-dan-bungalow-a-frame.jpg", "50% 40%"),
     ("Teras pribadi", 'Teras kayu, <i>teduh dan tenang.</i>',
      "Pintu kaca, kursi kayu, dan tanaman tropis di sekeliling. Tempat terbaik untuk kopi pagi tanpa terburu&#8209;buru.",
      "vip-superior-bungalow/10-teras-depan-pintu-kaca.jpg", "50% 50%"),
     ("Sore di pantai", 'Berdua, <i>di bawah payung.</i>',
      "Meja kayu di tepi pantai dan matahari bulat di cakrawala. Sore terasa lebih panjang di sini.",
      "senja/61-berdua-bawah-payung-dekat-1753.jpg", "50% 58%"),
     ("Kano saat senja", 'Kano <i>menuju cahaya.</i>',
      "Laut di depan resort tenang dan landai. Dorong kano ke air, lalu mendayung pelan ke arah matahari mulai pukul 17.00 WITA.",
      "senja/124-mendorong-kayak-ke-arah-matahari-1754.jpg", "50% 62%"),
     ("Golden hour", 'Cahaya emas <i>sebelum senja.</i>',
      "Menjelang pukul 17.45, cahaya berubah keemasan. Waktu terbaik untuk berfoto dan berbincang santai.",
      "senja/116-tiga-tamu-di-meja-golden-hour-1741.jpg", "50% 75%"),
     ("Saat air surut", 'Bergandengan <i>di tepi pantai.</i>',
      "Pasir basah memantulkan warna langit. Langkah terasa ringan, pikiran ikut tenang.",
      "senja/144-pasangan-bergandengan-di-air-surut-1753.jpg", "50% 62%"),
     ("Jam senja Desember", 'Pukul 18.00, <i>langit menyala.</i>',
      "Di bulan Desember, matahari terbenam sekitar pukul 18.00 sampai 18.15 WITA. Datanglah setengah jam lebih awal.",
      "senja/118-matahari-setengah-dan-daun-palem-1758.jpg", "50% 55%"),
     ("Senja Dinner", 'Makan malam <i>di tepi pantai.</i>',
      "Ikan bakar dari Bajoy Beach Resto, lampu temaram, dan suara ombak. Pesan sehari sebelumnya.",
      "malam/17-tepi-pantai-lampu-gantung.jpg", "50% 60%"),
     ("Setelah matahari tenggelam", 'Langit masih <i>bercerita.</i>',
      "Jangan buru&#8209;buru beranjak. Beberapa menit kemudian, langit berubah jingga dan merah muda.",
      "senja/112-tamu-di-taman-dan-lampu-gantung-1757.jpg", "50% 52%"),
     ("Malam di SunaRi", 'Malam yang <i>tenang.</i>',
      "Lampu taman menyala di antara pohon kelapa, angin laut berembus pelan. Hari ditutup dengan damai.",
      "malam/12-taman-kelapa-menuju-pantai.jpg", "50% 60%")]

RUTE = [("Pesawat", "Makassar ke Bandara Aroeppala, Selayar."),
        ("Darat dan kapal feri", "Makassar ke Pelabuhan Bira, Bulukumba, lalu feri ke Pelabuhan Pamatata."),
        ("Pamatata ke SunaRi", "Sekitar 1 sampai 1,5 jam perjalanan darat."),
        ("Antar-jemput", "Tersedia dari bandara dan pelabuhan, dengan biaya tambahan.")]
rute = f'''<div class="t" id="senja-selatan-04"><img src="{LOGO}" alt="" style="position:absolute;left:72px;top:80px;width:230px">
  <div class="pg" style="background:#A67C64">04 / {N:02d}</div>
  <div class="kick" style="top:300px">Perjalanan</div><div class="ttl" style="top:340px;font-size:76px">Cara menuju <i>Selayar.</i></div>
  <ul class="chk" style="top:520px">{"".join(f'<li style="display:block;padding:30px 0"><div style="display:flex;align-items:center;font-weight:600;font-size:24px;letter-spacing:.18em;text-transform:uppercase;color:#7A5039"><span class="dot"></span>{k}</div><div style="font-size:32px;line-height:1.4;margin:10px 0 0 28px">{v}</div></li>' for k, v in RUTE)}</ul>
  <div class="bt"><span><span class="dot"></span>{F}</span><span>Geser →</span></div></div>'''

for n, a in enumerate(A, start=2):
    S.append(rute if a is None else fr(n, *a))
S.append(cta("senja-selatan-15", "senja/106-deretan-kelapa-dan-matahari-dari-taman.jpg", "50% 60%", "Sampai jumpa di Pantai Sunari",
             'Senja berikutnya, <i>untukmu.</i>',
             ["Simpan untuk rencana liburanmu", "Bagikan kepada teman perjalananmu"],
             wa_label="Info dan reservasi WA", top=True))
(H / "senja-selatan.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
