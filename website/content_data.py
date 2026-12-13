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

# ---------------- Menuju SunaRi ----------------
# Sumber: location-carousel/, social/STORY_RUTE.md, services/build_docs_id.py
ROUTES = [
 dict(n="1", key="udara", name=("Jalur udara", "By air"), tag=("Tercepat", "Fastest"),
  legs=[(("Bandara Sultan Hasanuddin, Makassar → Bandara H. Aroeppala, Selayar", "Sultan Hasanuddin Airport, Makassar → H. Aroeppala Airport, Selayar"), ("±45 menit terbang", "±45 min flight")),
        (("Bandara H. Aroeppala → SunaRi (mobil)", "H. Aroeppala Airport → SunaRi (car)"), ("±10–15 menit", "±10–15 min"))],
  note=("Jadwal penerbangan mengikuti maskapai; cek sekitar H-7.", "Flight schedules depend on the airline; check about a week ahead.")),
 dict(n="2", key="darat", name=("Darat & feri", "Road & ferry"), tag=("Paling indah", "Most scenic"),
  legs=[(("Terminal Malengkeri, Makassar → Pelabuhan Bira", "Malengkeri Terminal, Makassar → Bira Port"), ("±4–5 jam", "±4–5 hrs")),
        (("Feri ASDP Bira → Pelabuhan Pamatata", "ASDP ferry Bira → Pamatata Port"), ("±2 jam", "±2 hrs")),
        (("Pelabuhan Pamatata → SunaRi (mobil)", "Pamatata Port → SunaRi (car)"), ("±1–1,5 jam", "±1–1.5 hrs"))],
  note=("Ada jadwal penyeberangan pagi dan siang.", "Ferries cross in the morning and around midday.")),
 dict(n="3", key="kapal", name=("Kapal langsung", "Direct ship"), tag=("Tanpa transit", "No transfers"),
  legs=[(("KM Dharma Kartika III: Pelabuhan Makassar → Pelabuhan Benteng", "KM Dharma Kartika III: Makassar Port → Benteng Port"), ("±10–11 jam", "±10–11 hrs")),
        (("Pelabuhan Benteng → SunaRi (mobil)", "Benteng Port → SunaRi (car)"), ("±20–30 menit", "±20–30 min"))],
  note=("Berangkat malam, tiba pagi, tidak setiap hari. Cek jadwal terbaru di PT DLU atau tanya kami.", "Sails overnight, arriving in the morning, not daily. Check the latest schedule with PT DLU or ask us.")),
]
PICKUPS = [("Bandara H. Aroeppala", "H. Aroeppala Airport"), ("Pelabuhan Benteng", "Benteng Port"), ("Pelabuhan Pamatata", "Pamatata Port")]
TRANSFER_OPTS = [
 (("Mobil privat penuh", "Private car, door to door"),
  ("Mobil privat dari Makassar langsung ke resort, termasuk penyeberangan feri. Paling nyaman dan praktis.", "A private car from Makassar straight to the resort, ferry crossing included. The most comfortable option.")),
 (("Bus premium + shuttle", "Premium bus + shuttle"),
  ("Bus sleeper/eksekutif Makassar–Pamatata, ditambah shuttle privat di Makassar dan Selayar. Pilihan lebih hemat.", "A sleeper/executive bus from Makassar to Pamatata, plus private shuttles in Makassar and Selayar. The budget option.")),
]
TRANSFER_NOTES = [
 ("Kendaraan privat khusus rombongan Anda, dengan sopir, BBM, dan parkir.", "A private vehicle just for your group, with driver, fuel and parking."),
 ("1 mobil untuk maksimal 4 tamu dan 4 koper sedang; 5–8 tamu memakai 2 mobil.", "One car carries up to 4 guests and 4 medium suitcases; 5–8 guests travel in 2 cars."),
 ("Tiket feri dan bus dihitung per orang sesuai tarif resmi operator.", "Ferry and bus tickets are charged per person at the operator's official fare."),
 ("Kirim jadwal pesawat atau kapal Anda paling lambat H-1 agar penjemputan bisa kami atur.", "Send us your flight or ship details at least one day ahead so we can arrange the pickup."),
]
STEPS = [
 (("Chat kami di WhatsApp", "Message us on WhatsApp"), ("Nomor resmi 0821-8903-3044, atau pakai formulir di beranda.", "Our official number is +62 821-8903-3044, or use the form on the home page.")),
 (("Kirim detail menginap", "Send your stay details"), ("Tanggal check-in dan check-out, jumlah tamu, tipe kamar, dan perlu antar-jemput atau tidak.", "Check-in and check-out dates, number of guests, room type, and whether you need a transfer.")),
 (("Terima tarif, transfer, selesai", "Get the rate, pay, done"), ("Kami kirim tarif. Transfer DP 50%, dan reservasi terkonfirmasi setelah bukti transfer kami terima. Sisanya dibayar saat check-in.", "We send the rate. Transfer a 50% deposit, and your booking is confirmed once we receive proof of payment. The rest is paid at check-in.")),
]
FAQ = [
 (("Jam berapa check-in dan check-out?", "What are the check-in and check-out times?"),
  ("Check-in 14.00 dan check-out 12.00 WITA. Kalau ingin datang lebih awal atau pulang lebih sore, tanyakan dulu lewat WhatsApp.", "Check-in is 2 pm and check-out 12 pm (WITA). If you would like to arrive earlier or leave later, ask us on WhatsApp first.")),
 (("Apakah sudah termasuk sarapan?", "Is breakfast included?"),
  ("Ya, semua tipe kamar sudah termasuk sarapan di Bajoy Beach Resto.", "Yes, every room type includes breakfast at Bajoy Beach Resto.")),
 (("Apakah ada Wi-Fi dan AC?", "Is there Wi-Fi and air conditioning?"),
  ("Ada, di semua tipe bungalow.", "Yes, in every bungalow.")),
 (("Kamar mana yang ada air panas?", "Which rooms have hot water?"),
  ("Hanya VIP Superior Bungalow, lengkap dengan bathtub.", "Only the VIP Superior Bungalow, which also has a bathtub.")),
 (("Bisa tambah extra bed?", "Can I add an extra bed?"),
  ("Bisa, dengan biaya tambahan: maksimal 1 extra bed (3 orang per kamar), dan 2 extra bed untuk Family Superior (maksimal 8 orang).", "Yes, at extra cost: up to 1 extra bed (3 people per room), or 2 extra beds in the Family Superior (up to 8 people).")),
 (("Apakah aman untuk anak-anak?", "Is it suitable for children?"),
  ("Pantai kami landai dan aman untuk anak. Untuk keluarga besar, Family Superior Bungalow punya dua lantai dan dua kamar mandi.", "Our beach shelves gently and is safe for children. For big families, the Family Superior Bungalow has two floors and two bathrooms.")),
 (("Jam berapa matahari terbenam?", "What time is sunset?"),
  ("Sekitar 17.50–18.00 WITA, tepat di depan Pantai Sunari. Musim terbaik April sampai Desember.", "Around 5:50–6:00 pm WITA, right in front of Sunari Beach. The best season is April to December.")),
 (("Apakah ada restoran?", "Is there a restaurant?"),
  ("Bajoy Beach Resto buka 07.00–21.00 untuk tamu menginap dan 07.00–19.00 untuk tamu luar. Senja Dinner bisa dipesan sehari sebelumnya.", "Bajoy Beach Resto is open 7 am–9 pm for hotel guests and 7 am–7 pm for visitors. A Sunset Dinner can be booked a day ahead.")),
 (("Apakah ada antar-jemput?", "Do you offer transfers?"),
  ("Ada, berbayar: dari Bandara H. Aroeppala, Pelabuhan Benteng, Pelabuhan Pamatata, dan paket dari Makassar. Tarif lengkap kami kirim lewat WhatsApp.", "Yes, at extra cost: from H. Aroeppala Airport, Benteng Port, Pamatata Port, and packages from Makassar. We send full rates on WhatsApp.")),
 (("Aktivitas apa saja yang tersedia?", "What activities are there?"),
  ("Kayak saat senja, ayunan raksasa (gratis), snorkeling, dan tur pulau ke Gusung, Bahuluang, Polassi dan Tambolongan, serta open trip 2 hari.", "Sunset kayaking, the giant swing (free), snorkeling, and island tours to Gusung, Bahuluang, Polassi and Tambolongan, plus a 2-day open trip.")),
 (("Bagaimana cara pembayarannya?", "How do I pay?"),
  ("DP 50% lewat transfer bank untuk mengunci kamar, sisanya dibayar saat check-in. Detail lengkap ada di halaman Kebijakan Menginap.", "A 50% deposit by bank transfer secures your room, and the rest is paid at check-in. Full details are on our Stay Policies page.")),
 (("Bagaimana kalau saya batal atau ganti tanggal?", "What if I cancel or change dates?"),
  ("DP tidak dapat dikembalikan jika reservasi dibatalkan, tetapi Anda boleh mengganti tanggal menginap satu kali, sesuai ketersediaan kamar.", "The deposit is non-refundable if you cancel, but you may move your stay to new dates once, subject to availability.")),
 (("Berapa harga kamar?", "How much are the rooms?"),
  ("Tarif tergantung tanggal dan tipe kamar, jadi kami kirimkan langsung lewat WhatsApp tanpa biaya pemesanan.", "Rates depend on your dates and room type, so we send them directly on WhatsApp, with no booking fee.")),
]

