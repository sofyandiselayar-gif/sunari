"""Data kamar SunaRi untuk website (sumber: ota/DESKRIPSI_OTA_GOOGLE.md).
Dipakai oleh build_images.py (foto) dan build_pages.py (halaman).
Setiap teks berupa pasangan (Bahasa Indonesia, English)."""

# ---- fasilitas umum ----
BF   = ("Sarapan termasuk", "Breakfast included")
AC   = ("AC", "Air conditioning")
WIFI = ("Wi-Fi gratis", "Free Wi-Fi")
BLK  = ("Tirai blackout", "Blackout curtains")
PIL  = ("Bantal & selimut tambahan", "Extra pillows & blankets")
DESK = ("Meja kerja/rias", "Work/vanity desk")
KET  = ("Kopi/teh & pemanas air", "Coffee/tea set & kettle")
TER  = ("Teras pribadi & kursi santai", "Private terrace & lounge chairs")
IRON = ("Setrika (atas permintaan)", "Ironing (on request)")
XB1  = ("Extra bed maks. 1 (berbayar)", "Extra bed, max. 1 (extra charge)")
XB2  = ("Extra bed maks. 2 (berbayar)", "Extra beds, max. 2 (extra charge)")
TOI  = ("Perlengkapan mandi lengkap", "Full toiletries")
TWL  = ("Handuk bersih untuk setiap tamu", "Fresh towels for every guest")
WC   = ("Toilet duduk", "Western toilet")
SHW  = ("Shower", "Shower")

G_SLEEP = ("Kamar", "Room")
G_BATH  = ("Kamar mandi", "Bathroom")
G_OUT   = ("Teras & pemandangan", "Terrace & view")
G_SVC   = ("Layanan", "Services")

