"""Seri kamar (Standard Bungalow, VIP Standard Bungalow), gaya foto berlabel (label + panah melengkung menunjuk fasilitas).
Label dua bahasa: Indonesia (atas) dan Inggris (bawah).
Ukuran berlabel: Google posting 1200x900, Google foto 1200x1200, Instagram 1080x1350, Story 1080x1920,
WhatsApp Status 1080x1920, WhatsApp katalog 1080x1080. Story & WhatsApp memuat nomor WhatsApp reservasi kamar.
Booking.com: foto bersih tanpa label/logo (aturan Booking.com), lanskap 4:3 resolusi penuh (min. 2048x1080).
Jalankan: python3 gbp/desain/standard.py [standard|vip-standard] && node gbp/desain/render_standard.js [standard|vip-standard]
Koordinat label dan target dalam % foto sumber (persegi atau lanskap)."""
import os, json
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
PH=os.path.join(ROOT,"assets/photos/")
FMT={"google":(1200,900),"google-foto":(1200,1200),"instagram":(1080,1350),"story":(1080,1920),
     "whatsapp-status":(1080,1920),"whatsapp-katalog":(1080,1080),
     # Booking.com berlabel: dirender 1496x1122 dengan skala 2x -> 2992x2244. Tanpa logo, nomor slide, dan nomor WhatsApp.
     "booking-label":(1496,1122)}
