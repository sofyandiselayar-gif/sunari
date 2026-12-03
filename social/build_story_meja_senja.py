"""Story 9:16 'Meja Menghadap Senja' dari foto gazebo (upload 3 Des 2026).
1) siapkan foto: cakrawala diluruskan 0.4°, grading SunaRi ringan -> assets/photos/senja/159-...
2) story HTML -> render: node social/render_ig.js social/story-meja-senja.html social/story-meja-senja
3) ekspor: python3 social/export_1080.py --tanggal 2026-12-03 social/story-meja-senja/*.png"""
import pathlib, math
import numpy as np
from PIL import Image
from siapkan_foto_29nov import grade
from ig_kit import page, img, LOGO_D, WA
H = pathlib.Path(__file__).parent
SRC = pathlib.Path("/root/.claude/uploads/e742c1fe-1dd5-51bc-b4d0-e841196f6d48/c34ee925-image.jpg")
FOTO = "senja/159-meja-gazebo-menghadap-senja.jpg"
dst = H.parent / "assets/photos" / FOTO
if not dst.exists():
    im = Image.open(SRC).convert("RGB"); W, Hh = im.size; deg = 0.4
    t = math.radians(deg); k = min(W / (W * math.cos(t) + Hh * math.sin(t)), Hh / (W * math.sin(t) + Hh * math.cos(t)))
    w, h = int(W * k), int(Hh * k); x, y = (W - w) // 2, (Hh - h) // 2
    im = im.rotate(deg, resample=Image.BICUBIC).crop((x, y, x + w, y + h))
    a = grade(np.asarray(im, np.float32) / 255, 0.45, lift=0.08, osat=-0.3)
    Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(dst, quality=95, subsampling=0)
    print("foto:", dst.relative_to(H.parent), Image.open(dst).size)

SH = "background:linear-gradient(180deg,rgba(30,18,10,.55) 0%,rgba(30,18,10,.35) 28%,rgba(30,18,10,0) 38%,rgba(30,18,10,0) 100%)"
story = f'''<div class="t s" id="story-meja-senja">{img(FOTO, "57% 50%", "bg")}<div class="sh" style="{SH}"></div>
  <img class="lg" src="{LOGO_D}" alt="" style="top:250px;width:180px">
  <div class="fk" style="top:352px">Sore di SunaRi</div>
  <div class="fh" style="top:394px;right:200px;font-size:80px">Satu meja,<br><i>satu senja.</i></div>
  <div style="position:absolute;left:72px;right:200px;top:584px;font-size:29px;line-height:1.45;font-weight:500;color:#FBF4EC;text-shadow:0 1px 12px rgba(30,18,10,.8)">Duduk sebentar, biarkan langit bercerita.</div></div>'''
(H / "story-meja-senja.html").write_text(page([story]), encoding="utf-8")
print("ok")
