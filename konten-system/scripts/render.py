"""Render carousel / story dari konten.json ke PNG (gaya: template/gaya.css).

Tipe slide ("tipe"):
  foto     : foto, label, judul, teks, letak ("bawah" default | "atas"), polos (true: tanpa teks)
  daftar   : judul, poin[ ], foto (opsional, diredupkan), gelap (0-1, opsional: foto ramai)
  harga    : judul, baris[[item, harga], ...], total, catatan, foto (opsional)
  kutipan  : kutipan, nama, foto
  kuis     : judul, pilihan[ ], foto
  banding  : foto_atas, foto_bawah, tag_atas, tag_bawah, judul
  cta      : judul, teks, tombol, foto (opsional)
  jam      : foto, bulan, jam, keterangan, info[[label, nilai], ...], nomor (mis. "01 / 12"),
             letak ("bawah" default | "atas" bila matahari/subjek ada di bawah),
             gelap (0-1, default 0.6: kepekatan lapisan gelap di belakang teks)
  kolase   : sampul kolase: latar, nav[ ], label, judul, judul_miring, tag[ ], lokasi,
             utama{foto,posisi}, samping[{foto,label,posisi}] (3), panel{avatar,judul,teks,foto[ ]} (4)
             (foto kolase boleh mengulang foto slide lain: ini rangkuman seri)
  kalender : judul, bulan[[nama, jam, rentang], ...] (12 kartu), catatan, kaki_kanan, foto (opsional)

Contoh konten.json:
{
  "format": "feed",                 # feed 1080x1350 | story 1080x1920
  "logo": "brand/logo.png",         # opsional, tampil di slide terakhir
  "gradasi": 0.6,                   # opsional, 0-1: kurangi lapisan gelap di belakang teks
  "slides": [
    {"tipe": "foto", "foto": "output/x/pantai_feed.jpg", "label": "Hidden gem",
     "judul": "Jam berapa senja di Selayar?", "teks": "Tebak dulu sebelum geser"},
    {"tipe": "daftar", "judul": "5 hal sebelum ke Selayar", "poin": ["...", "..."]},
    {"tipe": "harga", "judul": "Biaya trip 3 hari", "baris": [["Transport", "Rp ..."]],  # BUKAN tarif kamar
     "total": "Rp ...", "catatan": "Harga per orang"},
    {"tipe": "cta", "judul": "Simpan untuk liburanmu", "teks": "Tag teman perjalananmu", "tombol": "WhatsApp 0821-8903-3044"}
  ]
}
Jalankan: python scripts/render.py output/<folder>/konten.json [--ig]

--ig : kualitas terbaik untuk Instagram, disimpan juga sebagai JPEG q95 (4:4:4, profil sRGB) di <folder>/ig/.
       - Slide berfoto latar: teks/gradasi dirender 2x di atas latar transparan lalu diperkecil (Lanczos);
         foto diperkecil SATU kali dari resolusi penuh ke 1080 px, ditajamkan di ukuran akhir
         ("tajam_akhir" di konten.json, 0-2; 0.8 = halus), lalu keduanya ditumpuk. Pakai foto
         edit_foto.py --maks agar detail asli kamera terbawa.
       - Slide lain (kolase, banding): gambar latar CSS lebih dulu diperkecil dengan Lanczos ke ukuran
         piksel layar persis, supaya tidak dikecilkan kasar oleh browser.
       Kunci opsional konten.json: "tajam_akhir": 0.8
"""
import html
import json
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from warna import buka_srgb, perkecil, pertajam, simpan

UKURAN = {"feed": (1080, 1350), "story": (1080, 1920)}
AKAR = Path(__file__).resolve().parent.parent


def uri(path):
    p = Path(path)
    if not p.is_absolute():
        p = AKAR / p
    if not p.exists():
        raise SystemExit(f"File tidak ditemukan: {p}")
    return p.resolve().as_uri()


def e(t):
    return html.escape(str(t or "")).replace("\n", "<br>")


def latar(s, kunci="foto", redup=False):
    if not s.get(kunci):
        return ""
    lapis = '<div class="redup"></div>' if redup else '<div class="gradasi"></div>'
    return f'<div class="latar" style="background-image:url(\'{uri(s[kunci])}\')"></div>{lapis}'