# Format yang memuat nomor WhatsApp untuk reservasi kamar
CTA={"story","whatsapp-status","whatsapp-katalog"}
WA_LOKAL="0821-8903-3044"; WA_INTL="+62 821-8903-3044"
PHONE='<svg viewBox="0 0 24 24"><path fill="#fff" d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>'
# slug, foto, fokus potong {google: y%, instagram: x%, story: x%}, [(label ID, label EN, target x,y, label x,y)]
import sys
from PIL import Image, ImageOps
# Tipe kamar: python3 gbp/desain/standard.py [standard|vip-standard]
ROOM=sys.argv[1] if len(sys.argv)>1 else "standard"
STANDARD_S=[
("01-teras-menghadap-laut","standard-bungalow/01-teras-view-laut.jpg",{"google":55,"booking":55,"instagram":20,"story":30},[
 ("Atap kayu tinggi","High timber roof",62,18,76,9),("Pemandangan laut","Sea view",7,53,15,44),("Taman tropis","Tropical garden",62,52,72,44),
 ("Pintu teras","Terrace gate",53,62,66,66),("Meja & bangku kayu","Wooden table & benches",20,66,30,82),("Lantai kayu","Wooden floor",62,86,76,92)]),
("02-queen-bed","standard-bungalow/02-kamar-sudut.jpg",{"google":70,"booking":70,"instagram":55,"story":50},[
 ("AC","Air conditioning",34,28,20,18),("Atap tinggi","High ceiling",70,14,80,7),("Bantal ekstra","Extra pillows",60,60,54,49),("Tirai blackout","Blackout curtains",88,52,86,42),
 ("Tempat tidur queen","Queen bed",40,70,18,58),("Meja samping","Side table",82,73,84,88)]),
("03-ac-wifi","standard-bungalow/03-kamar-depan.jpg",{"google":70,"booking":70,"instagram":40,"story":50},[
 ("AC","Air conditioning",50,33,50,22),("Atap kayu tinggi","High timber roof",24,14,22,6),("Meja kerja/rias","Work & vanity desk",8,68,12,56),("Tirai","Curtains",84,48,84,37),
 ("Bantal","Pillows",81,65,72,45),("Tempat tidur queen","Queen bed",48,70,46,58)]),
("04-kamar-mandi-bambu","standard-bungalow/04-kamar-mandi-bambu.jpg",{"google":50,"booking":50,"instagram":50,"story":62},[
 ("Cermin besar","Large mirror",25,30,24,9),("Meja kayu","Wooden counter",30,53,30,64),("Dinding bambu","Bamboo walls",57,32,57,17),("Shower","Shower",73,32,84,38),
 ("Toilet duduk","Western toilet",96,62,86,52)]),
("05-shower-perlengkapan","standard-bungalow/05-kamar-mandi-toilet.jpg",{"google":50,"booking":50,"instagram":50,"story":62},[
 ("Wastafel","Washbasin",18,60,14,46),("Shower","Shower",43,25,28,32),("Jendela","Window",73,22,74,9),("Semprotan","Bidet spray",66,52,58,57),
 ("Toilet duduk","Western toilet",79,74,88,59),("Meja wastafel kayu","Wooden vanity",20,70,15,83)]),
("06-senja-dari-sini","senja/74-matahari-menyentuh-laut-kapal.jpg",{"google":60,"booking":60,"instagram":50,"story":48},[
 ("Matahari terbenam","Sunset",54,57,66,46),("Kapal","Boat",30,62,22,73),("Laut tenang","Calm sea",52,82,70,84)]),
]
# VIP Standard: foto sumber lanskap 4:3. Fokus "square" = posisi x% untuk ukuran 1:1.
VIP_STANDARD=[
("01-rumah-panggung-rumbia","vip-standard-bungalow/01-eksterior-rumah-panggung.jpg",{"google":50,"booking":50,"square":45,"instagram":45,"story":45},[
 ("Atap rumbia","Thatched roof",62,33,72,20),("Rumah panggung","Stilt house",46,72,60,86),("Teras pribadi","Private terrace",37,55,30,40),
 ("Taman tropis","Tropical garden",85,74,86,62)]),
("02-teras-menghadap-pantai","vip-standard-bungalow/02-teras-view-pantai.jpg",{"google":50,"booking":50,"square":50,"instagram":50,"story":50},[
 ("Pemandangan laut","Sea view",62,52,72,30),("Pantai Sunari","Sunari Beach",48,67,30,44),("Atap kayu melengkung","Curved timber roof",22,22,20,9),
 ("Meja kayu","Wooden table",14,82,12,66),("Lantai kayu","Wooden floor",58,88,74,90)]),
("03-teras-samping","vip-standard-bungalow/03-teras-samping.jpg",{"google":50,"booking":50,"square":60,"instagram":70,"story":55},[
 ("Meja & kursi kayu","Wooden table & chairs",37,60,35,40),("Pemandangan laut","Sea view",84,55,85,40),("Pohon kelapa","Coconut palms",66,42,68,25),
 ("Lantai kayu","Wooden floor",40,82,25,90)]),
("04-king-bed","vip-standard-bungalow/05-kamar-sudut.jpg",{"google":50,"booking":50,"square":45,"instagram":45,"story":40},[
 ("AC","Air conditioning",37,36,30,22),("Lampu dinding","Wall lights",21,38,9,52),("Bantal ekstra","Extra pillows",38,56,55,44),
 ("Tirai blackout","Blackout curtains",86,55,77,36),("Tempat tidur king","King bed",47,64,70,70),("Meja samping","Side table",23,65,10,85)]),
("05-kopi-teh-ac","vip-standard-bungalow/06-kamar-depan.jpg",{"google":50,"booking":50,"square":55,"instagram":55,"story":55},[
 ("Atap kayu tinggi","High timber roof",40,14,22,12),("AC","Air conditioning",62,29,80,16),("Lampu dinding","Wall lights",69,35,86,44),
 ("Kopi/teh & kettle","Coffee/tea & kettle",36,45,22,32),("Tempat tidur king","King bed",45,56,20,75)]),
("06-kamar-luas","vip-standard-bungalow/07-kamar-samping.jpg",{"google":50,"booking":50,"square":45,"instagram":45,"story":40},[
 ("AC","Air conditioning",30,22,18,9),("Lampu dinding","Wall lights",34,34,46,28),("Tirai blackout","Blackout curtains",86,40,72,30),
 ("Bantal ekstra","Extra pillows",33,52,14,55),("Tempat tidur king","King bed",60,58,62,44),("Meja samping","Side table",25,73,12,88)]),
("07-wastafel-gantungan-baju","vip-standard-bungalow/08-wastafel-gantungan.jpg",{"google":50,"booking":50,"square":62,"instagram":65,"story":65},[
 ("Gantungan baju","Clothes rack",50,25,42,38),("Cermin","Mirror",74,32,82,15),("Wastafel","Washbasin",74,58,80,72),
 ("Meja wastafel kayu","Wooden vanity",62,62,58,82)]),
("08-toilet","vip-standard-bungalow/09-toilet.jpg",{"google":50,"booking":50,"square":60,"instagram":62,"story":65},[
 ("Kamar mandi dalam","En-suite bathroom",42,40,30,20),("Toilet duduk","Western toilet",68,70,50,86),("Semprotan","Bidet spray",87,30,78,17)]),
("09-shower-perlengkapan-mandi","vip-standard-bungalow/10-kamar-mandi-shower.jpg",{"google":50,"booking":50,"square":55,"instagram":55,"story":60},[
 ("Shower","Shower",71,9,56,24),("Perlengkapan mandi","Toiletries",74,41,63,53),("Toilet duduk","Western toilet",25,75,42,62),
 ("Semprotan","Bidet spray",24,38,15,28)]),
]
# room: (folder keluaran, slide berlabel, foto Booking.com tambahan tanpa label)
ROOMS={"standard":("standard-bungalow",STANDARD_S,[]),
       "vip-standard":("vip-standard-bungalow",VIP_STANDARD,[("10-teras-view-laut","vip-standard-bungalow/04-teras-view-laut.jpg",{"booking":50})])}
