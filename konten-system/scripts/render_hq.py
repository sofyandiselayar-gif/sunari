"""Render HQ untuk Instagram: foto jernih + tulisan tajam, Full HD (lebar 1080).

Cara kerja (dua lapis, dikomposit di Python):
  1. Tulisan, ilustrasi garis, veil: dirender Chromium 2x (supersampling) dengan latar TRANSPARAN,
     foto latar disembunyikan. Lalu diperkecil Lanczos (alpha premultiplied) ke ukuran akhir.
  2. Foto latar: langsung dari file mentah resolusi penuh -> konversi P3 ke sRGB -> kontras lokal ringan ->
     SATU kali Lanczos ke ukuran akhir -> penajaman di ukuran akhir. Tidak melalui JPEG perantara atau browser.
  3. Lapis 1 ditumpuk di atas lapis 2 -> JPEG q95 4:4:4 + profil sRGB.
Slide tanpa foto latar (mis. slide krem) dirender 2x lalu diperkecil.

Foto latar dikenali dari <img class="bg" data-mentah="mentah/..../x.jpg" data-fx="0.5" data-fy="0.5">.

Contoh (dari konten-system/):
  python3 scripts/render_hq.py output/<folder>/carousel.html output/<folder>/ig --ukuran 1080x1350
  python3 scripts/render_hq.py output/<folder>/story.html   output/<folder>/ig --ukuran 1080x1920
Opsi: --pilih ".s" (selector tiap slide), --tajam 0.8, --jernih 0.3, --awalan "" (nama file: <awalan>NN.jpg)
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from warna import buka_srgb, jernihkan, perkecil, pertajam, simpan

AKAR = Path(__file__).resolve().parent.parent
SKALA = 2

JS = r"""
const {chromium}=require('playwright');
const [,, html, sel, w, h, dsf, out]=process.argv;
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:+dsf});
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);
await p.waitForFunction(()=>[...document.images].every(i=>i.complete));
await p.addStyleTag({content:'html,body{background:transparent!important}'});
const info=[];let i=0;
for(const el of await p.$$(sel)){i++;
  const bg=await el.evaluate(s=>{const im=s.querySelector(':scope > img.bg');if(!im)return null;
    const r={mentah:im.dataset.mentah,fx:+(im.dataset.fx||.5),fy:+(im.dataset.fy||.5)};im.style.visibility='hidden';return r;});
  const f=`${out}/l${String(i).padStart(2,'0')}.png`;
  await el.screenshot({path:f,omitBackground:true});
  if(bg){await el.evaluate(s=>{const im=s.querySelector(':scope > img.bg');im.style.visibility='';});}
  info.push({lapis:f,bg});}
require('fs').writeFileSync(`${out}/info.json`,JSON.stringify(info));await b.close()})();
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html"); ap.add_argument("keluar")
    ap.add_argument("--ukuran", default="1080x1350")
    ap.add_argument("--pilih", default=".s")
    ap.add_argument("--tajam", type=float, default=0.8)
    ap.add_argument("--jernih", type=float, default=0.3)
    ap.add_argument("--awalan", default="")
    a = ap.parse_args()
    W, H = (int(v) for v in a.ukuran.lower().split("x"))
    html = Path(a.html).resolve()
    out = Path(a.keluar); out.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    js = tmp / "r.js"; js.write_text(JS)
    subprocess.run(["node", str(js), str(html), a.pilih, str(W), str(H), str(SKALA), str(tmp)], check=True,
                   cwd=str(AKAR))
    info = json.loads((tmp / "info.json").read_text())
    cache = {}
    for n, it in enumerate(info, 1):
        lap = Image.open(it["lapis"]).convert("RGBA")
        lap = lap.convert("RGBa").resize((W, H), Image.LANCZOS).convert("RGBA")
        bg = it["bg"]
        if bg and bg.get("mentah"):
            key = (bg["mentah"], bg["fx"], bg["fy"])
            if key not in cache:
                src = (AKAR / bg["mentah"]) if not Path(bg["mentah"]).is_absolute() else Path(bg["mentah"])
                im = jernihkan(buka_srgb(src), a.jernih)
                cache[key] = pertajam(perkecil(im, (W, H), (bg["fx"], bg["fy"])), a.tajam).convert("RGBA")
            dasar = cache[key].copy()
            dasar.alpha_composite(lap)
            hasil = dasar.convert("RGB")
        else:
            latar = Image.new("RGBA", (W, H), (251, 244, 236, 255))
            latar.alpha_composite(lap)
            hasil = latar.convert("RGB")
        nama = out / f"{a.awalan}{n:02d}.jpg"
        simpan(hasil, nama, 95)
        print("ok", nama.name, "(foto HQ)" if bg else "(tanpa foto latar)")


if __name__ == "__main__":
    main()
