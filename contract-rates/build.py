"""Contract Rates 2026 untuk mitra travel agent: A4, gaya SunaRi (Bahasa Indonesia).
Run: python3 contract-rates/build.py && node contract-rates/render.js"""
import pathlib
H = pathlib.Path(__file__).parent

# ------------------------------------------------------------ CONTENT
TAHUN = "2026"
BERLAKU = "1 Januari – 31 Desember 2026"
WA = ["0813-4150-4973", "0821-8903-3044"]
ROOMS = [  # (nama, foto, [(kapasitas, publish, agent)])
    ("Standard Bungalow", "standard", [("2 orang", 900000, 750000), ("3 orang", 1050000, 900000)]),
    ("VIP Standard Bungalow", "vip-standard", [("2 orang", 1000000, 850000), ("3 orang", 1150000, 1000000)]),
    ("Superior Bungalow", "superior", [("1 – 2 orang", 1500000, 1200000), ("3 orang", 1650000, 1350000)]),
    ("VIP Superior Bungalow", "vip-superior", [("1 – 2 orang", 2500000, 1950000), ("3 orang", 2650000, 2100000)]),
    ("Family Superior Bungalow", "family", [("4 – 6 orang", 2500000, 1800000), ("7 orang", 2650000, 1950000), ("8 orang", 2800000, 2100000)]),
]
TERMS = [
    ("Uang muka", "DP sebesar <b>50%</b> dari total tagihan untuk mengonfirmasi reservasi."),
    ("Pelunasan", "Sisa pembayaran dilunasi pada saat <b>check-in</b>."),
    ("Pembatalan", "Pembayaran yang telah diterima <b>tidak dapat dikembalikan</b> (non-refundable)."),
    ("Reschedule", "Perubahan jadwal dapat dilakukan dalam jangka waktu <b>1 (satu) tahun</b> sejak tanggal pembatalan."),
]

