"""Optimasi HTML setelah build (dipanggil otomatis oleh build_pages.py; aman dijalankan berulang).
- Logo PNG -> WebP (lebih ringan), PNG tetap disimpan untuk keperluan lain.
- width/height pada setiap <img> lokal, supaya tata letak tidak bergeser saat foto dimuat.
- srcset versi kecil (-s.webp, 800 px) untuk foto yang punya versi itu, supaya ponsel memuat file kecil.
Jalankan manual:  python3 postbuild.py
"""
import glob, os, re
from PIL import Image

SIZES = "(max-width:700px) 92vw, 46vw"
_dims = {}


def dims(path):
    if path not in _dims:
        with Image.open(path) as im:
            _dims[path] = im.size
    return _dims[path]


def fix_img(m):
    tag = m.group(0)
    src = re.search(r'\ssrc="([^"]+)"', tag)
    if not src or src.group(1).startswith(("http", "data:")):
        return tag
    s = src.group(1)
    if re.match(r"img/logo-sunari-color(-dark)?\.png$", s):
        s2 = s[:-4] + ".webp"
        tag = tag.replace(f'src="{s}"', f'src="{s2}"')
        s = s2
    if not os.path.exists(s):
        return tag
    if " width=" not in tag:
        w, h = dims(s)
        tag = tag.replace("<img ", f'<img width="{w}" height="{h}" ', 1)
    small = s[:-5] + "-s.webp" if s.endswith(".webp") else None
    old = re.search(r'\ssrcset="(img/[^" ]+-s\.webp) (\d+)w', tag)
    if old and (not os.path.exists(old.group(1)) or old.group(2) != "800"):
        tag = re.sub(r'\s(srcset|sizes)="[^"]*"', "", tag)  # srcset lama: buat ulang
    if small and os.path.exists(small) and "srcset=" not in tag:
        w = dims(s)[0]
        tag = tag.replace(f'src="{s}"', f'src="{s}" srcset="{small} 800w, {s} {w}w" sizes="{SIZES}"')
    return tag


def run():
    here = os.getcwd()
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    try:
        for f in sorted(glob.glob("*.html")):
            html = open(f).read()
            new = re.sub(r"<img\b[^>]*>", fix_img, html)
            if new != html:
                open(f, "w").write(new)
    finally:
        os.chdir(here)


if __name__ == "__main__":
    run()
    print("postbuild selesai")
