"""Optimalkan, color-grade, dan pertajam foto website SunaRi.
Jalankan dari folder website/:  python3 build_images.py"""
from PIL import Image, ImageOps, ImageEnhance, ImageFilter
import numpy as np, os
P = "../assets/photos/"
# nama: (file, lebar, profil)
M = {
 "hero":("senja/33-payung-kelapa-senja-1749.jpg",2000,"sunset"),
 "story":("senja/59-makan-senja-payung-1810.jpg",1800,"sunset"),
 "room-vip-standard":("vip-standard-bungalow/01-eksterior-rumah-panggung.jpg",1100,"day"),
 "room-standard":("standard-bungalow/01-teras-view-laut.jpg",1100,"day"),
 "room-superior":("superior-bungalow/02-eksterior-depan.jpg",1100,"day"),
 "room-vip-superior":("vip-superior-bungalow/01-eksterior-a-frame.jpg",1100,"day"),
 "room-family":("family-superior-bungalow/01-eksterior-taman.jpg",1100,"day"),
 "exp-kayak":("senja/45-dua-kayak-matahari-1751.jpg",1000,"sunset"),
 "exp-ayunan":("aktivitas/05-ayunan-raksasa-senja.jpg",1000,"sunset"),
 "exp-resto":("resto/02-bakar-cumi-ayam.jpg",1000,"food"),
 "exp-pulau":("polassi-tambolongan/07-punggung-bukit-nane-dan-teluk.jpg",1400,"day"),
 "g1":("senja/24-pohon-tepi-pantai-senja.jpg",900,"sunset"),
 "g2":("senja/28-matahari-di-bawah-daun.jpg",900,"sunset"),
 "g3":("senja/29-dua-kursi-menghadap-senja.jpg",900,"sunset"),
 "g4":("senja/53-afterglow-lampu-gantung-1807.jpg",900,"sunset"),
 "g5":("pantai/04-kursi-santai-bawah-pohon.jpg",900,"day"),
 "g6":("malam/18-kelapa-dan-bintang.jpg",900,"night"),
 # --- halaman Pengalaman ---
 "pg-hero":("senja/11-kayak-dan-pulau.jpg",1800,"sunset"),
 "pg-kayak":("senja/09-kayak-pasangan.jpg",1100,"sunset"),
 "pg-ayunan":("aktivitas/06-ayunan-gaun-merah-senja.jpg",1000,"sunset"),
 "spot-pantai":("senja/35-matahari-cakrawala-1751.jpg",800,"sunset"),
 "spot-ayunan":("aktivitas/07-ayunan-gaun-merah-tengah.jpg",800,"sunset"),
 "spot-teras":("senja/43-teras-bingkai-daun-b-1743.jpg",800,"sunset"),
 "spot-kayak":("senja/41-kayak-single-belakang-b-1753.jpg",800,"sunset"),
 "spot-pohon":("senja/24-pohon-tepi-pantai-senja.jpg",800,"sunset"),
 "spot-payung":("senja/32-payung-lampu-senja-1751.jpg",800,"sunset"),
 "tur-gusung":("gusung/04-udara-teluk-dan-terumbu.jpg",900,"day"),
 "tur-bahuluang":("bahuluang/10-air-dangkal-toska.jpg",1000,"day"),
 "tur-polassi":("polassi-tambolongan/07-punggung-bukit-nane-dan-teluk.jpg",1000,"day"),
 "tur-opentrip":("bahuluang/12-berjalan-di-pasir-timbul.jpg",1000,"day"),
 "tur-gua":("bahuluang/06-gua-lipang-stalaktit.jpg",1000,"day"),
 # --- halaman Menuju SunaRi ---
 "lk-hero":("senja/36-jalan-setapak-taman-golden.jpg",1800,"sunset"),
 # --- halaman Bajoy Beach Resto ---
 "bj-hero":("senja/59-makan-senja-payung-1810.jpg",1800,"sunset"),
 "bj-grill":("resto/02-bakar-cumi-ayam.jpg",900,"food"),
 "bj-malam":("resto/03-resto-malam.jpg",900,"night"),
 "bj-taman":("resto/05-makan-malam-taman.jpg",900,"night"),
 "bj-lampu":("malam/17-tepi-pantai-lampu-gantung.jpg",1100,"night"),
 "bj-meja":("senja/50-meja-dua-gelas-bawah-daun-1752.jpg",900,"sunset"),
 "bj-kopi":("resto/black-coffee.jpg",900,"food"),
 "bj-milkshake":("resto/coklat-milkshake-2-gelas.jpg",900,"food"),
 "bj-esteh":("resto/es-teh-lemon-tea.jpg",900,"food"),
 "bj-greentea":("resto/green-tea-orange-milk-tea.jpg",900,"food"),
 # --- halaman Tentang & Kebijakan (crop opsional: potongan atas–bawah, pecahan tinggi) ---
 "tt-hero":("senja/57-matahari-cakrawala-emas-1753.jpg",1800,"sunset",(.27,.73)),
 "tt-perahu":("senja/70-perahu-nelayan-daun-kelapa.jpg",1000,"sunset"),
 "tt-nelayan":("pantai/02-perahu-nelayan-biru.jpg",1000,"day"),
 "tt-taman":("senja/55-taman-bougenvil-kelapa-1748.jpg",900,"sunset"),
 "kb-hero":("taman/05-meja-taman-view-laut-gazebo.jpg",1800,"day"),
}
# kontras, saturasi, kecerahan, hangat (+R/-B), angkat bayangan
PROF = {
 "sunset":dict(c=1.08,s=1.10,b=1.03,warm=4,shadow=.10),
 "day":   dict(c=1.07,s=1.12,b=1.02,warm=3,shadow=.12),
 "food":  dict(c=1.06,s=1.08,b=1.05,warm=5,shadow=.12),
 "night": dict(c=1.05,s=1.08,b=1.10,warm=0,shadow=.06),
 "interior": dict(c=1.05,s=1.00,b=1.03,warm=0,shadow=.14),
}
def grade(im,p):
    a=np.asarray(im).astype(np.float32)/255
    # angkat bayangan lembut (detail tidak hilang di area gelap)
    lum=(a*[.299,.587,.114]).sum(2,keepdims=True)
    a=a+p["shadow"]*(1-lum)**2*(1-a)*.5
    a[...,0]*=1+p["warm"]/255*2; a[...,2]*=1-p["warm"]/255*2
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
    im=ImageEnhance.Contrast(im).enhance(p["c"])
    im=ImageEnhance.Color(im).enhance(p["s"])
    im=ImageEnhance.Brightness(im).enhance(p["b"])
    return im