ROOMS = [
 dict(
  slug="standard", folder="standard-bungalow", name="Standard Bungalow",
  hero="01-teras-view-laut", hero_pos="50% 55%",
  tagline=("Teras luas, laut di depan mata.", "A wide terrace, the sea in front of you."),
  cap=("2 tamu (maks. 3)", "2 guests (max. 3)"),
  bed=("Queen bed", "Queen bed"),
  view=("Laut & taman", "Sea & garden"),
  intro=(
   "Bungalow kayu yang sejuk dan bersih dengan atap tinggi dan teras pribadi yang luas menghadap laut. Nikmati kopi pagi sambil melihat ombak dari kursi santai, lalu berjalan ke pantai untuk menunggu senja.",
   "A cool, clean wooden bungalow with a high ceiling and a spacious private terrace facing the sea. Enjoy morning coffee with an ocean view from your lounge chair, then stroll to the beach for sunset."),
  intro2=(
   "Kamar mandi dalam bernuansa bambu dengan lantai batu alam, shower, dan toilet duduk. Pilihan yang pas untuk pasangan atau pelancong yang ingin dekat dengan laut.",
   "The en-suite bathroom has bamboo walls, a natural stone floor, shower and western toilet. A good fit for couples or travellers who want to be close to the sea."),
  bath=("Kamar mandi dalam, nuansa bambu", "En-suite, bamboo walls"),
  tv=False, minibar=False, loft=False, hot=False,
  groups=[
   (G_SLEEP, [BF, ("Queen bed", "Queen bed"), AC, WIFI, BLK, PIL, DESK, KET]),
   (G_BATH,  [("Kamar mandi dalam bernuansa bambu", "En-suite bamboo bathroom"), ("Lantai batu alam", "Natural stone floor"), SHW, WC, TOI, TWL]),
   (G_OUT,   [TER, ("Pemandangan laut & taman", "Sea & garden view")]),
   (G_SVC,   [IRON, XB1]),
  ],
  photos=[
   ("01-teras-view-laut", "Teras kayu luas menghadap laut", "Spacious wooden terrace facing the sea"),
   ("02-kamar-sudut", "Kamar dengan queen bed dan langit-langit kayu tinggi", "Room with queen bed and high timber ceiling"),
   ("03-kamar-depan", "Queen bed dan rak kayu", "Queen bed and wooden shelf"),
   ("04-kamar-mandi-bambu", "Kamar mandi bernuansa bambu dengan lantai batu alam", "Bamboo bathroom with natural stone floor"),
   ("05-kamar-mandi-toilet", "Wastafel, shower, dan toilet duduk", "Washbasin, shower and western toilet"),
  ]),
 dict(
  slug="vip-standard", folder="vip-standard-bungalow", name="VIP Standard Bungalow",
  hero="02-teras-view-pantai", hero_pos="50% 50%",
  tagline=("Rumah panggung di bibir pantai.", "A stilt house on the shoreline."),
  cap=("2 tamu (maks. 3)", "2 guests (max. 3)"),
  bed=("King bed", "King bed"),
  view=("Laut atau taman", "Sea or garden"),
  intro=(
   "Rumah panggung beratap rumbia di tepi Pantai Sunari, dengan kamar yang lebih luas dibanding Standard Bungalow. Dari teras pribadi dengan kursi santai, nikmati pemandangan laut atau taman, dan di unit tepi pantai, matahari terbenam tepat di depan mata.",
   "A thatched-roof stilt house by Sunari Beach, with more space than the Standard Bungalow. From the private terrace with lounge chairs, enjoy sea or garden views, and in the beachfront units, the sunset right in front of you."),
  intro2=(
   "Kamar bernuansa kayu dengan lampu dinding temaram, king bed, dan area wastafel dengan gantungan baju. Kamar mandi dalam dilengkapi shower dan toilet duduk.",
   "The wooden room has soft wall lights, a king bed and a washbasin area with clothes rack. The en-suite bathroom has a shower and western toilet."),
  bath=("Kamar mandi dalam, shower", "En-suite, shower"),
  tv=False, minibar=False, loft=False, hot=False,
  groups=[
   (G_SLEEP, [BF, ("King bed", "King bed"), AC, WIFI, BLK, PIL, DESK, KET, ("Area wastafel & gantungan baju", "Washbasin area & clothes rack")]),
   (G_BATH,  [("Kamar mandi dalam", "En-suite bathroom"), SHW, WC, TOI, TWL]),
   (G_OUT,   [TER, ("Pemandangan laut atau taman (sesuai unit)", "Sea or garden view (by unit)")]),
   (G_SVC,   [IRON, XB1]),
  ],
  photos=[
   ("01-eksterior-rumah-panggung", "Rumah panggung beratap rumbia", "Thatched stilt house"),
   ("02-teras-view-pantai", "Teras dengan pemandangan pantai", "Terrace with beach view"),
   ("03-teras-samping", "Meja dan kursi di teras", "Table and chairs on the terrace"),
   ("04-teras-view-laut", "Pagar teras dan laut", "Terrace railing and the sea"),
   ("05-kamar-sudut", "King bed di bawah atap kayu", "King bed under the timber roof"),
   ("06-kamar-depan", "Kamar dengan lampu dinding temaram", "Room with soft wall lights"),
   ("07-kamar-samping", "Tempat tidur dan meja samping", "Bed and bedside table"),
   ("08-wastafel-gantungan", "Wastafel dan gantungan baju", "Washbasin and clothes rack"),
   ("09-toilet", "Toilet duduk", "Western toilet"),
   ("10-kamar-mandi-shower", "Kamar mandi dengan shower", "Bathroom with shower"),
  ]),
 dict(
  slug="superior", folder="superior-bungalow", name="Superior Bungalow",
  hero="02-eksterior-depan", hero_pos="50% 45%",
  tagline=("A-frame di antara pohon kelapa.", "An A-frame among coconut palms."),
  cap=("2 tamu (maks. 3)", "2 guests (max. 3)"),
  bed=("King bed", "King bed"),
  view=("Laut atau taman", "Sea or garden"),
  intro=(
   "Bungalow kayu beratap A-frame di antara pohon kelapa, dengan loteng di bawah langit-langit kayu yang menjulang. Kamarnya lebih luas dibanding Standard dan VIP Standard Bungalow, dilengkapi king bed dan TV.",
   "A wooden A-frame bungalow nestled among coconut palms, with a loft under the soaring timber ceiling. More spacious than the Standard and VIP Standard Bungalows, with a king bed and TV."),
  intro2=(
   "Keistimewaannya adalah kamar mandi semi-outdoor dengan rain shower, dikelilingi taman hijau dan langit terbuka. Teras kayu pribadi dengan kursi santai menghadap laut atau taman.",
   "The highlight is a semi-outdoor bathroom with rain shower, surrounded by a tropical garden and open sky. The private wooden terrace with lounge chairs looks out to the sea or garden."),
  bath=("Semi-outdoor, rain shower", "Semi-outdoor, rain shower"),
  tv=True, minibar=False, loft=True, hot=False,
  groups=[
   (G_SLEEP, [BF, ("King bed", "King bed"), ("Loteng", "Loft"), ("TV", "TV"), AC, WIFI, BLK, PIL, DESK, KET]),
   (G_BATH,  [("Kamar mandi semi-outdoor", "Semi-outdoor bathroom"), ("Rain shower", "Rain shower"), WC, TOI, TWL]),
   (G_OUT,   [TER, ("Pemandangan laut atau taman (sesuai unit)", "Sea or garden view (by unit)")]),
   (G_SVC,   [IRON, XB1]),
  ],
  photos=[
   ("01-eksterior-samping", "Bungalow A-frame di antara pohon kelapa", "A-frame bungalow among coconut palms"),
   ("02-eksterior-depan", "Tampak depan bungalow A-frame", "Front of the A-frame bungalow"),
   ("03-teras", "Teras kayu pribadi", "Private wooden terrace"),
   ("04-kamar-loteng", "Kamar dengan TV dan loteng", "Room with TV and loft"),
   ("05-kamar-tempat-tidur", "King bed dan tangga ke loteng", "King bed and loft stairs"),
   ("06-meja-rias", "Meja rias dan cermin", "Vanity desk and mirror"),
   ("07-tv-minibar", "TV dan lemari kayu", "TV and wooden cabinet"),
   ("08-wastafel-semi-outdoor", "Wastafel di kamar mandi semi-outdoor", "Washbasin in the semi-outdoor bathroom"),
   ("09-shower", "Rain shower", "Rain shower"),
   ("10-kamar-mandi-taman", "Kamar mandi dikelilingi taman", "Bathroom surrounded by garden"),
   ("11-toilet", "Toilet duduk", "Western toilet"),
  ]),
 dict(
  slug="vip-superior", folder="vip-superior-bungalow", name="VIP Superior Bungalow",
  hero="01-eksterior-a-frame", hero_pos="40% 40%",
  tag=("Kelas tertinggi", "Top category"),
  tagline=("Berendam air hangat di bawah pohon kelapa.", "A warm soak beneath the coconut palms."),
  cap=("2 tamu (maks. 3)", "2 guests (max. 3)"),
  bed=("King bed", "King bed"),
  view=("Laut atau taman", "Sea or garden"),
  intro=(
   "Kelas tertinggi di SunaRi. Bungalow A-frame beratap rumbia dengan loteng, jendela segitiga yang membiarkan cahaya pagi masuk, dan teras kayu pribadi yang teduh dengan kursi santai.",
   "Our highest room category. A thatched A-frame bungalow with a loft, a triangular window that lets in the morning light, and a shady private wooden terrace with lounge chairs."),
  intro2=(
   "Keistimewaannya adalah kamar mandi semi-outdoor beratap kaca dengan bathtub, rain shower, dan air panas. Ini satu-satunya tipe kamar kami dengan air panas, sehingga Anda bisa berendam air hangat dengan pohon kelapa tepat di atas kepala.",
   "Its signature is a glass-roofed semi-outdoor bathroom with a bathtub, rain shower and hot water. It is our only room type with hot water, so you can enjoy a warm soak with coconut palms right above you."),
  bath=("Semi-outdoor beratap kaca, bathtub", "Glass-roofed semi-outdoor, bathtub"),
  tv=True, minibar=True, loft=True, hot=True,
  groups=[
   (G_SLEEP, [BF, ("King bed", "King bed"), ("Loteng", "Loft"), ("TV", "TV"), ("Mini bar/kulkas", "Minibar/fridge"), AC, WIFI, BLK, PIL, DESK, KET]),
   (G_BATH,  [("Kamar mandi semi-outdoor beratap kaca", "Glass-roofed semi-outdoor bathroom"), ("Bathtub", "Bathtub"), ("Air panas & dingin", "Hot & cold water"), ("Rain shower", "Rain shower"), WC, TOI, TWL]),
   (G_OUT,   [TER, ("Pemandangan laut atau taman (sesuai unit)", "Sea or garden view (by unit)")]),
   (G_SVC,   [IRON, XB1]),
  ],
  photos=[
   ("01-eksterior-a-frame", "A-frame beratap rumbia dengan jendela segitiga", "Thatched A-frame with triangular window"),
   ("02-teras", "Teras kayu yang teduh", "Shady wooden terrace"),
   ("03-kamar-loteng", "Loteng di bawah atap kayu yang menjulang", "Loft under the soaring timber roof"),
   ("04-kamar-tempat-tidur", "King bed di bawah jendela segitiga", "King bed beneath the triangular window"),
   ("05-kamar-dari-loteng", "Kamar dilihat dari loteng", "The room seen from the loft"),
   ("06-bathtub-semi-outdoor", "Bathtub di kamar mandi beratap kaca", "Bathtub in the glass-roofed bathroom"),
   ("07-detail-sabun", "Perlengkapan mandi", "Toiletries"),
   ("08-wastafel", "Wastafel", "Washbasin"),
   ("09-kamar-mandi-toilet", "Kamar mandi dan toilet", "Bathroom and toilet"),
   ("10-teras-depan-pintu-kaca", "Pintu kaca menuju teras", "Glass doors to the terrace"),
  ]),
 dict(
  slug="family-superior", folder="family-superior-bungalow", name="Family Superior Bungalow",
  hero="01-eksterior-taman", hero_pos="50% 55%",
  tag=("Untuk keluarga", "For families"),
  tagline=("Satu rumah, dua lantai, semua bersama.", "One house, two floors, everyone together."),
  cap=("6 tamu (maks. 8)", "6 guests (max. 8)"),
  bed=("1 tempat tidur besar + 4 kasur", "1 large bed + 4 mattresses"),
  view=("Laut atau taman", "Sea or garden"),
  intro=(
   "Family Superior adalah tipe bungalow terbesar di SunaRi, ideal untuk keluarga besar. Lantai 1 untuk 2–3 orang dengan tempat tidur besar, dan lantai 2 untuk 4–5 orang dengan empat kasur di bawah atap kayu yang tinggi.",
   "The Family Superior is SunaRi's largest bungalow, ideal for big families. The ground floor sleeps 2–3 guests in a large bed, and the upper floor sleeps 4–5 guests on four mattresses under a high timber roof."),
  intro2=(
   "Toilet dan kamar mandi tersedia di kedua lantai. Teras pribadi dengan kursi santai menghadap laut atau taman, pas untuk berkumpul sebelum senja.",
   "Each floor has its own toilet and bathroom. The private terrace with lounge chairs looks out to the sea or garden, perfect for gathering before sunset."),
  bath=("2 kamar mandi (lantai 1 & 2)", "2 bathrooms (both floors)"),
  tv=False, minibar=False, loft=False, hot=False,
  groups=[
   (G_SLEEP, [BF, ("Dua lantai", "Two floors"), ("Lantai 1: tempat tidur besar (2–3 orang)", "Ground floor: large bed (2–3 guests)"), ("Lantai 2: empat kasur (4–5 orang)", "Upper floor: four mattresses (4–5 guests)"), AC, ("Wi-Fi di kamar", "In-room Wi-Fi"), BLK, PIL, DESK, KET]),
   (G_BATH,  [("Kamar mandi di lantai 1 & 2", "Bathroom on both floors"), SHW, WC, TOI, TWL]),
   (G_OUT,   [TER, ("Pemandangan laut atau taman", "Sea or garden view")]),
   (G_SVC,   [IRON, XB2]),
  ],
  photos=[
   ("01-eksterior-taman", "Bungalow dua lantai dengan jembatan kayu di taman", "Two-storey bungalow with a wooden bridge in the garden"),
   ("02-teras-samping", "Teras samping", "Side terrace"),
   ("03-teras-sofa", "Sofa kayu di teras", "Wooden sofa on the terrace"),
   ("04-kamar-bawah-samping", "Kamar lantai 1", "Ground-floor bedroom"),
   ("05-kamar-bawah-depan", "Tempat tidur besar di lantai 1", "Large bed on the ground floor"),
   ("06-kamar-bawah-sudut", "Kamar lantai 1 dengan area kopi/teh", "Ground-floor room with coffee/tea area"),
   ("07-lorong-pintu", "Lorong menuju kamar", "Corridor to the rooms"),
   ("08-lantai-atas-meja", "Lantai 2 dengan meja", "Upper floor with table"),
   ("09-lantai-atas-4-kasur", "Empat kasur di lantai 2", "Four mattresses on the upper floor"),
   ("10-lantai-atas-kasur-kettle", "Lantai 2 di bawah atap kayu tinggi", "Upper floor under the high timber roof"),
   ("11-wastafel", "Wastafel", "Washbasin"),
   ("12-kamar-mandi-shower", "Kamar mandi dengan shower", "Bathroom with shower"),
   ("13-toilet", "Toilet duduk", "Western toilet"),
  ]),
]
