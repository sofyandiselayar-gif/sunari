"""Story senja 7 Des 2026 (17.40-18.07), 8 foto senja, diunggah 8 Des. Ide foto = teknik untuk tamu (lensa dari EXIF: 3x=69 mm, 1x=23 mm, 5x=115 mm). Warna asli foto (tanpa grading jernih, permintaan 8 Des).
Tuple: (id, foto, jam, cx, kicker, tebal, miring, kecil, top|None).
Run: python3 social/build_story_senja_7des.py && node social/render_story_senja_7des.js && python3 social/export_story_senja_7des.py"""
import re, pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import crop_asli
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
TOP = 790  # tiap foto punya top sendiri: blok ditaruh di bidang tenang (langit/bayangan) agar subjek tidak tertutup
SOFT = set()  # langit biru bersih: backdrop tipis, gelap pekat terlihat seperti noda
S = [
 ("s1", "senja/113-ayunan-pergola-bambu-siluet-7des-1740.jpg", "17.40", .5, "Ide foto", "Ayunan", "jadi siluet.", "ketuk langit kuning, geser eksposur ke bawah", 1010),
 ("s2", "senja/114-matahari-keluarga-berenang-siluet-7des-1759.jpg", "17.59", .5, "Ide foto", "Kursi gelap,", "laut menyala.", "zoom 5x dari meja tepi pantai, ketuk matahari", 1610),
 ("s3", "senja/115-tamu-tripod-senja-siluet-7des-1759.jpg", "17.59", .5, "Ide foto", "Pasang tripod,", "rekam senja.", "zoom 5x, kunci eksposur, biarkan HP merekam", 190),
 ("s4", "senja/116-kayak-kecil-daun-siluet-7des-1759.jpg", "17.59", .5, "Ide foto", "Kayak kecil,", "laut luas.", "zoom 5x, sisakan ruang kosong di sekitar kayak", 1490),
 ("s5", "senja/117-matahari-cakrawala-fotografer-7des-1800.jpg", "18.00", .5, "Ide foto", "Matahari", "di garis laut.", "zoom tele, jaga garis laut tetap lurus", 250),
 ("s6", "senja/118-pinisi-cakrawala-siluet-7des-1806.jpg", "18.06", .5, "Ide foto", "Kapal kecil,", "langit lebar.", "zoom 5x, garis laut di sepertiga bawah", 330),
 ("s7", "senja/119-langit-jingga-laut-7des-1807.jpg", "18.07", .5, "Ide foto", "Jangan pulang", "dulu.", "tunggu beberapa menit, zoom 5x ke langit paling merah", 330),
 ("s8", "senja/120-kayak-jingga-pendayung-7des-1807.jpg", "18.07", .5, "Ide foto", "Kayak jingga,", "laut tenang.", "zoom 5x, ketuk fokus ke pendayung", 1570),
]
html = ['<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>' + CSS + '.rg{height:400px;background:radial-gradient(ellipse 66% 46% at 50% 50%,rgba(30,13,3,.5),rgba(30,13,3,0))}.vt{height:240px;background:linear-gradient(180deg,rgba(30,13,3,.32),rgba(30,13,3,0))}.vb{height:300px;background:linear-gradient(0deg,rgba(30,13,3,.5),rgba(30,13,3,0))}\n.rg.soft{height:380px;background:radial-gradient(ellipse 60% 45% at 50% 50%,rgba(30,13,3,.45),rgba(30,13,3,0))}</style></head><body>']
for sid, src, t, cx, k, b, i, sm, top in S:
    top = top or TOP; g = "graded/" + src.replace("/", "__").replace(".jpg", ".png")
    crop_asli(P / src, cx=cx).save(P / g)  # warna asli foto, atas permintaan 8 Des
    html.append(f'''<div class="s" id="{sid}"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg{' soft' if sid in SOFT else ''}" style="top:{top-115}px"></div>
<div class="top sh">senja <b>kemarin.</b></div>
<div class="ref sh" style="top:{top}px"><div class="rk">{k}</div><div class="rh"><b>{b}</b> <i>{i}</i></div><div class="rs">{sm}</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>7 Des · {t} WITA</div></div>''')
html.append('</body></html>'); (D / "story_senja_7des.html").write_text("\n".join(html)); print("ok")
