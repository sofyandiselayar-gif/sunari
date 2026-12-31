"""Story IG "Halo, 2027" 6 frame (1080x1920). Jalankan dari konten-system/:
  python3 output/2027-01-01-halo-2027-story/build.py
  (membuat edit/, story.html, lalu render 2x dan ekspor ig/NN.jpg)
"""
import datetime as dt, pathlib, subprocess, sys
from PIL import Image
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
sys.path.insert(0, str(KS / "scripts"))
import warna
from kalender_senja import BULAN, jam, terbenam
A = KS.parent / "assets/photos"
ED = H / "edit"; ED.mkdir(exist_ok=True)

def foto(p, fx=.5, fy=.5, size=(2160, 3840)):
    out = ED / (p.stem + ".jpg")
    im = warna.jernihkan(warna.perkecil(warna.buka_srgb(p), size, (fx, fy)), .3)
    warna.simpan(im, out, 93)
    return f"edit/{out.name}"

V = "rgba(25,13,6,"
VEIL = f"linear-gradient(180deg,{V}.35) 0%,{V}.55) 14%,{V}.35) 32%,{V}0) 46%,{V}0) 78%,{V}.35) 100%)"
BR = '<div class="brand sh">Sunari · Selayar</div>'
def bg(src, veil=VEIL): return f'<img class="bg" src="{src}" alt=""><div class="veil" style="background:{veil}"></div>'
def s(i, isi, kelas=""): return f'<div class="s {kelas}" id="s{i:02d}">{isi}</div>'

kal = "".join(f"<div><span>{b}</span><b>{jam(terbenam(dt.date(2027, i + 1, 15)))}</b></div>" for i, b in enumerate(BULAN))
S = [
 s(1, bg(foto(KS / "mentah/2027-01-dua-kursi-pagi/01jan-tanpajam-dua-kursi-ketapang.jpg"), f"linear-gradient(180deg,{V}.4) 0%,{V}.45) 34%,{V}.05) 43%,{V}.05) 49%,{V}.4) 54%,{V}0) 64%)")
   + '''<div class="txt sh" style="top:250px"><div class="kick">Selamat tahun baru dari SunaRi</div><div class="th">2027</div>
<h2 class="o">mulai dengan duduk dulu</h2></div>
<div class="note sh" style="left:500px;top:985px;font-size:52px">Kursinya masih kosong,<br>buat kamu</div>
<svg class="art" viewBox="0 0 1080 1920" fill="none" stroke="#FDB15D" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M480 1040 q-130 10 -170 120"/><path d="M296 1132 l12 32 l28 -20"/></svg>'''),
 s(2, f'''<div class="ctxt"><div class="kick dk">Rencana kecil 2027</div><h1 class="dk">Tidak perlu banyak,</h1><h2 class="dk">yang penting terasa</h2></div>
<img class="frame" style="top:560px;height:390px" src="{foto(A / 'pantai/02-perahu-nelayan-biru.jpg', .5, .72, (1872, 780))}" alt="">
<div class="dua"><div><h3>Kurangi</h3><p>Buru-buru</p><p>Notifikasi</p><p>“Nanti saja”</p></div>
<div><h3>Perbanyak</h3><p>Duduk lama</p><p>Ngobrol tanpa HP</p><p>Senja sampai habis</p></div></div>''' + BR, "cream"),
 s(3, bg(foto(A / "aktivitas/08-ayunan-gaun-merah-kelapa.jpg"))
   + '<div class="txt sh" style="top:270px"><div class="kick">Giliranmu</div><h1>Satu hal kecil</h1><h2>yang mau kamu mulai di 2027?</h2></div>' + BR),
 s(4, f'''<div class="ctxt"><div class="kick dk">Kalender senja 2027</div><h1 class="dk">Simpan jamnya,</h1><h2 class="dk">pilih bulanmu</h2></div>
<img class="frame" style="top:560px;height:340px" src="{foto(A / 'senja/57-matahari-cakrawala-emas-1753.jpg', .5, .5, (1872, 680))}" alt="">
<div class="jam">{kal}</div><div class="ket">Jam matahari terbenam di Pantai Sunari, WITA, tiap tanggal 15.</div>''', "cream"),
 s(5, bg(foto(A / "senja/47-payung-di-antara-kelapa-1755.jpg"))
   + '<div class="txt sh" style="top:270px"><div class="kick">Senja pertamamu tahun ini</div><h1>Bulan apa</h1><h2>kamu mau duduk di sini?</h2></div>' + BR),
 s(6, bg(foto(A / "senja/53-afterglow-lampu-gantung-1807.jpg"))
   + '''<div class="txt sh" style="top:270px"><div class="kick">Sampai ketemu di 2027</div><h1>Senjanya ada</h1><h2>setiap hari</h2><p>Kamu tinggal pilih harinya.</p></div>
<div class="card"><div class="cfoot" style="margin:0"><img src="../../../assets/logo-sunari-color.png" style="width:290px" alt="">
<div style="text-align:center"><div style="font-size:28px;margin-bottom:14px">Tanya kamar &amp; tanggal</div><div class="btn">WhatsApp 0821-8903-3044</div></div></div></div>'''),
]
(H / "story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{(H / "gaya.css").read_text()}</style></head><body>\n' + "\n".join(S) + "\n</body></html>")
subprocess.run(["node", str(H / "render.js"), "2"], check=True)
(H / "ig").mkdir(exist_ok=True)
for p in sorted((H / "png").glob("story_*.png")):
    im = Image.open(p).convert("RGB").resize((1080, 1920), Image.LANCZOS)
    warna.simpan(warna.pertajam(im, .5), H / "ig" / f"{p.stem[-2:]}.jpg", 95)
