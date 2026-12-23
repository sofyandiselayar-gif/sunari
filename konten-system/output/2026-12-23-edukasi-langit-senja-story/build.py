"""Story IDE-049 "Mendung bukan berarti senja batal", 6 frame 1080x1920, foto layar penuh TANPA bingkai (permintaan pemilik).
Dari konten-system/: python3 output/2026-12-23-edukasi-langit-senja-story/build.py, lalu
python3 scripts/render_hq.py <folder>/story.html <folder>/ig --ukuran 1080x1920
"""
import importlib.util, pathlib
H = pathlib.Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("feed", H.parent / "2026-12-23-edukasi-langit-senja" / "build.py")
b = importlib.util.module_from_spec(sp); sp.loader.exec_module(b)
M, K, F = b.M, b.K, b.F

CSS = b.CSS[:b.CSS.index(".s{position")] + """
.s{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Montserrat;color:#FFFDF8;background:transparent}
.penuh{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.veil{position:absolute;inset:0}
.bawah{background:linear-gradient(transparent 52%,rgba(28,16,10,.62) 72%,rgba(28,16,10,.86) 100%)}
.atas{background:linear-gradient(rgba(28,16,10,.5) 0%,rgba(28,16,10,.46) 32%,transparent 52%,transparent 74%,rgba(28,16,10,.6) 100%)}
.teks{position:absolute;left:72px;right:72px;text-shadow:0 2px 14px rgba(20,10,5,.75),0 1px 3px rgba(20,10,5,.6)}
.kicker{font-weight:600;font-size:26px;letter-spacing:.24em;text-transform:uppercase;color:#FFD9A8}
.judul{font-family:Playfair;font-size:88px;line-height:1.08;margin-top:18px}
.judul i{color:#FFC98A}
.isi{font-size:36px;line-height:1.45;font-weight:500;margin-top:20px}
.kaki{position:absolute;left:72px;right:72px;top:1560px;display:flex;justify-content:space-between;align-items:center}
.ketuk{font-weight:600;font-size:26px;letter-spacing:.2em;text-shadow:0 1px 8px rgba(20,10,5,.8)}
.wa{display:inline-flex;align-items:center;gap:14px;background:#FF8A5C;color:#fff;font-weight:600;font-size:34px;padding:18px 34px;border-radius:999px}
.wa svg{width:36px;height:36px}
.pita{position:absolute;left:0;right:0;overflow:hidden}
.pita img{width:100%;height:100%;object-fit:cover;display:block}
.pita:after{content:"";position:absolute;inset:0;background:linear-gradient(transparent 45%,rgba(28,16,10,.72))}
.pita p{position:absolute;z-index:1;left:72px;right:72px;bottom:22px;display:flex;justify-content:space-between;align-items:baseline;
  font-weight:600;font-size:31px;text-shadow:0 1px 6px rgba(20,10,5,.9)}
.pita p b{font-family:Playfair;font-weight:400;font-size:52px}
"""


def frame(latar, kicker, judul, isi, y, veil="bawah", akhir=False):
    kanan = "" if akhir else '<span class="ketuk">KETUK &rarr;</span>'
    v = f'<div class="veil {veil}"></div>' if veil else ""
    return (f'<div class="s">{latar}{v}<div class="teks" style="top:{y}px"><div class="kicker">{kicker}</div>'
            f'<div class="judul">{judul}</div><div class="isi">{isi}</div></div>'
            f'<div class="kaki">{b.wa_pil()}{kanan}</div></div>')


def penuh(rel, fx=.5, fy=.5):
    """Foto latar diambil render_hq.py langsung dari file asli resolusi penuh (satu kali perkecil + tajam di ukuran akhir)."""
    return f'<img class="bg penuh" src="../../{rel}" data-mentah="{rel}" data-fx="{fx}" data-fy="{fy}" alt="">'


def pita():
    """Empat foto disusun tanpa kompresi (PNG) di ukuran akhir, lalu ditajamkan sekali oleh render_hq.py."""
    from PIL import Image
    susun, h, y = Image.new("RGB", (1080, 1920), "#2A1A12"), "", 0
    for (nama, ket, f, fx, fy, *_), t in zip(b.BABAK, (430, 330, 330, 330)):
        susun.paste(b.warna.perkecil(b.warna.buka_srgb(b.KS / f), (1080, t), (fx, fy)), (0, y))
        h += f'<div class="pita" style="top:{y}px;height:{t}px"><p><b>{nama}</b><span>{ket}</span></p></div>'
        y += t
    (H / "edit").mkdir(exist_ok=True)
    susun.save(H / "edit" / "pita.png")
    rel = (H / "edit" / "pita.png").relative_to(b.KS)
    return f'<img class="bg penuh" src="edit/pita.png" data-mentah="{rel}" alt="">' + h


diagram = '<div class="veil">' + b.diagram(H, 900, 1600, .5, True).replace("<svg ", '<svg width="1080" height="1920" ', 1) + "</div>"
S = [
    frame(penuh(K + "tanpajam-kayak-siluet-senja.jpg", .72), "Belajar membaca langit", "Mendung bukan<br>berarti <i>senja batal.</i>",
          "Ketuk, ini cara membaca langitnya.", 290, "atas"),
    frame(penuh(M + "05des-1805-dua-tamu-perahu.jpg"), "Tebak dulu", "Awan mana yang bikin <i>senja berwarna?</i>",
          "Jawab di kuis, lalu ketuk.", 1210),
    frame(penuh(M + "06des-1802-kayak-emas.jpg"), "Jawabannya", "Awan tipis<br><i>jadi layarnya.</i>",
          "Awan tinggi menangkap jingga,<br>lalu memantulkannya.", 290, "atas"),
    frame(diagram, "Kenapa begitu?", "Kenapa senja <i>jingga?</i>",
          "Cahaya menembus udara lebih jauh. Birunya tersebar, jingganya sampai ke matamu.", 1250, ""),
    frame(pita(), "Empat babak cahaya", "", "", 1440, ""),
    frame(penuh(M + "11des-1807-daun-laut.jpg"), "Sampai jumpa di tepi pantai", "Langit tak bisa dipesan, <i>tapi bisa ditunggu.</i>",
          "Simpan untuk liburanmu.<br>Tag orang yang mau kamu ajak.", 1130, akhir=True),
]
S[4] = S[4].replace('<div class="judul"></div><div class="isi"></div>', '<div class="isi" style="margin-top:12px">Datang 30 menit sebelum matahari terbenam.</div>')
(H / "story.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS + "</style></head><body>" + "".join(S) + "</body></html>")
print(len(S), "frame story")
