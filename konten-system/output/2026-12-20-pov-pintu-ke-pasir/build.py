"""POV "Dari Pintu Bungalow ke Pasir" (IDE-037), VERSI FOTO: Reels/TikTok 9:16 dari 6 foto asli + Story 3 frame.
Versi video asli (POV berjalan + hitungan langkah) menunggu klip dari lokasi: lihat PANDUAN-REKAM.md.

Jalankan dari konten-system/:
  python3 output/2026-12-20-pov-pintu-ke-pasir/build.py          # tulis video.html + story.html
  python3 scripts/render_hq.py output/2026-12-20-pov-pintu-ke-pasir/video.html output/2026-12-20-pov-pintu-ke-pasir/frame --ukuran 1080x1920
  python3 scripts/render_hq.py output/2026-12-20-pov-pintu-ke-pasir/story.html output/2026-12-20-pov-pintu-ke-pasir/story --ukuran 1080x1920
  python3 scripts/render_hq.py output/2026-12-20-pov-pintu-ke-pasir/cover.html output/2026-12-20-pov-pintu-ke-pasir/cover --ukuran 1080x1920
  python3 output/2026-12-20-pov-pintu-ke-pasir/build.py video    # rakit reels.mp4 (zoom pelan + transisi)
Zona aman TikTok/Reels: teks di y 280–1440 dan x ≤ 930 (kanan & bawah tertutup tombol/caption).
"""
import json, pathlib, shutil, subprocess, sys, tempfile
from PIL import Image

H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
sys.path.insert(0, str(KS / "scripts"))
import warna
import render_hq

ED = H / "edit"; ED.mkdir(exist_ok=True)
F = "../assets/photos/"
WA = "0821-8903-3044"
WA_SVG = '<svg viewBox="0 0 32 32" fill="#fff"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'
VEIL_ATAS = "inset:0;background:linear-gradient(180deg,rgba(30,18,10,.62) 0%,rgba(30,18,10,.38) 30%,rgba(30,18,10,0) 46%)"


def latar(rel, fx=.5, fy=.5):
    src = ED / (pathlib.Path(rel).stem + "-2160x3840.jpg")
    if not src.exists():
        warna.simpan(warna.jernihkan(warna.perkecil(warna.buka_srgb(KS / rel), (2160, 3840), (fx, fy)), .3), src, 94)
    return (f'<img class="bg" src="edit/{src.name}" data-mentah="{rel}" data-fx="{fx}" data-fy="{fy}" '
            'style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover" alt="">')


def wa(top):
    return f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span class="wa">{WA_SVG}WhatsApp {WA}</span></div>'


def teks_atas(kicker, judul, isi="", top=300):
    k = f'<div class="kicker" style="color:#FDB15D;font-size:26px">{kicker}</div>' if kicker else ""
    s = f'<div class="isi" style="color:#FBF4EC;font-size:42px;margin-top:20px">{isi}</div>' if isi else ""
    return (f'<div class="sh" style="position:absolute;left:72px;right:150px;top:{top}px;color:#FBF4EC">{k}'
            f'<div class="judul" style="color:#FBF4EC;font-size:84px;margin-top:16px">{judul}</div>{s}</div>')


# (file, fx, fy, detik, isi overlay)
SHOT = [
    (F + "vip-superior-bungalow/10-teras-depan-pintu-kaca.jpg", .5, .5, 3.2,
     f'<div class="veil" style="{VEIL_ATAS}"></div>'
     + teks_atas("POV", 'Buka pintu<br><i style="color:#FDB15D">bungalow-mu,</i>', "lalu ikuti jalan batu ini.")),
    (F + "taman/03-taman-dari-teras-bungalow.jpg", .55, .5, 2.4,
     f'<div class="veil" style="{VEIL_ATAS}"></div>' + teks_atas("", "Turun dari teras…")),
    (F + "taman/06-jalan-setapak-kamboja.jpg", .74, .5, 2.6,
     f'<div class="veil" style="{VEIL_ATAS}"></div>' + teks_atas("", 'lewat bawah<br><i style="color:#FDB15D">pohon kamboja…</i>')),
    (F + "taman/05-meja-taman-view-laut-gazebo.jpg", .45, .5, 2.6,
     f'<div class="veil" style="{VEIL_ATAS}"></div>' + teks_atas("", "laut mulai<br>kelihatan.")),
    (F + "pantai/04-kursi-santai-bawah-pohon.jpg", .5, .5, 2.6,
     f'<div class="veil" style="{VEIL_ATAS}"></div>' + teks_atas("", 'Lalu, <i style="color:#FDB15D">tepi laut.</i>')),
    (F + "pantai/03-pulau-di-seberang.jpg", .5, .5, 4.2,
     '<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(30,18,10,.6) 0%,rgba(30,18,10,.55) 45%,rgba(30,18,10,.5) 62%,rgba(30,18,10,.2) 80%)"></div>'
     '<div class="sh" style="position:absolute;left:72px;right:150px;top:380px;text-align:center;color:#FBF4EC">'
     '<div class="judul" style="color:#FBF4EC;font-size:76px">Taman dulu,<br><i style="color:#FDB15D">lalu laut.</i></div>'
     '<div class="isi" style="font-size:38px;margin-top:30px">Simpan untuk liburanmu.<br>Tag orang yang mau kamu ajak.</div></div>'
     '<div style="position:absolute;left:0;right:78px;top:950px;text-align:center"><span class="wa">' + WA_SVG + f'WhatsApp {WA}</span></div>'
     '<div style="position:absolute;left:0;right:78px;top:1080px;text-align:center">'
     '<img src="../../../assets/logo-sunari-color-dark.png" style="width:260px;height:auto;filter:drop-shadow(0 2px 12px rgba(0,0,0,.85))" alt="SunaRi Beach Resort Selayar"></div>'),
]

