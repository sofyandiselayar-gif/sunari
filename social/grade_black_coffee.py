"""Grade SunaRi + crop 9:16 Black Coffee (cangkir+lepek di tengah) -> 2160x3840. Run: python3 social/grade_black_coffee.py"""
import pathlib
from PIL import Image, ImageOps
from sunari_grade import grade_sunari
R = pathlib.Path(__file__).resolve().parent.parent
im = ImageOps.exif_transpose(Image.open(R / "assets/photos/resto/black-coffee.jpg")).convert("RGB")
cw = 2192; ch = round(cw * 16 / 9); cx = 1096; top = 4000 - ch      # pusat lepek x=1096
im = im.crop((cx - cw // 2, top, cx - cw // 2 + cw, top + ch))
grade_sunari(im).resize((2160, 3840), Image.LANCZOS).save(R / "social/story-black-coffee/bg.jpg", quality=97, subsampling=0)
print(im.size, top)