# foto kamar (halaman Kamar): galeri 1400 px, hero 2000 px
from rooms_data import ROOMS
os.makedirs("img/kamar", exist_ok=True)
for r in ROOMS:
    for code, *_ in r["photos"]:
        src = f'{r["folder"]}/{code}.jpg'
        prof = "day" if ("eksterior" in code or code.startswith("0") and "teras" in code) else "interior"
        M[f'kamar/{r["slug"]}-{code[:2]}'] = (src, 1280, prof)
    M[f'kamar/{r["slug"]}-hero'] = (f'{r["folder"]}/{r["hero"]}.jpg', 1800, "day")

def build(k, f, w, prof, crop=None):
    im=ImageOps.exif_transpose(Image.open(P+f)).convert("RGB")
    if crop: im=im.crop((0,round(im.height*crop[0]),im.width,round(im.height*crop[1])))
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im=grade(im,PROF[prof])
    # pertajam setelah resize: unsharp halus
    im=im.filter(ImageFilter.UnsharpMask(radius=1.4,percent=85,threshold=2))
    if k.startswith("kamar/") and not k.endswith("-hero"):
        # galeri kamar: versi besar untuk lightbox + thumbnail untuk grid
        im.save(f"img/{k}.webp","WEBP",quality=74,method=6)
        t=im.resize((720,round(im.height*720/im.width)),Image.LANCZOS)
        t.save(f"img/{k}-t.webp","WEBP",quality=74,method=6)
    else:
        im.save(f"img/{k}.webp","WEBP",quality=82 if not k.startswith("kamar/") else 70,method=6)
        if k.endswith("-hero") or k == "hero":  # versi ponsel
            m=im.resize((900,round(im.height*900/im.width)),Image.LANCZOS)
            m.save(f"img/{k}-m.webp","WEBP",quality=72,method=6)
        elif im.width > 900:  # versi kecil untuk srcset (ponsel & kartu)
            m=im.resize((800,round(im.height*800/im.width)),Image.LANCZOS)
            m.save(f"img/{k}-s.webp","WEBP",quality=74,method=6)

if __name__ == "__main__":
    import sys
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    n = 0
    for k,v in M.items():
        if only and not k.startswith(only): continue
        build(k,*v); n += 1
    print("selesai", n, "foto")
