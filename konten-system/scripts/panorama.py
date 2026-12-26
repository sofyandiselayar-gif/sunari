"""Carousel panorama bersambung: foto berbingkai menyeberang dari satu slide ke slide berikutnya.

Pakai:  python scripts/panorama.py output/<tanggal>-<slug>/konten.json
Hasil:  feed_NN.png, ig/NN.jpg (1080x1350, siap unggah), pratinjau.jpg (semua slide berjajar)

format "story": 1080x1920 (story_NN.png), tiap frame berdiri sendiri; bingkai menempel ke tepi kiri
dan teks berada di zona aman (atas 250 px, bawah 340 px). Kunci cta_y = posisi CTA.

Slide ganjil = foto penuh, slide genap = foto berbingkai di atas krem, slide terakhir = foto + CTA.
Kunci per slide: foto, posisi [x,y] 0-1, zoom, baris [[gaya, teks], ...] (gaya: pov | ringan | miring | isi | salah | lokasi),
x/y (posisi teks di dalam slide, px), warna, bayang (kegelapan halus di belakang teks, 0-1),
gradien [arah CSS, kuat 0-1, sampai %], tengah (rata tengah).
"""
import base64
import json
import os
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from warna import buka_srgb, pertajam, simpan  # noqa: E402

AKAR = Path(__file__).resolve().parent.parent
L, S = 1080, 2          # ukuran slide; S = teks & foto dirender 2x lalu diperkecil
MASUK = 151                      # foto penuh mengintip di tepi kanan slide sebelumnya
BX, BY, BL, BT, TEBAL = 948, 130, 1153, 1090, 40   # bingkai, dihitung dari slide sebelumnya
TEPI = 58                        # margin krem slide terakhir
FONT = [("Montserrat", 400, "normal", "montserrat-latin-400-normal"),
        ("Montserrat", 500, "normal", "montserrat-latin-500-normal"),
        ("Playfair Display", 500, "italic", "playfair-display-latin-500-italic")]
PIN = ('<svg viewBox="0 0 24 24"><path d="M12 22s7-7.2 7-12.5A7 7 0 0 0 5 9.500C5 14.800 12 22 12 22Z"/>'
       '<circle cx="12" cy="9.500" r="2.600"/></svg>')


def potong(path, w, h, posisi, zoom):
    im = buka_srgb(path)
    im = im.convert("RGB")
    k = min(im.width / w, im.height / h) / zoom
    cw, ch = w * k, h * k
    x, y = (im.width - cw) * posisi[0], (im.height - ch) * posisi[1]
    return im.resize((w * S, h * S), Image.LANCZOS, box=(x, y, x + cw, y + ch))


