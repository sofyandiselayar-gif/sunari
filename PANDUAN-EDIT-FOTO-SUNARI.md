# Panduan Edit Foto & Story IG SunaRi Beach Resort Selayar

Panduan ini berdiri sendiri. Salin file ini ke repo GitHub lain, buat 3 file kode di bawah (isi persis seperti di sini), lalu hasil story akan sama dengan repo `sunari`: grading, ukuran, font, posisi teks, gradien, dan ekspor HD.

Kalau repo baru dikerjakan bersama Claude, cukup katakan: **"Ikuti PANDUAN-EDIT-FOTO-SUNARI.md"**.

---

## 1. Persiapan (sekali saja)

Perlu Python 3.10+ dan Node.js 18+.

```bash
pip install pillow numpy
npm install playwright
npx playwright install chromium
```

Struktur folder:

```
repo/
├── PANDUAN-EDIT-FOTO-SUNARI.md   ← file ini
├── tools/
│   ├── sunari_story.py           ← grading + HTML + ekspor (bagian 4)
│   └── render.js                 ← render Chromium 2x (bagian 5)
├── stories/
│   └── 2026-12-09-sore.json      ← isi teks per story (bagian 3)
├── foto/                         ← foto asli (tidak pernah diubah)
└── hasil/                        ← output story (otomatis)
```

Jalankan satu story:

```bash
python3 tools/sunari_story.py stories/2026-12-09-sore.json
```

Hasil ada di `hasil/<nama>/`: `<nama>-s1.png` (untuk upload) dan `<nama>-s1.jpg` (cadangan).

---

## 2. Aturan gaya (wajib)

### Format & kualitas
- Story **1080 × 1920** (9:16). Dirender 2x (2160 × 3840) di Chromium, lalu diperkecil dengan Lanczos + unsharp ringan.
- Ekspor: **PNG untuk upload** dan **JPG q98, subsampling 4:4:4, profil sRGB** sebagai cadangan.
- Foto dipotong ke 9:16 tanpa diperbesar. `cx` (0–1) menggeser potongan ke kiri atau kanan, 0.5 = tengah.

### Grading
- Standar: **"jernih"**. Hitam pekat, tanpa bayangan yang diangkat atau kusam, sedikit hangat, warna +6%, clarity, dan detail tajam.
- Pengecualian: jika diminta **"warna asli foto"**, pakai `"grade": "asli"`. Foto hanya dipotong, warnanya tidak diubah.

### Susunan story (dari atas ke bawah)
1. **Label atas**:
   - `update <b>pagi ini.</b>` / `siang` / `sore` / `senja` / `malam`.
   - Untuk foto hari sebelumnya: `senja <b>kemarin.</b>`, dan footer memakai tanggal.
2. **Blok tengah** (posisi `top` per foto):
   - **Kicker**: huruf kapital renggang, biasanya `Ide foto` (atau `Ide pose` bila cocok).
   - **Judul**: bagian tebal + bagian miring (warna krem `#FFE2B8`), **maksimal ±27 karakter** agar muat satu baris.
   - **Baris kecil**: rata kanan, berisi teknik memotret.
3. **Footer**: `SunaRi Beach Resort Selayar · 16.27 WITA` (jam dari EXIF). Untuk arsip: `7 Des · 18.06 WITA`.

### Konsep "Ide foto"
- Judul memberi nama bidikan. Baris kecil mengajarkan **teknik nyata yang bisa ditiru tamu resort**: lensa atau zoom, jarak, framing, fokus. Isinya harus nyambung dengan judul.
- Zoom diambil dari EXIF (focal length setara 35 mm, tag 41989). Untuk Galaxy S24 Ultra:

  | Focal 35 mm | Tulis |
  |---|---|
  | 13 mm | lensa 0.5x |
  | 23 mm | lensa 1x |
  | 69 mm | zoom 3x |
  | 115 mm | zoom 5x |
  | kamera lain (mis. Nikon 85 mm) | zoom tele |

