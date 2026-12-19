"""Panduan internal terapis: area & urutan Traditional Massage (2 halaman A4, desain dokumen layanan SunaRi).
Run: python3 services/build_panduan_pijat.py && node services/render.js"""
from build_docs import header, ul, table, FONTS, CSS, H

CORAL, GOLD, DRIFT, DEEP = "#FF8A5C", "#FDB15D", "#A67C64", "#5A3E31"
# zona: no -> (nama, warna)
Z = {1: ("Punggung, bahu &amp; leher belakang", "#FF8A5C"), 2: ("Paha belakang &amp; betis", "#FDB15D"),
     3: ("Telapak kaki", "#E0663A"), 4: ("Paha depan &amp; tungkai bawah", "#F3CB8C"),
     5: ("Tangan &amp; lengan", "#C9946F"), 6: ("Kepala &amp; wajah", "#8E6650")}
SKIN, AVOID = "#EBDCC8", "url(#hatch)"

def limb(x1, y1, x2, y2, w, c):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def badge(x, y, n):
    return f'<circle cx="{x}" cy="{y}" r="11" fill="#FBF4EC" stroke="{DEEP}" stroke-width="1.4"/><text x="{x}" y="{y + 4.2}" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="12" fill="{DEEP}">{n}</text>'
TORSO = "M-48 78 C -54 80 -56 92 -54 104 L -40 180 C -42 192 -46 202 -44 214 L 44 214 C 46 202 42 192 40 180 L 54 104 C 56 92 54 80 48 78 Z"

def figure(cx, back):
    c = lambda n: Z[n][1]
    arm, leg_up, leg_lo = c(5), (c(2) if back else c(4)), (c(2) if back else c(4))
    g = []
    for s in (-1, 1):  # lengan
        g += [limb(s * 50, 86, s * 62, 160, 22, arm), limb(s * 62, 160, s * 70, 236, 17, arm),
              f'<ellipse cx="{s * 72}" cy="258" rx="11" ry="16" fill="{arm}"/>']
    for s in (-1, 1):  # tungkai
        g += [limb(s * 22, 222, s * 25, 300, 34, leg_up), limb(s * 25, 300, s * 25, 372, 24, leg_lo)]
        g.append(f'<ellipse cx="{s * 26}" cy="392" rx="13" ry="20" fill="{c(3)}"/>' if back else
                 f'<path d="M{s * 18} 380 Q {s * 26} 372 {s * 34} 380 L {s * 36} 398 Q {s * 26} 406 {s * 16} 398 Z" fill="{c(3)}"/>')
        if back:  # lipatan lutut: hindari
            g.append(f'<ellipse cx="{s * 25}" cy="300" rx="12" ry="8" fill="{AVOID}" stroke="{DEEP}" stroke-width=".8"/>')
    g.append(f'<path d="{TORSO}" fill="{c(1) if back else AVOID}" stroke="{DEEP if not back else "none"}" stroke-width=".8"/>')
    g.append(f'<path d="M-44 214 L 44 214 L 46 232 Q 0 244 -46 232 Z" fill="{SKIN}"/>')  # panggul (tidak dipijat)
    g.append(f'<rect x="-11" y="56" width="22" height="26" fill="{c(1) if back else AVOID}" stroke="{DEEP if not back else "none"}" stroke-width=".8"/>')
    g.append(f'<ellipse cx="0" cy="32" rx="25" ry="30" fill="{c(6)}"/>')
    if back:  # tulang belakang: jangan ditekan langsung
        g.append(f'<line x1="0" y1="62" x2="0" y2="212" stroke="{DEEP}" stroke-width="2.2" stroke-dasharray="5 4"/>')
        g += [badge(-30, 132, 1), badge(-48, 268, 2), badge(48, 392, 3), badge(-72, 200, 5), badge(28, 22, 6)]
    else:
        g.append(f'<path d="M-9 30 q 4 -3 8 0 M 3 30 q 4 -3 8 0 M -6 46 q 6 4 12 0" fill="none" stroke="#FBF4EC" stroke-width="1.6" stroke-linecap="round"/>')
        g += [badge(-48, 268, 4), badge(48, 398, 3), badge(-72, 200, 5), badge(30, 22, 6)]
    label = "Belakang · tengkurap" if back else "Depan · telentang"
    return (f'<g transform="translate({cx} 18)">{"".join(g)}</g>'
            f'<text x="{cx}" y="446" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="11" letter-spacing="1.4" fill="#8A5F48">{label.upper()}</text>')

