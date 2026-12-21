"""Carousel BERSAMBUNG (panorama) 8 slide 1080x1350: "Jalan Batu di Taman SunaRi" (IDE-042, ulang IDE-037 fokus taman).
Satu jalan batu tinta (scripts/ilustrasi.jalan_taman) mengalir melintasi semua slide; foto bulat detail bunga
terbelah tepat di sambungan slide, jadi orang terdorong menggeser. Semua foto asli SunaRi, tanpa wajah.
Jalankan dari konten-system/:
  python3 output/2026-12-21-taman-jalan-batu/build.py
  python3 scripts/render_hq.py output/2026-12-21-taman-jalan-batu/carousel.html output/2026-12-21-taman-jalan-batu/ig --ukuran 1080x1350
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
sys.path.insert(0, str(KS / "scripts"))
import warna, ilustrasi

ED = H / "edit"; ED.mkdir(exist_ok=True)
F = "../assets/photos/"
N = 8
WA = "0821-8903-3044"
WA_SVG = '<svg viewBox="0 0 32 32" fill="#fff"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'
PW, PH, PY = 860, 860, 250          # foto utama (besar, menonjol)
JY = 1110                            # atas pita jalan batu (tinggi 300, terpotong di 1350)
CD, CY = 300, 680                    # foto bulat di sambungan (diameter, pusat y)


def foto(rel, w, h, fx=.5, fy=.5, kotak=None):
    p = KS / rel
    tag = "" if kotak is None else "-" + "-".join(f"{v:.2f}" for v in kotak)
    out = ED / f"{p.stem}{tag}-{w}x{h}.jpg"
    if not out.exists():
        im = warna.buka_srgb(p)
        if kotak:
            W0, H0 = im.size
            im = im.crop((int(kotak[0] * W0), int(kotak[1] * H0), int(kotak[2] * W0), int(kotak[3] * H0)))
        warna.simpan(warna.jernihkan(warna.perkecil(im, (w * 2, h * 2), (fx, fy)), .3), out, 92)
    return f"edit/{out.name}"


# (kicker, judul, teks kolom samping, foto utama, fx, fy)
SLIDE = [
    ("Seri taman SunaRi", 'Ada taman yang menunggumu, <i>tepat di depan pintu.</i>',
     None, F + "vip-superior-bungalow/01-eksterior-a-frame.jpg", .5, .5),
    ("Pelan-pelan saja", 'Liburan tak harus <i style="white-space:nowrap">ke mana-mana.</i>',
     "Kadang cukup turun dari teras.", F + "taman/03-taman-dari-teras-bungalow.jpg", .5, .5),
    ("Jalan batu", 'Berkelok <i>di bawah pohon kamboja.</i>',
     "Daunnya menaungi langkahmu.", F + "taman/06-jalan-setapak-kamboja.jpg", .68, .5),
    ("Warna di kiri-kanan", 'Bougenvil merah muda <i>di sepanjang taman.</i>',
     "Siapkan kameramu.", F + "taman/02-bungalow-bougainvillea.jpg", .5, .28),
    ("Tempat singgah", 'Meja kayu <i>di bawah kamboja.</i>',
     "Duduk, baca buku, selama kamu mau.", F + "taman/08-meja-taman-kamboja-a.jpg", .45, .5),
    ("Menjelang sore", 'Cahaya sore <i>di sela pohon kelapa.</i>',
     "Jalan yang sama, warna yang berbeda.", F + "senja/36-jalan-setapak-taman-golden.jpg", .5, .5),
    ("Setelah gelap", 'Malam hari, <i>taman berganti wajah.</i>',
     "Bougenvil di bawah cahaya bulan.", F + "malam/19-taman-bulan-jembatan.jpg", .5, .5),
    ("Seri taman SunaRi", 'Pelan-pelan saja. <i>Tamannya tidak <span style="white-space:nowrap">ke mana-mana.</span></i>',
     None, F + "taman/11-meja-taman-dahan-kamboja.jpg", .4, .5),
]
# foto bulat detail di sambungan: (sambungan setelah slide ke-, foto, kotak potong pecahan x0,y0,x1,y1)
BULAT = [
    (1, F + "taman/07-meja-taman-bougenvil-a.jpg", (0.0, .45, .30, .85)),
    (3, F + "taman/09-meja-taman-kamboja-b.jpg", (.42, .08, .66, .40)),
    (5, F + "taman/10-meja-taman-a-frame-langit.jpg", (.72, .58, 1.0, .86)),
    (7, F + "malam/06-taman-malam-bougainvillea.jpg", (.5, .52, 1.0, .80)),
]

FRAME = "border:10px solid #FBF4EC;box-shadow:0 12px 30px rgba(90,62,49,.28)"


def slide(i):
    kicker, judul, isi, f, fx, fy = SLIDE[i]
    x0 = i * 1080
    kanan = i % 2 == 0                               # slide 1,3,5,7: foto agak ke kanan; 2,4,6,8: agak ke kiri
    akhir = i == N - 1
    pw, ph = (600, 780) if akhir else (PW, PH)
    px = 180 if kanan else 40
    h = [ilustrasi.kertas(1080, 1350)]
    h.append(f'<div style="position:absolute;left:0;top:{JY}px">{ilustrasi.jalan_taman(i, N, tanam_atas=False)}</div>')
    h.append(f'<div style="position:absolute;left:56px;right:56px;top:52px;display:flex;justify-content:space-between">'
             f'<span class="kicker" style="font-size:23px">{kicker}</span>'
             f'<span style="font-weight:600;font-size:22px;letter-spacing:.18em;color:#A67C64">{i + 1:02d} / {N:02d}</span></div>')
    h.append(f'<div class="judul" style="position:absolute;left:56px;right:56px;top:94px;font-size:{58 if i == 0 else 50 if akhir else 52}px;line-height:1.08">{judul}</div>')
    h.append(f'<img class="ph" src="{foto(f, pw - 20, ph - 20, fx, fy)}" style="left:{px}px;top:{PY}px;width:{pw}px;height:{ph}px;border-radius:24px;{FRAME}" alt="">')
    if isi:                                          # keterangan pendek di bawah foto, di sisi yang lega
        h.append(f'<div class="isi" style="position:absolute;{"right:56px;text-align:right" if kanan else "left:56px"};'
                 f'top:{PY + ph + 22}px;font-size:30px">{isi}</div>')
    if i == 0:
        h.append(f'<div class="isi" style="position:absolute;right:56px;top:{PY + ph + 22}px;font-size:30px;font-weight:700;color:#C0592C;'
                 '">Ikuti jalan batunya, geser →</div>')
    if akhir:
        kx = px + pw + 36
        h.append(f'<div style="position:absolute;left:{kx}px;right:40px;top:{PY + 40}px">'
                 '<div class="isi" style="font-size:32px">Simpan untuk liburanmu.</div>'
                 '<div class="isi" style="font-size:32px;margin-top:18px">Tag orang yang mau kamu ajak.</div>'
                 '<img src="../../../assets/logo-sunari-color.png" style="width:300px;height:auto;margin-top:44px" alt="SunaRi Beach Resort Selayar"></div>')
        h.append(f'<div style="position:absolute;left:0;right:0;top:{PY + ph + 30}px;text-align:center"><span class="wa">{WA_SVG}WhatsApp {WA}</span></div>')
    for s_, bf, kotak in BULAT:                      # foto bulat yang terbelah di sambungan kiri/kanan slide ini
        cx = s_ * 1080 - x0
        if -CD < cx < 1080 + CD:
            h.append(f'<img class="ph" src="{foto(bf, CD - 16, CD - 16, kotak=kotak)}" style="left:{cx - CD // 2}px;top:{CY - CD // 2}px;'
                     f'width:{CD}px;height:{CD}px;border-radius:50%;{FRAME}" alt="">')
    return f'<div class="s" style="{ilustrasi.LATAR}">' + "".join(h) + "</div>"

CSS = (H / "gaya.css").read_text() + "\n.judul i{color:#C0592C}\n.isi b{color:#C0592C;font-weight:700}\n"
(H / "carousel.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                                 '</style></head><body>' + "".join(slide(i) for i in range(N)) + '</body></html>')
print(N, "slide ->", H / "carousel.html")
