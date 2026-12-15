"""Story Instagram 7 frame (1080x1920) untuk carousel IDE-015 "Selayar susah dijangkau?".
Zona aman: teks mulai y=270, kartu berhenti 380 px dari bawah. Peta dari ../assets/maps (1080x1920, apa adanya).
Jalankan dari konten-system/:
  python3 output/2026-12-15-mitos-fakta-rute-story/build.py
  python3 scripts/render_hq.py output/2026-12-15-mitos-fakta-rute-story/story.html output/2026-12-15-mitos-fakta-rute-story/ig --ukuran 1080x1920
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
ROOT = KS.parent
sys.path.insert(0, str(KS / "scripts"))
import warna

ED = H / "edit"; ED.mkdir(exist_ok=True)
REG = {}
WA = "0821-8903-3044"
R1, R2, R3 = "#E8674A", "#2B8289", "#D8932D"


def foto(path, fx=.5, fy=.5):
    p = pathlib.Path(path)
    out = ED / f"{p.stem}-story.jpg"
    if not out.exists():
        warna.simpan(warna.jernihkan(warna.perkecil(warna.buka_srgb(p), (1080, 1920), (fx, fy)), 0.3), out, 90)
    REG[f"edit/{out.name}"] = (str(p.relative_to(KS)) if p.is_relative_to(KS) else "../" + str(p.relative_to(ROOT)), fx, fy)
    return f'<img class="bg" src="edit/{out.name}" alt="">'


def peta(nama):
    return f'<img class="peta" src="../../../assets/maps/{nama}.png" alt="">'


VEIL_ATAS = '<div class="veil" style="background:linear-gradient(180deg,rgba(20,12,6,.72) 0%,rgba(20,12,6,.5) 22%,rgba(20,12,6,0) 38%)"></div>'


WA_SVG = '<svg viewBox="0 0 32 32" fill="#FBF4EC"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'
WA_GELAP = WA_SVG.replace('fill="#FBF4EC"', 'fill="#2E9E5B"')


def wa_line():
    """Nomor WhatsApp wajib di setiap frame story (permintaan tetap pemilik, 2026-12-15)."""
    return f'<div class="wa">{WA_GELAP}<span>WhatsApp <b>{WA}</b></span></div>'


def row(t, w="", num=None, c=None):
    n = f'<div class="num" style="background:{c or "#A67C64"}">{num}</div>' if num else ''
    return f'<div class="row">{n}<div class="t">{t}</div>' + (f'<div class="w">{w}</div>' if w else '') + '</div>'


def frame_peta(i, nama, mitos, fakta, kartu, bawah=240, atas=130):
    m = f'<div class="mitos"><span class="pill m">Mitos</span><s>“{mitos}”</s></div>' if mitos else ''
    return (f'<div class="s" id="s{i:02d}" style="background:#0b3463"><img class="peta" src="../../../assets/maps/{nama}.png" style="top:{atas}px" alt="">'
            f'<div class="panel"><div class="txt">{m}<span class="pill f">Fakta</span><h1>{fakta}</h1></div></div>'
            f'<div class="card lo" style="bottom:{bawah}px">{kartu}{wa_line()}</div></div>')


def frame(i, latar, mitos, fakta, kartu, veil=VEIL_ATAS):
    m = f'<div class="mitos"><span class="pill m">Mitos</span><s>“{mitos}”</s></div>' if mitos else ''
    return (f'<div class="s" id="s{i:02d}">{latar}{veil}<div class="txt sh">{m}<span class="pill f">Fakta</span>'
            f'<h1>{fakta}</h1></div><div class="card">{kartu}{wa_line()}</div></div>')


S = []
# 01 HOOK + kuis (stiker Kuis ditambahkan di aplikasi, di area langit/laut tengah)
S.append(f'''<div class="s" id="s01">{foto(KS / "mentah/2026-12-senja-minggu-lalu/06des-1802-matahari-cakrawala.jpg", .5, .5)}
<div class="veil" style="background:linear-gradient(180deg,rgba(20,12,6,.65) 0%,rgba(20,12,6,.3) 26%,rgba(20,12,6,0) 40%)"></div>
<div class="txt sh"><div class="kick">Mitos vs Fakta · Rute ke SunaRi</div>
<h1>Selayar susah<br>dijangkau?</h1><h2>Tebak dulu, lalu geser.</h2></div>
<div class="card" style="padding:18px 34px">{wa_line().replace('class="wa"', 'class="wa solo"')}</div></div>''')

# 02 JAWABAN KUIS: pesawat
S.append(frame_peta(2, "04_rute1_pesawat", "", "Cuma <em>±45 menit</em> terbang.",
    row("Sultan Hasanuddin → <b>H. Aroeppala</b>", "±45 mnt", "1", R1) +
    '<div class="note">Jadwal mengikuti maskapai, cek dari H-7 ya.</div>', atas=95))

# 03 TIGA JALAN
S.append(frame_peta(3, "03_tiga_rute", "Cuma bisa lewat laut.", "Ada <em>3 jalan</em> dari Makassar.",
    '<div class="leg">'
    f'<div><div class="num" style="background:{R1}">1</div><div><b>Pesawat</b><small>paling cepat</small></div></div>'
    f'<div><div class="num" style="background:{R2}">2</div><div><b>Darat + feri</b><small>lewat pemandangan</small></div></div>'
    f'<div><div class="num" style="background:{R3}">3</div><div><b>Kapal</b><small>tanpa transit</small></div></div></div>'))

# 04 TIBA PAGI
S.append(frame(4, foto(ROOT / "assets/photos/senja/36-jalan-setapak-taman-golden.jpg", .5, .5),
    "Tiba pagi, harus menunggu check-in.", "<em>Titip barang</em>, lanjut land tour.",
    row("Pesawat tiba <b>pagi</b>", "", "1") + row("Bandara ke SunaRi", "±10–15 mnt", "2") +
    row("Titip barang, <b>jalan-jalan dulu</b>", "", "3") +
    '<div class="note">Kamar belum siap? Kopermu aman bersama kami.</div>',
    veil='<div class="veil" style="background:linear-gradient(180deg,rgba(20,12,6,.85) 0%,rgba(20,12,6,.72) 28%,rgba(20,12,6,0) 46%)"></div>'))

# 05 SLEEPER BUS
S.append(frame(5, foto(KS / "mentah/2026-12-transportasi/15des-0706-sleeper-bus.jpg", .2, .5),
    "Lewat darat harus nyetir sendiri.", "Ada <em>sleeper bus</em> sampai Selayar.",
    row("Makassar → <b>Selayar</b>, tiket sudah termasuk feri", "", "✓", R2) +
    '<div class="note">Tinggal rebahan, nikmati jalannya.</div>',
    veil='<div class="veil" style="background:linear-gradient(180deg,rgba(20,12,6,.88) 0%,rgba(20,12,6,.78) 30%,rgba(20,12,6,0) 47%)"></div>'))

# 06 KAPAL (jujur)
S.append(frame_peta(6, "06_rute3_kapal_laut", "Kapal ke Selayar ada tiap hari.", "Kapal langsung <em>tidak tiap hari</em>.",
    row("KM Dharma Kartika III → <b>Benteng</b>", "±10–11 jam", "1", R3) +
    row("Benteng → <b>SunaRi</b>", "±20–30 mnt", "2", R3), bawah=210, atas=110))

# 07 CTA (stiker Link WhatsApp ditambahkan di aplikasi, di atas kartu)
S.append(f'''<div class="s" id="s07">{foto(H.parent / "2026-12-14-mitos-fakta-rute/edit/seimbang-09des-1803-daun-kelapa-matahari.jpg", .5, .5)}
<div class="veil" style="background:linear-gradient(180deg,rgba(20,12,6,.6) 0%,rgba(20,12,6,.3) 26%,rgba(20,12,6,0) 40%)"></div>
<div class="txt sh"><h1>Kami atur<br>dari Makassar<br>sampai Selayar.</h1><h2>Senjanya menunggumu.</h2></div>
<div class="card"><div class="kecil">Atau kami jemput di</div>
<div style="font-size:34px;font-weight:700;margin-top:10px">Aroeppala · Benteng · Pamatata</div>
<div class="btn">{WA_SVG}WhatsApp {WA}</div></div></div>''')


def tandai(html):
    for src, (mentah, fx, fy) in REG.items():
        html = html.replace(f'class="bg" src="{src}"', f'class="bg" src="{src}" data-mentah="{mentah}" data-fx="{fx}" data-fy="{fy}"')
    return html


CSS = (H / "gaya.css").read_text()
(H / "story.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                              '</style></head><body>' + tandai("".join(S)) + '</body></html>')
print(len(S), "frame ->", H / "story.html")