OUT,S,EXTRA=ROOMS[ROOM]
def size(src):
    return ImageOps.exif_transpose(Image.open(PH+src)).size

logo="file://"+os.path.join(ROOT,"assets/logo-sunari-color-dark.png")
cards=[]
for fmt,(W,H) in FMT.items():
    for k,(slug,src,foc,ann) in enumerate(S,1):
        if W>H: fx,fy=50,foc.get(fmt,foc["booking"])
        elif W==H: fx,fy=foc.get("square",50),50
        else: fx,fy=foc.get(fmt,foc["story"]),50
        iw,ih=size(src)
        data=json.dumps({"W":W,"H":H,"iw":iw,"ih":ih,"fx":fx/100,"fy":fy/100,"ann":ann})
        tall=" tall" if H/W>1.6 else ""
        cta=(f'<div class="wa"><span class="wi">{PHONE}</span><span>Reservasi kamar · Room reservation</span>'
             f'<b>{WA_LOKAL}</b></div>') if fmt in CTA else ""
        cards.append(f'''<div class="tpl {fmt}{tall}{' cta' if cta else ''}" id="{fmt}--{slug}" data-a='{data}' style="width:{W}px;height:{H}px;background-image:url('file://{PH+src}');background-position:{fx}% {fy}%">
<div class="shade"></div><img class="logo" src="{logo}"><svg class="ar" width="{W}" height="{H}"></svg>{cta}<div class="no">{k}/{len(S)}</div></div>''')
html=f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#222}}
.tpl{{position:relative;background-size:cover;overflow:hidden;margin-bottom:10px;font-family:Montserrat,sans-serif}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,14,10,.42) 0%,rgba(20,14,10,0) 22%)}}
.logo{{position:absolute;top:26px;left:50%;transform:translateX(-50%);width:240px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.55));z-index:3}}
.tall .logo{{top:70px;width:280px}}
.ar{{position:absolute;inset:0;z-index:1;overflow:visible}}
.lb{{position:absolute;z-index:2;transform:translate(-50%,-50%);background:rgba(90,62,49,.94);color:#FBF4EC;font-weight:600;
 font-size:33px;line-height:1.12;padding:11px 22px;border-radius:14px;border:1.5px solid rgba(251,244,236,.4);
 box-shadow:0 4px 14px rgba(0,0,0,.3);white-space:nowrap;text-align:center}}
.lb b{{display:block;font-weight:600}}.lb i{{display:block;font-style:normal;font-weight:500;font-size:.62em;opacity:.82;margin-top:3px;letter-spacing:.3px}}
.google .lb,.google-foto .lb{{font-size:27px;padding:9px 18px}}
.no{{position:absolute;right:30px;bottom:24px;font-size:18px;letter-spacing:2px;color:rgba(251,244,236,.92);text-shadow:0 1px 4px rgba(0,0,0,.6);z-index:3}}
.tall .no{{bottom:60px}}
.wa{{position:absolute;left:50%;transform:translateX(-50%);bottom:270px;z-index:4;display:flex;align-items:center;gap:12px;
 background:rgba(20,14,10,.42);backdrop-filter:blur(6px);border:1px solid rgba(251,244,236,.25);border-radius:40px;
 padding:9px 22px 9px 10px;white-space:nowrap;color:rgba(251,244,236,.92);font-size:21px;font-weight:500}}
