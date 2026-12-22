"""Table tent meja kasir (A4, lipat tengah). Jalankan setelah build_senja.py:
python3 qr-review/build_kasir.py && node qr-review/render.js kasir"""
from build import DIR

src = (DIR / "senja.html").read_text(encoding="utf-8")
head = src[src.index("<link"):src.index("<style>")]
svg = src[src.index("<svg"):].replace('width="100%" height="100%"', 'width="105mm" height="148mm"')
# satu gradasi id dipakai bersama oleh kedua sisi
marks = "".join(f'<i style="left:{x}mm;top:{y}mm;width:8mm;border-top:.2mm {s} #555"></i>'
                for y, s in ((.5, "solid"), (148.5, "dashed"), (296.5, "solid")) for x in (42, 160))
marks += "".join(f'<i style="left:{x}mm;top:{y}mm;height:8mm;border-left:.2mm solid #555"></i>'
                 for x in (52.5, 157.5) for y in (60, 225))
(DIR / "kasir.html").write_text(f'''<!doctype html><meta charset="utf-8">
{head}<style>@page{{size:210mm 297mm;margin:0}}*{{margin:0;padding:0}}
body{{width:210mm;height:297mm;overflow:hidden;position:relative;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
svg{{position:absolute;left:52.5mm;display:block}}i{{position:absolute}}
.a{{top:.5mm;transform:rotate(180deg)}}.b{{top:148.5mm}}main{{position:absolute;inset:0;transform:scale(.95)}}</style>
<main>
{svg.replace("<svg", '<svg class="a"', 1)}{svg.replace("<svg", '<svg class="b"', 1)}{marks}</main>''', encoding="utf-8")