SVG = f'''<svg viewBox="0 0 400 456" width="336" height="383"><defs><pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
<rect width="7" height="7" fill="#F3EADF"/><line x1="0" y1="0" x2="0" y2="7" stroke="#B59A86" stroke-width="2"/></pattern></defs>
{figure(105, True)}{figure(298, False)}</svg>'''
LEGEND = "".join(f'<div class="lz"><i style="background:{col}"></i><b>{n}</b>{name}</div>' for n, (name, col) in Z.items())
LEGEND += ('<div class="lz"><i style="background:repeating-linear-gradient(45deg,#F3EADF 0 3px,#B59A86 3px 5px)"></i><b>×</b>Tidak dipijat</div>'
           '<div class="lz"><i style="background:none;border:none;border-top:2px dashed #5A3E31;height:0;margin-top:2px"></i><b>×</b>Tulang belakang: jangan ditekan langsung</div>')

EXTRA = """
.map{display:flex;gap:26px;align-items:center;margin-top:8px}
.lg{flex:1}
.lz{display:flex;align-items:center;gap:9px;font-size:12.5px;padding:5px 0;border-bottom:1px solid rgba(138,95,72,.18)}
.lz i{display:block;width:22px;height:14px;border-radius:3px;flex:none;border:1px solid rgba(90,62,49,.25)}
.lz b{width:14px;text-align:center;font-weight:700;color:#C0592C}
.urut table{font-size:11.2px} .urut td{padding:5px 5px;line-height:1.35} .urut th{padding:5px 5px}
.urut td.n{font-weight:700;color:#C0592C;width:20px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:12px 26px}
.two ul.l{font-size:12.6px} .two h3{font-family:'Playfair Display',serif;font-weight:500;font-size:17px;margin:4px 0 4px;color:#45301F}
.warn{margin-top:16px;padding:12px 16px;border-left:3px solid #C0592C;font-size:12.4px;line-height:1.55;background:rgba(255,138,92,.07)}
.ft2{position:absolute;left:56px;right:56px;bottom:36px;display:flex;justify-content:space-between;font-size:9.5px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:#8A5F48;padding-top:10px;border-top:1px solid rgba(138,95,72,.45)}
"""
def page(inner, n):
    return (f'<div class="page compact"><div class="frame"></div><div class="frame2"></div>{inner}'
            f'<div class="ft ft2"><span>Dokumen internal · untuk terapis SunaRi</span><span>Traditional Massage · {n}/2</span></div></div>')

URUT = [
 ("1", "Punggung, bahu &amp; leher belakang", "Tengkurap", "20", "30",
  "Ratakan minyak dengan usapan panjang, remas bahu. Tekan ibu jari di otot <b>sepanjang sisi</b> tulang belakang. Leher belakang lembut."),
 ("2", "Paha belakang &amp; betis", "Tengkurap", "10", "15",
  "Usap dari pergelangan kaki ke atas. Remas betis dan paha. <b>Lewati lipatan lutut.</b>"),
 ("3", "Telapak kaki", "Tengkurap", "8", "12",
  "Tekan ibu jari dari tumit ke pangkal jari. Pijat tumit, lalu tarik pelan tiap jari kaki."),
 ("4", "Paha depan &amp; tungkai bawah", "Telentang", "5", "8",
  "Usap ke atas, remas paha depan. Di tungkai bawah pijat otot samping; <b>jangan tekan tulang kering</b> dan tempurung lutut."),
 ("5", "Tangan &amp; lengan", "Telentang", "8", "12",
  "Usap dari pergelangan ke bahu. Pijat telapak tangan dengan ibu jari, lalu tarik pelan tiap jari."),
 ("6", "Kepala &amp; wajah", "Telentang", "9", "13",
  "Gerakan melingkar di kulit kepala, pelipis, dahi. Wajah sangat lembut, <b>jauhi mata</b>. Tanya dulu sebelum memakai minyak di rambut."),
]
rows = [[f'<span style="color:#C0592C;font-weight:700">{n}</span>', a, pos, t60, t90, tek] for n, a, pos, t60, t90, tek in URUT]
rows.append(["", "<b>Total</b>", "", "<b>60</b>", "<b>90</b>", "Bagian 6 sengaja di akhir supaya sesi selesai dengan tenang."])

p1 = header("Panduan internal terapis", 'Area &amp; urutan <span class="it">pijat</span>',
            "Traditional Massage, full body 60–90 menit. Ikuti nomor 1 sampai 6 secara berurutan.",
            '<span class="chip"><b>●</b> Tengkurap: 1–3</span><span class="chip"><b>●</b> Telentang: 4–6</span><span class="chip"><b>●</b> Minyak di semua area kecuali rambut</span>')