- Istilah Gen Z seperti "0.5x" boleh. Hindari kalimat jualan murni, kecuali diminta.
- Contoh yang sudah dipakai:
  - `Perahu lewat, tetap tajam.` / `zoom 5x, ketuk perahu, ikuti geraknya`
  - `Intip lewat dahan kamboja.` / `lensa 0.5x, dahan jadi bingkai, meja di kanan`
  - `Ayunan jadi siluet.` / `ketuk langit kuning, geser eksposur ke bawah`

### Kata yang dilarang
- **"rumah"** untuk bungalow. Bangunan atap segitiga disebut **SunaRi Bungalow**.
- **"baruga"**.
- **"terburu-buru"**, "buru-buru", dan semua variannya.
- **Font script atau tulisan tangan** (mis. Great Vibes). Hanya **Playfair Display** (judul) dan **Montserrat** (lainnya).

### Penempatan teks
- Teks tidak boleh menutupi subjek (orang, perahu, bunga, kursi, matahari).
- Taruh blok di bidang yang tenang: langit polos, laut, atau bayangan tanah. Angka `top` adalah posisi kicker dalam piksel dari atas (0–1920):
  - Langit atas: ±190–420
  - Tengah: ±790–1200
  - Bawah: ±1420–1620. Footer ada di 1822, jadi jangan lewat ±1640.
- Setelah render, **selalu cek hasilnya**. Kalau teks menyentuh subjek, ubah `top` lalu render ulang.

### Gradien gelap (versi tipis, standar sejak 8 Des 2026)
- `.rg` (bayangan lembut di belakang teks): elips 66% × 46%, gelap `rgba(30,13,3,.5)`, tinggi 400 px.
- `.vt` (atas): 240 px, `.32`. `.vb` (bawah): 300 px, `.5`.
- `soft: true` per slide: untuk langit biru bersih, supaya gelap tidak terlihat seperti noda.

### Penamaan foto
- Simpan foto asli dengan nama deskriptif: `<nomor>-<isi-foto>-<tgl>-<jam>.jpg`, contoh `19-perahu-nelayan-kursi-zoom-9des-1627.jpg`.
- Sebelum menyimpan, cek duplikat dengan md5.

---

## 3. Format file story (JSON)

```json
{
  "nama": "story-sore-9des",
  "label": "update <b>sore ini.</b>",
  "grade": "jernih",
  "slides": [
    {
      "foto": "foto/18-ketapang-kursi-perahu-laut-zoom-9des-1627.jpg",
      "jam": "16.27",
      "kicker": "Ide foto",
      "tebal": "Bingkai daun",
      "miring": "dan kursi.",
      "kecil": "zoom 3x, ketapang di atas, kursi di bawah",
      "top": 880
    },
    {
      "foto": "foto/19-perahu-nelayan-kursi-zoom-9des-1627.jpg",
      "jam": "16.27",
      "kicker": "Ide foto",
      "tebal": "Perahu lewat,",
      "miring": "tetap tajam.",
      "kecil": "zoom 5x, ketuk perahu, ikuti geraknya",
      "top": 1200
    }
  ]
}
```

Kolom opsional per slide:
- `"cx": 0.5`: geser potongan horizontal.
- `"soft": true`: gradien lebih tipis untuk langit biru bersih.
- `"tanggal": "7 Des"`: untuk arsip; footer menjadi `7 Des · 18.06 WITA`.
- `"label"`: label atas khusus untuk slide itu.

Kolom opsional di level story:
- `"grade": "asli"`: warna asli foto, tanpa grading.

---

## 4. `tools/sunari_story.py`

