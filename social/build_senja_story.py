"""Story Instagram "Senja di SunaRi", 28 frame untuk 4-31 Desember 2026 (1080x1920, satu story per hari).
Tata letak editorial sama dengan seri siang. Jam terbenam dihitung astronomis untuk Pantai Sunari (6.13 LS, 120.47 BT, WITA).
Run: python3 social/build_senja_story.py && node social/render_senja_story.js && python3 social/export_senja_story.py
-> social/senja-story/ (PNG 2x) dan social/senja-story/upload/ (JPG 1080x1920 siap upload)"""
from PIL import Image, ImageEnhance, ImageOps
import pathlib, math, datetime as dt
H = pathlib.Path(__file__).resolve().parent
R = H.parent / "assets/photos"
G = R / "graded"
LAT, LON = -6.13, 120.47
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]


def sunset_min(d):
    g = 2 * math.pi / 365 * (d.timetuple().tm_yday - 1)
    eot = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g) - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    dec = 0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g) + 0.000907 * math.sin(2 * g) - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g)
    ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(math.radians(LAT)) * math.cos(dec)) - math.tan(math.radians(LAT)) * math.tan(dec)))
    return round(720 - 4 * (LON - ha) - eot + 480)


def grade_senja(src):
    """Grading senja ringan: foto senja sudah kuat warnanya, cukup kontras dan saturasi tipis."""
    dst = G / ("senjastory__" + src.replace("/", "__"))
    im = ImageOps.exif_transpose(Image.open(R / src)).convert("RGB")
    im = ImageEnhance.Contrast(im).enhance(1.04)
    im = ImageEnhance.Color(im).enhance(1.04)
    im.save(dst, quality=96, subsampling=0)
    return "../assets/photos/graded/" + dst.name


