"""Carousel cerita "Sebelas Menit di Pantai Sunari" (busana adat, 8 slide 1080x1350), soft selling.
Foto: assets/photos/graded/baju-adat__* (tamu sudah mengizinkan dipakai di Instagram). Layanan sesi foto adat BELUM
dikonfirmasi, jadi tidak ditawarkan; ajakan hanya ke Pantai Sunari & reservasi.
Run: python3 social/build_busana_adat.py && node social/render_ig.js social/busana-adat.html social/busana-adat"""
import pathlib
from ig_kit import page, img, cta, LOGO_D
H = pathlib.Path(__file__).parent
G = "graded/baju-adat__"
N = 8
FOOT = "Cerita tamu · SunaRi"
TOP_SH = "background:linear-gradient(180deg,rgba(40,24,14,.68) 0%,rgba(40,24,14,.35) 22%,rgba(40,24,14,0) 38%)"
BOT_SH = "background:linear-gradient(0deg,rgba(40,24,14,.82) 0%,rgba(40,24,14,.55) 22%,rgba(40,24,14,0) 46%)"

def foot_row(n, light=True, right="Geser →"):
    c = "#FBF4EC" if light else "#7A5039"; line = "rgba(251,244,236,.45)" if light else "rgba(166,124,100,.45)"
    sh = "text-shadow:0 1px 8px rgba(40,24,14,.6);" if light else ""
    return f'''<div style="position:absolute;left:72px;right:72px;bottom:44px;display:flex;justify-content:space-between;padding-top:16px;border-top:1px solid {line};font-weight:600;font-size:20px;letter-spacing:.2em;text-transform:uppercase;color:{c};{sh}z-index:3">
    <span><span class="dot"></span>{FOOT} · {n:02d}/{N:02d}</span><span>{right}</span></div>'''

def top_text(id, n, src, pos, kicker, title, logo=False, k_top=110, size=74, foot=""):
    """Foto penuh, teks di atas (area atap/langit), objek di tengah-bawah tetap bersih."""
    lg = f'<img class="lg" src="../assets/logo-sunari-color-dark.png" alt="">' if logo else ""
    ft = f'''<div style="position:absolute;left:72px;right:72px;bottom:112px;font-size:29px;font-weight:500;line-height:1.4;color:#FBF4EC;text-shadow:0 1px 10px rgba(40,24,14,.7);z-index:3">{foot}</div>''' if foot else ""
    return f'''<div class="t" id="{id}">{img(src, pos, "bg")}<div class="sh" style="{TOP_SH}"></div>
  <div class="sh" style="background:linear-gradient(0deg,rgba(40,24,14,.6) 0%,rgba(40,24,14,0) 22%)"></div>{lg}
  <div class="fk" style="top:{k_top}px">{kicker}</div><div class="fh" style="top:{k_top + 40}px;font-size:{size}px">{title}</div>{ft}{foot_row(n)}</div>'''

def bottom_text(id, n, src, pos, kicker, title, size=66):
    """Foto penuh, teks di bawah (area sarung/lantai), wajah & mahkota di atas tetap bersih."""
    return f'''<div class="t" id="{id}">{img(src, pos, "bg")}<div class="sh" style="{BOT_SH}"></div>
  <div style="position:absolute;left:72px;right:72px;bottom:118px;z-index:3;text-shadow:0 2px 14px rgba(40,24,14,.6)">
    <div style="font-weight:600;font-size:24px;letter-spacing:.3em;text-transform:uppercase;color:#FDB15D">{kicker}</div>
    <div style="font-family:'Playfair Display',serif;font-size:{size}px;line-height:1.08;color:#FBF4EC;margin-top:12px">{title}</div></div>
  {foot_row(n)}</div>'''

def two_up(id, n, a, b, kicker, title, body):
    """Dua foto potret 9:16 utuh berdampingan, teks di bawah."""
    ph = lambda src, x: f'''<div style="position:absolute;left:{x}px;top:72px;width:444px;height:790px;overflow:hidden;outline:1.5px solid rgba(166,124,100,.6);outline-offset:10px">{img(src, "50% 50%")}</div>'''
    return f'''<div class="t" id="{id}">{ph(a, 84)}{ph(b, 552)}
  <div class="kick" style="top:904px">{kicker}</div><div class="ttl" style="top:944px;font-size:56px">{title}</div>
  <div class="body" style="top:1088px;font-size:28px;line-height:1.42">{body}</div>{foot_row(n, light=False)}</div>'''

S = [
 top_text("adat-01", 1, f"{G}08-mahkota-emas-di-bawah-atap-a-frame-1732.jpg", "50% 38%", "Cerita tamu · Pantai Sunari",
          'Ada sore yang tidak cukup<br><i>hanya dipandang.</i>', logo=True, k_top=214, size=70, foot="Kisah dua tamu kami, dalam sebelas menit."),
 two_up("adat-02", 2, f"{G}01-bergandengan-di-tebing-karang-1722.jpg", f"{G}02-salam-di-depan-tebing-karang-1723.jpg",
        "17.22 · Tebing karang Pantai Sunari", 'Sore itu, mereka memilih<br><i>ikut merasakannya.</i>',
        "Baju bodo kuning, mahkota emas, songkok, dan lipa' sabbe: busana adat Sulawesi Selatan."),
 two_up("adat-03", 3, f"{G}03-duduk-di-batu-karang-pandan-1724.jpg", f"{G}04-berlutut-menggenggam-tangan-1725.jpg",
        "17.24 · Batu karang &amp; pandan", 'Ia berlutut, lalu<br><i>menggenggam tangannya.</i>',
        "Tidak ada yang terburu-buru. Cahaya sore membuat semuanya tampak keemasan."),
 top_text("adat-04", 4, f"{G}05-berdiri-di-pantai-pasir-putih-1726.jpg", "50% 91%", "17.26 · Pantai Sunari",
          'Laut tenang,<br><i>langkah pelan.</i>', k_top=96, size=66),
 bottom_text("adat-05", 5, f"{G}06-duduk-di-tangga-bungalow-1730-feed.jpg", "50% 50%", "17.30 · Tangga bungalow",
             'Kembali ke bungalow,<br><i>tawa datang lebih dulu.</i>'),
 bottom_text("adat-06", 6, f"{G}07-kecup-kening-depan-pintu-1731.jpg", "50% 57%", "17.31 · Depan pintu kayu",
             'Ada janji yang tidak perlu<br><i>diucapkan keras-keras.</i>'),
 two_up("adat-07", 7, f"{G}09-saling-menatap-di-teras-1733.jpg", f"{G}10-senyum-di-teras-a-frame-1733.jpg",
        "17.33 · Teras A-frame", 'Sebelas menit. <i>Cukup untuk<br>kenangan yang panjang.</i>',
        "Semua foto ini diambil antara 17.22 dan 17.33, di Pantai Sunari dan teras bungalow kami."),
 cta("adat-08", "graded/senja__85-dua-kursi-santai-bawah-ketapang-1750-feed.jpg", "50% 50%", "Pantai Sunari · Selayar",
     'Sore seperti ini<br><i>masih menunggumu.</i>',
     ["<b>Simpan</b> untuk liburanmu berikutnya", "<b>Tag</b> orang yang ingin kamu ajak menikmati sore"]),
]
(H / "busana-adat.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
