"""IDE-049 "Mendung bukan berarti senja batal": edukasi kenapa langit senja jingga & cara membaca awan.
Gaya seri "Surat dari Pantai SunaRi" (sama dengan 2026-12-21-taman-jalan-batu). Sumber: lihat CATATAN.md.
Jalankan dari konten-system/: python3 output/2026-12-23-edukasi-langit-senja/build.py lalu scripts/render_hq.py.
"""
import math, pathlib, random, sys
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
HS = H.parent / "2026-12-23-edukasi-langit-senja-story"
sys.path.insert(0, str(KS / "scripts"))
import warna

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



def diagram(dir_, w, h):
    """Jalur cahaya siang (pendek) vs senja (panjang) menembus lapisan udara. Bukan skala sebenarnya."""
    R, T = 900, 105
    X, Y = 640, int(h * .70)
    cy = Y + R
    masuk = X - math.sqrt((R + T) ** 2 - R ** 2)
    atas = Y - T
    acak = random.Random(4)
    titik = ""
    for k in range(34):
        x = masuk + 14 + (X - masuk - 60) * (k + acak.random()) / 34
        dy = acak.choice((-1, 1)) * acak.uniform(20, 62)
        batas = cy - math.sqrt(max(0, (R + T) ** 2 - (x - X) ** 2)) + 12
        tanah = cy - math.sqrt(max(0, R ** 2 - (x - X) ** 2)) - 10
        y = min(max(Y - 12 + dy, batas), tanah)
        titik += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{acak.uniform(4, 7.5):.1f}" fill="#3E86B8" opacity=".85"/>'
    for k in range(5):
        titik += f'<circle cx="{X + acak.choice((-1, 1)) * acak.uniform(20, 46):.0f}" cy="{atas + 14 + k * 15}" r="5" fill="#3E86B8" opacity=".85"/>'
    sinar = "".join(f'<line x1="{X}" y1="{h*.17:.0f}" x2="{X}" y2="{h*.17-96:.0f}" transform="rotate({a} {X} {h*.17:.0f})"/>' for a in range(0, 360, 30))
    ys = h * .17
    return f'''<svg viewBox="0 0 {w} {h}" font-family="Montserrat" font-weight="600" fill="#3F2B22">
<defs><linearGradient id="lg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#FDF3E3"/><stop offset="1" stop-color="#FBD9B5"/></linearGradient>
<linearGradient id="jl" gradientUnits="userSpaceOnUse" x1="{masuk:.0f}" x2="{X}" y1="0" y2="0"><stop offset="0" stop-color="#FFD98A"/><stop offset=".5" stop-color="#FF9F55"/><stop offset="1" stop-color="#E8532B"/></linearGradient></defs>
<rect width="{w}" height="{h}" fill="url(#lg)"/>
<circle cx="{X}" cy="{cy}" r="{R+T}" fill="#CFE3EC"/><circle cx="{X}" cy="{cy}" r="{R}" fill="#A67C64"/>
<circle cx="{X}" cy="{cy}" r="{R-10}" fill="#5A3E31"/>
<g stroke="#FDB15D" stroke-width="5" stroke-linecap="round">{sinar}</g><circle cx="{X}" cy="{ys:.0f}" r="66" fill="#FDB15D" stroke="#FDF3E3" stroke-width="12"/>
<line x1="{X}" y1="{ys+108:.0f}" x2="{X}" y2="{Y-42}" stroke="#FFC766" stroke-width="13" stroke-linecap="round"/>
<circle cx="74" cy="{Y-12}" r="66" fill="#FF8A5C" stroke="#FDF3E3" stroke-width="12"/>
<line x1="152" y1="{Y-12}" x2="{masuk:.0f}" y2="{Y-12}" stroke="#FFD98A" stroke-width="13" stroke-linecap="round"/>
<rect x="{masuk:.0f}" y="{Y-18.5}" width="{X-masuk-22:.0f}" height="13" rx="6" fill="url(#jl)"/>
{titik}
<g transform="translate({X},{Y})" fill="#3F2B22"><circle cx="0" cy="-34" r="11"/><path d="M-11 4 V-14 a11 11 0 0 1 22 0 V4z"/></g>
<text x="{X+118}" y="{ys-4:.0f}" font-size="34">Siang</text><text x="{X+118}" y="{ys+34:.0f}" font-size="26" font-weight="500">jalur pendek</text>
<text x="34" y="{Y-168}" font-size="34">Senja</text><text x="34" y="{Y-130}" font-size="26" font-weight="500">jalur panjang</text>
<text x="{w-26}" y="{Y-66}" font-size="26" fill="#2E6286" text-anchor="end">lapisan udara</text>
<g fill="#FBF4EC"><text x="{X}" y="{Y+66}" font-size="28" text-anchor="middle">Kamu, di tepi pantai</text>
<circle cx="{X-196}" cy="{Y+128}" r="9" fill="#7DBBE0"/><text x="{X-174}" y="{Y+137}" font-size="25" font-weight="500">= cahaya biru yang tersebar</text></g></svg>'''


