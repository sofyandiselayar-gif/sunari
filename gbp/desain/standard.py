"""Seri khusus Standard Bungalow, gaya kapsul. Dua ukuran: Google 1200x900 & Instagram 1080x1350.
Jalankan: python3 gbp/desain/standard.py && node gbp/desain/render_standard.js"""
import os
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
PH=os.path.join(ROOT,"assets/photos/")
# slug, foto, judul kapsul, status, posisi kapsul % (google, instagram), posisi foto y% (google, instagram)
S=[
("01-teras-menghadap-laut","standard-bungalow/01-teras-view-laut.jpg","Standard Bungalow","Teras menghadap laut",(36,40),(55,50)),
("02-queen-bed","standard-bungalow/02-kamar-sudut.jpg","Queen bed","Bantal & selimut ekstra",(36,36),(70,50)),
("03-ac-wifi","standard-bungalow/03-kamar-depan.jpg","AC & Wi-Fi","On",(60,50),(35,50)),
("04-kamar-mandi-bambu","standard-bungalow/04-kamar-mandi-bambu.jpg","Kamar mandi","Bambu & batu alam",(36,40),(60,50)),
("05-shower-perlengkapan","standard-bungalow/05-kamar-mandi-toilet.jpg","Perlengkapan mandi","Lengkap",(36,40),(60,50)),
("06-senja-dari-sini","senja/74-matahari-menyentuh-laut-kapal.jpg","Senja","Beberapa langkah dari teras",(30,30),(50,50)),
]
mark=open(os.path.join(ROOT,"assets/mark-sunari-driftwood.svg")).read()
logo="file://"+os.path.join(ROOT,"assets/logo-sunari-color-dark.png")
def card(fmt,w,h,k,s):
    slug,src,t,st,pp,fp=s; i=0 if fmt=="google" else 1
    return f'''<div class="tpl {fmt}" id="{fmt}--{slug}" style="width:{w}px;height:{h}px;background-image:url('file://{PH+src}');background-position:50% {fp[i]}%">
<div class="shade"></div><img class="logo" src="{logo}">
<div class="pill" style="top:{pp[i]}%"><div class="ic">{mark}</div><div class="tx"><b>{t}</b><span>{st}</span></div><div class="dots"><i></i><i></i><i></i></div></div>
<div class="no">{k}/6</div></div>'''
body="".join(card("google",1200,900,k,s) for k,s in enumerate(S,1))+"".join(card("instagram",1080,1350,k,s) for k,s in enumerate(S,1))
html=f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#222}}
.tpl{{position:relative;background-size:cover;overflow:hidden;margin-bottom:10px;font-family:Montserrat,sans-serif}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,14,10,.45) 0%,rgba(20,14,10,0) 34%)}}
.logo{{position:absolute;top:34px;left:50%;transform:translateX(-50%);width:300px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.55))}}
.instagram .logo{{top:60px;width:320px}}
.pill{{position:absolute;left:50%;transform:translate(-50%,-50%);min-width:430px;height:104px;padding:0 34px;box-sizing:border-box;
 display:flex;align-items:center;gap:26px;border-radius:52px;background:rgba(251,244,236,.9);backdrop-filter:blur(14px);box-shadow:0 8px 30px rgba(0,0,0,.18)}}
.ic svg{{width:50px;height:50px;display:block}}
.tx{{flex:1;display:flex;flex-direction:column;align-items:center;line-height:1.15;white-space:nowrap}}
.tx b{{font-weight:500;font-size:29px;color:#5A3E31}}.tx span{{font-size:21px;color:#A67C64;margin-top:3px}}
.dots{{display:flex;gap:6px}}.dots i{{width:7px;height:7px;border-radius:50%;background:#C9B29E;display:block}}
.no{{position:absolute;right:34px;bottom:28px;font-size:18px;letter-spacing:2px;color:rgba(251,244,236,.9);text-shadow:0 1px 4px rgba(0,0,0,.5)}}
</style></head><body>{body}</body></html>'''
open(os.path.join(HERE,"standard.html"),"w").write(html); print("ok")