def ukuran_judul(t, besar=110):
    n = len(t or "")
    return besar if n <= 18 else int(besar * .84) if n <= 32 else int(besar * .7) if n <= 50 else int(besar * .58)


def bawah(fmt):
    return 400 if fmt == "story" else 200  # story: hindari kolom balas IG (±340 px bawah)


def t_foto(s, fmt):
    if s.get("polos"):  # foto tanpa teks & tanpa gradasi (mis. foto yang sudah "bicara" sendiri)
        return latar(s).replace('<div class="gradasi"></div>', '')
    lbl = f'<div class="label">{e(s["label"])}</div>' if s.get("label") else ""
    teks = f"<p>{e(s['teks'])}</p>" if s.get("teks") else ""
    if s.get("letak") == "atas":  # teks di atas bila subjek foto ada di bawah
        bg = latar(s).replace('<div class="gradasi"></div>', '<div class="gradasi" style="transform:scaleY(-1)"></div>')
        pos = "top:340px" if fmt == "story" else "top:140px"
    else:
        bg, pos = latar(s), f"bottom:{bawah(fmt)}px"
    return (bg + f'<div class="isi" style="{pos}">{lbl}'
            f'<h1 style="font-size:{ukuran_judul(s.get("judul"))}px">{e(s.get("judul"))}</h1>{teks}</div>')


def t_daftar(s, fmt):
    poin = "".join(f"<li><b>{i}</b><span>{e(p)}</span></li>" for i, p in enumerate(s.get("poin", []), 1))
    bg = latar(s, redup=True).replace('class="redup"', 'class="redup redup-atas"')
    if s.get("gelap") and s.get("foto"):  # foto ramai: lapisan atas lebih pekat, tetap memudar ke bawah
        g, w = float(s["gelap"]), "45,30,22"
        bg = bg.replace('class="redup redup-atas"', f'class="redup" style="background:linear-gradient(180deg, rgba({w},{g}) 0%, '
                        f'rgba({w},{g * .95:.2f}) 52%, rgba({w},{g * .55:.2f}) 68%, rgba({w},0) 88%)"')
    return (bg + f'<div class="isi" style="top:{300 if fmt == "story" else 170}px">'
            f'<h1 style="font-size:{ukuran_judul(s.get("judul"), 84)}px">{e(s.get("judul"))}</h1>'
            f'<ol class="poin">{poin}</ol></div>')


def t_harga(s, fmt):
    baris = "".join(f'<div class="baris"><span>{e(a)}</span><span>{e(b)}</span></div>' for a, b in s.get("baris", []))
    total = f'<div class="total"><span>Total</span><span>{e(s["total"])}</span></div>' if s.get("total") else ""
    cat = f'<div class="catatan">{e(s["catatan"])}</div>' if s.get("catatan") else ""
    top = 300 if fmt == "story" else 160
    return (latar(s, redup=True) + f'<div class="isi" style="top:{top}px"><div class="kartu">'
            f'<h1 style="font-size:{ukuran_judul(s.get("judul"), 72)}px">{e(s.get("judul"))}</h1>'
            f"{baris}{total}{cat}</div></div>")


def t_kutipan(s, fmt):
    return (latar(s, redup=True) + f'<div class="isi" style="bottom:{bawah(fmt) + 40}px">'
            f'<div class="tanda">“</div><blockquote>{e(s.get("kutipan"))}</blockquote>'
            f'<div class="nama">— {e(s.get("nama"))}</div></div>')


def t_kuis(s, fmt):
    pil = "".join(f"<div><b>{chr(65 + i)}</b>{e(p)}</div>" for i, p in enumerate(s.get("pilihan", [])))
    return (latar(s) + f'<div class="isi" style="bottom:{bawah(fmt)}px"><div class="label">Kuis</div>'
            f'<h1 style="font-size:{ukuran_judul(s.get("judul"), 88)}px">{e(s.get("judul"))}</h1>'
            f'<div class="pilihan">{pil}</div></div>')


