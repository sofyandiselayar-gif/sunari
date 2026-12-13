"""Konten halaman Pengalaman & Bajoy Beach Resto (pasangan ID, EN).
Sumber: social/SUNSET_GUIDE.md, social/KAYAK_TIPS.md, services/build_docs*.py, resto/MENU_BAJOY.md."""

# ---------------- Senja ----------------
TIMELINE = [
    ("14.00", ("Check-in", "Check-in"), ("Taruh tas, ganti baju santai.", "Drop your bags, change into something light.")),
    ("15.00", ("Paling lambat tiba", "Arrive by"), ("Supaya senja pertama tidak terlewat.", "So you never miss your first sunset.")),
    ("16.00", ("Turun ke pantai", "Head to the beach"), ("Pilih spot, sewa kayak.", "Pick your spot, rent a kayak.")),
    ("16.50", ("Golden hour", "Golden hour"), ("Cahaya hangat untuk foto wajah dan pasangan.", "Warm light for portraits and couples.")),
    ("17.50", ("Matahari terbenam", "Sunset"), ("Sekitar 17.50–18.00, turun lurus ke laut.", "Around 5:50–6:00 pm, straight into the sea.")),
    ("18.10", ("Afterglow", "Afterglow"), ("Langit jingga-ungu. Jangan buru-buru pulang.", "Orange-violet sky. Don't rush off.")),
    ("18.30", ("Senja Dinner", "Sunset Dinner"), ("Makan malam di tepi pantai (pesan H-1).", "Dinner by the sea (book a day ahead).")),
]
# (bulan ID, bulan EN, jam terbenam, skor: 2 terbaik, 1 baik, 0 musim hujan)
KALENDER = [("Jan", "Jan", "18.20", 0), ("Feb", "Feb", "18.20", 0), ("Mar", "Mar", "18.12", 0),
            ("Apr", "Apr", "17.58", 1), ("Mei", "May", "17.50", 1), ("Jun", "Jun", "17.51", 2),
            ("Jul", "Jul", "17.58", 2), ("Agu", "Aug", "18.00", 2), ("Sep", "Sep", "17.55", 2),
            ("Okt", "Oct", "17.51", 1), ("Nov", "Nov", "17.55", 1), ("Des", "Dec", "18.07", 1)]
# (kunci foto, nama, jam terbaik, keterangan)
SPOTS = [
    ("spot-pantai", ("Bibir pantai", "The shoreline"), "17.30–18.00",
     ("Tepat di depan resort, jalur cahaya di air paling cantik dari sini.", "Right in front of the resort, where the light path on the water is at its best.")),
    ("spot-ayunan", ("Ayunan raksasa", "The giant swing"), "17.30–18.10",
     ("Siluet berayun dengan matahari di cakrawala. Gratis untuk tamu.", "A swinging silhouette against the horizon. Free for guests.")),
    ("spot-teras", ("Teras bungalow", "Your terrace"), "17.40–18.00",
     ("Senja dibingkai daun ketapang, tanpa beranjak dari kursi.", "Sunset framed by almond leaves, without leaving your chair.")),
    ("spot-kayak", ("Di atas kayak", "From a kayak"), "17.00–18.10",
     ("Mendayung ke arah matahari di atas air keemasan.", "Paddle toward the sun across golden water.")),
    ("spot-pohon", ("Pohon tepi pantai", "The shoreline tree"), "17.40–18.15",
     ("Ranting meranggas dengan matahari di sela-selanya.", "Bare branches with the sun caught between them.")),
    ("spot-payung", ("Kursi & payung", "Chairs & umbrellas"), "16.30–18.00",
     ("Kursi kayu, payung, dan lampu gantung di tepi pantai.", "Wooden chairs, umbrellas and string lights by the sand.")),
]

