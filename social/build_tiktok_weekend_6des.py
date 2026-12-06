"""TikTok slide foto (13 slide 1080x1920): "Minggu di SunaRi", 6 Des 2026 sore-malam, storytelling + soft selling WA.
Slide 1 = momen puncak (flash-forward 18.02), slide 2-8 kronologis 17.00 -> 19.37, slide 9-13 malam (foto 23 Nov, tanpa jam/tanggal). Grading jernih.
Zona aman TikTok: atas ~150 px (tab), bawah ~420 px (caption & tombol), kanan ~140 px (ikon) -> blok teks di kiri, selesai di atas y 1480.
Run: python3 social/build_tiktok_weekend_6des.py && node social/render_tiktok_weekend_6des.js && python3 social/export_tiktok_weekend_6des.py"""
import pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
WA = "0821-8903-3044"
# (id, foto, cx, kicker, tebal, miring, isi, top)
S = [
 ("t1", "senja/112-kayak-siluet-langit-emas-6des-1802.jpg", .5, "Weekend di SunaRi", "Minggu ini berakhir", "di sini.", "Tapi ceritanya mulai satu jam sebelumnya. Geser &rarr;", 330),
 ("t2", "resto/06-resto-bingkai-balok-kamboja-6des-1700.jpg", .5, "17.00 &middot; Resto", "Sore dimulai", "pelan.", "Meja kayu, kamboja, dan obrolan panjang dengan teman.", 200),
 ("t3", "resto/07-coco-bar-dayung-cahaya-sore-6des-1749.jpg", .5, "17.49 &middot; Coco Bar", "Cahaya mulai", "miring.", "Dayung sudah bersandar di dinding. Lautnya mulai memanggil.", 630),
 ("t4", "resto/08-coco-bar-barista-minuman-6des-1750.jpg", .5, "17.50 &middot; Coco Bar", "Satu gelas", "dulu.", "Isi tenaga di bar sebelum turun ke laut.", 210),
 ("t5", "senja/110-kayak-sendiri-kapal-cakrawala-6des-1754.jpg", .5, "17.54 &middot; Laut", "Lalu dia", "mendayung.", "Sendirian, pelan, ke arah kapal di ujung cakrawala.", 330),
 ("t6", "senja/111-kayak-ketapang-drone-6des-1754.jpg", .5, "17.54 &middot; Dari tepi", "Kami cukup", "menonton.", "Di bawah ketapang, kayaknya makin kecil, langitnya makin jingga.", 250),
 ("t7", "malam/25-taman-lampu-meja-tamu-6des-1925.jpg", .5, "19.25 &middot; Taman", "Malam turun,", "lampu menyala.", "Makan malam di rumput, ditemani angin laut.", 290),
 ("t8", "resto/09-pendopo-meja-bundar-atap-simetris-6des-1937.jpg", .5, "19.37 &middot; Pendopo", "Meja bundar", "sudah siap.", "Lampu kuning, atap tinggi, dan makan malam yang hangat.", 220),
 ("t9", "malam/21-bajoy-beach-resto-malam.jpg", .5, "Malam &middot; Bajoy Beach Resto", "Resto masih", "terang.", "Meja kayu di bawah lampu, angin laut lewat dari pantai.", 200),
 ("t10", "malam/12-taman-kelapa-menuju-pantai.jpg", .55, "Malam &middot; Taman", "Lalu berjalan", "ke pantai.", "Lampu taman menuntun langkah di antara pohon kelapa.", 220),
 ("t11", "malam/24-family-superior-bulan.jpg", .45, "Malam &middot; Family Superior", "Bulan di atas", "atap kamar.", "<span style='display:block;max-width:540px'>Kamar kayu yang hangat menunggu di ujung malam.</span>", 190),
 ("t12", "malam/16-tangga-kayu-lantai-2.jpg", .55, "Malam &middot; Kamar", "Naik ke", "lantai dua.", "Tangga kayu, bayangan daun, lalu tidur yang nyenyak.", 250),
 ("t13", "malam/14-teras-kayu-sofa.jpg", .5, "Malam &middot; Teras kamar", "Weekend depan,", "giliran kamu.", f"Kamar, kayak, dan meja makan dekat laut bisa dipesan lewat WhatsApp.<span class='wa'>WhatsApp {WA}</span>", 220),
]
DARK = {"t12", "t13"}  # latar ramai (pagar, balok) -> backdrop lebih gelap
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;color:#FBF4EC;margin-bottom:20px}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vt{position:absolute;left:0;right:0;top:0;height:240px;background:linear-gradient(180deg,rgba(40,18,4,.40),rgba(40,18,4,0))}
.vb{position:absolute;left:0;right:0;bottom:0;height:460px;background:linear-gradient(0deg,rgba(40,18,4,.50),rgba(40,18,4,0))}
.rg{position:absolute;left:-60px;width:1080px;height:600px;background:radial-gradient(ellipse 60% 50% at 45% 50%,rgba(40,18,4,.60),rgba(40,18,4,0))}
.rg.x{height:760px;background:radial-gradient(ellipse 70% 52% at 42% 50%,rgba(30,13,3,.82),rgba(30,13,3,0))}
.sh{text-shadow:0 2px 14px rgba(40,18,4,.8),0 0 3px rgba(40,18,4,.4)}
.b{position:absolute;left:84px;width:800px}
.k{font-weight:600;font-size:24px;letter-spacing:.42em;text-transform:uppercase;margin-bottom:18px;color:#FFE2B8}
.h{font-family:'Playfair Display',serif;font-size:84px;line-height:1.02}.h b{font-weight:600;display:block}.h i{font-weight:400;color:#FFE2B8}
.t{font-size:34px;line-height:1.42;margin-top:22px;font-weight:400;max-width:760px}
.wa{display:inline-block;margin-top:22px;padding:14px 28px;border:2px solid #FDB15D;border-radius:40px;font-weight:600;font-size:32px;letter-spacing:.04em;background:rgba(40,18,4,.35)}
.n{margin-top:30px;font-size:22px;letter-spacing:.3em;font-weight:600;opacity:.85}
.n i{font-style:normal;display:inline-block;width:6px;height:6px;border-radius:50%;background:#FDB15D;margin:0 14px 5px}"""
html = ['<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>' + CSS + '</style></head><body>']
for n, (sid, src, cx, k, b, i, t, top) in enumerate(S, 1):
    g = "graded/" + src.replace("/", "__").replace(".jpg", ".png")
    if not (P / g).exists(): grade_jernih(P / src, cx=cx, warm=.4).save(P / g)
    html.append(f'''<div class="s" id="{sid}"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg{' x' if sid in DARK else ''}" style="top:{top-(200 if sid in DARK else 120)}px"></div>
<div class="b sh" style="top:{top}px"><div class="k">{k}</div><div class="h"><b>{b}</b><i>{i}</i></div><div class="t">{t}</div><div class="n">SUNARI BEACH RESORT SELAYAR<i></i>{n}/{len(S)}</div></div></div>''')
html.append('</body></html>'); (D / "tiktok_weekend_6des.html").write_text("\n".join(html)); print("ok")
