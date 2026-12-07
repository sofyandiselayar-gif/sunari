"""TikTok slide foto (9 slide 1080x1920): "Surat untuk Kamu yang Rindu Cakrawala" (pendamping carousel ide no. 7).
Gaya TikTok SunaRi: foto penuh, blok teks di kiri. Zona aman TikTok: atas ~150 px, bawah ~420 px, kanan ~140 px.
Foto grade jernih dari assets/photos/surat-jernih/.
Run: python3 social/build_tiktok_surat.py && node social/render_ig.js social/tiktok-surat.html social/tiktok-surat"""
import pathlib, glob, os
D = pathlib.Path(__file__).resolve().parent
WA = "0821-8903-3044"
def src(n): return "surat-jernih/" + os.path.basename(glob.glob(str(D.parent / f"assets/photos/surat-jernih/{n}-*.jpg"))[0])
# (id, foto, posisi, kicker, tebal, miring, isi, top)
S = [
 ("t1", 67, "50% 50%", "Sepucuk surat", "Untuk kamu yang", "rindu cakrawala.", "Dari kami di ujung selatan Sulawesi.<br>Geser &rarr;", 300),
 ("t2", 104, "50% 50%", "Hai, kamu", "Apa kabar", "kotamu?", "Macet, pesan masuk tanpa henti, langit hanya terlihat dari sela gedung.", 640),
 ("t3", "03", "62% 50%", "Di sini", "Pagi datang", "pelan.", "Tanpa alarm. Cuma cahaya matahari di taman depan teras.", 230),
 ("t4", "06", "45% 50%", "Setelah sarapan", "Jalan kaki", "tanpa tujuan.", "Jalan setapak kami tidak menuju ke tempat penting. Justru di situ serunya.", 230),
 ("t5", 27, "50% 50%", "Sudut favorit", "Bawa buku", "yang tertunda.", "Jembatan kayu kecil dan payung bali, tempat halaman lama akhirnya terbaca.", 230),
 ("t6", 58, "50% 50%", "Kalau ingin bergerak", "Dayung pelan", "ke tengah laut.", "Menjelang sore, laut berubah jadi kaca berwarna jingga.", 280),
 ("t7", 111, "50% 50%", "Sebenarnya", "Duduk saja", "sudah cukup.", "Secangkir teh, kursi kayu, dan matahari yang turun perlahan.", 250),
 ("t8", "08", "50% 50%", "Malamnya", "Sunyi yang", "hangat.", "Lampu taman redup, serangga malam, dan ombak dari kejauhan.", 230),
 ("t9", 133, "50% 50%", "Salam hangat, dari kami", "Pintu kami", "selalu terbuka.", f"Kalau suatu hari kamu butuh tempat untuk bernapas, balas surat kami.<span class='wa'>WhatsApp {WA}</span>", 260),
]
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;color:#FBF4EC;margin-bottom:20px}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vt{position:absolute;left:0;right:0;top:0;height:240px;background:linear-gradient(180deg,rgba(40,18,4,.40),rgba(40,18,4,0))}
.vb{position:absolute;left:0;right:0;bottom:0;height:460px;background:linear-gradient(0deg,rgba(40,18,4,.50),rgba(40,18,4,0))}
.band{position:absolute;left:0;right:0;top:0;background:linear-gradient(180deg,rgba(30,13,3,.8) 0%,rgba(30,13,3,.74) 62%,rgba(30,13,3,0) 100%)}
.rg{position:absolute;left:-60px;width:1080px;height:600px;background:radial-gradient(ellipse 60% 50% at 45% 50%,rgba(40,18,4,.60),rgba(40,18,4,0))}
.rg.x{height:760px;background:radial-gradient(ellipse 70% 52% at 42% 50%,rgba(30,13,3,.82),rgba(30,13,3,0))}
.sh{text-shadow:0 2px 14px rgba(40,18,4,.8),0 0 3px rgba(40,18,4,.4)}
.b{position:absolute;left:84px;width:800px}
.k{font-weight:600;font-size:24px;letter-spacing:.42em;text-transform:uppercase;margin-bottom:18px;color:#FFE2B8}
.h{font-family:'Playfair Display',serif;font-size:84px;line-height:1.02}.h b{font-weight:600;display:block}.h i{font-weight:400;color:#FFE2B8}
.tx{font-size:34px;line-height:1.42;margin-top:22px;font-weight:400;max-width:760px}
.wa{display:inline-block;margin-top:22px;padding:14px 28px;border:2px solid #FDB15D;border-radius:40px;font-weight:600;font-size:32px;letter-spacing:.04em;background:rgba(40,18,4,.35)}
.n{margin-top:30px;font-size:22px;letter-spacing:.3em;font-weight:600;opacity:.85}
.n i{font-style:normal;display:inline-block;width:6px;height:6px;border-radius:50%;background:#FDB15D;margin:0 14px 5px}"""
BAND = {"t3", "t4", "t5"}; DARK = {"t2", "t9"}
html = ['<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>' + CSS + '</style></head><body>']
for n, (sid, photo, pos, k, b, i, t, top) in enumerate(S, 1):
    html.append(f'''<div class="s t" id="tiktok-surat-{sid}"><img class="bg" src="../assets/photos/{src(photo)}" style="object-position:{pos}" alt="">
<div class="vt"></div><div class="vb"></div>{f'<div class="band" style="height:{top+560}px"></div>' if sid in BAND else f'<div class="rg{" x" if sid in DARK else ""}" style="top:{top-(200 if sid in DARK else 120)}px"></div>'}
<div class="b sh" style="top:{top}px"><div class="k">{k}</div><div class="h"><b>{b}</b><i>{i}</i></div><div class="tx">{t}</div><div class="n">SUNARI BEACH RESORT SELAYAR<i></i>{n}/{len(S)}</div></div></div>''')
html.append('</body></html>'); (D / "tiktok-surat.html").write_text("\n".join(html)); print("ok", len(S))