STORY = [
    # 1 pertanyaan (ruang stiker pertanyaan di y ±1050–1400, di atas jalan setapak)
    (F + "taman/12-meja-taman-portrait.jpg", .5, .5,
     f'<div class="veil" style="{VEIL_ATAS}"></div>'
     + teks_atas("Tebak dulu", 'Dari pintu kamar<br>ke pasir, <i style="color:#FDB15D">berapa langkah?</i>',
                 "Jawab di kotak bawah ini.") + wa(1560)),
    # 2 ajakan ke Reels
    (F + "senja/36-jalan-setapak-taman-golden.jpg", .5, .5,
     f'<div class="veil" style="{VEIL_ATAS}"></div>'
     + teks_atas("Jalan batu SunaRi", 'Ujung jalan ini<br><i style="color:#FDB15D">laut.</i>',
                 "Lihat jalannya di Reels terbaru kami.") + wa(1560)),
    # 3 CTA
    (F + "taman/05-meja-taman-view-laut-gazebo.jpg", .62, .5,
     '<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(30,18,10,.66) 0%,rgba(30,18,10,.48) 32%,rgba(30,18,10,.3) 52%,rgba(30,18,10,0) 64%)"></div>'
     '<div class="sh" style="position:absolute;left:72px;right:72px;top:300px;text-align:center;color:#FBF4EC">'
     '<div class="judul" style="color:#FBF4EC;font-size:76px">Jalan batu ini<br><i style="color:#FDB15D">menunggumu.</i></div>'
     '<div class="isi" style="font-size:38px;margin-top:26px">Simpan untuk liburanmu.<br>Tag orang yang mau kamu ajak.</div></div>'
     + wa(800) +
     '<div style="position:absolute;left:0;right:0;top:920px;text-align:center">'
     '<img src="../../../assets/logo-sunari-color-dark.png" style="width:260px;height:auto;filter:drop-shadow(0 2px 12px rgba(0,0,0,.85))" alt="SunaRi Beach Resort Selayar"></div>'),
]

CSS = (H / "gaya.css").read_text() + "\n.s{height:1920px}\n"


def tulis(nama, isi):
    fr = "".join(f'<div class="s" style="background:transparent">{latar(f, fx, fy)}{o}</div>' for f, fx, fy, *_, o in isi)
    (H / nama).write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                          '</style></head><body>' + fr + '</body></html>')
    print(len(isi), "frame ->", H / nama)


def ff(*a):
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr)


def video():
    """Foto (2160x3840) zoom pelan 1.00→1.06 + lapisan teks HQ (render_hq, 2x lalu diperkecil) + transisi 0.4 dtk."""
    FPS, XF = 30, 0.4
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        js = t / "r.js"; js.write_text(render_hq.JS)
        subprocess.run(["node", str(js), str(H / "video.html"), ".s", "1080", "1920", "2", str(t)], check=True, cwd=KS)
        info = json.loads((t / "info.json").read_text())
        klip = []
        for i, ((f, fx, fy, dt, _), it) in enumerate(zip(SHOT, info), 1):
            lap = t / f"o{i}.png"
            Image.open(it["lapis"]).resize((1080, 1920), Image.LANCZOS).save(lap)
            src = ED / (pathlib.Path(f).stem + "-2160x3840.jpg")
            n = int(round(dt * FPS))
            vf = (f"[0:v]zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={FPS},"
                  f"setsar=1,unsharp=5:5:0.5[b];[b][1:v]overlay=0:0,format=yuv420p[v]")
            out = t / f"k{i}.mp4"
            ff("-i", str(src), "-i", str(lap), "-filter_complex", vf, "-map", "[v]", "-frames:v", str(n),
               "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-r", str(FPS), str(out))
            klip.append((out, n / FPS))
        # rangkai dengan xfade
        args, chain, off, prev = [], "", 0.0, "0:v"
        for p, _ in klip:
            args += ["-i", str(p)]
        for j in range(1, len(klip)):
            off += klip[j - 1][1] - XF
            lab = f"x{j}"
            chain += f"[{prev}][{j}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[{lab}];"
            prev = lab
        total = sum(d for _, d in klip) - XF * (len(klip) - 1)
        ff(*args, "-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=44100:cl=stereo",
           "-filter_complex", chain.rstrip(";"), "-map", f"[{prev}]", "-map", f"{len(klip)}:a",
           "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-profile:v", "high",
           "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(H / "reels.mp4"))
        print(f"✓ {H / 'reels.mp4'} ({total:.1f} dtk)")


if __name__ == "__main__":
    tulis("video.html", SHOT)
    tulis("story.html", STORY)
    # cover Reels: teks di zona tengah 4:5 (y 285–1635) agar tetap utuh di grid profil
    tulis("cover.html", [(SHOT[0][0], .5, .5,
        '<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(30,18,10,.1) 0%,rgba(30,18,10,.6) 24%,rgba(30,18,10,.5) 46%,rgba(30,18,10,0) 62%)"></div>'
        + teks_atas("POV", 'Buka pintu<br><i style="color:#FDB15D">bungalow-mu,</i>', "lalu ikuti jalan batu ini.", top=520))])
    if sys.argv[1:] == ["video"]:
        video()