p1 += f'<div class="map">{SVG}<div class="lg"><div class="caps" style="font-size:9.5px;margin-bottom:6px">Keterangan warna</div>{LEGEND}</div></div>'
p1 += '<h2 style="margin-top:6px"><span class="n">01</span>Urutan &amp; <span class="it">pembagian waktu</span></h2>'
p1 += '<div class="urut">' + table(["No", "Area", "Posisi", "60'", "90'", "Teknik &amp; catatan"], rows, right_from=9) + "</div>"

p2 = '<div class="hd" style="margin-top:10px"><div class="caps" style="font-size:10.5px">Panduan internal terapis</div><h1 style="font-size:32px">Aturan <span class="it">sebelum, selama &amp; sesudah</span> sesi</h1></div>'
p2 += '<h2><span class="n">02</span>Sebelum <span class="it">sesi</span></h2><div class="two"><div>' + ul([
    "Siapkan ruangan: handuk bersih, minyak pijat, teh hangat, lampu redup.",
    "Cuci tangan. Kuku pendek, tanpa cincin atau jam tangan.",
    "Sambut tamu, cocokkan nama dan nomor kamar.",
]) + '</div><div>' + ul([
    "<b>Tanyakan:</b> hamil, cedera, operasi baru, tekanan darah, alergi minyak.",
    "<b>Tanyakan:</b> tekanan yang diinginkan (lembut, sedang, atau kuat) dan area yang perlu dihindari.",
    "Jelaskan urutan dan durasi (60 atau 90 menit).",
]) + '</div></div>'
p2 += '<h2><span class="n">03</span>Selama <span class="it">sesi</span></h2><div class="two"><div>' + ul([
    "Tutup dengan handuk semua bagian tubuh yang sedang tidak dipijat.",
    "Tanyakan tekanan di menit-menit awal tiap area, lalu ikuti jawaban tamu.",
    "Tekanan selalu dari lembut, naik perlahan. Usapan kaki dan lengan ke arah atas.",
]) + '</div><div>' + ul([
    "Berhenti atau kurangi tekanan bila tamu meringis, menegang, atau bilang sakit.",
    "Jaga tangan tetap menyentuh tubuh tamu saat pindah gerakan.",
    "Bicara seperlunya. Biarkan tamu beristirahat.",
]) + '</div></div>'
p2 += '<h2><span class="n">04</span>Area yang <span class="it">tidak dipijat</span></h2><div class="two"><div>' + ul([
    "Dada, perut, dan area pribadi.",
    "Leher bagian depan.",
    "Lipatan belakang lutut dan tempurung lutut.",
], "no") + '</div><div>' + ul([
    "Tulang belakang dan tulang kering: jangan ditekan langsung.",
    "Mata, serta luka, memar, ruam, atau pembuluh vena yang menonjol.",
    "Area yang diminta tamu untuk dihindari.",
], "no") + '</div></div>'
p2 += '<h2><span class="n">05</span>Jangan mulai, <span class="it">lapor dulu</span></h2>' + ul([
    "Tamu demam, sedang sakit, atau tampak mabuk.",
    "Tamu hamil, punya cedera atau operasi baru, penyakit jantung, atau tekanan darah tinggi. Lapor ke resepsionis; jangan memutuskan sendiri.",
    "Tamu baru makan berat (kurang dari 1 jam): tawarkan menunggu sebentar.",
], "dot")
p2 += '<h2><span class="n">06</span>Sesudah <span class="it">sesi</span></h2><div class="two"><div>' + ul([
    "Bangunkan tamu perlahan, bantu duduk.",
    "Sajikan teh hangat dan segelas air putih.",
]) + '</div><div>' + ul([
    "Ganti handuk dan sarung bantal; lap meja pijat.",
    "Catat nama, nomor kamar, durasi, dan keluhan tamu bila ada.",
]) + '</div></div>'
p2 += '<div class="warn"><b>Jika ragu, jangan.</b> Panduan ini membantu urutan kerja dan tidak menggantikan pelatihan pijat. Bila tamu merasa sakit atau pusing, hentikan sesi dan hubungi resepsionis.</div>'

key = "07_Panduan_Area_Pijat_Terapis"
(H / f"{key}.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}{EXTRA}</style></head><body>{page(p1, 1)}{page(p2, 2)}</body></html>')
print("ok", key)