def t_banding(s, fmt):
    return (f'<div class="separuh atas" style="background-image:url(\'{uri(s["foto_atas"])}\')"></div>'
            f'<div class="separuh bawah" style="background-image:url(\'{uri(s["foto_bawah"])}\')"></div>'
            f'<div class="tag" style="top:{270 if fmt == "story" else 60}px">{e(s.get("tag_atas"))}</div>'
            f'<div class="tag" style="bottom:{360 if fmt == "story" else 60}px">{e(s.get("tag_bawah"))}</div>'
            '<div class="garis"></div>'
            + (f'<div class="judul-tengah">{e(s["judul"])}</div>' if s.get("judul") else ""))


def t_cta(s, fmt, logo):
    lg = f'<img class="logo-besar" src="{uri(logo)}">' if logo else ""
    tombol = f'<div class="tombol">{e(s["tombol"])}</div>' if s.get("tombol") else ""
    teks = f"<p>{e(s['teks'])}</p>" if s.get("teks") else ""
    return (latar(s, redup=True).replace('class="redup"', 'class="redup redup-tengah"') + f'<div class="cta">{lg}'
            f'<h1 style="font-size:{ukuran_judul(s.get("judul"), 96)}px">{e(s.get("judul"))}</h1>{teks}{tombol}</div>')


def t_jam(s, fmt):
    info = "".join(f'<div><span>{e(a)}</span><b>{e(b)}</b></div>' for a, b in s.get("info", []))
    atas = s.get("letak") == "atas"
    if fmt == "story":
        posisi = "top:340px" if atas else "bottom:440px"
    else:
        posisi = "top:150px" if atas else f"bottom:{bawah(fmt) - 40}px"
    g = float(s.get("gelap", 0.6))  # kepekatan lapisan gelap di area teks (0-1), per slide
    w = "28,18,12"  # cokelat sangat gelap: menjaga warna senja tetap hidup
    if atas:
        lapis = (f"linear-gradient(180deg, rgba({w},{g}) 0%, rgba({w},{g * .75:.2f}) 30%, rgba({w},0) 58%),"
                 f"linear-gradient(0deg, rgba({w},.35) 0%, rgba({w},0) 14%)")
    else:
        lapis = (f"linear-gradient(0deg, rgba({w},{g}) 0%, rgba({w},{g * .75:.2f}) 32%, rgba({w},0) 60%),"
                 f"linear-gradient(180deg, rgba({w},.35) 0%, rgba({w},0) 14%)")
    bg = (f'<div class="latar" style="background-image:url(\'{uri(s["foto"])}\')"></div>'
          f'<div class="lapis" style="background:{lapis}"></div>')
    return (bg + '<div class="kicker">Kalender Senja · Selayar</div>'
            f'<div class="isi jam-isi" style="{posisi}">'
            f'<div class="bulan">{e(s.get("bulan"))}</div>'
            f'<div class="angka">{e(s.get("jam"))}</div>'
            f'<div class="ket">{e(s.get("keterangan"))}</div>'
            f'<div class="info">{info}</div></div>'
            f'<div class="kaki"><span>SunaRi · Selayar</span><span>{e(s.get("nomor"))}</span></div>')


def t_kalender(s, fmt):
    kartu = "".join(f'<div class="kk"><span>{e(n)}</span><b>{e(j)}</b><i>{e(r)}</i></div>'
                    for n, j, r in s.get("bulan", []))
    cat = f'<div class="kal-cat">{e(s["catatan"])}</div>' if s.get("catatan") else ""
    return (latar(s, redup=True) + '<div class="kicker">Kalender Senja · Selayar</div>'
            f'<div class="isi" style="top:{340 if fmt == "story" else 150}px"><h1 style="font-size:{ukuran_judul(s.get("judul"), 84)}px">'
            f'{e(s.get("judul"))}</h1><div class="kal">{kartu}</div>{cat}</div>'
            f'<div class="kaki"><span>SunaRi · Selayar</span><span>{e(s.get("kaki_kanan", "Simpan ✦"))}</span></div>')



