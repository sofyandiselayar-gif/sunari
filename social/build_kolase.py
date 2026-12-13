"""Template Story "Kolase Tipografi" (1080x1920): 5 foto kolase + judul kuning besar + subjudul + ikon + menu kata.
Gaya diadaptasi dari referensi kolase foto jalanan (judul besar di pertemuan foto, kotak transparan, caption tipis).
Edit CONTENT lalu jalankan:
  python3 social/build_kolase.py && node social/render_kolase.js && python3 social/build_kolase.py --final
  -> social/story-kolase/<id>.jpg (1080x1920, JPEG q95 4:4:4 sRGB, siap unggah) + <id>.png

Kualitas HD: tiap foto dipotong di Python dari file resolusi penuh tepat ke ukuran kotak x2 (Lanczos + clarity
+ penajaman), sehingga browser tidak memperbesar/memperkecil foto. Halaman dirender 2x (2160x3840), lalu
diperkecil Lanczos ke 1080x1920 dan ditajamkan sedikit di ukuran unggah."""
import pathlib, sys
from PIL import Image
H = pathlib.Path(__file__).parent
sys.path.insert(0, str(H.parent / "konten-system" / "scripts"))
from warna import buka_srgb, jernihkan, pertajam, simpan
P = "../assets/photos/"
SKALA = 2
SLOT = {"tl": (644, 640), "tr": (430, 640), "mid": (1080, 636), "bl": (430, 632), "br": (644, 632)}
CACHE = H / "story-kolase" / "_slot"
OUT = H / "story-kolase"


def potong_slot(file, pos, cls, jernih):
    """Potong seperti object-fit:cover + object-position, langsung ke ukuran kotak x SKALA."""
    W, Hh = (v * SKALA for v in SLOT[cls])
    px, py = (float(v.strip("%")) / 100 for v in (pos or "50% 50%").split())
    tujuan = CACHE / f"{pathlib.Path(file).stem}_{cls}_{int(px*100)}-{int(py*100)}_{W}x{Hh}.jpg"
    if not tujuan.exists():
        img = buka_srgb(H.parent / "assets" / "photos" / file)
        k = max(W / img.width, Hh / img.height)
        cw, ch = W / k, Hh / k
        x, y = (img.width - cw) * px, (img.height - ch) * py
        if k > 1:
            print(f"  peringatan: {file} diperbesar {k:.2f}x untuk kotak {cls} (kurang tajam)")
        img = img.resize((W, Hh), Image.LANCZOS, box=(x, y, x + cw, y + ch))
        img = pertajam(jernihkan(img, jernih), 0.5)
        CACHE.mkdir(parents=True, exist_ok=True)
        simpan(img, tujuan, kualitas=96)
    return "story-kolase/_slot/" + tujuan.name