# ---------------------------------------------------------------- Kebijakan
# Sumber: jawaban pemilik 13 Des 2026 (pembayaran & pembatalan) + BRAND_GUIDE §9.
# Aturan rumah (rokok, hewan, anak, jam tenang) BELUM dikonfirmasi: jangan ditambahkan.
POLICIES = [
 {"id": "pembayaran", "h": ("Reservasi & pembayaran", "Booking & payment"), "items": [
   ("Reservasi langsung lewat WhatsApp resmi kami, +62 821-8903-3044, atau formulir di beranda. Tanpa biaya pemesanan.",
    "Book directly on our official WhatsApp, +62 821-8903-3044, or through the form on the home page. There is no booking fee."),
   ("Untuk mengunci kamar, transfer <b>DP 50%</b> dari total menginap ke rekening bank yang kami kirimkan.",
    "To secure your room, transfer a <b>50% deposit</b> of the total stay to the bank account we send you."),
   ("Reservasi terkonfirmasi setelah bukti transfer DP kami terima.",
    "Your booking is confirmed once we receive proof of the deposit transfer."),
   ("<b>Sisa 50%</b> dibayar saat check-in.",
    "The <b>remaining 50%</b> is paid at check-in."),
   ("Demi keamanan, pastikan nomor rekening Anda terima dari nomor WhatsApp resmi di atas.",
    "For your safety, make sure the bank details come from the official WhatsApp number above."),
 ]},
 {"id": "pembatalan", "h": ("Pembatalan & ganti tanggal", "Cancellation & date changes"), "items": [
   ("DP <b>tidak dapat dikembalikan</b> jika reservasi dibatalkan.",
    "The deposit is <b>non-refundable</b> if you cancel."),
   ("Anda boleh <b>mengganti tanggal menginap satu kali</b>, sesuai ketersediaan kamar. DP yang sudah dibayar tetap berlaku untuk tanggal baru.",
    "You may <b>move your stay to new dates once</b>, subject to availability. Your deposit carries over to the new dates."),
   ("Kabari kami lewat WhatsApp sesegera mungkin agar pilihan tanggal masih banyak.",
    "Let us know on WhatsApp as early as you can, while more dates are still open."),
 ]},
 {"id": "check-in", "h": ("Check-in & check-out", "Check-in & check-out"), "items": [
   ("Check-in mulai <b>14.00 WITA</b>, check-out paling lambat <b>12.00 WITA</b>.",
    "Check-in from <b>2 pm WITA</b>, check-out by <b>12 pm WITA</b>."),
   ("Ingin datang lebih awal atau pulang lebih sore? Tanyakan dulu lewat WhatsApp, kami bantu sesuai ketersediaan.",
    "Would you like to arrive early or leave later? Ask us on WhatsApp and we'll help if the room is free."),
 ]},
 {"id": "kamar", "h": ("Kamar, sarapan & extra bed", "Rooms, breakfast & extra beds"), "items": [
   ("Standard, VIP Standard, Superior dan VIP Superior Bungalow untuk 2 orang. Family Superior Bungalow untuk 6 orang.",
    "Standard, VIP Standard, Superior and VIP Superior Bungalows sleep 2. The Family Superior Bungalow sleeps 6."),
   ("Extra bed tersedia dengan biaya tambahan: maksimal 1 per kamar (3 orang), dan 2 untuk Family Superior (8 orang).",
    "Extra beds are available at extra cost: up to 1 per room (3 people), or 2 in the Family Superior (8 people)."),
   ("Sarapan di Bajoy Beach Resto sudah termasuk di semua tipe kamar.",
    "Breakfast at Bajoy Beach Resto is included with every room type."),
 ]},
]
POLICY_NOTE = ("Ketentuan ini berlaku untuk reservasi langsung lewat WhatsApp. Pemesanan lewat agen perjalanan online mengikuti ketentuan di platform tersebut.",
               "These terms apply to bookings made directly on WhatsApp. Bookings through online travel agents follow that platform's terms.")