# ---------------- Kayak ----------------
KAYAK_PRICES = [
    (("Kayak single", "Single kayak"), "Rp 50.000", ("1 orang", "1 person")),
    (("Kayak double", "Double kayak"), "Rp 100.000", ("2 orang", "2 people")),
    (("Alat snorkeling", "Snorkeling gear"), "Rp 40.000", ("mulai, per set/hari", "from, per set/day")),
]
KAYAK_TIPS = [
    ("Pelampung wajib dipakai selama di air, juga untuk perenang mahir.", "Life jackets are worn at all times on the water, even by strong swimmers."),
    ("Turun ke air sekitar 17.00 dan sudah kembali di pantai paling lambat 18.10.", "Launch around 5 pm and be back on the sand by 6:10 pm at the latest."),
    ("Tetap di area depan resort dan hindari karang saat air surut.", "Stay in front of the resort and steer clear of the reef at low tide."),
    ("Anak-anak mendayung bersama orang dewasa di kayak double.", "Children paddle with an adult in a double kayak."),
]

# ---------------- Tur ----------------
TOURS = [
 dict(
  key="gusung", img="tur-gusung", kind=("Tur privat · 1 hari", "Private tour · 1 day"),
  name=("Pulau Gusung", "Gusung Island"),
  sub=("Hopping pulau dan snorkeling, berangkat langsung dari pantai SunaRi.", "Island hopping and snorkeling, departing straight from SunaRi's beach."),
  hl=[("Snorkeling Liang Kareta & Jekneia", "Snorkeling at Liang Kareta & Jekneia"), ("Pantai Bone Malea", "Bone Malea Beach"),
      ("Gua laut Balojaha", "Balojaha sea cave"), ("Kembali sekitar 15.00", "Back around 3 pm")],
  itin=[("07.00", "Sarapan dan persiapan di resort.", "Breakfast and preparation at the resort."),
        ("08.00", "Berangkat dengan kapal sewa privat.", "Depart by private boat charter."),
        ("08.30", "<b>Snorkeling Liang Kareta:</b> terumbu karang dan biota laut.", "<b>Snorkeling at Liang Kareta:</b> coral reefs and marine life."),
        ("09.30", "Pantai Liang Kareta, lalu Pantai Bone Malea.", "Liang Kareta Beach, then Bone Malea Beach."),
        ("10.30", "<b>Pantai & Gua Balojaha:</b> gua laut, foto, dan berenang.", "<b>Balojaha Beach & Cave:</b> sea cave, photos and swimming."),
        ("11.30", "Makan siang (lunchbox) di lokasi.", "Lunch (lunchbox) on location."),
        ("12.30", "<b>Snorkeling Jekneia:</b> taman karang bawah laut.", "<b>Snorkeling at Jekneia:</b> underwater coral garden."),
        ("13.30", "Waktu bebas dan berenang.", "Free time and swimming."),
        ("15.00", "Tiba kembali di resort.", "Arrive back at the resort.")],
  incl=[("Kapal sewa privat", "Private boat charter"), ("Alat snorkeling & pelampung", "Snorkeling gear & life jacket"),
        ("Lunchbox & air mineral", "Lunchbox & mineral water"), ("Tiket masuk semua destinasi", "All entrance tickets"),
        ("Kapten & kru berpengalaman", "Experienced captain & crew"), ("Pemandu lokal (paket dengan pemandu)", "Local guide (guided option)")]),
 dict(
  key="bahuluang", img="tur-bahuluang", kind=("Tur privat · 1 hari", "Private tour · 1 day"),
  name=("Pulau Bahuluang", "Bahuluang Island"),
  sub=("Gua Lipang, pasir timbul, dan snorkeling di Makam Karang.", "Lipang Cave, a tidal sandbar and snorkeling at Makam Karang."),
  hl=[("Snorkeling Makam Karang", "Snorkeling at Makam Karang"), ("Pasir Timbul Bahuluang", "Bahuluang Sandbar"),
      ("Gua Lipang", "Lipang Cave"), ("Kembali sekitar 16.00", "Back around 4 pm")],
  itin=[("07.00", "Sarapan dan persiapan di resort.", "Breakfast and preparation at the resort."),
        ("08.00", "Mobil privat ke Desa Turungan.", "Private car to Turungan Village."),
        ("09.00", "Bertemu kapten, menyeberang ke Pulau Bahuluang.", "Meet the captain, cross to Bahuluang Island."),
        ("10.00", "<b>Snorkeling Makam Karang:</b> formasi karang yang unik.", "<b>Snorkeling at Makam Karang:</b> unique coral formations."),
        ("11.00", "<b>Pasir Timbul Bahuluang</b> (tergantung pasang-surut).", "<b>Bahuluang Sandbar</b> (subject to tides)."),
        ("12.00", "Pantai Bahuluang dan makan siang (lunchbox).", "Bahuluang Beach and lunch (lunchbox)."),
        ("13.00", "<b>Jelajah Gua Lipang.</b>", "<b>Lipang Cave exploration.</b>"),
        ("15.00", "Perjalanan pulang, tiba di resort sekitar 16.00.", "Return journey, back at the resort around 4 pm.")],
  incl=[("Mobil privat resort ⇄ Desa Turungan", "Private car resort ⇄ Turungan Village"), ("Kapal sewa privat", "Private boat charter"),
        ("Alat snorkeling & pelampung", "Snorkeling gear & life jacket"), ("Lunchbox & air mineral", "Lunchbox & mineral water"),
        ("Tiket masuk semua destinasi", "All entrance tickets"), ("Pemandu lokal (paket dengan pemandu)", "Local guide (guided option)")]),
 dict(
  key="polassi", img="tur-polassi", kind=("Tur privat · 1 hari", "Private tour · 1 day"),
  name=("Polassi & Tambolongan", "Polassi & Tambolongan"),
  sub=("Trekking Bukit Nane, hopping pulau, dan pasir timbul Tambolongan.", "Nane Hill trekking, island hopping and the Tambolongan sandbar."),
  hl=[("Trekking Bukit Nane (±15 menit)", "Nane Hill trek (±15 min)"), ("Snorkeling Tambolongan", "Snorkeling at Tambolongan"),
      ("Pasir Timbul Tambolongan", "Tambolongan Sandbar"), ("Kembali sekitar 16.30", "Back around 4:30 pm")],
  itin=[("07.00", "Sarapan dan persiapan di resort.", "Breakfast and preparation at the resort."),
        ("08.00", "Mobil privat ke Desa Turungan.", "Private car to Turungan Village."),
        ("09.00", "Menyeberang ke Pulau Polassi.", "Boat crossing to Polassi Island."),
        ("10.30", "<b>Trekking Bukit Nane:</b> panorama laut dan foto.", "<b>Nane Hill trek:</b> ocean panorama and photos."),
        ("11.45", "Pantai Bukit Nane, makan siang (lunchbox).", "Nane Hill Beach, lunch (lunchbox)."),
        ("13.00", "<b>Snorkeling Tambolongan:</b> terumbu karang dan berenang.", "<b>Snorkeling at Tambolongan:</b> coral reef and swimming."),
        ("14.00", "<b>Pasir Timbul Tambolongan</b> dan waktu bebas.", "<b>Tambolongan Sandbar</b> and free time."),
        ("15.00", "Perjalanan pulang, tiba di resort sekitar 16.30.", "Return journey, back at the resort around 4:30 pm.")],
  incl=[("Mobil privat resort ⇄ Desa Turungan", "Private car resort ⇄ Turungan Village"), ("Kapal sewa privat", "Private boat charter"),
        ("Alat snorkeling & pelampung", "Snorkeling gear & life jacket"), ("Lunchbox & air mineral", "Lunchbox & mineral water"),
        ("Tiket Bukit Nane & semua atraksi", "Nane Hill & all attraction tickets"), ("Pemandu lokal (paket dengan pemandu)", "Local guide (guided option)")]),
 dict(
  key="opentrip", img="tur-opentrip", kind=("Open trip · 2 hari", "Open trip · 2 days"),
  name=("Jelajah Selayar", "Explore Selayar"),
  sub=("Gabung rombongan selama dua hari: Gusung, lalu Bahuluang dan Polassi.", "Join a group for two days: Gusung, then Bahuluang and Polassi."),
  hl=[("Hari 1: Pulau Gusung", "Day 1: Gusung Island"), ("Hari 2: Bukit Nane & Gua Lipang", "Day 2: Nane Hill & Lipang Cave"),
      ("Dokumentasi foto & video", "Photo & video documentation"), ("Minimal 8 peserta", "Minimum 8 participants")],
  itin=[("Hari 1", "Penjemputan dan briefing, Pantai Balojaha, tebing Liang Tarrusu, makan siang di Pantai Bone Malea, snorkeling di Liang Kareta.",
                    "Pick-up and briefing, Balojaha Beach, Liang Tarrusu cliffs, lunch at Bone Malea Beach, snorkeling at Liang Kareta."),
        ("Hari 2", "Panorama 360° Bukit Nane, Pasir Timbul Polassi, makan siang di pulau, Gua Lipang, snorkeling di Makam Karang, serah terima dokumentasi.",
                    "360° Nane Hill panorama, Polassi Sandbar, island lunch, Lipang Cave, snorkeling at Makam Karang, documentation handover.")],
  incl=[("Antar-jemput titik temu di Selayar", "Meeting-point transfers in Selayar"), ("Kapal bersama selama 2 hari", "Shared boat for 2 days"),
        ("Alat snorkeling & pelampung", "Snorkeling gear & life jacket"), ("Lunchbox & air mineral 2 hari", "Lunchboxes & water for 2 days"),
        ("Pemandu lokal berlisensi", "Licensed local guide"), ("Foto & video resolusi tinggi", "High-res photos & videos")]),
]