# ---- CONTENT: ganti teks & foto di sini ----
CONTENT = [
  dict(id="kolase-01",
       title=["Ngobrol", "Bareng Senja"], underline=True,
       sub="Datanglah sebelum matahari turun, duduk tanpa rencana, dan biarkan sore yang menentukan sisanya.",
       date="17.51 WITA", credit="", handle="@sunaribeachresortselayar",
       nav=["Pantai.", "Kayak.", "Dan.", "Senjanya"],
       tl="pantai/05-kursi-santai-dan-kayak.jpg", tr="pantai/02-perahu-nelayan-biru.jpg",
       mid="senja/28-matahari-di-bawah-daun.jpg", bl="aktivitas/01-kayak-sore.jpg", br="pantai/03-pulau-di-seberang.jpg",
       cap_top="DIAMBIL DI PANTAI SUNARI", cap_bottom="SUNARI BEACH RESORT SELAYAR"),
  # Seri trip akhir pekan (foto: assets/photos/trip/). Tambah "|x% y%" di nama foto untuk geser potongan.
  dict(id="trip-01-weekend", pagi=True,
       title=["Weekend,", "Start Trip"], underline=True,
       sub="Tas sudah di bagasi, kopi pagi sudah habis. Akhir pekan ini perjalanan dimulai dari halaman SunaRi.",
       date="WEEKEND TRIP", credit="", handle="@sunaribeachresortselayar",
       nav=["Kumpul.", "Angkut.", "Dan.", "Berangkat"],
       tl="trip/06-mobil-bawah-kelapa.jpg|50% 42%", tr="trip/05-jalan-ke-parkir.jpg|40% 50%",
       mid="trip/07-muat-tas-freedive.jpg|50% 58%", bl="trip/03-kumpul-di-gazebo.jpg|45% 60%", br="trip/08-naik-mobil.jpg|60% 50%",
       cap_top="AKHIR PEKAN DI SUNARI", cap_bottom="SUNARI BEACH RESORT SELAYAR"),
  dict(id="trip-02-snorkeling", pagi=True,
       title=["Snorkeling", "Pinang Beach"], underline=True,
       sub="Pagi-pagi perlengkapan sudah naik mobil. Tujuan hari ini: snorkeling di Pinang Beach.",
       date="TRIP SNORKELING", credit="", handle="@sunaribeachresortselayar",
       nav=["Pagi.", "Angkut.", "Dan.", "Snorkeling"],
       tl="trip/04-gazebo-berangkat.jpg|50% 55%", tr="trip/07-muat-tas-freedive.jpg|38% 55%",
       mid="trip/02-awan-pagi-pantulan-laut.jpg|50% 52%", bl="trip/06-mobil-bawah-kelapa.jpg|30% 50%", br="trip/01-kursi-meja-pagi.jpg|50% 62%",
       cap_top="NEXT STOP: PINANG BEACH", cap_bottom="SUNARI BEACH RESORT SELAYAR"),
  # Gabungan dua tema di atas dalam satu story
  dict(id="trip-03-gabungan", pagi=True, kuat=True,
       title=["Weekend Trip", "Pinang Beach"], underline=True,
       sub="Pagi ini tas sudah di bagasi, alat snorkeling siap. Akhir pekan dimulai: berangkat ke Pinang Beach.",
       date="WEEKEND · PAGI", credit="", handle="@sunaribeachresortselayar",
       nav=["Pagi.", "Kumpul.", "Dan.", "Berangkat"],
       tl="trip/06-mobil-bawah-kelapa.jpg|50% 42%", tr="trip/04-gazebo-berangkat.jpg|30% 55%",
       mid="trip/08-naik-mobil-plat-samar.jpg|50% 62%", bl="trip/01-kursi-meja-pagi.jpg|38% 62%", br="trip/07-muat-tas-freedive.jpg|45% 60%",
       cap_top="START TRIP DARI SUNARI", cap_bottom="SUNARI BEACH RESORT SELAYAR"),
]
# ---- akhir CONTENT ----

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#ccc;font-family:Montserrat,sans-serif;color:#fff}
.s{width:1080px;height:1920px;background:#1b130f;position:relative;overflow:hidden;margin:30px auto}
.ph{position:absolute;overflow:hidden;background:#2a1d16}
.ph img{width:100%;height:100%;object-fit:cover;display:block;filter:contrast(1.08) saturate(.92) brightness(.88) sepia(.12)}
.ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,12,8,.10),rgba(20,12,8,.38))}
/* kolase: 2 atas, 1 lebar tengah, 2 bawah (celah 6px) */
.tl{left:0;top:0;width:644px;height:640px}
.tr{left:650px;top:0;width:430px;height:640px}
.mid{left:0;top:646px;width:1080px;height:636px}
.bl{left:0;top:1288px;width:430px;height:632px}
.br{left:436px;top:1288px;width:644px;height:632px}
.mid::after{background:linear-gradient(90deg,rgba(20,12,8,.72),rgba(20,12,8,.35) 62%,rgba(20,12,8,.08))}
 /* mode pagi: lebih terang & segar, tanpa nuansa sepia */
.pagi .ph img{filter:contrast(1.05) saturate(1.05) brightness(1.02)}
.pagi .ph::after{background:linear-gradient(180deg,rgba(10,20,30,0),rgba(10,20,30,.22))}
.pagi .mid::after{background:linear-gradient(90deg,rgba(12,24,36,.62),rgba(12,24,36,.25) 62%,rgba(12,24,36,0))}
 /* foto utama ramai di kotak tengah: bayangan kiri & bawah lebih tebal agar teks terbaca */