# ---------------------------------------------------------------- Tentang
# Sumber: brand/BRAND_GUIDE.md §1–2 (cerita, visi, misi, nilai inti).
VALUES = [
 (("Tenang", "Calm"), ("Pantai yang belum ramai, taman yang teduh, dan waktu yang berjalan pelan.", "An uncrowded beach, a shady garden, and time that moves slowly.")),
 (("Hangat", "Warm"), ("Kami menyambut seperti tuan rumah di pulau: ramah, santai, apa adanya.", "We welcome you like island hosts: friendly, relaxed and down to earth.")),
 (("Segar & Tropis", "Fresh & Tropical"), ("Laut toska di siang hari, kelapa dan bougenvil di taman, angin laut di teras.", "A turquoise sea by day, palms and bougainvillea in the garden, a sea breeze on the terrace.")),
 (("Lokal", "Local"), ("Rasa, budaya, dan warga Selayar menjadi bagian dari cerita menginap Anda.", "Selayar's flavours, culture and people become part of your stay.")),
 (("Lestari", "Sustainable"), ("Pantai dan terumbu karang di depan kami harus tetap indah untuk tamu berikutnya.", "The beach and reef in front of us should stay beautiful for the next guests.")),
]
MISSION = [
 ("Menghadapkan bungalow, restoran, dan area santai ke arah matahari terbenam.", "Facing our bungalows, restaurant and lounging spots towards the sunset."),
 ("Menjadikan senja sebagai ritual harian.", "Making the sunset a daily ritual."),
 ("Mengangkat budaya, kuliner, dan warga lokal Selayar.", "Celebrating Selayar's culture, food and people."),
 ("Menjaga pantai dan terumbu karang tetap lestari.", "Keeping the beach and coral reef healthy."),
]
