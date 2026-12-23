"""Carousel TikTok (photo mode) 8 slide "Cara Memotret Senja Pakai HP" (IDE-022), 1080x1920.
Versi TikTok dari output/2026-12-16-foto-senja-hp: foto penuh 9:16, teks lebih besar, satu trik per slide.
Zona aman TikTok: teks di luar ±150 px atas, ±440 px bawah (caption & nama akun), ±150 px kanan (tombol).
Fakta: data/fakta.md (30 menit sebelum terbenam, jam Desember, afterglow ±20 menit); jam foto dari KATALOG_FOTO.md / EXIF.
Ilustrasi tinta kuas: scripts/ilustrasi.py (claude-drawing-skill).
Jalankan dari konten-system/:
  python3 output/2026-12-17-foto-senja-hp-tiktok/build.py
  python3 scripts/render_hq.py output/2026-12-17-foto-senja-hp-tiktok/carousel.html output/2026-12-17-foto-senja-hp-tiktok/tiktok --ukuran 1080x1920
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
sys.path.insert(0, str(KS / "scripts"))
import warna, ilustrasi

ED = H / "edit"; ED.mkdir(exist_ok=True)
KERTAS = ilustrasi.kertas(1080, 1920)
PAPER = ilustrasi.LATAR
WA = "0821-8903-3044"
N = 8
S = []


def latar(rel, fx=.5, fy=.5):
    """Foto penuh 1080x1920; render_hq mengambil ulang dari file asli resolusi penuh (data-mentah)."""
    src = ED / (pathlib.Path(rel).stem + "-1080x1920.jpg")
    if not src.exists():
        warna.simpan(warna.jernihkan(warna.perkecil(warna.buka_srgb(KS / rel), (2160, 3840), (fx, fy)), .3), src, 92)
    return (f'<img class="bg" src="edit/{src.name}" data-mentah="{rel}" data-fx="{fx}" data-fy="{fy}" '
            'style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover" alt="">')


def potong(rel, kotak, nama):
    """Potongan resolusi penuh (tanpa diperbesar) untuk dipakai sebagai data-mentah."""
    out = ED / f"{nama}.jpg"
    if not out.exists():
        warna.simpan(warna.buka_srgb(KS / rel).crop(kotak), out, 95)
    return str(out.relative_to(KS))


ATAS = 'background:linear-gradient(180deg,rgba(30,18,10,.62) 0%,rgba(30,18,10,.42) 22%,rgba(30,18,10,0) 40%)'


def label(t, top=170):
    return (f'<div style="position:absolute;left:72px;top:{top}px;background:rgba(30,18,10,.55);color:#FBF4EC;font-weight:600;'
            f'font-size:28px;letter-spacing:.06em;padding:12px 24px;border-radius:999px">{t}</div>')


def foto_trik(no, rel, fx, fy, judul, isi, extra="", jam=None):
    return f"""<div class="s" style="background:transparent">{latar(rel, fx, fy)}
{extra}<div class="veil" style="inset:0;{ATAS}"></div>
<div class="sh" style="position:absolute;left:72px;right:150px;top:200px;color:#FBF4EC">
 <div style="display:flex;align-items:center;gap:22px"><span class="badge">{no}</span><span class="kicker" style="color:#FDB15D;font-size:28px">Trik {no} dari 5</span></div>
 <div class="judul" style="color:#FBF4EC;font-size:88px;margin-top:26px">{judul}</div>
 <div class="isi" style="color:#FBF4EC;font-size:40px;margin-top:22px">{isi}</div></div>
{label(jam, 1360) if jam else ""}</div>"""


# 01 HOOK: siluet tamu mengarahkan HP ke matahari (07 Des, 18.00)
S.append(f"""<div class="s" style="background:transparent">{latar("mentah/2026-12-senja-minggu-lalu/07des-1800-tamu-memotret-matahari.jpg", .5, .5)}
<div class="veil" style="inset:0;{ATAS}"></div>
<div class="sh" style="position:absolute;left:72px;right:150px;top:210px;color:#FBF4EC">
 <div class="kicker" style="color:#FDB15D;font-size:28px">Tips foto senja pakai HP</div>
 <div class="judul" style="color:#FBF4EC;font-size:100px;margin-top:22px;line-height:1.04">Senjanya indah,<br>di foto kok<br><i style="color:#FDB15D">biasa saja?</i></div>
 <div class="isi" style="color:#FBF4EC;font-size:42px;margin-top:26px">5 trik sederhana. Geser →</div></div>