.kuat .mid::after{background:linear-gradient(0deg,rgba(12,18,24,.75),rgba(12,18,24,0) 30%),linear-gradient(90deg,rgba(12,18,24,.8),rgba(12,18,24,.45) 55%,rgba(12,18,24,.05) 85%)}
.cap{position:absolute;font-size:17px;font-weight:500;letter-spacing:.42em;text-transform:uppercase;color:rgba(255,255,255,.92);z-index:3;text-shadow:0 1px 6px rgba(0,0,0,.55)}
.box{position:absolute;left:0;top:546px;width:142px;height:170px;background:rgba(251,244,236,.52);z-index:3}
.title{position:absolute;left:154px;top:520px;z-index:4;font-weight:700;font-size:108px;line-height:1.08;color:#FDB15D;letter-spacing:-.01em;text-shadow:0 4px 18px rgba(0,0,0,.35)}
.ul{position:absolute;left:154px;top:760px;width:420px;height:6px;background:#FDB15D;z-index:4}
.sub{position:absolute;left:154px;top:810px;width:520px;z-index:4;font-size:26px;line-height:1.5;font-weight:400;color:#fff}
.ico{position:absolute;left:154px;top:975px;z-index:4;display:flex;gap:16px}
.ico i{width:46px;height:46px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center}
.ico svg{width:24px;height:24px}
.rule{position:absolute;left:154px;top:1065px;width:200px;height:4px;background:#fff;z-index:4}
.date{position:absolute;left:154px;top:1100px;z-index:4;font-size:22px}
.credit{position:absolute;left:154px;top:1227px;z-index:4;font-size:20px;line-height:1.35}
.nav{position:absolute;right:48px;top:1218px;z-index:4;display:flex;gap:40px;align-items:center;font-size:21px}
.nav span.on{background:#FBF4EC;color:#5A3E31;padding:9px 22px;border-radius:30px;font-weight:600}
.logo{position:absolute;right:56px;top:150px;width:210px;z-index:4;filter:drop-shadow(0 2px 6px rgba(0,0,0,.4))}
"""
ICONS = ['<path d="M7 2h10a5 5 0 015 5v10a5 5 0 01-5 5H7a5 5 0 01-5-5V7a5 5 0 015-5zm5 5.5A4.5 4.5 0 1016.5 12 4.5 4.5 0 0012 7.5zm5.2-2.3a1.1 1.1 0 100 2.2 1.1 1.1 0 000-2.2z" fill="#1b130f"/>',
         '<path d="M3 5l7.5 6L3 19h3l6-5 6 5h3l-7.5-8L21 5h-3l-5.5 4.5L8 5z" fill="#1b130f"/>',
         '<path d="M13 22v-8h3l.5-3.5H13V8.6c0-1 .4-1.7 1.8-1.7h1.8V3.8c-.3 0-1.4-.2-2.6-.2-2.6 0-4.3 1.6-4.3 4.4v2.5H6.5V14h3.2v8z" fill="#1b130f"/>',
         '<path d="M3 7a3 3 0 013-3h12a3 3 0 013 3v10a3 3 0 01-3 3H6a3 3 0 01-3-3zm7 2v6l5-3z" fill="#1b130f"/>',
         '<path d="M12 2a10 10 0 100 20 10 10 0 000-20zm1 5v4h4v2h-4v4h-2v-4H7v-2h4V7z" fill="#1b130f"/>']

def slide(c):
    t = "<br>".join(c["title"])
    ul = '<div class="ul"></div>' if c.get("underline") else ""
    def ph(k, cls):
        f, _, pos = c[k].partition("|")
        src = potong_slot(f, pos, cls, c.get("jernih", 0.35))
        return f'<div class="ph {cls}"><img src="{src}" alt=""></div>'
    nav = "".join(f'<span class="{"on" if i == len(c["nav"])-1 else ""}">{n}</span>' for i, n in enumerate(c["nav"]))
    ico = "".join(f'<i><svg viewBox="0 0 24 24">{x}</svg></i>' for x in ICONS)
    return f'''<div class="s{" pagi" if c.get("pagi") else ""}{" kuat" if c.get("kuat") else ""}" id="{c["id"]}">
  {ph("tl","tl")}{ph("tr","tr")}{ph("mid","mid")}{ph("bl","bl")}{ph("br","br")}
  <img class="logo" src="../assets/logo-sunari-cream.png" alt="">
  <div class="cap" style="left:150px;top:440px">{c["cap_top"]}</div>
  <div class="box"></div>
  <div class="title">{t}</div>{ul}
  <div class="sub">{c["sub"]}</div>
  <div class="ico">{ico}</div><div class="rule"></div>
  <div class="date">{c["date"]}</div>
  <div class="credit">{(c["credit"] + " :<br>") if c.get("credit") else ""}<b>{c["handle"]}</b></div>
  <div class="nav">{nav}</div>
  <div class="cap" style="left:430px;top:1830px">{c["cap_bottom"]}</div>
</div>'''

html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Story Kolase SunaRi</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{"".join(slide(c) for c in CONTENT)}</body></html>'''
if "--final" in sys.argv:
    # render_kolase.js menyimpan versi 2x di story-kolase/_2x/; di sini diperkecil ke ukuran unggah IG
    for c in CONTENT:
        src = OUT / "_2x" / f'{c["id"]}.png'
        besar = Image.open(src).convert("RGB")
        img = pertajam(besar.resize((1080, 1920), Image.LANCZOS), 0.35)
        simpan(img, OUT / f'{c["id"]}.jpg', kualitas=95)
        simpan(img, OUT / f'{c["id"]}.png')
        # Folder ig/: siap unggah. 1080x1920 = ukuran tampil story biasa (Instagram tidak perlu memperkecil lagi);
        # 1440x2560 = spesifikasi story/Reels iklan (Ads Manager). JPEG q95, 4:4:4, sRGB tertanam.
        (OUT / "ig").mkdir(exist_ok=True)
        simpan(img, OUT / "ig" / f'{c["id"]}_story_1080x1920.jpg', kualitas=95)
        iklan = pertajam(besar.resize((1440, 2560), Image.LANCZOS), 0.3)
        simpan(iklan, OUT / "ig" / f'{c["id"]}_iklan_1440x2560.jpg', kualitas=95)
        print("final", c["id"], img.size, iklan.size)
else:
    (H / "kolase.html").write_text(html, encoding="utf-8")
    print("kolase.html ditulis,", len(CONTENT), "slide")
