"""Desain posting Google gaya 'pill' (logo atas, kapsul status di tengah foto).
Jalankan: python3 gbp/desain/build.py && node gbp/desain/render.js"""
import os, glob
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
# nomor: (judul kapsul, status, posisi vertikal kapsul dalam %, tema logo: 'terang' untuk foto terang)
L={
1:("Senja","Setiap hari",50),2:("Bungalow","5 pilihan",50),3:("Air hangat","On",50),
4:("Bajoy Beach Resto","Bakaran menyala",50),5:("Pulau Gusung","Terlihat dari pantai",50),
6:("Mode keluarga","On",50),7:("Mode berdua","On",50),8:("Superior Bungalow","A-frame",50),
9:("Bahuluang","Air toska",50),10:("Sarapan","Termasuk",50),11:("Rumah panggung","Tepi pantai",50),
12:("Senja Dinner","Pesan H-1",50),13:("Ayunan raksasa","Gratis untuk tamu",50),14:("Pagi","Tenang",50),
15:("Kopi pagi","On",50),16:("Gua Lipang","Jelajahi",50),17:("Minuman dingin","Siap",50),
18:("Antar-jemput","Bandara & pelabuhan",50),19:("Pantai landai","Ramah anak",50),20:("Lampu taman","On",50),
21:("Kayak","Golden hour",50),22:("Pasir Timbul","Saat air surut",50),23:("Senja","± 17.50 WITA",50),
24:("Lantai 2","4 kasur",50),25:("Bukit Nane","Polassi & Tambolongan",50),26:("Mode jeda","On",50),
27:("Langit malam","Berbintang",50),28:("Ulasan","Bagikan cerita",50),29:("Blue hour","Setelah senja",50),
30:("Reservasi","3 langkah",50),
}
POS=dict(); exec(open(os.path.join(HERE,"posisi.py")).read()) if os.path.exists(os.path.join(HERE,"posisi.py")) else None
mark=open(os.path.join(ROOT,"assets/mark-sunari-driftwood.svg")).read()
logo="file://"+os.path.join(ROOT,"assets/logo-sunari-color-dark.png")
tpl=[]
for f in sorted(glob.glob(os.path.join(ROOT,"gbp/posts/*.jpg"))):
    n=int(os.path.basename(f)[:2]); t,s,y=L[n]; y=POS.get(n,y)
    tpl.append(f'''<div class="tpl" id="{os.path.basename(f)[:-4]}" style="background-image:url('file://{f}')">
<div class="shade"></div><img class="logo" src="{logo}">
<div class="pill" style="top:{y}%"><div class="ic">{mark}</div><div class="tx"><b>{t}</b><span>{s}</span></div><div class="dots"><i></i><i></i><i></i></div></div></div>''')
html=f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#222}}
.tpl{{position:relative;width:1200px;height:900px;background-size:cover;background-position:center;overflow:hidden;margin-bottom:10px;font-family:Montserrat,sans-serif}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,14,10,.45) 0%,rgba(20,14,10,0) 34%)}}
.logo{{position:absolute;top:34px;left:50%;transform:translateX(-50%);width:300px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.55))}}
.pill{{position:absolute;left:50%;transform:translate(-50%,-50%);min-width:430px;height:104px;padding:0 34px;box-sizing:border-box;
 display:flex;align-items:center;gap:26px;border-radius:52px;background:rgba(251,244,236,.9);backdrop-filter:blur(14px);
 box-shadow:0 8px 30px rgba(0,0,0,.18)}}
.ic svg{{width:50px;height:50px;display:block}}
.tx{{flex:1;display:flex;flex-direction:column;align-items:center;line-height:1.15;white-space:nowrap}}
.tx b{{font-weight:500;font-size:29px;color:#5A3E31;letter-spacing:.2px}}
.tx span{{font-weight:400;font-size:21px;color:#A67C64;margin-top:3px}}
.dots{{display:flex;gap:6px}}.dots i{{width:7px;height:7px;border-radius:50%;background:#C9B29E;display:block}}
</style></head><body>{"".join(tpl)}</body></html>'''
open(os.path.join(HERE,"desain.html"),"w").write(html); print(len(tpl),"template")