BABAK = [("Golden hour", "40 menit sebelum terbenam", "senja/44-dua-kayak-emas-1743.jpg", .5, .75),
         ("Terbenam", "Desember: 18.01–18.15", "senja/35-matahari-cakrawala-1751.jpg", .5, .55),
         ("Afterglow", "±20 menit setelahnya", "senja/75-afterglow-dua-sahabat.jpg", .5, .5, (0, .38, .68, .97)),
         ("Blue hour", "Setelah afterglow", "senja/38-blue-hour-kayak-1815.jpg", .5, .6)]


def babak(dir_, w, h):
    cw, ch = (w - 10) // 2, (h - 10) // 2
    return '<div class="babak">' + "".join(
        f'<div><img src="{foto(dir_, F + f, cw, ch, fx, fy, *k)}" alt=""><p><b>{n}</b>{t}</p></div>' for n, t, f, fx, fy, *k in BABAK) + "</div>"


JINGGA = ("Kenapa begitu?", 'Kenapa senja <i>berwarna jingga?</i>', "Cahaya menembus udara lebih jauh. Birunya tersebar, jingganya sampai ke matamu.", diagram, 0, 0, None)
LAYAR = ("Tanda baik 1", 'Awan tipis <i>jadi layarnya.</i>', "Awan tinggi menangkap jingga, lalu memantulkannya.", F + "senja/53-afterglow-lampu-gantung-1807.jpg", .5, .42, None)
EMPAT = ("Empat babak cahaya", 'Jangan pulang <i>terlalu cepat.</i>', "Datang 30 menit sebelum matahari terbenam.", babak, 0, 0, None)
TUTUP = "Simpan untuk liburanmu.<br>Tag orang yang mau kamu ajak."
# (kicker, judul, isi, foto/fungsi, fx, fy, kotak)
FEED = [
    ("Belajar membaca langit", 'Mendung bukan berarti<br><i>senja batal.</i>', "Geser, ini cara membaca langitnya.", F + "senja/60-berdua-bawah-payung-kelapa-1753.jpg", .5, .5, None),
    JINGGA,
    LAYAR,
    ("Tanda baik 2", 'Ada celah <i>di atas laut.</i>', "Langit terbuka di barat memberi jalan untuk cahaya.", F + "senja/57-matahari-cakrawala-emas-1753.jpg", .5, .4, None),
    ("Tanda baik 3", 'Habis hujan, <i>tunggu sebentar.</i>', "Udara lebih bersih, warna senja bisa lebih tegas.", F + "senja/74-matahari-menyentuh-laut-kapal.jpg", .5, .5, None),
    ("Jujur saja", 'Kalau awannya <i>rendah dan tebal?</i>', "Warnanya sering tertahan. Nikmati laut dan anginnya.", F + "senja/30-matahari-merah-dan-daun.jpg", .5, .6, None),
    EMPAT,
    ("Sampai jumpa di tepi pantai", 'Langit tak bisa dipesan,<br><i>tapi bisa ditunggu.</i>', TUTUP, F + "senja/59-makan-senja-payung-1810.jpg", .5, .5, None),
]
STORY = [
    FEED[0][:2] + ("Ketuk, ini cara membaca langitnya.",) + FEED[0][3:],
    ("Tebak dulu", 'Awan mana yang bikin<br><i>senja berwarna?</i>', "Jawab di kuis, lalu ketuk.", F + "senja/66-matahari-setengah-kayak-1754.jpg", .5, 1, None),
    ("Jawabannya",) + LAYAR[1:],
    JINGGA,
    EMPAT,
    FEED[7][:3] + (F + "senja/47-payung-di-antara-kelapa-1755.jpg", .5, .5, None),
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
.bingkai svg{display:block;width:100%;height:100%}
.babak{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:10px;width:100%;height:100%}
.babak>div{position:relative;overflow:hidden}
.babak p{position:absolute;left:0;right:0;bottom:0;padding:70px 24px 22px;color:#FFFDF8;font-weight:600;font-size:27px;line-height:1.3;
  background:linear-gradient(transparent,rgba(30,18,12,.82));text-shadow:0 1px 4px rgba(0,0,0,.6)}
.babak p b{display:block;font-family:Playfair;font-weight:400;font-size:44px;line-height:1.15}
.grid:after{display:none}
.sumber{font-size:22px;color:#7A5A48;margin-top:14px}
"""


def wa_pil():
    return f'<span class="wa">{WA_SVG}WhatsApp {WA}</span>'


def kartu(dir_, item, no, total, tinggi, foto_h, teks_y, foot_y, akhir=False, wa=False, wa_y=None, story=False):
    kicker, judul, isi, f, fx, fy, kotak = item
    if callable(f):
        media = f(dir_, 1012 - 26, foto_h - 26)
    else:
        media = f'<img src="{foto(dir_, f, 1012 - 26, foto_h - 26, fx, fy, kotak)}" alt="">'
    kanan = "SIMPAN &amp; BAGIKAN" if akhir else ("KETUK &rarr;" if story else "GESER &rarr;")
    nomor = f'<div class="no">{no:02d} <b>/ {total:02d}</b></div>' if no else ""
    h = (f'<img class="grain" src="../_ilustrasi/kertas-1080-1920-grain.jpg" alt="">'
         f'<div class="bingkai{" grid" if f is babak else ""}" style="top:34px;height:{foto_h}px">{media}{nomor}</div>'
         f'<div class="teks" style="top:{teks_y}px"><div class="kicker">{kicker}</div>'
         f'<div class="judul">{judul}</div><div class="isi">{isi}</div></div>')
    if wa:
        h += f'<div style="position:absolute;left:46px;top:{wa_y}px">{wa_pil()}</div>'
    h += f'<div class="foot" style="top:{foot_y}px"><span><span class="dot"></span>SURAT DARI PANTAI SUNARI</span><span>{kanan}</span></div>'
    kls = "s" + (" st" if story else "") + (" hook" if no == 1 else "")
    return f'<div class="{kls}" style="height:{tinggi}px">{h}</div>'


def halaman(isi):
    return '<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>' + isi + '</body></html>'


# FEED: slide dengan judul/isi dua baris memakai foto lebih pendek
DUA = {1: 830, 2: 830}
feed = []
for n, it in enumerate(FEED, 1):
    if n == len(FEED):
        feed.append(kartu(H, it, n, len(FEED), 1350, 700, 768, 1262, akhir=True, wa=True, wa_y=1150))
    else:
        fh = DUA.get(n, 900)
        feed.append(kartu(H, it, n, len(FEED), 1350, fh, fh + 72, 1262))
(H / "carousel.html").write_text(halaman("".join(feed)))

HS.mkdir(exist_ok=True)
story = [kartu(HS, it, 0, 0, 1920, 1050, 1122, 1620, akhir=n == len(STORY), wa=True, wa_y=1494, story=True) for n, it in enumerate(STORY, 1)]
(HS / "story.html").write_text(halaman("".join(story)))
print(len(feed), "slide feed,", len(story), "frame story")
