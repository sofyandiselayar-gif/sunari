"""Rakit Reels 9:16 otomatis dari klip video dan/atau foto, dengan teks hook.

Contoh reels.json:
{
  "keluar": "output/2026-12-10-pov-kabur/reels.mp4",
  "audio": "mentah/audio/ombak.mp3",        # opsional; tanpa ini audio klip dipakai
  "volume_klip": 0.0,                        # 0 = bisukan audio klip jika ada "audio"
  "klip": [
    {"file": "mentah/video/macet.mp4", "mulai": 2.0, "durasi": 2.5,
     "teks": "POV: kamu kabur dari kota", "posisi": "tengah"},
    {"file": "mentah/foto/pantai1.jpg", "durasi": 3,
     "teks": "ke Selayar", "posisi": "bawah", "zoom": true},
    {"file": "mentah/video/snorkel.mp4", "mulai": 0, "durasi": 4}
  ],
  "cover": {"klip": 1, "detik": 1.0}           # ambil frame untuk cover.jpg
}
Jalankan: python scripts/reels.py output/<folder>/reels.json
Butuh: ffmpeg di PATH, Pillow.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
AKAR = Path(__file__).resolve().parent.parent
FOTO = {".jpg", ".jpeg", ".png", ".webp", ".heic"}
TEKS_WARNA = (90, 62, 49, 255)      # Driftwood Deep #5A3E31
KOTAK_WARNA = (251, 244, 236, 235)  # Shell Cream #FBF4EC
FONT_CADANGAN = [
    AKAR / "brand/fonts/judul.ttf",  # Playfair Display (brand)
    Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf"),   # macOS
    Path("C:/Windows/Fonts/arialbd.ttf"),                         # Windows
    Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"), # Linux
]


def jalur(p):
    p = Path(p)
    return p if p.is_absolute() else AKAR / p


def font(ukuran):
    for f in FONT_CADANGAN:
        if f.exists():
            return ImageFont.truetype(str(f), ukuran)
    return ImageFont.load_default(size=ukuran)


def bungkus(teks, fnt, lebar_maks, draw):
    baris, kini = [], ""
    for kata in teks.split():
        coba = f"{kini} {kata}".strip()
        if draw.textlength(coba, font=fnt) <= lebar_maks:
            kini = coba
        else:
            if kini:
                baris.append(kini)
            kini = kata
    if kini:
        baris.append(kini)
    return baris


def gambar_teks(teks, posisi, tujuan):
    """PNG transparan 1080x1920 berisi teks dalam kotak, gaya teks Reels."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    ukuran = 84 if len(teks) <= 24 else 70 if len(teks) <= 48 else 58
    fnt = font(ukuran)
    baris = bungkus(teks, fnt, W - 200, d)
    tinggi_baris = int(ukuran * 1.3)
    total = tinggi_baris * len(baris)
    y = {"atas": 300, "tengah": (H - total) // 2, "bawah": H - total - 420}.get(posisi, (H - total) // 2)
    for b in baris:
        lb = d.textlength(b, font=fnt)
        x = (W - lb) / 2
        pad = 22
        d.rounded_rectangle([x - pad, y - 10, x + lb + pad, y + tinggi_baris - 4], 18, fill=KOTAK_WARNA)
        d.text((x, y), b, font=fnt, fill=TEKS_WARNA)
        y += tinggi_baris + 8
    img.save(tujuan)


def ffmpeg(*args):
    hasil = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args], capture_output=True, text=True)
    if hasil.returncode != 0:
        raise SystemExit(f"ffmpeg gagal:\n{hasil.stderr}")


def punya_audio(f):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                          "stream=index", "-of", "csv=p=0", str(f)], capture_output=True, text=True)
    return bool(out.stdout.strip())