.wa b{{font-weight:600;font-size:24px;color:#FBF4EC;letter-spacing:.3px}}
.wi{{width:34px;height:34px;border-radius:50%;background:#25D366;display:flex;align-items:center;justify-content:center;flex:none}}
.wi svg{{width:19px;height:19px}}
.whatsapp-katalog .wa{{bottom:24px;font-size:19px}}.whatsapp-katalog .wa b{{font-size:22px}}
.whatsapp-katalog .no{{bottom:auto;top:24px}}
.booking-label .logo,.booking-label .no,.booking-label .shade{{display:none}}
.booking-label .lb{{font-size:30px;padding:10px 20px}}
</style></head><body>{"".join(cards)}
<script>
const NS='http://www.w3.org/2000/svg';
document.querySelectorAll('.tpl').forEach(t=>{{
 const a=JSON.parse(t.dataset.a), W=a.W, H=a.H; // foto ditarik "cover"
 const sc=Math.max(W/a.iw,H/a.ih), dw=a.iw*sc, dh=a.ih*sc, x0=(dw-W)*a.fx, y0=(dh-H)*a.fy;
 const P=(x,y)=>[x/100*dw-x0, y/100*dh-y0];
 const svg=t.querySelector('svg');
 svg.innerHTML='<defs><marker id="h'+t.id+'" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L10,5 L0,10 L3,5 Z" fill="#FBF4EC"/></marker><filter id="s'+t.id+'"><feDropShadow dx="0" dy="1.5" stdDeviation="2" flood-opacity=".55"/></filter></defs>';
 const logoBox=t.classList.contains('booking-label')?{{x1:0,x2:0,y1:0,y2:0}}:{{x1:W/2-170,x2:W/2+170,y1:0,y2:(t.classList.contains('tall')?200:130)}};
 const wa=t.querySelector('.wa'); const ctaTop=wa?wa.offsetTop-14:H;
 a.ann.forEach(([txt,en,tx,ty,lx,ly],i)=>{{
  let [X,Y]=P(tx,ty); if(X<W*.03||X>W*.97||Y<H*.03||Y>Math.min(H*.97,ctaTop-40)) return;
  let [LX,LY]=P(lx,ly);
  const el=document.createElement('div'); el.className='lb'; el.innerHTML='<b>'+txt+'</b>'+(en&&en!==txt?'<i>'+en+'</i>':''); t.appendChild(el);
  const bw=el.offsetWidth, bh=el.offsetHeight, m=22;
  LX=Math.min(Math.max(LX,bw/2+m),W-bw/2-m); LY=Math.min(Math.max(LY,bh/2+m),H-bh/2-m-40,ctaTop-bh/2-16);
  if(LX+bw/2>logoBox.x1&&LX-bw/2<logoBox.x2&&LY-bh/2<logoBox.y2) LY=logoBox.y2+bh/2+8;
  el.style.left=LX+'px'; el.style.top=LY+'px';
  // titik awal: tepi kotak label ke arah target
  let dx=X-LX, dy=Y-LY; const d=Math.hypot(dx,dy); if(d<bh) return;
  const sx=Math.abs(dx)>0?(bw/2+8)/Math.abs(dx):1e9, sy=Math.abs(dy)>0?(bh/2+8)/Math.abs(dy):1e9, s=Math.min(sx,sy);
  const ax=LX+dx*s, ay=LY+dy*s; const L=Math.hypot(X-ax,Y-ay); if(L<25) return;
  const ex=X-(X-ax)/L*12, ey=Y-(Y-ay)/L*12;
  const side=(i%2?1:-1), cx=(ax+ex)/2+(-(ey-ay))/L*L*0.22*side, cy=(ay+ey)/2+((ex-ax))/L*L*0.22*side;
  const p=document.createElementNS(NS,'path');
  p.setAttribute('d',`M${{ax}},${{ay}} Q${{cx}},${{cy}} ${{ex}},${{ey}}`); p.setAttribute('fill','none'); p.setAttribute('stroke','#FBF4EC');
  p.setAttribute('stroke-width','5'); p.setAttribute('stroke-linecap','round'); p.setAttribute('marker-end','url(#h'+t.id+')'); p.setAttribute('filter','url(#s'+t.id+')');
  svg.appendChild(p);
 }});
}});
</script></body></html>'''
open(os.path.join(HERE,ROOM+".html"),"w").write(html); print("ok",len(cards))

# Booking.com: foto bersih (tanpa label, panah, atau logo), lanskap 4:3, resolusi penuh tanpa pembesaran
BK=os.path.join(ROOT,"gbp",OUT,"booking"); os.makedirs(BK,exist_ok=True)
for slug,src,foc,*_ in S+EXTRA:
    im=ImageOps.exif_transpose(Image.open(PH+src)).convert("RGB"); w,h=im.size
    cw,ch=(w,w*3//4) if w/h<=4/3 else (h*4//3,h)
    x=(w-cw)//2; y=int((h-ch)*foc["booking"]/100)
    out=im.crop((x,y,x+cw,y+ch)); assert out.width>=2048 and out.height>=1080, (slug,out.size)
    out.save(os.path.join(BK,slug+".jpg"),quality=92,subsampling=0)
print("booking ok")