# ---------------- Bajoy Beach Resto ----------------
# Singkatan (D., M.S, L.M) ditulis sesuai menu cetak; lihat catatan di resto/MENU_BAJOY.md.
MENU = [
 (("Makanan", "Food"), [("Nasi Goreng Sunari", 45), ("Nasi Goreng Seafood", 45), ("Nasi Goreng Egois", 45), ("Nasi Goreng Kampung", 45),
   ("Ayam Lalapan", 50), ("Ayam Bakar", 50), ("Beef Sandwich", 30), ("Beef Sandwich D.", 40), ("Egg Sandwich", 25), ("Egg Sandwich D.", 35),
   ("Indomie Goreng", 20), ("Indomie Kuah", 20)]),
 (("Camilan", "Snacks"), [("French Fries", 25), ("Toast", 25), ("Banana Roll", 25), ("Fried Cassava", 25), ("Fried Banana", 25)]),
 (("Minuman", "Drinks"), [("Chocolate M.S", 25), ("Oreo M.S", 25), ("Orange Punch", 25), ("Watermelon L.M", 25), ("Green Tea", 25), ("Hot Tea", 10),
   ("Ice Tea", 20), ("Black Coffee", 20), ("Coffee Milk", 20), ("Milk Tea", 25), ("Original Coconut", 25), ("Saronso", 25)]),
 (("Jus buah", "Fresh juice"), [("Avocado", 25), ("Watermelon", 25), ("Melon", 25), ("Mango", 25), ("Dragon Fruit", 25), ("Soursop Fruit", 25),
   ("Apple", 25), ("Orange", 25)]),
 (("Minuman ringan", "Soft drinks"), [("Coke", 15), ("Fanta", 15), ("Sprite", 15), ("Fresh Tea", 15), ("Pulpy", 15), ("Mineral Water", 10)]),
]
