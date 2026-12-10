"""Konten "Hujan Siang, Senja Lebih Berwarna" (kalimat persuasif):
  - feed carousel 7 slide (1080x1350, 4:5)
  - story 7 frame (1080x1920, 9:16): gambar & kalimat sama dengan feed
  - TikTok slide foto 7 slide (1080x1920, 9:16): gambar & kalimat sama, gaya TikTok SunaRi
Foto: assets/photos/sunari-tone/ (lihat siapkan_foto_hujan_senja.py). Gaya bingkai TIPIS seperti feed sebelumnya.
Run: python3 social/build_hujan_senja.py
     node social/render_ig.js social/hujan-senja.html social/hujan-senja/render
     node social/render_ig.js social/tiktok-hujan-senja.html social/hujan-senja/tiktok
     python3 social/export_1080.py --tanggal hujan-senja social/hujan-senja/render/*.png social/hujan-senja/tiktok/*.png
     mkdir -p social/upload/hujan-senja/tiktok && mv social/upload/hujan-senja/story/tiktok-* social/upload/hujan-senja/tiktok/"""
import pathlib
from ig_kit import page, full, framed, cta, img, P, FONTS, WA
H = pathlib.Path(__file__).parent
N = 7; F = "Pantai SunaRi · Selayar"; ID = "hujan-senja"
FT = {145: "senja__145-rombongan-di-meja-bawah-payung-1755.jpg", 11: "hujan__11-meja-kursi-kayu-menghadap-pulau.jpg",
      123: "senja__123-dua-orang-dan-kayak-di-air-surut-1754.jpg", 134: "senja__134-tamu-di-bawah-payung-matahari-kanan-1749.jpg",
      120: "senja__120-kayak-di-laut-merah-muda-1822.jpg", 155: "senja__155-dua-tamu-di-meja-lampu-gantung-matahari-kanan-1754.jpg",
      133: "senja__133-deretan-kelapa-ayunan-dan-matahari-b-1748.jpg"}
def src(n): return "sunari-tone/" + FT[n]
def fr(n, kicker, title, body, photo, pos):
    x = framed(f"{ID}-{n:02d}", src(photo), pos, f"{n:02d} / {N:02d}", kicker, title, body, F)
    return x.replace('top:878px', 'top:966px').replace('top:918px', 'top:1000px').replace('top:1086px', 'top:1080px')
TIPIS = """<style>
.ph{left:40px;top:40px;width:1000px;height:890px;outline-offset:8px}
.pg{right:64px;top:64px}
.kick,.ttl,.body{left:48px;right:48px}
.bt{left:48px;right:48px;bottom:30px}
</style>"""
GELAP_ATAS = "background:linear-gradient(180deg,rgba(30,18,10,.7) 0%,rgba(30,18,10,.35) 28%,rgba(30,18,10,0) 45%)"
SHADE_CTA = "background:linear-gradient(180deg,rgba(30,18,10,.78),rgba(30,18,10,.3) 30%,rgba(30,18,10,0) 45%)"

# ---------- Isi (satu sumber untuk feed, story, TikTok) ----------
COVER = (145, "50% 50%", "Catatan senja SunaRi", "Hujan di siang hari?", "Senjanya bisa lebih indah.")
# (no, kicker, judul tegak, judul miring, isi, foto, posisi)
ISI = [(2, "Siang · hujan turun", "Jangan", "batal dulu.",
        "Hujan membersihkan udara dari debu. Sorenya, langit sering tampil lebih bersih dan jernih.", 11, "50% 55%"),
       (3, "Sore · langit membersih", "Langit jadi", "lebih jernih.",
        "Udara yang bersih membuat cahaya matahari sore lebih mudah menembus. Warnanya terasa lebih hidup.", 123, "50% 45%"),
       (4, "Menjelang senja · awan pecah", "Awan pecah,", "warna menyala.",
        "Celah di antara awan sering jadi panggung terbaik matahari. Jingga, merah, dan emas tampil bergantian.", 134, "50% 55%"),
       (5, "Setelah matahari tenggelam", "Lalu datang", "afterglow.",
        "Beberapa menit setelah matahari hilang, langit bisa berubah merah muda dan ungu. Jangan pulang dulu.", 120, "50% 60%"),
       (6, "Cara menikmatinya", "Nikmati dari", "tepi pantai.",
        "Duduk santai, pesan minuman hangat, dan lihat langit berganti warna bersama orang tersayang.", 155, "50% 60%")]
AJAK = (133, "50% 55%", "Rencanakan senjamu", "Hujan reda,", "senja menunggu.",
        ["Senja sehabis hujan sering jadi yang paling berkesan", "Tanyakan tanggal kosong lewat WhatsApp"])