F = [
    # (tanggal, foto, posisi, kata suasana, label kiri, baris 1, baris 2, soft selling, label kanan)
    ("4", "29-dua-kursi-menghadap-senja.jpg", "50% 50%", "berdua.", "Pantai SunaRi", "Dua kursi menghadap laut,", "menunggu matahari turun pelan-pelan.", "Sore di SunaRi cukup duduk di sini. Kursinya sudah kami siapkan.", "Kursi pantai"),
    ("5", "03-kayak-matahari-merah.jpg", "50% 50%", "merah.", "Kayak senja", "Matahari merah di cakrawala,", "kayak meluncur di jalurnya.", "Kayak bisa dipakai sore hari, pas matahari mulai turun.", "Pantai depan resort"),
    ("6", "20-payung-lampu-gantung.jpg", "50% 50%", "hangat.", "Tepi pantai", "Lampu gantung mulai menyala,", "meja di bawah payung menunggu tamu.", "Mau makan malam di tepi pantai? Pesan tempat lewat WhatsApp.", "Makan malam"),
    ("7", "24-pohon-tepi-pantai-senja.jpg", "50% 50%", "tenang.", "Pantai SunaRi", "Ranting kering, laut keemasan,", "sore yang tidak minta apa-apa.", "Butuh sore yang sepi? Datang saja ke Selayar.", "Pohon tepi pantai"),
    ("8", "42-teras-bingkai-daun-1744.jpg", "50% 50%", "menepi.", "Teras bungalow", "Dari teras, senja dibingkai daun,", "tidak perlu jalan jauh.", "Senja bisa dinikmati dari teras bungalow, sambil minum teh.", "Senja dari teras"),
    ("9", "17-kayak-berdua.jpg", "50% 50%", "mendayung.", "Kayak berdua", "Mendayung berdua,", "matahari tinggal sejengkal lagi.", "Ajak pasanganmu, kayak untuk dua orang juga ada.", "Aktivitas sore"),
    ("10", "14-daun-matahari-story.jpg", "50% 50%", "jingga.", "Pantai SunaRi", "Daun ketapang dan matahari jingga,", "dilihat dari bawah pohon.", "Ambil kursi, cari bayangan pohon, lalu tunggu jam enam.", "Di bawah pohon"),
    ("11", "54-payung-lampu-matahari-1751.jpg", "50% 50%", "santap.", "Bajoy Beach Resto", "Makan malam dimulai,", "sebelum matahari benar-benar hilang.", "Meja di tepi pantai cepat penuh saat senja. Pesan dulu lewat WhatsApp.", "Makan senja"),
    ("12", "72-ayunan-di-antara-kelapa.jpg", "62% 50%", "berayun.", "Ayunan kelapa", "Ayunan di antara pohon kelapa,", "langit pelan-pelan berganti warna.", "Ayunan ini jadi tempat foto favorit tamu menjelang senja.", "Spot foto"),
    ("13", "50-meja-dua-gelas-bawah-daun-1752.jpg", "50% 50%", "bersulang.", "Pantai SunaRi", "Dua gelas di meja kayu,", "matahari merah di ujung laut.", "Minumannya bisa dipesan dari resto, diantar ke meja pantai.", "Minum sore"),
    ("14", "57-matahari-cakrawala-emas-1753.jpg", "50% 50%", "emas.", "Pantai SunaRi", "Langit emas dari ujung ke ujung,", "laut ikut berkilau.", "Senja di Selayar jarang mengecewakan. Datang dan lihat sendiri.", "Cakrawala"),
    ("15", "52-pohon-kelapa-bungalow-1747.jpg", "50% 50%", "libur.", "Bungalow SunaRi", "Pohon kelapa, atap bungalow,", "langit sore yang merah muda.", "Akhir Desember mulai ramai. Kabari kami kalau mau ikut menginap.", "Libur akhir tahun"),
    ("16", "63-kayak-single-jalur-cahaya-1748.jpg", "50% 50%", "sendiri.", "Kayak senja", "Satu kayak di jalur cahaya,", "air tenang sampai ke cakrawala.", "Mendayung sendirian di sore hari ternyata menenangkan.", "Jalur cahaya"),
    ("17", "07-payung-kursi-pantai.jpg", "50% 50%", "duduk.", "Tepi pantai", "Payung, kursi, lampu kecil,", "semuanya menghadap ke barat.", "Duduk di sini sambil menunggu senja, pesananmu diantar ke meja.", "Menghadap barat"),
    ("18", "55-taman-bougenvil-kelapa-1748.jpg", "50% 50%", "mekar.", "Taman SunaRi", "Bougenvil di taman,", "matahari turun di balik kelapa.", "Jalan sore keliling taman dulu sebelum makan malam.", "Taman sore"),
    ("19", "69-meja-berdua-matahari-merah.jpg", "50% 50%", "bercerita.", "Bajoy Beach Resto", "Meja untuk berdua,", "matahari merah jadi latarnya.", "Mau makan malam berdua di tepi pantai? Kabari kami, mejanya kami siapkan.", "Makan berdua"),
    ("20", "74-matahari-menyentuh-laut-kapal.jpg", "50% 50%", "tenggelam.", "Pantai SunaRi", "Matahari menyentuh laut,", "kapal nelayan pulang pelan.", "Momen ini cuma beberapa menit. Datang lebih awal supaya tidak terlewat.", "Detik terakhir"),
    ("21", "28-matahari-di-bawah-daun.jpg", "50% 50%", "teduh.", "Pantai SunaRi", "Matahari bulat di bawah daun,", "sore yang teduh dan lambat.", "Bawa buku, duduk di bawah pohon, biarkan hari selesai sendiri.", "Sore lambat"),
    ("22", "75-afterglow-dua-sahabat.jpg", "50% 50%", "bersahabat.", "Pantai SunaRi", "Langit masih merah muda,", "obrolan belum selesai.", "Liburan bareng sahabat lebih seru kalau senjanya seperti ini.", "Afterglow"),
    ("23", "36-jalan-setapak-taman-golden.jpg", "50% 50%", "berjalan.", "Taman SunaRi", "Jalan setapak menuju pantai,", "cahaya emas di sela kelapa.", "Dari bungalow ke pantai cuma beberapa langkah.", "Jalan setapak"),
    ("24", "64-kayak-double-bawah-matahari-1750.jpg", "50% 50%", "", "Kayak senja", "Senja di malam Natal,", "laut tenang, hati juga.", "Selamat merayakan malam Natal bersama orang-orang tersayang.", "Malam Natal"),
    ("25", "33-payung-kelapa-senja-1749.jpg", "50% 50%", "", "Pantai SunaRi", "Senja di hari Natal,", "hangatnya seperti di rumah.", "Selamat Natal dari kami di Pantai Sunari, Selayar.", "Hari Natal"),
    ("26", "79-meja-kayak-golden-hour.jpg", "50% 50%", "santai.", "Pantai SunaRi", "Botol minum di meja,", "kayak menunggu di pasir.", "Mau mendayung atau cukup duduk, sore ini terserah kamu.", "Golden hour"),
    ("27", "23-pohon-meranggas-senja.jpg", "50% 50%", "hening.", "Pantai SunaRi", "Pohon meranggas di tepi pantai,", "langit oranye di belakangnya.", "Minggu sore yang pelan, sebelum kembali ke rutinitas.", "Pohon senja"),
    ("28", "77-ayunan-siluet-dekat.jpg", "50% 50%", "lepas.", "Ayunan pantai", "Duduk di ayunan,", "kaki menggantung di atas pasir.", "Ayunan di tepi pantai boleh dipakai tamu kapan saja.", "Spot foto"),
    ("29", "81-resto-tirai-senja.jpg", "50% 50%", "berkumpul.", "Bajoy Beach Resto", "Tirai resto tersibak angin,", "cahaya senja masuk ke meja.", "Makan malam di Bajoy Beach Resto, menghadap laut.", "Resto tepi pantai"),
    ("30", "37-afterglow-kayak-pelampung-1814.jpg", "50% 50%", "redup.", "Pantai SunaRi", "Matahari sudah turun,", "langit masih menyisakan warna.", "Mau tutup tahun di Selayar? Tanya ketersediaan kamar lewat WhatsApp.", "Afterglow"),
    ("31", "35-matahari-cakrawala-1751.jpg", "50% 50%", "", "Pantai SunaRi", "Senja terakhir di 2026,", "terima kasih sudah singgah.", "Tempat senja pulang. Sampai jumpa di 2027.", "Senja terakhir 2026"),
]