def t_kolase(s, fmt):
    """Sampul kolase: kartu foto utama + kolom kartu kecil + panel kaca (gaya 'typography feed')."""
    bg = lambda f, pos="center": f"background-image:url('{uri(f)}');background-position:{pos}"
    nav = "".join(f'<span class="{"aktif" if i == 1 else ""}">{e(n)}</span>' for i, n in enumerate(s.get("nav", [])))
    u = s["utama"]
    tag = "".join(f"<span>{e(x)}</span>" for x in s.get("tag", []))
    samping = "".join(f'<div class="kol-kartu" style="{bg(k["foto"], k.get("posisi", "center"))}"><b>{e(k["label"])}</b></div>'
                      for k in s.get("samping", []))
    p = s.get("panel", {})
    thumb = "".join(f'<i style="{bg(f)}"></i>' for f in p.get("foto", []))
    avatar = f'<img src="{uri(p["avatar"])}">' if p.get("avatar") else ""
    pin = ('<svg viewBox="0 0 24 24" width="30" height="30"><path fill="#FF8A5C" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 '
           '7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>')
    return (f'<div class="kol-latar" style="{bg(s["latar"])}"></div><div class="kol-kabut"></div>'
            f'<div class="kol-nav">{nav}</div>'
            f'<div class="kol-utama" style="{bg(u["foto"], u.get("posisi", "center"))}"><div class="kol-utama-isi">'
            f'<div class="kol-kicker">{e(s.get("label"))}</div>'
            f'<h1>{e(s.get("judul"))}<br><em>{e(s.get("judul_miring"))}</em></h1>'
            f'<div class="kol-tag">{tag}</div></div></div>'
            f'<div class="kol-lokasi">{pin}{e(s.get("lokasi"))}</div>'
            f'<div class="kol-samping">{samping}</div>'
            f'<div class="kol-panel"><div class="kol-panel-kepala">{avatar}<div><b>{e(p.get("judul"))}</b>'
            f'<p>{e(p.get("teks"))}</p></div><span class="kol-titik">⋮</span></div>'
            f'<div class="kol-thumb">{thumb}</div></div>')

TIPE = {"jam": t_jam, "kalender": t_kalender, "foto": t_foto, "daftar": t_daftar, "harga": t_harga, "kutipan": t_kutipan,
        "kuis": t_kuis, "banding": t_banding, "kolase": t_kolase}


GRADASI = 1.0  # kepekatan gradasi slide foto (peredup daftar/cta tetap); diatur "gradasi" di konten.json (0-1)


def halaman(s, i, total, fmt, logo, komposit=False):
    w, h = UKURAN[fmt]
    tipe = s.get("tipe", "foto")
    if tipe == "cta":
        tubuh = t_cta(s, fmt, logo)
    elif tipe in TIPE:
        tubuh = TIPE[tipe](s, fmt)
    else:
        raise SystemExit(f"Tipe slide tidak dikenal: {tipe}. Pilihan: {', '.join([*TIPE, 'cta'])}")
    if fmt == "feed" and total > 1 and tipe not in ("banding", "jam", "kalender"):
        tubuh += f'<div class="nomor">{i}/{total}</div>'
        if i == 1:
            tubuh += '<div class="geser">Geser →</div>'
    if logo and i == total and tipe != "cta":
        tubuh += f'<img class="logo" src="{uri(logo)}">'
    css = (AKAR / "template" / "gaya.css").resolve().as_uri()
    return (f'<!DOCTYPE html><html lang="id"><head><meta charset="utf-8">'
            f'<link rel="stylesheet" href="{css}"><style>:root{{--w:{w}px;--h:{h}px;--gradasi:{GRADASI}}}'
            + ('html,body{background:transparent!important}.latar{visibility:hidden!important}' if komposit else '')
            + '</style></head>'
            f'<body class="{fmt}">{tubuh}</body></html>')


def jalur_foto(path):
    p = Path(path)
    return p if p.is_absolute() else AKAR / p


PRASKALA_JS = """() => [...document.querySelectorAll('*')].flatMap((el, i) => {
  const cs = getComputedStyle(el);
  const m = cs.backgroundImage.match(/^url\\("?(file:[^"]*)"?\\)$/);
  if (!m || cs.backgroundSize !== 'cover') return [];
  const r = el.getBoundingClientRect();
  el.dataset.ps = i;
  return [{i, url: m[1], w: r.width, h: r.height}];
})"""
GANTI_JS = """async (items) => {
  for (const it of items) {
    const el = document.querySelector(`[data-ps="${it.i}"]`);
    el.style.backgroundImage = `url("${it.url}")`;
    el.style.backgroundSize = `${it.w}px ${it.h}px`;
  }
  await Promise.all(items.map(it => { const im = new Image(); im.src = it.url; return im.decode().catch(() => {}); }));
  await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
}"""


