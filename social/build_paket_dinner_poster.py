"""Paket Dinner "Menu Komplit" dalam SATU gambar 1080x1920 (Full HD), tema makan malam gaya SunaRi.
Memakai fungsi foto & lengkung dari build_paket_dinner.py. Ubah teks di bagian CONTENT build_paket_dinner.py.
python3 social/build_paket_dinner_poster.py && node social/render_paket_dinner_poster.js && python3 social/export_paket_dinner_poster.py
"""
import build_paket_dinner as B

INCL = ["Ruang makan indoor yang nyaman", "Sudah termasuk pajak 10%", "Tiket masuk area gratis",
        "Parkir gratis", "Pelayanan hingga 21.00 WITA"]
MENU = [m for row in B.MENU for m in row]

# Potongan potret untuk lengkung atas
B.CROPS.update({
    "ikan-bakar": ("09-makan-siang-ikan-bakar-cumi-kangkung", .16, .72, 3.8),
    "udang":      ("07-udang-goreng-tepung", .50, .52, 1.35),
    "prasmanan":  ("01-prasmanan-meja-panjang", .47, .50, 1.15),
    "sate":       ("05-sate-bumbu-kacang", .52, .56, 1.3),
    "tahu":       ("08-tahu-tempe-bumbu-kecap", .38, .63, 1.5),
})
B.OUT.mkdir(parents=True, exist_ok=True)

CSS = B.CSS + """
.bgtop{position:absolute;left:0;right:0;top:0;width:100%;height:1000px;object-fit:cover;filter:saturate(.4) brightness(.36);
 -webkit-mask-image:linear-gradient(180deg,#000 0%,#000 35%,transparent 100%);mask-image:linear-gradient(180deg,#000 0%,#000 35%,transparent 100%)}
.p-logo{position:absolute;left:50%;transform:translateX(-50%);top:528px;width:250px}
.p-body{position:absolute;left:72px;right:72px;top:690px;text-align:center}
.p-h{font-size:78px;line-height:1.1;margin-top:14px;white-space:nowrap}
.p-h .it{font-size:78px}
.p-lead{margin:16px auto 0}
.p-cols{display:grid;grid-template-columns:290px 1px 1fr;gap:0 38px;text-align:left;margin:30px 0 0}
.p-cols .sep{background:rgba(230,200,155,.35)}
.p-cols .kick{font-size:18px;margin-bottom:16px}
.p-menu{list-style:none}
.p-menu li{display:flex;align-items:center;gap:20px;font-family:'Playfair Display',serif;font-size:34px;line-height:1;padding:8px 0}
.p-menu li b{flex:none;width:7px;height:7px;transform:rotate(45deg);background:#E6C89B}
.p-incl{list-style:none}
.p-incl li{display:flex;align-items:center;gap:20px;font-size:28px;line-height:1.3;padding:13px 0;border-bottom:1px solid rgba(230,200,155,.22);color:rgba(251,244,236,.92)}
.p-incl li:last-child{border-bottom:0}
.p-incl li b{flex:none;width:8px;height:8px;transform:rotate(45deg);border:1px solid #FDB15D}
.p-price{display:flex;align-items:center;justify-content:center;gap:20px;margin-top:30px}
.p-price .pf{font-size:92px;line-height:1}
.p-price small{font-size:22px;font-weight:500;letter-spacing:.3em;color:#E6C89B;text-transform:uppercase;margin-top:34px}
.p-terms{margin-top:14px}
.p-cta{margin-top:30px}
.p-cta .it{font-size:42px}
.p-wa{margin-top:16px;display:inline-block;padding:18px 54px;border:1px solid #E6C89B}
.p-wa .kick{font-size:17px;margin-bottom:6px}
.p-wa .pf{font-size:48px}
"""

fan = B.fan([("ikan-bakar", 1.0), ("udang", 1.0), ("prasmanan", .9), ("sate", 1.0), ("tahu", 1.0)],
            540, 2290, 1830, 2290, -90 - 16.6, -90 + 16.6, .8, 'p', rings=(1802,), prefix="p-")
menu = "".join(f"<li><b></b>{m}</li>" for m in MENU)
incl = "".join(f"<li><b></b>{x}</li>" for x in INCL)
ORN = B.ORN.format(c=" c")

poster = f"""<div class="s" id="paket-dinner-poster">
<img class="bgtop" src="{B.bg_blur('p-bg-prasmanan.jpg')}" alt="">
{fan}
<img class="p-logo" src="../assets/logo-sunari-color-dark.png" alt="SunaRi">
<div class="p-body">
 <div class="kick">Paket Dinner · Menu Komplit</div>
 <div class="pf p-h">Satu meja, <span class="it">banyak tawa.</span></div>
 <div class="body p-lead">Makan malam prasmanan untuk acara kantor, arisan &amp; gathering.<br>Kamu cukup datang, sisanya biar kami.</div>
 <div style="margin-top:28px">{ORN}</div>
 <div class="p-cols">
  <div><div class="kick">Menu</div><ul class="p-menu">{menu}</ul></div>
  <div class="sep"></div>
  <div><div class="kick">Sudah termasuk</div><ul class="p-incl">{incl}</ul></div>
 </div>
 <div class="p-price"><i class="sun"></i><span class="pf">{B.HARGA}</span><small>/ orang</small></div>
 <div class="kick p-terms">Minimal 20 orang · Pesan paling lambat H-1</div>
 <div class="p-cta"><div class="it">Ceritakan rencana acaramu, kami bantu siapkan.</div>
  <div class="p-wa"><div class="kick">Reservasi via WhatsApp</div><div class="pf">{B.WA}</div></div></div>
</div>
</div>"""

html = f"""<!doctype html><html lang="id"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{poster}</body></html>"""
(B.HERE / "paket_dinner_poster.html").write_text(html, encoding="utf-8")
print("ok")