def buat_klip(k, i, tmp):
    src = jalur(k["file"])
    if not src.exists():
        raise SystemExit(f"File tidak ditemukan: {src}")
    if src.suffix.lower() == ".heic":  # ffmpeg tidak membaca HEIC: konversi via Pillow
        from PIL import ImageOps
        try:
            from pillow_heif import register_heif_opener
            register_heif_opener()
        except ImportError:
            raise SystemExit("HEIC butuh: pip install pillow-heif")
        konv = tmp / f"heic{i:02d}.jpg"
        ImageOps.exif_transpose(Image.open(src)).convert("RGB").save(konv, quality=95)
        src = konv
    dur = float(k.get("durasi", 3))
    tujuan = tmp / f"klip{i:02d}.mp4"
    isi_layar = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1"

    if src.suffix.lower() in FOTO:
        n = int(dur * FPS)
        if k.get("zoom", True):
            vf = (f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
                  f"zoompan=z='min(zoom+0.0009,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                  f":d={n}:s={W}x{H}:fps={FPS},setsar=1")
            masukan = ["-i", str(src)]  # zoompan membuat n frame dari 1 gambar
        else:
            vf = isi_layar + f",fps={FPS}"
            masukan = ["-loop", "1", "-t", str(dur), "-i", str(src)]
        audio = ["-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=44100:cl=stereo"]
        peta_audio = "2:a" if k.get("teks") else "1:a"
    else:
        vf = isi_layar + f",fps={FPS}"
        masukan = ["-ss", str(k.get("mulai", 0)), "-t", str(dur), "-i", str(src)]
        if punya_audio(src):
            audio, peta_audio = [], "0:a"
        else:
            audio = ["-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=44100:cl=stereo"]
            peta_audio = "2:a" if k.get("teks") else "1:a"

    if k.get("teks"):
        png = tmp / f"teks{i:02d}.png"
        gambar_teks(k["teks"], k.get("posisi", "tengah"), png)
        filt = f"[0:v]{vf}[v];[v][1:v]overlay=0:0[out]"
        args = [*masukan, "-i", str(png), *audio, "-filter_complex", filt, "-map", "[out]"]
    else:
        args = [*masukan, *audio, "-vf", vf, "-map", "0:v"]
        if peta_audio != "0:a":
            peta_audio = "1:a"
    args += ["-map", peta_audio, "-t", str(dur), "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100", "-ac", "2",
             str(tujuan)]
    ffmpeg(*args)
    return tujuan, dur


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg belum terpasang. Mac: brew install ffmpeg | Windows: winget install ffmpeg")
    cfg_path = Path(sys.argv[1])
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    keluar = jalur(cfg.get("keluar", cfg_path.parent / "reels.mp4"))
    keluar.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        klip = [buat_klip(k, i, tmp) for i, k in enumerate(cfg["klip"], 1)]
        daftar = tmp / "daftar.txt"
        daftar.write_text("".join(f"file '{p}'\n" for p, _ in klip))
        gabung = tmp / "gabung.mp4"
        ffmpeg("-f", "concat", "-safe", "0", "-i", str(daftar), "-c", "copy", str(gabung))
        total = sum(d for _, d in klip)

        if cfg.get("audio"):
            vol = float(cfg.get("volume_klip", 0.0))
            fade = max(0, total - 1.5)
            filt = (f"[1:a]volume=1.0,afade=t=in:d=0.5,afade=t=out:st={fade}:d=1.5[m];"
                    f"[0:a]volume={vol}[k];[k][m]amix=inputs=2:duration=first:normalize=0[a]")
            ffmpeg("-i", str(gabung), "-i", str(jalur(cfg["audio"])), "-filter_complex", filt,
                   "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                   "-t", str(total), "-movflags", "+faststart", str(keluar))
        else:
            ffmpeg("-i", str(gabung), "-c", "copy", "-movflags", "+faststart", str(keluar))

        c = cfg.get("cover", {"klip": 1, "detik": 0.5})
        idx = max(1, int(c.get("klip", 1))) - 1
        awal = sum(d for _, d in klip[:idx]) + float(c.get("detik", 0.5))
        ffmpeg("-ss", str(awal), "-i", str(keluar), "-frames:v", "1", "-q:v", "2",
               str(keluar.with_name("cover.jpg")))

    print(f"✓ {keluar}  ({total:.1f} detik)")
    print(f"✓ {keluar.with_name('cover.jpg')}")


if __name__ == "__main__":
    main()