</div>""")

# 02 PROBLEM: ilustrasi tinta kuas
masalah = ["Langit jadi putih pucat", "Matahari cuma titik terang", "Warnanya tidak seperti aslinya"]
lm = "".join(f'<div class="li" style="padding:22px 0;border-color:rgba(90,62,49,.22)"><div class="dot"></div>'
             f'<div class="isi" style="font-size:40px">{m}</div></div>' for m in masalah)
S.append(f"""<div class="s" style="{PAPER}">{KERTAS}
<div style="position:absolute;left:72px;right:150px;top:200px">
 <div class="kicker" style="font-size:28px">Pernah begini?</div>
 <div class="judul" style="margin-top:20px;font-size:88px">Di mata indah,<br><i>di layar pucat</i></div>
 <div style="margin-top:30px">{lm}</div></div>
<div style="position:absolute;left:60px;top:930px">{ilustrasi.memotret_senja(900)}</div>
</div>""")

# 03–07 TRIK
S.append(foto_trik(1, "../assets/photos/senja/39-kayak-single-samping-1753.jpg", .5, .5,
                   "Datang <i style='color:#FDB15D'>lebih awal</i>",
                   "Tiba 30 menit sebelum terbenam. Desember: sekitar 18.00–18.15.", jam="Pukul 17.53"))

S.append(f"""<div class="s" style="{PAPER}">{KERTAS}
<div style="position:absolute;left:72px;right:150px;top:200px">
 <div style="display:flex;align-items:center;gap:22px"><span class="badge">2</span><span class="kicker" style="font-size:28px">Trik 2 dari 5</span></div>
 <div class="judul" style="font-size:88px;margin-top:26px">Ketuk langit,<br><i>turunkan terang</i></div>
 <div class="isi" style="font-size:40px;margin-top:22px">Ketuk dekat matahari, lalu geser ikon matahari ke bawah. Warna lebih pekat.</div></div>
<div style="position:absolute;left:200px;top:760px">{ilustrasi.layar_hp_eksposur(600)}</div>
</div>""")

S.append(foto_trik(3, "../assets/photos/senja/40-kayak-single-belakang-a-1753.jpg", .5, .5,
                   "Biarkan <i style='color:#FDB15D'>jadi siluet</i>",
                   "Taruh orang, kayak, atau pohon di depan matahari. Biarkan gelap."))

# Trik 4: potongan foto 66 supaya cakrawala tepat di garis bantu bawah (2/3 tinggi)
p66 = potong("../assets/photos/senja/66-matahari-setengah-kayak-1754.jpg", (355, 1888, 1528, 3973), "66-cakrawala-sepertiga")
grid = ('<svg style="position:absolute;left:0;top:0" width="1080" height="1920">'
        + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="1920" stroke="#fff" stroke-width="2.5" opacity=".7"/>' for x in (360, 720))
        + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#fff" stroke-width="2.5" opacity=".7"/>' for y in (640, 1280))
        + '</svg>')
S.append(foto_trik(4, p66, .5, .5, "Nyalakan <i style='color:#FDB15D'>garis bantu</i>",
                   "Cakrawala di garis bawah dan lurus. Langitnya jadi lebih luas.", extra=grid))

S.append(foto_trik(5, "../assets/photos/senja/37-afterglow-kayak-pelampung-1814.jpg", .5, .5,
                   "Jangan <i style='color:#FDB15D'>langsung pulang</i>",
                   "Langit sering memerah lagi ±20 menit setelah matahari hilang.", jam="Pukul 18.14"))

# 08 CTA
WA_SVG = '<svg viewBox="0 0 32 32" fill="#fff"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'
S.append(f"""<div class="s" style="background:transparent">{latar("../assets/photos/senja/44-dua-kayak-emas-1743.jpg", .5, .5)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(30,18,10,.72) 0%,rgba(30,18,10,.6) 45%,rgba(30,18,10,.25) 70%,rgba(30,18,10,.1) 100%)"></div>
<div class="sh" style="position:absolute;left:72px;right:72px;top:230px;text-align:center;color:#FBF4EC">
 <img src="../../../assets/logo-sunari-color-dark.png" style="width:240px;height:auto;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))" alt="SunaRi Beach Resort Selayar">
 <div class="judul" style="color:#FBF4EC;font-size:78px;margin-top:40px">Simpan dulu,<br>praktikkan</div>
 <div class="judul" style="color:#FDB15D;font-size:84px;font-style:italic;margin-top:6px">di senja berikutnya.</div>
 <div style="margin:40px auto 34px;width:260px;height:2px;background:#FDB15D"></div>
 <div class="isi" style="font-size:40px">Simpan untuk liburanmu.<br>Tag orang yang mau kamu ajak.</div>
 <div style="margin-top:40px"><span class="wa" style="font-size:38px;padding:24px 44px">{WA_SVG}WhatsApp {WA}</span></div></div>
</div>""")

assert len(S) == N
CSS = (H / "gaya.css").read_text()
(H / "carousel.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                                 '</style></head><body>' + "".join(S) + '</body></html>')
print(N, "slide ->", H / "carousel.html")