def praskala(page, folder, skala, tajam):
    """Perkecil gambar latar CSS (background-size: cover) dengan Lanczos ke ukuran piksel layar persis."""
    import math
    from urllib.parse import unquote, urlparse
    from PIL import Image
    ganti, cache = [], {}
    for it in page.evaluate(PRASKALA_JS):
        src = Path(unquote(urlparse(it["url"]).path))
        if src not in cache:
            cache[src] = buka_srgb(src)
        img = cache[src]
        k = max(it["w"] * skala / img.width, it["h"] * skala / img.height)
        if k >= 1:  # gambar lebih kecil dari tampilan: biarkan browser
            continue
        tw, th = math.ceil(img.width * k), math.ceil(img.height * k)
        tujuan = folder / f"{src.stem}_{tw}x{th}.png"
        if not tujuan.exists():
            pertajam(img.resize((tw, th), Image.LANCZOS), tajam).save(tujuan)
        ganti.append({"i": it["i"], "url": tujuan.resolve().as_uri(), "w": tw / skala, "h": th / skala})
    if ganti:
        page.evaluate(GANTI_JS, ganti)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    ig = "--ig" in sys.argv[1:]
    if len(args) != 1:
        raise SystemExit(__doc__)
    jalur = Path(args[0])
    data = json.loads(jalur.read_text(encoding="utf-8"))
    fmt = data.get("format", "feed")
    global GRADASI
    GRADASI = float(data.get("gradasi", 1.0))
    tajam = float(data.get("tajam_akhir", 0))  # penajaman foto di ukuran unggah (mode --ig)
    w, h = UKURAN[fmt]
    slides, keluar = data["slides"], jalur.parent

    with sync_playwright() as pw:
        # CHROMIUM_PATH opsional: pakai Chromium yang sudah terpasang bila versi Playwright berbeda
        # warna layar dipatok sRGB: hasil sama di mesin mana pun
        browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None,
                                     args=["--force-color-profile=srgb"])
        page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=2 if ig else 1)
        sementara = keluar / "_praskala"
        for i, s in enumerate(slides, 1):
            # foto latar penuh -> ditumpuk di Python (mode --ig); kolase/banding tetap dirender browser
            foto = s.get("foto") if ig and s.get("tipe", "foto") not in ("banding", "kolase") else None
            tmp = keluar / f"_slide{i}.html"
            tmp.write_text(halaman(s, i, len(slides), fmt, data.get("logo"), komposit=bool(foto)), encoding="utf-8")
            page.goto(tmp.resolve().as_uri())
            page.wait_for_load_state("networkidle")
            page.evaluate("document.fonts.ready")  # pastikan font brand sudah termuat
            tujuan = keluar / f"{fmt}_{i:02d}.png"
            if ig:
                import io
                from PIL import Image
                if foto:
                    lapis = Image.open(io.BytesIO(page.screenshot(omit_background=True))).convert("RGBA")
                    lapis = lapis.resize((w, h), Image.LANCZOS)  # RGBA diperkecil dengan alfa premultiplied
                    dasar = pertajam(perkecil(buka_srgb(jalur_foto(foto)), (w, h)), tajam).convert("RGBA")
                    img = Image.alpha_composite(dasar, lapis).convert("RGB")
                else:
                    sementara.mkdir(exist_ok=True)
                    praskala(page, sementara, 2, tajam)
                    img = Image.open(io.BytesIO(page.screenshot())).convert("RGB").resize((w, h), Image.LANCZOS)
                simpan(img, tujuan)
                (keluar / "ig").mkdir(exist_ok=True)
                simpan(img, keluar / "ig" / f"{i:02d}.jpg")
            else:
                page.screenshot(path=str(tujuan))
            tmp.unlink()
            print("✓", tujuan)
        browser.close()
        if sementara.exists():
            import shutil
            shutil.rmtree(sementara)


if __name__ == "__main__":
    main()
