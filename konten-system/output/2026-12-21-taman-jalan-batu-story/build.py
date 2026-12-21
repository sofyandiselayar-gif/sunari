"""Story 7 frame 1080x1920 "Jalan Batu di Taman SunaRi" (IDE-042), pendamping carousel output/2026-12-21-taman-jalan-batu.
Foto taman penuh layar (foto ditonjolkan), teks singkat di atas, WhatsApp di setiap frame (aturan 18).
Zona aman: teks y ≥ 270, ±250 px bawah kosong.
Jalankan dari konten-system/:
  python3 output/2026-12-21-taman-jalan-batu-story/build.py
  python3 scripts/render_hq.py output/2026-12-21-taman-jalan-batu-story/story.html output/2026-12-21-taman-jalan-batu-story/ig --ukuran 1080x1920
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
sys.path.insert(0, str(KS / "scripts"))
import warna

ED = H / "edit"; ED.mkdir(exist_ok=True)
F = "../assets/photos/"
WA = "0821-8903-3044"
WA_SVG = '<svg viewBox="0 0 32 32" fill="#fff"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'
VEIL = "inset:0;background:linear-gradient(180deg,rgba(30,18,10,.64) 0%,rgba(30,18,10,.4) 26%,rgba(30,18,10,0) 40%)"


def potong(rel, kotak):
    """Potong dulu (mis. buang cap tanggal) ke edit/, hasilnya dipakai sebagai data-mentah resolusi penuh."""
    p = KS / rel
    out = ED / f"{p.stem}-potong.jpg"
    if not out.exists():
        im = warna.buka_srgb(p); W, Hh = im.size
        warna.simpan(im.crop((int(kotak[0] * W), int(kotak[1] * Hh), int(kotak[2] * W), int(kotak[3] * Hh))), out, 95)
    return str(out.relative_to(KS))


def latar(rel, fx=.5, fy=.5):
    src = ED / (pathlib.Path(rel).stem + "-1080x1920.jpg")
    if not src.exists():
        warna.simpan(warna.jernihkan(warna.perkecil(warna.buka_srgb(KS / rel), (2160, 3840), (fx, fy)), .3), src, 92)
    return (f'<img class="bg" src="edit/{src.name}" data-mentah="{rel}" data-fx="{fx}" data-fy="{fy}" '
            'style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover" alt="">')


def wa(top):
    return f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span class="wa">{WA_SVG}WhatsApp {WA}</span></div>'


def teks(kicker, judul, isi=""):
    s = f'<div class="isi" style="color:#FBF4EC;font-size:40px;margin-top:22px">{isi}</div>' if isi else ""
    return (f'<div class="sh" style="position:absolute;left:72px;right:72px;top:300px;color:#FBF4EC">'
            f'<div class="kicker" style="color:#FDB15D;font-size:26px">{kicker}</div>'
            f'<div class="judul" style="color:#FBF4EC;font-size:82px;margin-top:18px">{judul}</div>{s}</div>')


def frame(rel, fx, fy, isi, veil=VEIL):
    return f'<div class="s" style="background:transparent">{latar(rel, fx, fy)}<div class="veil" style="{veil}"></div>{isi}</div>'


G = 'style="color:#FDB15D"'
FR = [
    frame(F + "vip-superior-bungalow/01-eksterior-a-frame.jpg", .55, .5,
          teks("Seri taman SunaRi", f'Ada taman yang<br>menunggumu, <i {G}>tepat<br>di depan pintu.</i>') + wa(1560)),
    frame(F + "taman/06-jalan-setapak-kamboja.jpg", .7, .5,
          teks("Jalan batu", f'Berkelok di bawah<br><i {G}>pohon kamboja.</i>', "Daunnya menaungi langkahmu.") + wa(1560)),
    frame(potong(F + "taman/02-bungalow-bougainvillea.jpg", (0, 0, 1, .9)), .5, .5,
          teks("Warna di kiri-kanan", f'Bougenvil<br><i {G}>merah muda.</i>', "Siapkan kameramu.") + wa(1300)),
    # polling: stiker di y ±700–950 (dedaunan kamboja di atas meja), jangan menutupi meja
    frame(F + "taman/08-meja-taman-kamboja-a.jpg", .45, .5,
          teks("Jawab dulu", f'Duduk di sini,<br><i {G}>atau jalan terus?</i>', "Pilih di polling bawah ini.") + wa(1560)),
    frame(F + "senja/36-jalan-setapak-taman-golden.jpg", .5, .5,
          teks("Menjelang sore", f'Cahaya sore<br><i {G}>di sela pohon kelapa.</i>') + wa(1560)),
    frame(F + "malam/19-taman-bulan-jembatan.jpg", .5, .5,
          teks("Setelah gelap", f'Malam hari,<br><i {G}>taman berganti wajah.</i>', "Bougenvil di bawah cahaya bulan.") + wa(1560)),
    frame(F + "taman/12-meja-taman-portrait.jpg", .5, .5,
          '<div class="sh" style="position:absolute;left:72px;right:72px;top:300px;text-align:center;color:#FBF4EC">'
          f'<div class="judul" style="color:#FBF4EC;font-size:76px">Pelan-pelan saja.</div>'
          f'<div class="judul" style="color:#FDB15D;font-size:76px;font-style:italic;margin-top:6px">Tamannya tidak<br>ke mana-mana.</div>'
          '<div class="isi" style="font-size:38px;margin-top:26px">Simpan untuk liburanmu.<br>Tag orang yang mau kamu ajak.</div></div>'
          + wa(960) +
          '<div style="position:absolute;left:0;right:0;top:815px;text-align:center">'
          '<img src="../../../assets/logo-sunari-color-dark.png" style="width:240px;height:auto;filter:drop-shadow(0 2px 12px rgba(0,0,0,.85))" alt="SunaRi Beach Resort Selayar"></div>',
          veil="inset:0;background:linear-gradient(180deg,rgba(30,18,10,.7) 0%,rgba(30,18,10,.55) 35%,rgba(30,18,10,.45) 58%,rgba(30,18,10,0) 72%)"),
]
CSS = (KS / "output/2026-12-21-taman-jalan-batu/gaya.css").read_text() + "\n.s{height:1920px}\n"
(H / "story.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                              '</style></head><body>' + "".join(FR) + '</body></html>')
print(len(FR), "frame ->", H / "story.html")
