"""IDE-042 "Jalan Batu di Taman SunaRi" — gaya seri "Surat dari Pantai SunaRi" (acuan: postingan akun, dikirim pemilik 2026-12-21):
foto besar berbingkai tipis di atas, nomor slide di pojok foto, kicker spasi lebar, judul Playfair dengan bagian miring
warna driftwood, isi Montserrat, footer garis + titik coral "SURAT DARI PANTAI SUNARI" dan "GESER →".
Menulis carousel.html (feed 8 slide 1080x1350) dan ../2026-12-21-taman-jalan-batu-story/story.html (story 7 frame 1080x1920).
Jalankan dari konten-system/:
  python3 output/2026-12-21-taman-jalan-batu/build.py
  python3 scripts/render_hq.py output/2026-12-21-taman-jalan-batu/carousel.html output/2026-12-21-taman-jalan-batu/ig --ukuran 1080x1350
  python3 scripts/render_hq.py output/2026-12-21-taman-jalan-batu-story/story.html output/2026-12-21-taman-jalan-batu-story/ig --ukuran 1080x1920
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
HS = H.parent / "2026-12-21-taman-jalan-batu-story"
sys.path.insert(0, str(KS / "scripts"))
import warna, ilustrasi

F = "../assets/photos/"
WA = "0821-8903-3044"
WA_SVG = '<svg viewBox="0 0 32 32" fill="#fff"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'


def foto(dir_, rel, w, h, fx=.5, fy=.5, kotak=None):
    ed = dir_ / "edit"; ed.mkdir(exist_ok=True)
    p = KS / rel
    out = ed / f"{p.stem}-{w}x{h}.jpg"
    if not out.exists():
        im = warna.buka_srgb(p)
        if kotak:
            W0, H0 = im.size
            im = im.crop((int(kotak[0] * W0), int(kotak[1] * H0), int(kotak[2] * W0), int(kotak[3] * H0)))
        warna.simpan(warna.jernihkan(warna.perkecil(im, (w * 2, h * 2), (fx, fy)), .3), out, 92)
    return f"edit/{out.name}"


TANPA_CAP = (0, 0, 1, .9)            # taman/02 punya cap tanggal di bawah: dipotong
# (kicker, judul, isi, foto, fx, fy, kotak)
FEED = [
    ("Seri taman", 'Ada taman<br><i>tepat di depan pintu.</i>', "Ikuti jalan batunya pelan-pelan. Geser.",
     F + "vip-superior-bungalow/01-eksterior-a-frame.jpg", .55, .5, None),
    ("Pelan-pelan saja", 'Liburan tak harus <i style="white-space:nowrap">ke mana-mana.</i>', "Kadang cukup turun dari teras, lalu lihat sekeliling.",
     F + "taman/03-taman-dari-teras-bungalow.jpg", .5, .5, None),
    ("Jalan batu", 'Berkelok <i>di bawah kamboja.</i>', "Daunnya menaungi setiap langkahmu.",
     F + "taman/06-jalan-setapak-kamboja.jpg", .55, .5, None),
    ("Warna di kiri-kanan", 'Bougenvil <i>merah muda.</i>', "Menyala di sepanjang taman. Siapkan kameramu.",
     F + "taman/02-bungalow-bougainvillea.jpg", .5, .4, TANPA_CAP),
    ("Tempat singgah", 'Meja kayu <i>di bawah kamboja.</i>', "Duduk, baca buku, selama kamu mau.",
     F + "taman/08-meja-taman-kamboja-a.jpg", .45, .5, None),
    ("Menjelang sore", 'Cahaya sore <i>di sela kelapa.</i>', "Jalan yang sama, warna yang berbeda.",
     F + "senja/36-jalan-setapak-taman-golden.jpg", .5, .45, None),
    ("Setelah gelap", 'Taman <i>berganti wajah.</i>', "Bougenvil di bawah cahaya bulan.",
     F + "malam/19-taman-bulan-jembatan.jpg", .5, .5, None),
    ("Sampai jumpa di taman", 'Pelan-pelan saja. <i>Tamannya tidak <span style="white-space:nowrap">ke mana-mana.</span></i>', "Simpan untuk liburanmu.<br>Tag orang yang mau kamu ajak.",
     F + "taman/11-meja-taman-dahan-kamboja.jpg", .4, .5, None),
]
STORY = [
    FEED[0][:4] + (.55, .5, None),
    FEED[2],
    FEED[3],
    ("Jawab dulu", 'Duduk di sini, <i>atau jalan terus?</i>', "Pilih di polling.",
     F + "taman/08-meja-taman-kamboja-a.jpg", .45, .5, None),
    FEED[5],
    FEED[6],
    ("Sampai jumpa di taman", 'Pelan-pelan saja. <i>Tamannya tidak <span style="white-space:nowrap">ke mana-mana.</span></i>', "Simpan untuk liburanmu.<br>Tag orang yang mau kamu ajak.",
     F + "taman/12-meja-taman-portrait.jpg", .5, .45, None),
]

CSS = """
@font-face{font-family:Playfair;src:url(../../brand/fonts/playfair-display-latin-400-normal.woff2)}
@font-face{font-family:Playfair;font-style:italic;src:url(../../brand/fonts/playfair-display-latin-400-italic.woff2)}
@font-face{font-family:Montserrat;font-weight:400;src:url(../../brand/fonts/montserrat-latin-400-normal.woff2)}
@font-face{font-family:Montserrat;font-weight:500;src:url(../../brand/fonts/montserrat-latin-500-normal.woff2)}
@font-face{font-family:Montserrat;font-weight:600;src:url(../../brand/fonts/montserrat-latin-600-normal.woff2)}
@font-face{font-family:Montserrat;font-weight:700;src:url(../../brand/fonts/montserrat-latin-700-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{background:#ccc}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Montserrat;color:#5A3E31;
   background:radial-gradient(120% 80% at 50% 0%,#FCF8F2 0%,#F7EFE4 70%,#F3E9DC 100%);margin-bottom:20px}
.grain{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;mix-blend-mode:multiply;opacity:.55;pointer-events:none}
.bingkai{position:absolute;left:34px;right:34px;padding:12px;background:#FFFDF8;border:1px solid rgba(166,124,100,.22);
         box-shadow:0 24px 46px -26px rgba(74,51,40,.55),0 2px 6px rgba(74,51,40,.08)}
.bingkai img{display:block;width:100%;height:100%;object-fit:cover}
.bingkai:after{content:"";position:absolute;inset:24px;border:1px solid rgba(255,253,248,.55);pointer-events:none}
.no{position:absolute;right:40px;top:30px;color:#FFFDF8;font-family:Playfair;font-style:italic;font-size:30px;letter-spacing:.04em;
    padding:2px 16px 4px;border-radius:999px;background:rgba(40,26,18,.38);text-shadow:0 1px 3px rgba(0,0,0,.5)}
.no b{font-weight:400;opacity:.75;font-size:24px}
.kicker{display:flex;align-items:center;gap:16px;font-weight:600;font-size:23px;letter-spacing:.3em;text-transform:uppercase;color:#7A5A48}
.kicker:before{content:"";width:40px;height:2px;background:#FF8A5C;border-radius:2px}
.judul{font-family:Playfair;font-size:68px;line-height:1.08;color:#3F2B22;margin-top:14px;letter-spacing:-.005em}
.judul i{color:#B0785A}
.isi{font-size:30px;line-height:1.55;font-weight:400;color:#6B4E3F;margin-top:14px}
.teks{position:absolute;left:46px;right:46px}
.hook .judul{font-size:80px}
.st .judul{font-size:70px}
.st .isi{font-size:34px}
.foot{position:absolute;left:46px;right:46px;border-top:1px solid rgba(166,124,100,.3);padding-top:24px;
      display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:20px;letter-spacing:.28em;color:#A67C64}
.foot .dot{display:inline-block;width:12px;height:12px;border-radius:50%;background:#FF8A5C;margin-right:16px;vertical-align:1px;
           box-shadow:0 0 0 5px rgba(255,138,92,.18)}
.wa{display:inline-flex;align-items:center;gap:14px;background:#FF8A5C;color:#fff;font-weight:600;font-size:30px;letter-spacing:.02em;
    padding:17px 34px;border-radius:999px;box-shadow:0 12px 24px -12px rgba(192,89,44,.7)}
.wa svg{width:34px;height:34px}
"""


def wa_pil():
    return f'<span class="wa">{WA_SVG}WhatsApp {WA}</span>'


def kartu(dir_, item, no, total, tinggi, foto_h, teks_y, foot_y, akhir=False, wa=False, wa_y=None, story=False):
    kicker, judul, isi, f, fx, fy, kotak = item
    src = foto(dir_, f, 1012 - 23, foto_h - 23, fx, fy, kotak)
    kanan = "SIMPAN &amp; BAGIKAN" if akhir else ("KETUK &rarr;" if story else "GESER &rarr;")
    nomor = f'<div class="no">{no:02d} <b>/ {total:02d}</b></div>' if no else ""
    h = (f'<img class="grain" src="../_ilustrasi/kertas-1080-1920-grain.jpg" alt="">'
         f'<div class="bingkai" style="top:34px;height:{foto_h}px"><img src="{src}" alt="">{nomor}</div>'
         f'<div class="teks" style="top:{teks_y}px"><div class="kicker">{kicker}</div>'
         f'<div class="judul">{judul}</div><div class="isi">{isi}</div></div>')
    if wa:
        h += f'<div style="position:absolute;left:46px;top:{wa_y}px">{wa_pil()}</div>'
    h += f'<div class="foot" style="top:{foot_y}px"><span><span class="dot"></span>SURAT DARI PANTAI SUNARI</span><span>{kanan}</span></div>'
    kls = "s" + (" st" if story else "") + (" hook" if no == 1 else "")
    return f'<div class="{kls}" style="height:{tinggi}px">{h}</div>'


def halaman(isi):
    return '<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>' + isi + '</body></html>'


# FEED 1080x1350: foto 34..934, teks mulai 972, footer 1262
feed = []
for n, it in enumerate(FEED, 1):
    akhir = n == len(FEED)
    if akhir:   # CTA: foto sedikit lebih pendek agar judul 2 baris + isi + WhatsApp muat
        feed.append(kartu(H, it, n, len(FEED), 1350, 700, 768, 1262, akhir=True, wa=True, wa_y=1150))
    elif n in (1, 2):   # judul 2 baris: foto sedikit lebih pendek supaya teks bernapas
        feed.append(kartu(H, it, n, len(FEED), 1350, 830, 900, 1262))
    else:
        feed.append(kartu(H, it, n, len(FEED), 1350, 900, 972, 1262))
(H / "carousel.html").write_text(halaman("".join(feed)))

# STORY 1080x1920: foto 34..1084, teks 1122, WhatsApp 1494, footer 1620 (±250 px bawah kosong)
story = []
for n, it in enumerate(STORY, 1):
    akhir = n == len(STORY)
    story.append(kartu(HS, it, 0, 0, 1920, 1050, 1122, 1620, akhir=akhir, wa=True, wa_y=1494, story=True))
HS.mkdir(exist_ok=True)
(HS / "story.html").write_text(halaman("".join(story)))
print(len(feed), "slide feed,", len(story), "frame story")
