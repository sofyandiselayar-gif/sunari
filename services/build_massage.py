"""Paket Traditional Massage SunaRi (1 halaman, desain sama dengan dokumen layanan lain).
Run: python3 services/build_massage.py && node services/render.js"""
import build_docs as B
from build_docs import header, page, ul, FONTS, CSS, H

def rp(v): return "Rp " + f"{v:,}".replace(",", ".")
PRICE, MINUTES = 250000, "60–90"

p = header("SunaRi Beach Resort Selayar · Spa &amp; Wellness", 'Paket <span class="it">Traditional Massage</span>',
           "Pijat tradisional seluruh tubuh untuk melepas lelah setelah seharian di pantai",
           '<span class="chip"><b>●</b> Khusus tamu menginap</span><span class="chip"><b>●</b> Full body massage</span>')
facts = [("Harga paket", rp(PRICE), "per orang"), ("Durasi", f"{MINUTES} menit", "satu sesi"), ("Jam layanan", "15.00–21.00", "WITA")]
p += '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:22px">' + "".join(
    f'<div class="card price"><div class="caps" style="font-size:9px">{k}</div><div class="v" style="{"color:#A84A24;font-size:26px" if i == 0 else "font-size:22px"}">{v}</div><div style="font-size:10.5px;margin-top:2px">{s}</div></div>'
    for i, (k, v, s) in enumerate(facts)) + "</div>"
p += '<h2><span class="n">01</span>Termasuk dalam <span class="it">paket</span></h2>' + ul([
    f"<b>Traditional full body massage {MINUTES} menit</b> oleh terapis kami.",
    "<b>Seluruh tubuh:</b> punggung, bahu &amp; leher, lengan, tungkai dan kaki.",
    "<b>Tekanan sesuai kebutuhan:</b> lembut, sedang atau kuat, silakan sampaikan kepada terapis.",
    "<b>Minyak pijat</b> selama sesi.",
    "<b>Handuk bersih</b> dan perlengkapan pijat.",
    "<b>Teh hangat</b> setelah sesi."])
p += '<h2><span class="n">02</span>Ketentuan &amp; <span class="it">reservasi</span></h2>' + ul([
    "<b>Untuk siapa:</b> khusus tamu yang menginap di SunaRi Beach Resort.",
    "<b>Jam layanan:</b> pukul 15.00 – 21.00 WITA.",
    "<b>Harga:</b> " + rp(PRICE) + " per orang untuk satu sesi " + str(MINUTES) + " menit.",
    "<b>Reservasi:</b> hubungi kami lewat WhatsApp dan sebutkan nama serta nomor kamar Anda.",
    "<b>Kesehatan:</b> mohon informasikan kondisi khusus (hamil, cedera, alergi) sebelum sesi dimulai."], "dot")
p += '''<div class="card" style="margin-top:26px;text-align:center"><h4>Tutup hari dengan <span class="it">tubuh yang rileks</span></h4>
<p>Setelah snorkeling, hopping pulau atau berjalan di pantai, beri tubuh Anda waktu untuk pulih sebelum senja tiba.</p></div>'''

key = "06_Paket_Traditional_Massage"
(H / f"{key}.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{page(p, 1, 1)}</body></html>')
print("ok", key)
