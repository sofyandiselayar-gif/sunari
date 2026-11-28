"""Story Instagram "Pagi di SunaRi 2": rutinitas pagi dari kamar ke taman (8 frame, 1080x1920) + 1 frame poll.
Gaya & CSS sama dengan build_pagi_story.py. Safe zone IG: logo top 290px, teks bawah >= 430px dari tepi.
Run: python3 social/grade_pagi2.py && python3 social/build_pagi2_story.py && node social/render_pagi_story.js pagi2 && python3 social/export_pagi_story.py pagi2"""
import pathlib, re
H = pathlib.Path(__file__).parent
src = (H / "build_pagi_story.py").read_text()
CSS = re.search(r'CSS = """(.*?)"""', src, re.S).group(1)
FONTS = re.search(r"FONTS = '(.*?)'\n", src).group(1)
LOGO = "../assets/logo-sunari-cream.png"; P = "../assets/photos/graded/pagi2__"
CSS += """
.poll{position:absolute;left:90px;right:90px;top:560px;text-align:center;text-shadow:0 2px 16px rgba(50,32,24,.6)}
.hint{position:absolute;left:0;right:0;top:1300px;text-align:center;font-weight:600;font-size:24px;letter-spacing:.3em;text-transform:uppercase;color:#FBF4EC;opacity:.9;text-shadow:0 2px 10px rgba(50,32,24,.7)}
.vb{height:1050px;background:linear-gradient(0deg,rgba(66,43,33,.93),rgba(80,54,42,.66) 55%,rgba(90,62,49,0))}
.dim{position:absolute;inset:0;background:rgba(70,46,36,.42)}
"""
def frame(k, img, pos, a, b, kicker=""):
    kk = f'<div class="kk">{kicker}</div>' if kicker else ""
    return f'''<div class="s" id="pagi2-{k:02d}"><img class="bg" src="{P}{img}" style="object-position:{pos}" alt="">
  <div class="vt"></div><div class="vb"></div><img class="lg" src="{LOGO}" alt="">
  <div class="tx">{kk}<div class="orn"><i></i><b></b><i></i></div><div class="l1">{a}</div><div class="l2">{b}</div></div></div>'''
T = [frame(1, "01-kamar.jpg", "50% 50%", "Bangun tanpa alarm.", "Cahaya masuk lewat jendela segitiga.", "Pagi di SunaRi"),
     frame(2, "02-pintu-kaca.jpg", "72% 50%", "Buka pintunya pelan-pelan,", "taman sudah menunggu di luar."),
     frame(3, "03-teras.jpg", "50% 50%", "Teras kayu yang hangat,", "matahari jatuh di sela atap."),
     frame(4, "04-bathtub.jpg", "45% 50%", "Mandi pagi di bawah atap kaca,", "langit biru ikut menemani."),
     frame(5, "05-sabun.jpg", "60% 50%", "Detail kecil", "yang membuat pagi terasa istimewa.")]
# frame poll: ruang kosong di tengah untuk stiker Poll Instagram
T.append(f'''<div class="s" id="pagi2-06"><img class="bg" src="{P}06-taman.jpg" style="object-position:50% 50%" alt="">
  <div class="dim"></div><img class="lg" src="{LOGO}" alt="">
  <div class="poll"><div class="kk">Giliranmu</div><div class="orn"><i></i><b></b><i></i></div>
    <div class="l1">Pagi idealmu di SunaRi?</div><div class="l2">Pilih satu, ya.</div></div>
  <div class="hint">↓ &nbsp; Vote di bawah ini &nbsp; ↓</div></div>''')
T.append(frame(7, "07-eksterior.jpg", "50% 50%", "Rumah kayu beratap segitiga,", "tempat pulang setelah menyapa laut.").replace("pagi2-07", "pagi2-07"))
T.append(f'''<div class="s" id="pagi2-08"><img class="bg" src="{P}08-a-frame.jpg" style="object-position:42% 50%" alt="">
  <div class="vt"></div><div class="vb" style="height:1100px;background:linear-gradient(0deg,rgba(70,46,36,.94),rgba(80,54,42,.72) 60%,rgba(90,62,49,0))"></div><img class="lg" src="{LOGO}" alt="">
  <div class="tx" style="bottom:420px"><div class="orn"><i></i><b></b><i></i></div>
    <div class="l1" style="font-size:60px">Pagi seperti ini menunggumu ☀️</div>
    <div class="l2">Sarapan termasuk di setiap kamar.</div>
    <div style="margin-top:40px;font-weight:600;font-size:22px;letter-spacing:.36em;text-transform:uppercase;color:#FDB15D">Reservasi via WhatsApp</div>
    <div style="font-family:'Playfair Display',serif;font-size:60px;margin-top:8px">0821-8903-3044</div>
    <div style="margin-top:14px;font-weight:700;font-size:24px;letter-spacing:.14em;color:#FF8A5C">#SunaRiSelayar</div></div></div>''')
(H / "pagi2_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