```python
"""SunaRi story builder: grading jernih/asli -> HTML 1080x1920 -> render Chromium 2x -> ekspor HD (PNG + JPG q98 4:4:4 sRGB).
Pakai: python3 tools/sunari_story.py stories/<file>.json"""
import json, math, pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageCms, ImageEnhance, ImageFilter, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent


def crop_ratio(im, cx=0.5, ratio=(9, 16)):
    W, H = im.size; rw, rh = ratio; tw = int(H * rw / rh)
    if tw < W:                                                           # potong rasio, tanpa memperbesar
        x0 = int(min(max(cx*W - tw/2, 0), W - tw)); return im.crop((x0, 0, x0 + tw, H))
    th = int(W * rh / rw); y0 = (H - th)//2; return im.crop((0, y0, W, y0 + th))


def grade_jernih(path, rot=0.0, cx=0.5, warm=0.4, ratio=(9, 16)):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    if rot:                                                              # luruskan cakrawala, potong tepi kosong
        W, H = im.size; t = math.radians(abs(rot)); s = 1 / (math.cos(t) + max(W/H, H/W) * math.sin(t))
        im = im.rotate(rot, resample=Image.BICUBIC); w, h = int(W*s), int(H*s)
        im = im.crop(((W-w)//2, (H-h)//2, (W-w)//2 + w, (H-h)//2 + h))
    im = crop_ratio(im, cx, ratio)
    a = np.asarray(im, float) / 255
    a = a * (1 + warm*np.array([0.02, 0.0, -0.03]))                      # hangat SunaRi, ringan
    lo, hi = np.percentile(a.mean(2), [0.5, 99.7]); a = np.clip((a - lo) / (hi - lo), 0, 1)
    out = ImageEnhance.Color(Image.fromarray((a*255).astype(np.uint8))).enhance(1.06)
    out = out.filter(ImageFilter.UnsharpMask(radius=40, percent=18, threshold=0))    # clarity
    return out.filter(ImageFilter.UnsharpMask(radius=1.4, percent=70, threshold=3))  # detail tajam


def crop_asli(path, cx=0.5, ratio=(9, 16)):
    return crop_ratio(ImageOps.exif_transpose(Image.open(path)).convert("RGB"), cx, ratio)


CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;color:#FBF4EC;margin-bottom:20px}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vt{position:absolute;left:0;right:0;top:0;height:260px;background:linear-gradient(180deg,rgba(40,18,4,.45),rgba(40,18,4,0))}
.vb{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(0deg,rgba(40,18,4,.55),rgba(40,18,4,0))}
.sh{text-shadow:0 2px 14px rgba(40,18,4,.75),0 0 3px rgba(40,18,4,.35)}
.top{position:absolute;left:0;right:0;top:58px;text-align:center;font-size:28px;letter-spacing:.22em;font-weight:400}.top b{font-weight:700}
.rg{position:absolute;left:0;right:0;height:380px;background:radial-gradient(ellipse 60% 45% at 50% 50%,rgba(40,18,4,.42),rgba(40,18,4,0))}
.ref{position:absolute;left:50%;transform:translateX(-50%);white-space:nowrap}
.rk{font-weight:600;font-size:22px;letter-spacing:.5em;text-transform:uppercase;margin-bottom:14px}
.rh{font-family:'Playfair Display',serif;font-size:66px;line-height:1.05}.rh b{font-weight:600}.rh i{font-weight:400;color:#FFE2B8}
.rs{text-align:right;font-weight:400;font-size:28px;margin-top:10px;letter-spacing:.02em}
.ft{position:absolute;left:0;right:0;top:1822px;text-align:center;font-size:26px;font-weight:300;letter-spacing:.04em}.ft b{font-weight:600}
.ft i{font-style:normal;display:inline-block;width:6px;height:6px;border-radius:50%;background:#FDB15D;margin:0 16px 5px}
"""
CSS_TIPIS = (".rg{height:400px;background:radial-gradient(ellipse 66% 46% at 50% 50%,rgba(30,13,3,.5),rgba(30,13,3,0))}"
             ".vt{height:240px;background:linear-gradient(180deg,rgba(30,13,3,.32),rgba(30,13,3,0))}"
             ".vb{height:300px;background:linear-gradient(0deg,rgba(30,13,3,.5),rgba(30,13,3,0))}\n"
             ".rg.soft{height:380px;background:radial-gradient(ellipse 60% 45% at 50% 50%,rgba(30,13,3,.45),rgba(30,13,3,0))}")
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400'
         '&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet">')


def main(cfg_path):
    cfg = json.loads(pathlib.Path(cfg_path).read_text())
    nama = cfg["nama"]; out = ROOT / "hasil" / nama; (out / "graded").mkdir(parents=True, exist_ok=True)
    html = ['<!doctype html><html lang="id"><head><meta charset="utf-8">' + FONTS + '<style>' + CSS + CSS_TIPIS + '</style></head><body>']
    for n, s in enumerate(cfg["slides"], 1):
        sid = f"s{n}"; g = out / "graded" / f"{sid}.png"; cx = s.get("cx", 0.5)
        (crop_asli(ROOT / s["foto"], cx) if cfg.get("grade") == "asli" else grade_jernih(ROOT / s["foto"], cx=cx, warm=.4)).save(g)
        top = s["top"]; label = s.get("label", cfg["label"])
        waktu = f'{s["tanggal"]} · {s["jam"]}' if s.get("tanggal") else s["jam"]
        html.append(f'''<div class="s" id="{sid}"><img class="bg" src="graded/{sid}.png" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg{' soft' if s.get('soft') else ''}" style="top:{top-115}px"></div>
<div class="top sh">{label}</div>
<div class="ref sh" style="top:{top}px"><div class="rk">{s["kicker"]}</div><div class="rh"><b>{s["tebal"]}</b> <i>{s["miring"]}</i></div><div class="rs">{s["kecil"]}</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>{waktu} WITA</div></div>''')
        print("graded", sid, len(s["tebal"]) + len(s["miring"]) + 1, "karakter judul")
    html.append('</body></html>'); (out / "story.html").write_text("\n".join(html))
    subprocess.run(["node", str(ROOT / "tools" / "render.js"), str(out)], check=True)
    icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    for f in sorted(out.glob("*@2x.png")):
        n = f.name.replace("@2x.png", "")
        im = Image.open(f).convert("RGB").resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
        im.save(out / f"{nama}-{n}.png", icc_profile=icc, optimize=True)
        im.save(out / f"{nama}-{n}.jpg", quality=98, subsampling=0, icc_profile=icc, optimize=True)
        f.unlink(); print("ekspor", n, im.size)


if __name__ == "__main__":
    main(sys.argv[1])
```

