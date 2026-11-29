"""Story Instagram "Pagi di SunaRi 3": pagi bersama keluarga di Family Superior Bungalow (8 frame, 1080x1920) + frame kuis.
Fakta dari brand/BRAND_GUIDE.md: kapasitas 6 orang, maks. 8 dengan 2 extra bed (berbayar); lantai 2 empat kasur; set kopi/teh; sarapan termasuk.
Run: python3 social/grade_pagi3.py && python3 social/build_pagi3_story.py && node social/render_pagi_story.js pagi3 && python3 social/export_pagi_story.py pagi3"""
import pathlib, re
H = pathlib.Path(__file__).parent
src2 = (H / "build_pagi2_story.py").read_text(); src1 = (H / "build_pagi_story.py").read_text()
CSS = re.search(r'CSS = """(.*?)"""', src1, re.S).group(1) + re.search(r'CSS \+= """(.*?)"""', src2, re.S).group(1)
FONTS = re.search(r"FONTS = '(.*?)'\n", src1).group(1)
LOGO = "../assets/logo-sunari-cream.png"; P = "../assets/photos/graded/pagi3__"
def frame(k, img, pos, a, b, kicker=""):
    kk = f'<div class="kk">{kicker}</div>' if kicker else ""
    return f'''<div class="s" id="pagi3-{k:02d}"><img class="bg" src="{P}{img}" style="object-position:{pos}" alt="">
  <div class="vt"></div><div class="vb"></div><img class="lg" src="{LOGO}" alt="">
  <div class="tx">{kk}<div class="orn"><i></i><b></b><i></i></div><div class="l1">{a}</div><div class="l2">{b}</div></div></div>'''
T = [frame(1, "01-eksterior.jpg", "38% 50%", "Satu rumah, dua lantai,", "semua bangun bersama.", "Pagi bersama keluarga"),
     frame(2, "02-lantai-atas.jpg", "62% 50%", "Di lantai atas, empat kasur", "untuk si kecil yang masih bermimpi."),
     frame(3, "03-lantai-bawah.jpg", "58% 50%", "Lantai bawah untuk orang tua,", "pagi yang tenang dan lapang."),
     frame(4, "04-kettle.jpg", "22% 50%", "Set kopi dan teh sudah siap,", "tinggal seduh, lalu bersantai."),
     frame(5, "05-teras-sofa.jpg", "40% 50%", "Teras yang luas,", "tempat cerita pagi dimulai.")]
# frame kuis: ruang kosong di tengah untuk stiker Kuis Instagram
T.append(f'''<div class="s" id="pagi3-06"><img class="bg" src="{P}06-teras-samping.jpg" style="object-position:50% 50%" alt="">
  <div class="dim" style="background:rgba(60,40,30,.58)"></div><img class="lg" src="{LOGO}" alt="">
  <div class="poll"><div class="kk">Tebak, yuk!</div><div class="orn"><i></i><b></b><i></i></div>
    <div class="l1">Family Superior Bungalow</div><div class="l2">muat berapa orang?</div></div>
  <div class="hint" style="top:880px">↓ &nbsp; Jawab kuisnya di bawah &nbsp; ↓</div></div>''')
T.append(frame(7, "07-taman.jpg", "50% 50%", "Muat 6 orang,", "hingga 8 dengan extra bed (berbayar).", "Jawabannya"))
T.append(f'''<div class="s" id="pagi3-08"><img class="bg" src="{P}08-taman-b.jpg" style="object-position:50% 50%" alt="">
  <div class="vt"></div><div class="vb" style="height:1100px;background:linear-gradient(0deg,rgba(70,46,36,.94),rgba(80,54,42,.72) 60%,rgba(90,62,49,0))"></div><img class="lg" src="{LOGO}" alt="">
  <div class="tx" style="bottom:420px"><div class="orn"><i></i><b></b><i></i></div>
    <div class="l1" style="font-size:60px">Liburan keluarga dimulai di sini.</div>
    <div class="l2">Sarapan sudah termasuk.</div>
    <div style="margin-top:40px;font-weight:600;font-size:22px;letter-spacing:.36em;text-transform:uppercase;color:#FDB15D">Reservasi via WhatsApp</div>
    <div style="font-family:'Playfair Display',serif;font-size:60px;margin-top:8px">0821-8903-3044</div>
    <div style="margin-top:14px;font-weight:700;font-size:24px;letter-spacing:.14em;color:#FF8A5C">#SunaRiSelayar</div></div></div>''')
(H / "pagi3_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