# ------------------------------------------------------------ DESIGN
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#ddd;font-family:Montserrat,sans-serif;color:#45301F;font-variant-numeric:lining-nums tabular-nums;-webkit-font-smoothing:antialiased}
.page{width:794px;height:1123px;background:#FBF4EC;position:relative;overflow:hidden;margin:20px auto}
.hero{height:196px;position:relative;background:url(img/hero.jpg) center 58%/cover}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,24,14,.42) 0%,rgba(40,24,14,0) 45%,rgba(251,244,236,0) 78%,#FBF4EC 100%)}
.hero img{position:absolute;left:40px;top:22px;width:170px;z-index:1;filter:drop-shadow(0 2px 6px rgba(0,0,0,.35))}
.hero .tag{position:absolute;right:44px;top:30px;z-index:1;color:#fff;font-size:10px;font-weight:600;letter-spacing:.3em;text-transform:uppercase;text-shadow:0 1px 4px rgba(0,0,0,.4);text-align:right;line-height:1.9}
.body{padding:2px 48px 0}
.it{font-style:italic;color:#A0522D}
.caps{font-weight:600;text-transform:uppercase;letter-spacing:.24em;color:#8A5F48;font-size:9px}
.top{display:flex;justify-content:space-between;align-items:flex-end;gap:20px}
h1{font-family:'Playfair Display',serif;font-weight:500;font-size:42px;line-height:1;color:#3A2A1E}
.tagline{font-family:'Playfair Display',serif;font-style:italic;font-size:15px;color:#8A5F48;margin-top:6px}
.valid{border:1.4px solid #C98A63;border-radius:8px;padding:9px 16px;text-align:right;background:#FFFCF8}
.valid .d{white-space:nowrap;font-family:'Playfair Display',serif;font-weight:500;font-size:17px;margin-top:3px;color:#3A2A1E}
.intro{font-size:11.5px;line-height:1.55;margin-top:12px}
.intro b{font-weight:600}
h2{font-family:'Playfair Display',serif;font-weight:500;font-size:21px;display:flex;align-items:center;gap:10px;margin:12px 0 6px;color:#3A2A1E}
h2::after{content:"";flex:1;height:1px;background:rgba(160,82,45,.4)}
h2 .n{font-family:Montserrat;font-weight:700;font-size:10px;letter-spacing:.18em;color:#A0522D}
table{width:100%;border-collapse:separate;border-spacing:0;font-size:12px}
th{font-weight:700;font-size:8.5px;letter-spacing:.16em;text-transform:uppercase;color:#8A5F48;text-align:left;padding:0 10px 6px;border-bottom:1.4px solid #C98A63}
th.c,td.c{text-align:center} th.r,td.r{text-align:right}
th.ag{color:#A0522D}
td{padding:4.3px 10px;border-bottom:1px solid rgba(160,82,45,.16);vertical-align:middle}
tr.last td{border-bottom:1px solid rgba(160,82,45,.45)}
td.room{padding:5px 10px 5px 0;border-bottom:1px solid rgba(160,82,45,.45)}
td.room div{display:flex;align-items:center;gap:12px}
td.room img{width:66px;height:44px;object-fit:cover;border-radius:6px;flex:none;box-shadow:0 1px 3px rgba(60,40,30,.25)}
td.room span{font-family:'Playfair Display',serif;font-size:15px;line-height:1.15;color:#3A2A1E}
td.pub{color:#A08B7C;text-decoration:line-through;text-decoration-color:rgba(160,82,45,.55)}
td.ag{font-weight:700;font-size:13.5px;color:#A0522D;background:#F5E6D6}
tr.first td.ag{}
.note{font-size:10.5px;margin-top:7px;color:#6B5040}
.note b{font-weight:600;color:#45301F}
.terms{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.term{border:1.4px solid #C98A63;border-radius:8px;padding:7px 13px;display:flex;gap:11px;background:#FFFCF8}
.term .no{font-family:'Playfair Display',serif;font-style:italic;font-size:21px;color:#A0522D;line-height:1}
.term .k{font-size:8.5px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:#8A5F48}
.term p{font-size:11px;line-height:1.45;margin-top:3px}
.term b{font-weight:700}
.info{display:flex;gap:6px}
.noterow{display:flex;justify-content:space-between;align-items:center;margin-top:7px}
.noterow .note{margin-top:0;white-space:nowrap}
.pill{white-space:nowrap;background:#7FA3B5;color:#fff;font-size:9.5px;font-weight:600;padding:4px 11px;border-radius:20px}
.close{display:flex;justify-content:space-between;align-items:flex-end;margin-top:14px;gap:30px}
.close p{font-size:11.5px;line-height:1.6;flex:1}
.sign{text-align:right;white-space:nowrap}
.sign .s1{font-size:11px}
.sign .s2{font-family:'Playfair Display',serif;font-weight:500;font-size:17px;margin-top:4px;color:#3A2A1E}
.sign .s3{font-family:'Playfair Display',serif;font-style:italic;font-size:13px;color:#A0522D}
.ft{position:absolute;left:48px;right:48px;bottom:26px;text-align:center;padding-top:11px;border-top:1px solid rgba(160,82,45,.4)}
.ft .wa{font-family:'Playfair Display',serif;font-size:21px;margin-top:3px;color:#3A2A1E}
.ft .wa i{color:#A0522D}
.ft .conf{font-size:8.5px;letter-spacing:.14em;text-transform:uppercase;color:#A08B7C;margin-top:5px}
@page{size:210mm 297mm;margin:0} @media print{body{background:none}.page{margin:0}}
"""

def rp(v): return "Rp " + f"{v:,}".replace(",", ".")

rows = ""
for name, img, opts in ROOMS:
    for i, (cap, pub, ag) in enumerate(opts):
        cls = "last" if i == len(opts) - 1 else ""
        room = f'<td class="room" rowspan="{len(opts)}"><div><img src="img/{img}.jpg"><span>{name}</span></div></td>' if i == 0 else ""
        rows += f'<tr class="{cls}">{room}<td class="c">{cap}</td><td class="r pub">{rp(pub)}</td><td class="r ag">{rp(ag)}</td></tr>'

terms = "".join(f'<div class="term"><div class="no">0{i+1}</div><div><div class="k">{k}</div><p>{v}</p></div></div>' for i, (k, v) in enumerate(TERMS))

html = f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><title>SunaRi Contract Rates {TAHUN}</title>{FONTS}<style>{CSS}</style></head><body>
<div class="page">
 <div class="hero"><img src="../assets/logo-sunari-cream.png"><div class="tag">Contract Rates {TAHUN}<br>Mitra Travel Agent</div></div>
 <div class="body">
  <div class="top">
   <div><div class="caps">SunaRi Beach Resort Selayar</div>
    <h1 style="margin-top:8px">Contract <span class="it">Rates</span></h1>
    <div class="tagline">Tarif khusus mitra travel agent {TAHUN}</div></div>
   <div class="valid"><div class="caps">Masa berlaku</div><div class="d">{BERLAKU}</div></div>
  </div>
  <div class="intro">Yth. Bapak/Ibu <b>Mitra Travel Agent</b>,<br>Terima kasih atas kepercayaan dan kerja sama yang terjalin. Dengan hormat, kami sampaikan tarif kontrak akomodasi SunaRi Beach Resort Selayar yang berlaku khusus bagi mitra travel agent selama tahun {TAHUN}.</div>

  <h2><span class="n">01</span>Tarif <span class="it">akomodasi</span></h2>
  <table><tr><th>Tipe bungalow</th><th class="c">Kapasitas</th><th class="r">Harga publish</th><th class="r ag">Harga agent</th></tr>{rows}</table>
  <div class="noterow"><div class="note">Tarif dalam Rupiah (IDR), <b>per bungalow per malam</b>, <b>sudah termasuk pajak &amp; sarapan</b>.</div>
   <div class="info"><span class="pill">Check-in 14.00 · Check-out 12.00 WITA</span></div></div>

  <h2><span class="n">02</span>Pembayaran &amp; <span class="it">pembatalan</span></h2>
  <div class="terms">{terms}</div>

  <div class="close">
   <p>Untuk reservasi dan informasi lebih lanjut, silakan menghubungi tim reservasi kami. Kami berharap dapat terus menjalin kerja sama yang baik dan saling menguntungkan.</p>
   <div class="sign"><div class="s1">Hormat kami,</div><div class="s2">SunaRi Beach Resort Selayar</div><div class="s3">Reservation Department</div></div>
  </div>
 </div>
 <div class="ft"><div class="caps">Informasi &amp; reservasi</div>
  <div class="wa"><i>WhatsApp</i> {WA[0]} · {WA[1]}</div>
  <div class="conf">Dokumen rahasia · khusus mitra travel agent · tidak untuk dipublikasikan ke tamu</div></div>
</div></body></html>"""
(H / "Contract_Rates.html").write_text(html)
print("ok")
