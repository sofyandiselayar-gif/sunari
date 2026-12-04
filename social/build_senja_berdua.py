"""Carousel feed "Senja Berdua" (10 slide, 1080x1350): hook foto penuh + 8 cara + penutup CTA (gradien senja).
Gaya SunaRi + progress bar & panah geser di setiap slide (kecuali panah di slide terakhir).
Run: python3 social/grade_senja_berdua.py && python3 social/build_senja_berdua.py && node social/render_senja_berdua.js && python3 social/export_senja_berdua.py"""
import pathlib
H = pathlib.Path(__file__).parent
LOGO_D = "../assets/logo-sunari-color-dark.png"; P = "../assets/photos/graded/berdua__"
WA = "0821-8903-3044"; N = 10
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#FBF4EC}
.emb{text-shadow:0 1.5px 0 rgba(255,255,255,.85),0 2px 4px rgba(90,62,49,.22)}
.ph{position:absolute;left:60px;right:60px;top:60px;height:820px;border-radius:24px;overflow:hidden;box-shadow:0 14px 36px rgba(90,62,49,.18)}
.ph img{width:100%;height:100%;object-fit:cover}
.ph .lg{position:absolute;left:28px;top:26px;width:200px;height:auto;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}
.kick{position:absolute;left:0;right:0;top:928px;text-align:center;font-weight:700;font-size:21px;letter-spacing:.32em;text-transform:uppercase;color:#C0592C}
.ttl{position:absolute;left:64px;right:64px;top:970px;text-align:center;font-family:'Playfair Display',serif;font-size:74px;line-height:1.1;color:#45301F}
.ttl em{font-style:italic;color:#A0603E}
.sub{position:absolute;left:90px;right:90px;top:1074px;text-align:center;font-size:30px;line-height:1.5;color:#4A3426}
.pb{position:absolute;left:64px;right:64px;bottom:52px;display:flex;align-items:center;gap:22px;font-weight:700;font-size:18px;letter-spacing:.22em;text-transform:uppercase;z-index:10}
.pb .tr{flex:1;height:5px;border-radius:3px;overflow:hidden}.pb .fi{height:100%;border-radius:3px}
.sw{position:absolute;right:0;top:0;bottom:0;width:84px;z-index:9;display:flex;align-items:center;justify-content:center}
.fc .bgf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.fc .vt{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,rgba(20,12,6,.55),rgba(20,12,6,0))}
.fc .vb{position:absolute;left:0;right:0;bottom:0;height:420px;background:linear-gradient(0deg,rgba(20,12,6,.65),rgba(20,12,6,0))}
.fc .fk{position:absolute;left:0;right:0;top:120px;text-align:center;font-weight:600;font-size:22px;letter-spacing:.42em;text-transform:uppercase;color:#FBF4EC;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.fc .fh{position:absolute;left:80px;right:80px;top:176px;text-align:center;font-family:'Playfair Display',serif;font-size:96px;line-height:1.08;color:#FBF4EC;text-shadow:0 3px 18px rgba(0,0,0,.45)}
.fc .fh em{color:#FDB15D}
.fc .fl{position:absolute;left:50%;transform:translateX(-50%);bottom:104px;width:230px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.45))}
.cta{background:linear-gradient(165deg,#5A3E31 0%,#C0592C 52%,#FDB15D 100%)}
"""
def bar(i, light):
    pct = i / N * 100
    tr, fi, lb = ("rgba(90,62,49,.14)", "#FF8A5C", "#7A5039") if light else ("rgba(251,244,236,.25)", "#FBF4EC", "rgba(251,244,236,.85)")
    return f'<div class="pb" style="color:{lb}"><span>SunaRi · Selayar</span><div class="tr" style="background:{tr}"><div class="fi" style="width:{pct:.1f}%;background:{fi}"></div></div><span>{i:02d} / {N:02d}</span></div>'
def arrow(light):
    bg, st = ("rgba(90,62,49,.07)", "rgba(90,62,49,.45)") if light else ("rgba(251,244,236,.10)", "rgba(251,244,236,.8)")
    return f'<div class="sw" style="background:linear-gradient(to right,transparent,{bg})"><svg width="44" height="44" viewBox="0 0 24 24" fill="none"><path d="M9 6l6 6-6 6" stroke="{st}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'
SL = [("29-dua-kursi-menghadap-senja.jpg", "50% 60%", 'Kursi paling <em>depan</em>', "Datang lebih awal, biar dapat kursi paling depan."),
      ("50-meja-dua-gelas-bawah-daun-1752.jpg", "50% 74%", 'Dua gelas, satu <em>meja</em>', "Pesan minuman, lalu tunggu matahari turun pelan."),
      ("64-kayak-double-bawah-matahari-1750.jpg", "50% 62%", 'Satu kayak, dua <em>pendayung</em>', "Kayak double bisa disewa, dayung ke jalur cahaya."),
      ("75-afterglow-dua-sahabat.jpg", "50% 60%", 'Jalan di bibir <em>pantai</em>', "Lepas sandal, ikuti garis ombak di bibir pantai."),
      ("34-pasangan-selfie-bawah-daun.jpg", "50% 52%", 'Foto di bawah <em>ketapang</em>', "Daun ketapang jadi bingkainya, tinggal atur posisi."),
      ("54-payung-lampu-matahari-1751.jpg", "50% 62%", 'Duduk di bawah <em>payung</em>', "Lampu gantung menyala saat matahari menyentuh laut."),
      ("42-teras-bingkai-daun-1744.jpg", "50% 50%", 'Atau tetap di <em>teras</em>', "Dari teras bungalow, senja terlihat di sela daun."),
      ("53-afterglow-lampu-gantung-1807.jpg", "50% 40%", 'Jangan buru-buru <em>pulang</em>', "Matahari sudah tenggelam, langit masih merah muda.")]
T = [f'''<div class="t fc" id="berdua-01"><img class="bgf" src="{P}60-berdua-bawah-payung-kelapa-1753.jpg" style="object-position:50% 88%" alt="">
  <div class="vt"></div><div class="vb"></div>
  <div class="fk">Pantai Sunari · Selayar</div>
  <div class="fh">8 cara menikmati<br>senja <em>berdua.</em></div>
  <img class="fl" src="{LOGO_D}" alt="">{arrow(False)}{bar(1, False)}</div>''']
for k, (img, pos, t, sub) in enumerate(SL, 2):
    T.append(f'''<div class="t" id="berdua-{k:02d}"><div class="ph"><img src="{P}{img}" style="object-position:{pos}" alt=""><img class="lg" src="{LOGO_D}" alt=""></div>
  <div class="kick">Cara {k-1:02d}</div><div class="ttl emb">{t}</div><div class="sub">{sub}</div>{arrow(True)}{bar(k, True)}</div>''')
T.append(f'''<div class="t cta" id="berdua-{N:02d}"><div style="position:absolute;inset:36px;border:1.5px solid rgba(251,244,236,.45)"></div>
  <img src="{LOGO_D}" style="position:absolute;left:50%;transform:translateX(-50%);top:120px;width:340px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.3))" alt="">
  <div style="position:absolute;left:110px;right:110px;top:430px;text-align:center;color:#FBF4EC">
    <div style="font-weight:700;font-size:21px;letter-spacing:.32em;text-transform:uppercase;opacity:.85">Siapa yang mau kamu ajak?</div>
    <div style="font-family:'Playfair Display',serif;font-size:84px;line-height:1.1;margin-top:16px;text-shadow:0 2px 12px rgba(60,30,10,.3)">Tag dia di <em style="color:#FBF4EC">komentar.</em></div>
    <div style="margin:44px auto 0;width:120px;border-top:1.5px solid rgba(251,244,236,.6)"></div>
    <div style="margin-top:40px;font-size:29px;line-height:1.6">Simpan postingan ini untuk liburan berdua nanti.<br>Akhir Nov–Des, senja sekitar pukul 18.00 WITA.</div></div>
  <div style="position:absolute;left:0;right:0;bottom:200px;text-align:center;color:#FBF4EC">
    <div style="font-weight:700;font-size:20px;letter-spacing:.32em;text-transform:uppercase;opacity:.85">Info &amp; reservasi</div>
    <div style="font-family:'Playfair Display',serif;font-size:58px;margin-top:8px"><i>WhatsApp</i> {WA}</div>
    <div style="margin-top:14px;font-weight:700;font-size:18px;letter-spacing:.2em">#sunarisunsetmoment</div></div>
  {bar(N, False)}</div>''')
(H / "senja_berdua.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