TITLE = {"24": 'Malam<br><em>Natal.</em>', "25": 'Selamat<br><em>Natal.</em>', "31": 'Senja<br><em>terakhir.</em>'}
ZOOM = {}
BOW = {}
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500;1,600&family=Montserrat:wght@500;600;700;800&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#5A3E31;color:#FBF4EC}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.sh{text-shadow:0 2px 6px rgba(30,18,10,.5),0 4px 26px rgba(30,18,10,.55)}
.ed .ge{position:absolute;left:0;right:0;top:0;height:1250px;background:linear-gradient(180deg,rgba(52,34,24,.52),rgba(52,34,24,.36) 60%,rgba(52,34,24,0))}
.ed .gf{position:absolute;left:0;right:0;bottom:0;height:760px;background:linear-gradient(0deg,rgba(52,34,24,.72),rgba(52,34,24,.5) 45%,rgba(52,34,24,0))}
.ed .nv{position:absolute;top:250px;left:150px;right:150px;display:flex;align-items:center;gap:84px;font-weight:700;font-size:27px}
.ed .nv .on{color:#FDB15D;position:relative}.ed .nv .on:after{content:"";position:absolute;left:0;right:0;bottom:-10px;height:2px;background:#FDB15D}
.ed .nv .dots{margin-left:auto;letter-spacing:.08em;font-size:30px}
.ed .ht{position:absolute;top:372px;left:166px;font-weight:600;font-size:24px;letter-spacing:.2em}
.ed .bx{position:absolute;top:416px;left:124px;width:156px;height:404px;background:rgba(251,244,236,.2);border-left:2px solid rgba(253,177,93,.85)}
.ed .tt{position:absolute;top:450px;left:168px;font-family:'Playfair Display',serif;font-weight:500;font-size:100px;line-height:1.04;letter-spacing:-.005em}
.ed .tt em{font-style:italic;color:#FDB15D}
.ed .bo{position:absolute;top:694px;left:172px;right:96px;font-weight:500;font-size:26px;line-height:1.55}.ed .bo div{text-wrap:balance}
.ed .r1,.ed .r2{position:absolute;left:150px;right:150px;display:flex;justify-content:space-between;align-items:flex-end}
.ed .r1{top:905px}.ed .r2{top:1040px}
.ed .ic{width:34px;height:34px;display:block;margin-bottom:10px}
.ed .r1 b{font-weight:800;font-size:27px;letter-spacing:.02em}
.ed .rt{text-align:right}.ed .rt small{display:block;font-weight:500;font-size:25px;margin-bottom:4px}
.ed .r2 div{font-weight:500;font-size:25px;line-height:1.3}
.ed .cta{position:absolute;left:0;right:0;bottom:362px;display:flex;flex-direction:column;align-items:center;gap:10px}
.ed .cta span{font-weight:700;font-size:20px;letter-spacing:.3em;text-transform:uppercase}
.ed .cta b{font-family:'Playfair Display',serif;font-weight:500;font-size:44px;color:#FDB15D}
.ed.lo .nv{top:150px}.ed.lo .cta{bottom:200px}
.ed .cta i{font-style:normal;font-weight:500;font-size:22px;letter-spacing:.06em}
"""
CAL = ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="#FBF4EC" stroke-width="1.8"><rect x="3" y="5" width="18" height="16" rx="2"/>'
       '<path d="M3 10h18M8 3v4M16 3v4" stroke-linecap="round"/></svg>')


def split2(t):
    w = t.split()
    if len(w) < 2:
        return t, ""
    k = min(range(1, len(w)), key=lambda k: abs(len(" ".join(w[:k])) - len(" ".join(w[k:]))))
    return " ".join(w[:k]), " ".join(w[k:])


T = []
for d, img, pos, mood, lb, a, b, ss, badge in F:
    day = dt.date(2026, 12, int(d)); hari = HARI[day.weekday()]
    sm = sunset_min(day); jam = f"{sm // 60:02d}.{sm % 60:02d}"
    src = grade_senja("senja/" + img)
    l1, l2 = split2(lb); b1, b2 = split2(badge)
    title = TITLE.get(d, f"{hari}<br><em>{mood}</em>")
    T.append(f'''<div class="s ed lo" id="senja-{int(d):02d}des"><img class="bg" src="{src}" style="object-position:{pos};{ZOOM.get(d, '')}" alt="">
  <div class="ge"></div><div class="gf"></div>
  <div class="sh"><div class="nv"><span>pagi</span><span>siang</span><span class="on">senja</span><span class="dots">•••</span></div>
  <div class="ht">#senjadisunari</div></div><div class="bx"></div>
  <div class="sh"><div class="tt">{title}</div>
  <div class="bo" style="{BOW.get(d, '')}"><div>{a} {b}</div><div>{ss}</div></div>
  <div class="r1"><div>{CAL}<b>{day:%d/%m/%Y}</b></div><div class="rt"><small>{hari.lower()}, terbenam</small><b>{jam} WITA</b></div></div>
  <div class="r2"><div>{l1}<br>{l2}</div><div class="rt">{b1}<br>{b2}</div></div>
  <div class="cta"><span>Reservasi WA</span><b>0821-8903-3044</b><i>Pantai Sunari · Selayar</i></div></div></div>''')
(H / "senja_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T), "frames")
