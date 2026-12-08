"""Lima Detik Pertama: 5 story IG + 8 slide TikTok (1080x1920, 9:16), foto grade SunaRi (crop -story dari assets/photos/sunari-tone/).
Teks di area atap/langit (atas), subjek kamar di tengah-bawah tetap bersih.
Area aman story: atas 250 / bawah 350. TikTok: atas 150 / bawah 420 / kanan 140.
Run: python3 social/build_lima_detik_story_tiktok.py
     node social/render_ig.js social/story-lima-detik.html social/story-lima-detik
     node social/render_ig.js social/tiktok-lima-detik.html social/tiktok-lima-detik"""
import pathlib, glob, os
D = pathlib.Path(__file__).resolve().parent
WA = "0821-8903-3044"
LOGO_D = "../assets/logo-sunari-color-dark.png"; LOGO = "../assets/logo-sunari-color.png"
def src(n): return "../assets/photos/sunari-tone/" + os.path.basename(glob.glob(str(D.parent / f"assets/photos/sunari-tone/vip-superior-bungalow__{n}-*-story.jpg"))[0])
HEAD = '<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=Montserrat:wght@300;400;500;600;700&display=swap" rel="stylesheet"><style>'
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;color:#FBF4EC;margin-bottom:20px}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.band{position:absolute;left:0;right:0;top:0;background:linear-gradient(180deg,rgba(30,16,6,.82) 0%,rgba(30,16,6,.70) 60%,rgba(30,16,6,0) 100%)}
.vb{position:absolute;left:0;right:0;bottom:0;height:420px;background:linear-gradient(0deg,rgba(30,16,6,.40),rgba(30,16,6,0))}
.sh{text-shadow:0 2px 14px rgba(30,16,6,.75)}
.k{font-weight:600;font-size:24px;letter-spacing:.38em;text-transform:uppercase;color:#FDB15D}
.h{font-family:'Playfair Display',serif;line-height:1.05;margin-top:16px}.h i{color:#FFD9A8}
.tx{font-weight:400;line-height:1.42;margin-top:22px}
/* story: blok tengah */
.lgc{position:absolute;left:50%;top:262px;width:200px;transform:translateX(-50%)}
.sb{position:absolute;left:90px;right:90px;text-align:center}.sb .h{font-size:80px}.sb .tx{font-size:32px}
.stk{position:absolute;left:220px;right:220px;border:3px dashed rgba(251,244,236,.9);background:rgba(30,16,6,.25);display:flex;align-items:center;justify-content:center;text-align:center;font-weight:600;font-size:20px;letter-spacing:.22em;text-transform:uppercase}
.cr{background:#F7EFE6;color:#5A3E31}.cr .k{color:#A67C64}.cr .h i{color:#A67C64}.cr .stk{border-color:rgba(166,124,100,.7);background:rgba(166,124,100,.08);color:#A67C64}
/* tiktok: blok kiri */
.tb{position:absolute;left:84px;width:856px}.tb .h{font-size:84px}.tb .h b{font-weight:600;display:block}.tb .h i{font-weight:400}
.tb .tx{font-size:34px;max-width:856px}
.wa{display:inline-block;margin-top:24px;padding:14px 28px;border:2px solid #FDB15D;border-radius:40px;font-weight:600;font-size:32px;background:rgba(30,16,6,.35)}
.n{margin-top:28px;font-size:22px;letter-spacing:.3em;font-weight:600;opacity:.85}
.n i{font-style:normal;display:inline-block;width:6px;height:6px;border-radius:50%;background:#FDB15D;margin:0 14px 5px}"""

def story(id, n, pos, k, h, t, band=900, top=440, stk=None):
    s = f'<div class="stk" style="top:{stk[0]}px;height:{stk[1]}px">{stk[2]}</div>' if stk else ""
    return f'''<div class="s t" id="{id}"><img class="bg" src="{src(n)}" style="object-position:{pos}" alt=""><div class="band" style="height:{band}px"></div><div class="vb"></div>
<img class="lgc" src="{LOGO_D}" alt=""><div class="sb sh" style="top:{top}px"><div class="k">{k}</div><div class="h">{h}</div><div class="tx">{t}</div></div>{s}</div>'''

ST = [story("story-lima-detik-1", 19, "50% 50%", "Postingan baru", "Lima detik pertama<br><i>setelah pintu dibuka.</i>", "Ceritanya ada di feed. Geser sampai akhir, ya."),
      f'''<div class="s t cr" id="story-lima-detik-2"><img class="lgc" src="{LOGO}" alt="">
<div class="sb" style="top:430px"><div class="k">VIP Superior Bungalow</div><div class="h">Begini rasanya<br><i>tiba di bungalow kami.</i></div></div>
<div class="stk" style="top:820px;height:700px;left:200px;right:200px">Tempel postingan feed di sini</div></div>''',
      story("story-lima-detik-3", 21, "50% 50%", "Jujur saja", "Masuk kamar,<br><i>lihat apa dulu?</i>", "", band=900, stk=(690, 150, "Stiker polling")),
      story("story-lima-detik-4", 26, "50% 50%", "Detik kelima", "Langit di atas<br><i>kamar mandi.</i>", "Berendam sambil melihat awan lewat."),
      story("story-lima-detik-5", 24, "50% 50%", "Kapan giliranmu?", "Pintunya<br><i>kami bukakan.</i>", "Tanyakan tanggal kosong lewat WhatsApp.", band=980, stk=(800, 130, "Stiker tautan WhatsApp"))]
(D / "story-lima-detik.html").write_text(HEAD + CSS + "</style></head><body>" + "\n".join(ST) + "</body></html>", encoding="utf-8")

# (id, foto, posisi, kicker, tebal, miring, isi)
TT = [("t1", 19, "VIP Superior Bungalow", "Lima detik pertama", "setelah pintu dibuka.", "Begini rasanya tiba di bungalow kami.<br>Geser&nbsp;&rarr;"),
      ("t2", 13, "Detik pertama", "Tiga anak tangga,", "lalu teras.", "Palem dan tanaman tropis menyambutmu."),
      ("t3", 18, "Detik kedua", "Dua kursi", "sudah menunggu.", "Nanti jadi tempat kopi pagi dan obrolan sore."),
      ("t4", 21, "Detik ketiga", "Atap tinggi,", "napas panjang.", "Rangka kayu menjulang membentuk huruf&nbsp;A."),
      ("t5", 22, "Detik keempat", "Hal kecil yang", "kami siapkan.", "Ketel, cangkir, kulkas mini, dan AC."),
      ("t6", 26, "Detik kelima", "Langit di atas", "kamar mandi.", "Atap kaca, daun kelapa, dan bathtub."),
      ("t7", 24, "Lalu kamu menoleh", "Laut, di ujung", "pintu kamar.", "Sisa liburanmu dimulai dari situ."),
      ("t8", 23, "Kapan giliranmu?", "Pintunya", "kami bukakan.", f"Tanyakan tanggal kosong lewat WhatsApp.<br><span class='wa'>WhatsApp {WA}</span>")]
html = []
for i, (sid, n, k, b, it, t) in enumerate(TT, 1):
    html.append(f'''<div class="s t" id="tiktok-lima-detik-{sid}"><img class="bg" src="{src(n)}" alt=""><div class="band" style="height:{900 if sid != 't8' else 1000}px"></div><div class="vb"></div>
<div class="tb sh" style="top:230px"><div class="k">{k}</div><div class="h"><b>{b}</b><i>{it}</i></div><div class="tx">{t}</div><div class="n">SUNARI BEACH RESORT SELAYAR<i></i>{i}/{len(TT)}</div></div></div>''')
(D / "tiktok-lima-detik.html").write_text(HEAD + CSS + "</style></head><body>" + "\n".join(html) + "</body></html>", encoding="utf-8")
print("ok story", len(ST), "tiktok", len(TT))
