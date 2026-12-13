"""Warna & ketajaman bersama untuk edit_foto.py dan render.py.

Foto HP modern (mis. Galaxy S24 Ultra, iPhone) disimpan dalam ruang warna Display P3, sedangkan
Instagram dan browser menampilkan sRGB. Tanpa konversi, foto tampak kusam (saturasi ±20% lebih
rendah dari yang terlihat di galeri HP). ke_srgb() mengonversi dengan benar; warna yang lebih pekat
dari batas sRGB (kuning/oranye seragam, hijau daun) dimampatkan halus, bukan dipotong, supaya
lipatan kain dan tekstur daun tidak menjadi rata.

Penajaman hanya pada luminans (kanal Y), jadi tepi kuning/oranye tidak berpendar warna.
"""
import io
from pathlib import Path

from PIL import Image, ImageCms, ImageFilter

try:
    import numpy as np
except ImportError:  # tanpa numpy: konversi tetap jalan lewat LittleCMS (warna di luar gamut dipotong)
    np = None

SRGB_ICC = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()


def icc_dari(path):
    """Profil ICC dari file .icc/.icm atau dari foto yang memuat profil (mis. foto asli dari HP yang sama)."""
    p = Path(path)
    if p.suffix.lower() in (".icc", ".icm"):
        return p.read_bytes()
    return Image.open(p).info.get("icc_profile")


def nama_icc(icc):
    try:
        return ImageCms.getProfileDescription(ImageCms.ImageCmsProfile(io.BytesIO(icc))).strip()
    except Exception:
        return ""


def _display_p3(nama):
    # Samsung: "DCI-P3 D65 Gamut with sRGB Transfer"; Apple: "Display P3". Keduanya = Display P3.
    return "Display P3" in nama or ("P3" in nama and "D65" in nama and "sRGB" in nama)


if np is not None:
    # Display P3 -> sRGB (keduanya D65, cahaya linear)
    _M = np.array([[1.2249401, -0.2249404, 0.0],
                   [-0.0420569, 1.0420571, 0.0],
                   [-0.0196376, -0.0786361, 1.0982735]], np.float32)
    _LINEAR = np.array([v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
                        for v in (i / 255 for i in range(256))], np.float32)
    _Y = np.array([0.2126, 0.7152, 0.0722], np.float32)

    def _p3_ke_srgb(img, lutut=0.8):
        a = np.asarray(img.convert("RGB"))
        hasil = np.empty(a.shape, np.uint8)
        for y in range(0, a.shape[0], 256):  # per potongan: hemat memori untuk foto 12 MP
            lin = _LINEAR[a[y:y + 256]] @ _M.T
            Y = lin @ _Y  # luminans dijaga; hanya kroma yang dimampatkan
            c = lin - Y[..., None]
            with np.errstate(divide="ignore", invalid="ignore"):
                batas = np.where(c > 1e-7, (1 - Y[..., None]) / c,
                                 np.where(c < -1e-7, Y[..., None] / -c, np.inf)).min(-1)
            r = np.where(np.isfinite(batas) & (batas > 0), 1 / batas, 0)  # 1 = tepat di batas sRGB
            r2 = np.where(r <= lutut, r, lutut + (1 - lutut) * np.tanh((r - lutut) / (1 - lutut)))
            lin = Y[..., None] + c * np.where(r > 0, r2 / np.maximum(r, 1e-9), 1)[..., None]
            lin = np.clip(lin, 0, 1)
            srgb = np.where(lin <= 0.0031308, 12.92 * lin, 1.055 * np.power(lin, 1 / 2.4) - 0.055)
            hasil[y:y + 256] = np.round(srgb * 255).astype(np.uint8)
        return Image.fromarray(hasil)


def ke_srgb(img, icc):
    """Konversi ke sRGB sesuai profil ICC foto. Tanpa profil = sudah dianggap sRGB."""
    if not icc:
        return img
    nama = nama_icc(icc)
    if "sRGB" in nama and "P3" not in nama:
        return img
    if np is not None and _display_p3(nama):
        return _p3_ke_srgb(img)
    return ImageCms.profileToProfile(img, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile("sRGB"),
                                     renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC, outputMode="RGB",
                                     flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)


def _di_luminans(img, saring):
    y, cb, cr = img.convert("YCbCr").split()
    return Image.merge("YCbCr", (y.filter(saring), cb, cr)).convert("RGB")


def jernihkan(img, jumlah):
    """Kontras lokal (clarity): detail tampak 'bersih' di cahaya mendung. jumlah 0-1."""
    if jumlah <= 0:
        return img
    r = max(2, round(min(img.size) * 0.012))
    return _di_luminans(img, ImageFilter.UnsharpMask(radius=r, percent=int(30 * jumlah), threshold=0))


def pertajam(img, jumlah, radius=0.7, ambang=2):
    """Penajaman akhir, dipakai SETELAH foto diperkecil ke ukuran unggah. jumlah 0-2."""
    if jumlah <= 0:
        return img
    return _di_luminans(img, ImageFilter.UnsharpMask(radius=radius, percent=int(100 * jumlah), threshold=ambang))


def potong_rasio(img, rasio, fokus=(0.5, 0.5)):
    """Potongan terbesar dengan rasio w/h, koordinat bulat (tanpa resampling = tanpa blur)."""
    w, h = img.size
    if w / h > rasio:
        cw, ch = round(h * rasio), h
    else:
        cw, ch = w, round(w / rasio)
    x = round((w - cw) * fokus[0])
    y = round((h - ch) * fokus[1])
    return img.crop((x, y, x + cw, y + ch))


def perkecil(img, ukuran, fokus=(0.5, 0.5)):
    """Seperti CSS background-size: cover; potong rasio lalu SATU kali Lanczos ke ukuran akhir."""
    img = potong_rasio(img, ukuran[0] / ukuran[1], fokus)
    return img if img.size == tuple(ukuran) else img.resize(ukuran, Image.LANCZOS)


def buka_srgb(path):
    """Buka foto apa pun (orientasi EXIF dibenahi) sebagai RGB sRGB."""
    from PIL import ImageOps
    im = Image.open(path)
    icc = im.info.get("icc_profile")
    return ke_srgb(ImageOps.exif_transpose(im).convert("RGB"), icc)


def simpan(img, path, kualitas=95):
    """JPEG 4:4:4 / PNG dengan profil sRGB tertanam (warna sama di Android, iPhone, dan browser)."""
    path = Path(path)
    if path.suffix.lower() == ".png":
        img.save(path, optimize=True, icc_profile=SRGB_ICC)
    else:
        img.save(path, "JPEG", quality=kualitas, subsampling=0, optimize=True, icc_profile=SRGB_ICC)