---

## 5. `tools/render.js`

```js
// Render 2x (2160x3840) tiap .s di story.html: node tools/render.js <folder-hasil>
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const out = path.resolve(process.argv[2]);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(out, 'story.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  for (const id of await p.$$eval('.s', ts => ts.map(t => t.id))) { await p.locator('#' + id).screenshot({ path: path.join(out, id + '@2x.png') }); console.log('render', id); }
  await b.close();
})();
```

Font diambil dari Google Fonts, jadi komputer perlu internet saat render. Kalau font gagal dimuat, judul akan jatuh ke font serif bawaan. Cek ini di hasil.

---

## 6. Alur kerja tiap ada foto baru

1. **Cek EXIF**: jam foto (tag 306), kamera (272), focal 35 mm (ExifIFD 41989). Ini menentukan jam di footer dan zoom di baris kecil.
2. **Cek duplikat** dengan md5 terhadap folder `foto/`.
3. **Simpan** foto ke `foto/` dengan nama deskriptif.
4. **Tulis JSON story**:
   - Label pagi/siang/sore/senja/malam sesuai jam.
   - Judul ≤ ±27 karakter.
   - Baris kecil berisi teknik.
   - `top` di bidang yang tenang.
5. **Jalankan** `python3 tools/sunari_story.py stories/<file>.json`.
6. **Periksa hasil**: teks terbaca, tidak menutupi subjek, judul satu baris. Kalau perlu, ubah `top` atau kata-kata lalu jalankan lagi.
7. **Upload file PNG** ke Instagram Story. Simpan JPG sebagai cadangan.

Kalau foto dikirim tanpa permintaan, cukup simpan dan siapkan potongannya: 9:16 dan 4:5 dengan grading jernih. Tidak perlu dibuat story.

### Zip (opsional)

```bash
cd hasil && zip -r Story-SunaRi-9Des2026.zip story-sore-9des
```

---

## 7. Catatan "sama persis"

- Grading, CSS, ukuran, gradien, dan pengaturan ekspor di sini identik dengan repo `sunari` per 9 Des 2026.
- Hasil secara visual sama. Byte file bisa sedikit berbeda jika versi Chromium, Pillow, atau font berbeda.
- Versi yang dipakai di repo asal: Python 3.13, Pillow 13.0, NumPy 2.5, Node 22, Playwright 1.63.