def main():
    berkas = Path(sys.argv[1]).resolve()
    d = json.loads(berkas.read_text(encoding="utf-8"))
    slides, n = d["slides"], len(d["slides"])
    story = d.get("format") == "story"
    T, awalan, skala = (1920, "story", 1.12) if story else (1350, "feed", 1)
    kecil_t = T * 432 // L
    font = "".join(
        f"@font-face{{font-family:'{a}';font-weight:{b};font-style:{c};src:url(data:font/woff2;base64,"
        f"{base64.b64encode((AKAR / 'brand/fonts' / (f + '.woff2')).read_bytes()).decode()})}}"
        for a, b, c, f in FONT)
    with tempfile.TemporaryDirectory() as tmp:
        kerja = ThreadPoolExecutor(3)
        tugas = []
        lapis = {"penuh": [], "bingkai": [], "teks": []}
        for i, s in enumerate(slides):
            x0 = i * L
            if i == n - 1:
                x, y, w, h, jenis = x0 + TEPI, TEPI, L - 2 * TEPI, T - 2 * TEPI, "bingkai"
            elif i % 2 == 0:
                m = MASUK if i and not story else 0
                x, y, w, h, jenis = x0 - m, 0, L + m, T, "penuh"
            elif story:
                x, y, w, h, jenis = x0, 250 + TEBAL, 980, 1230, "bingkai"
            else:
                x, y, jenis = x0 - L + BX + TEBAL, BY + TEBAL, "bingkai"
                w, h = BL - 2 * TEBAL, BT - 2 * TEBAL
            f = Path(tmp) / f"{i}.jpg"
            tugas.append(kerja.submit(lambda a, f: potong(*a).save(f, quality=96, subsampling=0),
                                      (AKAR / s["foto"], w, h, s.get("posisi", [.5, .5]), s.get("zoom", 1)), f))
            if jenis == "bingkai" and i < n - 1:
                lapis[jenis].append(f'<div class="mat" style="left:{max(x-TEBAL, x0) if story else x-TEBAL}px;top:{y-TEBAL}px;'
                                    f'width:{w + (1 if story else 2)*TEBAL}px;height:{h + 2*TEBAL}px"></div>')
            gelap = ""
            if s.get("bayang"):
                cx, cy = x0 + s["x"] + 330 - x, s["y"] + s.get("tinggi", 90) - y
                gelap = (f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse 760px 380px at '
                         f'{cx}px {cy}px,rgba(40,24,16,{s["bayang"]}),rgba(40,24,16,{s["bayang"]*.55}) 45%,transparent)"></div>')
            if s.get("gradien"):
                arah, kuat, sampai = s["gradien"]
                gelap += (f'<div style="position:absolute;inset:0;background:linear-gradient(to {arah},'
                          f'rgba(40,24,16,{kuat}),rgba(40,24,16,{kuat*.7}) {sampai*.5}%,transparent {sampai}%)"></div>')
            lapis[jenis].append(f'<div class="foto" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
                                f'background-image:url(file://{f})">{gelap}</div>')
            isi = "".join(f'<div class="{g}">{PIN if g == "lokasi" else ""}{t}</div>' for g, t in s["baris"])
            lapis["teks"].append(f'<div class="teks" style="left:{x0+s["x"]}px;top:{s["y"]}px;'
                                 f'{"width:%dpx;text-align:center;" % (L - 2*s["x"]) if s.get("tengah") else ""}'
                                 f'color:{s.get("warna", "#FBF4EC")}">{isi}</div>')
            if i == n - 1:
                cta = "".join(f"<div>{t}</div>" for t in s["cta"])
                lapis["teks"].append(
                    f'<div class="cta" style="left:{x0}px;{"bottom:auto;top:%dpx" % s["cta_y"] if "cta_y" in s else ""}">{cta}</div>'
                    f'<img src="file://{(AKAR / d["logo"]).resolve()}" style="position:absolute;'
                    f'left:{x0 + L//2 - 160}px;top:{290 if story else 120}px;width:320px">')
        for t in tugas:
            t.result()
        html = f"""<meta charset="utf-8"><style>{font}
.teks>div,.cta>div{{zoom:{skala}}}
*{{box-sizing:border-box;margin:0}} body{{width:{n*L}px;height:{T}px;background:#FBF4EC;position:relative;overflow:hidden}}
.foto,.mat,.teks,.cta{{position:absolute}} .foto{{background-size:100% 100%}} .mat{{background:#E6C89B}}
.teks{{white-space:nowrap;text-shadow:0 1px 3px rgba(40,24,16,.35),0 2px 18px rgba(40,24,16,.4)}}
.ringan{{font:400 50px/1.24 Montserrat;letter-spacing:.055em}}
.isi{{font:500 35px/1.45 Montserrat;letter-spacing:.01em;margin-top:18px}}
.salah{{font:400 50px/1.3 Montserrat;letter-spacing:.055em;width:max-content;text-decoration:line-through;text-decoration-color:#FF8A5C;text-decoration-thickness:4px}}
.miring{{font:italic 500 72px/1.2 'Playfair Display';letter-spacing:.008em}}
.pov{{font:italic 500 92px/1.05 'Playfair Display';color:#FDB15D;margin-bottom:12px}}
.lokasi{{font:500 32px/1 Montserrat;letter-spacing:.03em;margin-top:26px;display:flex;align-items:center;gap:12px}}
.lokasi svg{{width:36px;height:36px;fill:none;stroke:#FF8A5C;stroke-width:2.2}}
.cta{{width:{L}px;bottom:112px;text-align:center;color:#FBF4EC;font:500 37px/1.6 Montserrat;letter-spacing:.02em;text-shadow:0 1px 10px rgba(40,24,16,.5)}}
</style><body>{''.join(lapis['penuh'] + lapis['bingkai'] + lapis['teks'])}"""
        h = Path(tmp) / "p.html"
        h.write_text(html, encoding="utf-8")
        ig = berkas.parent / "ig"
        ig.mkdir(exist_ok=True)
        jajar = Image.new("RGB", (n * 432, kecil_t))
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None,
                                  args=["--force-color-profile=srgb"])
            pg = b.new_page(viewport={"width": n * L, "height": T}, device_scale_factor=S)
            pg.goto(f"file://{h}")
            pg.evaluate("document.fonts.ready")
            for i in range(n):
                png = Path(tmp) / f"s{i}.png"
                pg.screenshot(path=str(png), clip={"x": i * L, "y": 0, "width": L, "height": T})
            b.close()

        def akhir(i):
            im = Image.open(Path(tmp) / f"s{i}.png").convert("RGB").resize((L, T), Image.LANCZOS)
            im = pertajam(im, d.get("tajam_akhir", .5))
            im.save(berkas.parent / f"{awalan}_{i+1:02d}.png")
            simpan(im, ig / f"{i+1:02d}.jpg")
            return im.resize((432, kecil_t), Image.LANCZOS)

        for i, kecil in enumerate(kerja.map(akhir, range(n))):
            jajar.paste(kecil, (i * 432, 0))
        jajar.save(berkas.parent / "pratinjau.jpg", quality=92)
    print(f"{n} slide -> {berkas.parent}")


if __name__ == "__main__":
    main()