# ---------- Feed 4:5 ----------
S = [full(f"{ID}-01", src(COVER[0]), COVER[1], COVER[2], f"{COVER[3]}<br><i>{COVER[4]}</i>", "", top=(230, 274), shade=GELAP_ATAS)]
S += [fr(n, k, f"{a} <i>{b}</i>", t, ft, pos) for n, k, a, b, t, ft, pos in ISI]
S += [cta(f"{ID}-07", src(AJAK[0]), AJAK[1], AJAK[2], f"{AJAK[3]} <i>{AJAK[4]}</i>", AJAK[5],
          wa_label="Info dan reservasi WA", shade=SHADE_CTA)]

# ---------- Story 9:16: gambar & kalimat sama dengan feed. Area aman: atas 250, bawah 350 ----------
def sfr(n, k, a, b, t, ft, pos):
    return (f'<div class="t s" id="{ID}-story-{n:02d}"><div class="ph" style="height:1100px">{img(src(ft), pos)}</div>'
            f'<div class="pg" style="top:282px">{n:02d} / {N:02d}</div>'
            f'<div class="kick" style="top:1196px">{k}</div><div class="ttl" style="top:1238px;font-size:76px">{a} <i>{b}</i></div>'
            f'<div class="body" style="top:1340px;font-size:34px">{t}</div>'
            f'<div class="bt" style="bottom:350px"><span><span class="dot"></span>{F}</span><span>Ketuk →</span></div></div>')
ST = [full(f"{ID}-story-01", src(COVER[0]), COVER[1], COVER[2], f"{COVER[3]}<br><i>{COVER[4]}</i>", "", right="",
           story=True, top=(440, 484), shade=GELAP_ATAS)]
ST += [sfr(*x) for x in ISI]
ST += [cta(f"{ID}-story-07", src(AJAK[0]), AJAK[1], AJAK[2], f"{AJAK[3]} <i>{AJAK[4]}</i>", AJAK[5],
           wa_label="Info dan reservasi WA", story=True, shade=SHADE_CTA)]
(H / f"{ID}.html").write_text(page(S + ST).replace("</head>", TIPIS + "</head>", 1), encoding="utf-8")

# ---------- TikTok 9:16 (slide foto): foto penuh, blok teks kiri. Area aman: atas 150, bawah 420, kanan 140 ----------
TCSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;color:#FBF4EC;margin-bottom:20px}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.band{position:absolute;left:0;right:0;top:0;height:1000px;background:linear-gradient(180deg,rgba(30,16,6,.78) 0%,rgba(30,16,6,.6) 45%,rgba(30,16,6,0) 100%)}
.vb{position:absolute;left:0;right:0;bottom:0;height:420px;background:linear-gradient(0deg,rgba(30,16,6,.40),rgba(30,16,6,0))}
.sh{text-shadow:0 2px 14px rgba(30,16,6,.75)}
.k{font-weight:600;font-size:24px;letter-spacing:.38em;text-transform:uppercase;color:#FDB15D}
.h{font-family:'Playfair Display',serif;line-height:1.05;margin-top:16px;font-size:84px}.h b{font-weight:600;display:block}.h i{font-weight:400;color:#FFD9A8}
.tx{font-weight:400;line-height:1.42;margin-top:22px;font-size:34px}
.tb{position:absolute;left:84px;width:856px;top:230px}
.wa{display:inline-block;margin-top:24px;padding:14px 28px;border:2px solid #FDB15D;border-radius:40px;font-weight:600;font-size:32px;background:rgba(30,16,6,.35)}
.n{margin-top:28px;font-size:22px;letter-spacing:.3em;font-weight:600;opacity:.85}
.n i{font-style:normal;display:inline-block;width:6px;height:6px;border-radius:50%;background:#FDB15D;margin:0 14px 5px}"""
TT = [(COVER[0], COVER[1], COVER[2], COVER[3], COVER[4].replace("bisa ", "bisa<br>"), "Ini alasannya. Geser&nbsp;&rarr;")]
TT += [(ft, pos, k, a, b, t) for n, k, a, b, t, ft, pos in ISI]
TT += [(AJAK[0], AJAK[1], AJAK[2], AJAK[3], AJAK[4], f"{AJAK[5][0]}. {AJAK[5][1]}.<br><span class='wa'>WhatsApp {WA}</span>")]
tt = []
for i, (ft, pos, k, a, b, t) in enumerate(TT, 1):
    tt.append(f'<div class="s t" id="tiktok-{ID}-t{i}"><img class="bg" src="{P}{src(ft)}" style="object-position:{pos}" alt="">'
              f'<div class="band"></div><div class="vb"></div><div class="tb sh"><div class="k">{k}</div>'
              f'<div class="h"><b>{a}</b><i>{b}</i></div><div class="tx">{t}</div>'
              f'<div class="n">SUNARI BEACH RESORT SELAYAR<i></i>{i}/{len(TT)}</div></div></div>')
(H / f"tiktok-{ID}.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{TCSS}</style></head><body>'
                                     + "\n".join(tt) + "</body></html>", encoding="utf-8")
print("ok feed", len(S), "story", len(ST), "tiktok", len(TT))
