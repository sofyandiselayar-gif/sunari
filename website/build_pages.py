"""Membuat halaman Kamar SunaRi dari rooms_data.py.
Jalankan dari folder website/:  python3 build_pages.py
Hasil: kamar.html (ringkasan + perbandingan) dan kamar-<tipe>.html (detail)."""
import html, json, urllib.parse
from rooms_data import ROOMS

DOMAIN = "https://sunaribeachresortselayar.com/"
WA = "6282189033044"
e = lambda s: html.escape(s, quote=True)


def t(pair, tag="span", cls="", attrs=""):
    """Elemen dua bahasa: teks ID di HTML, teks EN di data-en (ditukar oleh main.js)."""
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{attrs} data-en="{e(pair[1])}">{pair[0]}</{tag}>'


def wa_link(room, cls="btn", label=("Tanyakan ketersediaan", "Check availability")):
    msg = f"Halo SunaRi Beach Resort, saya ingin menanyakan ketersediaan dan tarif {room}."
    href = f"https://wa.me/{WA}?text={urllib.parse.quote(msg)}"
    return (f'<a class="{cls}" href="{href}" target="_blank" rel="noopener" data-wa-room="{e(room)}">'
            f'{t(label)}</a>')


# Bagian <head> yang sama di semua halaman (font lokal, ikon, manifest)
HEAD_COMMON = """<meta name="theme-color" content="#FBF4EC">
<link rel="icon" href="favicon.ico" sizes="32x32">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="fonts/montserrat-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/playfair-display-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
"""
OG_JOBS = []  # (nama file og, gambar sumber): dibuat oleh make_og()


def og_tags(title, desc, url, stem, alt):
    return f"""<meta property="og:site_name" content="SunaRi Beach Resort Selayar">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{DOMAIN}og/{stem}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(alt)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="id_ID">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
"""


def head(title, desc, canon, image):
    stem = canon.rsplit(".", 1)[0]
    OG_JOBS.append((stem, image))
    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{DOMAIN}{canon}">
{og_tags(title, desc, DOMAIN + canon, stem, title.split(" | ")[0])}{HEAD_COMMON}"""


def make_og():
    """Gambar pratinjau tautan 1200×630 (WhatsApp, Facebook, X) dengan logo."""
    from PIL import Image, ImageDraw
    import os
    os.makedirs("og", exist_ok=True)
    # aturan brand: di atas foto, logo berwarna diletakkan di kotak Shell Cream bersudut membulat
    logo = Image.open("img/logo-sunari-color.png").convert("RGBA")
    logo = logo.resize((round(logo.width * 116 / logo.height), 116), Image.LANCZOS)
    pad = 20
    box = Image.new("RGBA", (logo.width + 2 * pad, logo.height + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(box).rounded_rectangle((0, 0, box.width - 1, box.height - 1), 16, fill=(251, 244, 236, 236))
    box.alpha_composite(logo, (pad, pad))
    for stem, src in OG_JOBS:
        im = Image.open(src).convert("RGB")
        r = max(1200 / im.width, 630 / im.height)
        im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        x, y = (im.width - 1200) // 2, (im.height - 630) // 2
        im = im.crop((x, y, x + 1200, y + 630))
        im.paste(box, (44, 630 - box.height - 40), box)
        im.save(f"og/{stem}.jpg", "JPEG", quality=74, optimize=True, progressive=True)


def nav(active=""):
    items = [("kamar", "kamar.html", "nav_rooms", "Kamar"), ("senja", "pengalaman.html#senja", "nav_sunset", "Senja"),
             ("pengalaman", "pengalaman.html", "nav_exp", "Pengalaman"), ("bajoy", "bajoy.html", "nav_dine", "Bajoy Resto"),
             ("galeri", "index.html#galeri", "nav_gallery", "Galeri"), ("lokasi", "lokasi.html", "nav_location", "Lokasi")]
    links = "\n".join(f'    <a href="{h}"{" class=\"active\"" if k == active else ""} data-i18n="{i}">{lbl}</a>' for k, h, i, lbl in items)
    return f"""<header class="nav" id="nav">
  <a class="brand" href="index.html" aria-label="SunaRi Beach Resort Selayar">
    <img class="logo-dark" src="img/logo-sunari-color-dark.png" alt="SunaRi Beach Resort Selayar">
    <img class="logo-light" src="img/logo-sunari-color.png" alt="">
  </a>
  <nav class="links" id="links">
{links}
  </nav>
  <div class="nav-right">
    <div class="lang" role="group" aria-label="Language">
      <button data-lang="id" class="on">ID</button><span>/</span><button data-lang="en">EN</button>
    </div>
    <a class="btn btn-sm" href="index.html#reservasi" data-i18n="nav_book">Reservasi</a>
    <button class="burger" id="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span></button>
  </div>
</header>
"""

WA_ICON = '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.05-1.3A10 10 0 1 0 12 2zm5.2 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 1.9c.1.2.1.4 0 .5l-.4.6c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.1 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.8-1c.2-.3.4-.2.6-.1l1.8.9c.3.1.5.2.5.3.1.1.1.6-.1 1.2z"/></svg>'

FINAL = f"""<section class="final">
  <div class="wrap reveal">
    <h2 data-i18n-html="fin_title">Senja menunggu <em>Anda.</em></h2>
    <p data-i18n="fin_p">Ceritakan rencana Anda, kami bantu mengaturnya.</p>
    <a class="btn btn-lg" href="index.html#reservasi" data-en="Plan your stay">Rencanakan menginap</a>
  </div>
</section>
"""

FOOT = f"""<footer class="foot">
  <div class="wrap foot-in">
    <img src="img/logo-sunari-color-dark.png" alt="SunaRi Beach Resort Selayar" class="foot-logo">
    <p class="tag-line">Where every day ends beautifully.</p>
    <nav class="foot-nav" aria-label="Footer"><a href="kamar.html" data-i18n="nav_rooms">Kamar</a><a href="pengalaman.html" data-i18n="nav_exp">Pengalaman</a><a href="bajoy.html">Bajoy Resto</a><a href="lokasi.html" data-en="Getting here">Menuju SunaRi</a><a href="lokasi.html#faq">FAQ</a><a href="tentang.html" data-en="About">Tentang</a><a href="kebijakan.html" data-en="Policies">Kebijakan</a></nav>
    <p><a href="https://wa.me/{WA}" target="_blank" rel="noopener">+62 821-8903-3044</a> · <a href="https://www.instagram.com/sunaribeachresortselayar" target="_blank" rel="noopener">Instagram</a></p>
    <p class="copy">© <span id="yr"></span> SunaRi Beach Resort Selayar</p>
  </div>
</footer>
<a class="wa-float" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_ICON}</a>
"""

LIGHTBOX = """<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Galeri" hidden>
  <button class="lb-close" aria-label="Tutup">×</button>
  <button class="lb-prev" aria-label="Sebelumnya">‹</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <button class="lb-next" aria-label="Berikutnya">›</button>
</div>
"""


def hero(img, crumbs, eyebrow, title, sub, pos="50% 50%"):
    return f"""<section class="page-hero">
  <picture>
    <source media="(max-width:700px)" srcset="{img}-m.webp">
    <img class="hero-img" src="{img}.webp" alt="" style="object-position:{pos}" fetchpriority="high">
  </picture>
  <div class="hero-shade"></div>
  <div class="hero-copy">
    <nav class="crumbs" aria-label="Breadcrumb">{crumbs}</nav>
    {eyebrow}
    <h1>{title}</h1>
    {sub}
  </div>
</section>
"""


def spec_rows(r):
    rows = [
        (("Kapasitas", "Capacity"), r["cap"]),
        (("Tempat tidur", "Bed"), r["bed"]),
        (("Pemandangan", "View"), r["view"]),
        (("Kamar mandi", "Bathroom"), r["bath"]),
        (("Sarapan", "Breakfast"), ("Termasuk", "Included")),
        (("Check-in / out", "Check-in / out"), ("14.00 / 12.00 WITA", "2 pm / 12 pm WITA")),
    ]
    return "\n".join(f"<div>{t(k, 'dt')}{t(v, 'dd')}</div>" for k, v in rows)


CHECK = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5"/></svg>'


def detail(r):
    name, slug = r["name"], r["slug"]
    img = f"img/kamar/{slug}-hero"
    crumbs = (f'<a href="index.html" data-en="Home">Beranda</a><span>/</span>'
              f'<a href="kamar.html" data-en="Rooms">Kamar</a><span>/</span><span>{name}</span>')
    eyebrow = t(r["tag"], "p", "eyebrow") if r.get("tag") else '<p class="eyebrow" data-en="Rooms &amp; Bungalows">Kamar &amp; Bungalow</p>'
    chips = (f'<p class="chips">{t(r["cap"])}<i></i>{t(r["bed"])}<i></i>{t(r["view"])}</p>')
    out = head(f"{name} | SunaRi Beach Resort Selayar", r["intro"][0][:155],
               f"kamar-{slug}.html", f"img/kamar/{slug}-hero.webp")
    # data terstruktur
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "HotelRoom", "name": name, "description": r["intro"][1],
         "image": f"{DOMAIN}img/kamar/{slug}-hero.webp",
         "bed": r["bed"][1],
         "occupancy": {"@type": "QuantitativeValue", "maxValue": 8 if slug == "family-superior" else 3},
         "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": a[1], "value": True}
                            for _, items in r["groups"] for a in items],
         "containedInPlace": {"@type": "Resort", "name": "SunaRi Beach Resort Selayar", "url": DOMAIN}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "SunaRi", "item": DOMAIN},
            {"@type": "ListItem", "position": 2, "name": "Kamar", "item": DOMAIN + "kamar.html"},
            {"@type": "ListItem", "position": 3, "name": name, "item": f"{DOMAIN}kamar-{slug}.html"}]}]}
    out += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>\n<body>\n{nav("kamar")}<main id="top">\n'
    out += hero(img, crumbs, eyebrow, name, t(r["tagline"], "p", "lead") + chips, r["hero_pos"])

    # intro + spesifikasi
    out += f"""<section class="room-intro section">
  <div class="wrap two top">
    <div class="story-text reveal">
      <p class="eyebrow dark" data-en="The room">Tentang kamar</p>
      <h2>{t(r['tagline'])}</h2>
      {t(r['intro'], 'p')}
      {t(r['intro2'], 'p')}
    </div>
    <aside class="times spec reveal">
      <h3 data-en="At a glance">Sekilas</h3>
      <dl>{spec_rows(r)}</dl>
      {wa_link(name, "btn btn-block")}
      <p class="spec-note" data-en="Rates are confirmed on WhatsApp, with no booking fee.">Tarif dikonfirmasi lewat WhatsApp, tanpa biaya pemesanan.</p>
    </aside>
  </div>
</section>
"""
    # fasilitas
    groups = ""
    for g, items in r["groups"]:
        lis = "".join(f"<li>{CHECK}{t(a)}</li>" for a in items)
        groups += f'<div class="amen-group reveal">{t(g, "h3")}<ul>{lis}</ul></div>'
    out += f"""<section class="amen section tint">
  <div class="wrap">
    <header class="sec-head reveal">
      <p class="eyebrow dark" data-en="Amenities">Fasilitas</p>
      <h2 data-en="Everything you need, &lt;em&gt;nothing more.&lt;/em&gt;">Semua yang Anda perlukan, <em>tanpa berlebihan.</em></h2>
    </header>
    <div class="amen-grid">{groups}</div>
  </div>
</section>
"""
    # galeri
    tiles = ""
    n = len(r["photos"])
    # desktop 4 kolom: foto pertama 2x2; foto lebar (2 kolom) ditambahkan dari belakang agar grid penuh
    wide_d = (4 - (n + 3) % 4) % 4
    # ponsel 2 kolom: foto pertama selebar 2 kolom; bila sisa ganjil, foto terakhir juga lebar
    wide_m = (n - 1) % 2
    for i, (code, a_id, a_en) in enumerate(r["photos"]):
        base = f"img/kamar/{slug}-{code[:2]}"
        cls = "gal-item reveal"
        if i >= n - wide_d and i > 0: cls += " wd"
        if i == n - 1 and wide_m: cls += " wm"
        tiles += (f'<button class="{cls}" data-full="{base}.webp" data-cap="{e(a_id)}" data-cap-en="{e(a_en)}">'
                  f'<img src="{base}-t.webp" alt="{e(a_id)}" data-en-alt="{e(a_en)}" loading="lazy"></button>')
    out += f"""<section class="room-gallery section">
  <div class="wrap">
    <header class="sec-head reveal">
      <p class="eyebrow dark" data-en="Gallery">Galeri</p>
      <h2 data-en="Take a &lt;em&gt;closer look.&lt;/em&gt;">Lihat lebih <em>dekat.</em></h2>
      <p data-en="{len(r['photos'])} photos. Tap a photo to enlarge it.">{len(r['photos'])} foto. Ketuk foto untuk memperbesar.</p>
    </header>
    <div class="gal">{tiles}</div>
  </div>
</section>
"""
    # kamar lainnya
    cards = ""
    for o in ROOMS:
        if o["slug"] == slug:
            continue
        cards += f"""<a class="mini reveal" href="kamar-{o['slug']}.html">
  <div class="ph"><img src="img/kamar/{o['slug']}-hero-m.webp" alt="{e(o['name'])}" loading="lazy"></div>
  <h3>{o['name']}</h3>{t(o['cap'], 'p', 'meta')}
</a>"""
    out += f"""<section class="others section tint">
  <div class="wrap">
    <header class="sec-head reveal">
      <p class="eyebrow dark" data-en="Other rooms">Kamar lainnya</p>
      <h2 data-en="Compare &lt;em&gt;the other types.&lt;/em&gt;">Bandingkan dengan <em>tipe lain.</em></h2>
    </header>
    <div class="minis">{cards}</div>
    <p class="center"><a class="link" href="kamar.html#bandingkan" data-en="View the comparison table →">Lihat tabel perbandingan →</a></p>
  </div>
</section>
"""
    out += FINAL + "</main>\n" + FOOT + LIGHTBOX + '<script src="main.js"></script>\n</body>\n</html>\n'
    return out


def overview():
    out = head("Kamar & Bungalow | SunaRi Beach Resort Selayar",
               "Lima tipe bungalow kayu di tepi Pantai Sunari, Selayar: Standard, VIP Standard, Superior, VIP Superior, dan Family Superior. Semua dengan sarapan, AC, Wi-Fi, dan teras pribadi.",
               "kamar.html", "img/kamar/vip-standard-hero.webp")
    ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": r["name"], "url": f"{DOMAIN}kamar-{r['slug']}.html"}
        for i, r in enumerate(ROOMS)]}
    out += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>\n<body>\n{nav("kamar")}<main id="top">\n'
    crumbs = '<a href="index.html" data-en="Home">Beranda</a><span>/</span><span data-en="Rooms">Kamar</span>'
    out += hero("img/kamar/vip-standard-hero", crumbs,
                '<p class="eyebrow" data-en="Stay">Menginap</p>',
                '<span data-en="Rooms &amp; Bungalows">Kamar &amp; Bungalow</span>',
                '<p class="lead" data-en="Five wooden houses on one beach. Every one with a private terrace, breakfast, air conditioning and Wi-Fi.">Lima rumah kayu di satu pantai. Semuanya dengan teras pribadi, sarapan, AC, dan Wi-Fi.</p>')
    out += """<section class="section incl">
  <div class="wrap">
    <ul class="incl-list reveal">
      <li><b data-en="Breakfast">Sarapan</b><span data-en="included in every room">termasuk di semua kamar</span></li>
      <li><b>AC &amp; Wi-Fi</b><span data-en="in every bungalow">di setiap bungalow</span></li>
      <li><b data-en="Private terrace">Teras pribadi</b><span data-en="with lounge chairs">dengan kursi santai</span></li>
      <li><b>14.00 / 12.00</b><span>check-in / check-out (WITA)</span></li>
    </ul>
  </div>
</section>
"""
    rows = ""
    for i, r in enumerate(ROOMS):
        tag = t(r["tag"], "span", "tag") if r.get("tag") else ""
        rows += f"""<article class="room-row{' flip' if i % 2 else ''}">
  <a class="ph reveal" href="kamar-{r['slug']}.html"><img src="img/kamar/{r['slug']}-hero-m.webp" alt="{e(r['name'])}" loading="lazy"></a>
  <div class="txt reveal">
    {tag}
    <h2><a href="kamar-{r['slug']}.html">{r['name']}</a></h2>
    {t(r['tagline'], 'p', 'sub')}
    <p class="chips dark">{t(r['cap'])}<i></i>{t(r['bed'])}<i></i>{t(r['view'])}</p>
    {t(r['intro'], 'p')}
    <p class="row-actions"><a class="btn btn-dark" href="kamar-{r['slug']}.html" data-en="View room">Lihat kamar</a>{wa_link(r['name'], 'link', ('Tanyakan ketersediaan →', 'Check availability →'))}</p>
  </div>
</article>
"""
    out += f'<section class="rooms-list section tint"><div class="wrap">{rows}</div></section>\n'

    # tabel perbandingan
    yes = '<span class="yes" aria-label="Ya">●</span>'
    no = '<span class="no" aria-label="Tidak">–</span>'
    def row(label, vals):
        return f"<tr>{t(label, 'th', attrs=' scope=\"row\"')}" + "".join(f"<td>{v}</td>" for v in vals) + "</tr>"
    head_cells = "".join(f'<th scope="col"><a href="kamar-{r["slug"]}.html">{r["name"].replace(" Bungalow", "")}</a></th>' for r in ROOMS)
    body = "".join([
        row(("Kapasitas", "Capacity"), [t(r["cap"]) for r in ROOMS]),
        row(("Tempat tidur", "Bed"), [t(r["bed"]) for r in ROOMS]),
        row(("Pemandangan", "View"), [t(r["view"]) for r in ROOMS]),
        row(("Kamar mandi", "Bathroom"), [t(r["bath"]) for r in ROOMS]),
        row(("Loteng", "Loft"), [yes if r["loft"] else no for r in ROOMS]),
        row(("TV", "TV"), [yes if r["tv"] else no for r in ROOMS]),
        row(("Mini bar/kulkas", "Minibar/fridge"), [yes if r["minibar"] else no for r in ROOMS]),
        row(("Air panas", "Hot water"), [yes if r["hot"] else no for r in ROOMS]),
        row(("Sarapan, AC, Wi-Fi, teras", "Breakfast, AC, Wi-Fi, terrace"), [yes] * len(ROOMS)),
    ])
    out += f"""<section class="compare section" id="bandingkan">
  <div class="wrap">
    <header class="sec-head reveal">
      <p class="eyebrow dark" data-en="Compare">Bandingkan</p>
      <h2 data-en="Which bungalow &lt;em&gt;suits you?&lt;/em&gt;">Bungalow mana yang <em>cocok untuk Anda?</em></h2>
    </header>
    <div class="table-wrap reveal"><table>
      <thead><tr><th scope="col"><span class="sr" data-en="Feature">Fitur</span></th>{head_cells}</tr></thead>
      <tbody>{body}</tbody>
    </table></div>
    <p class="table-hint" data-en="Swipe the table sideways to see every type.">Geser tabel ke samping untuk melihat semua tipe.</p>
  </div>
</section>
"""
    out += FINAL + "</main>\n" + FOOT + '<script src="main.js"></script>\n</body>\n</html>\n'
    return out



# =====================================================================
# Halaman Pengalaman & Bajoy Beach Resto
# =====================================================================
from content_data import TIMELINE, KALENDER, SPOTS, KAYAK_PRICES, KAYAK_TIPS, TOURS, MENU, ROUTES, PICKUPS, TRANSFER_OPTS, TRANSFER_NOTES, STEPS, FAQ, POLICIES, POLICY_NOTE, VALUES, MISSION


def wa_msg(msg, cls, label):
    """Tautan WhatsApp dengan pesan dua bahasa (ditukar oleh main.js)."""
    href = f"https://wa.me/{WA}?text={urllib.parse.quote(msg[0])}"
    return (f'<a class="{cls}" href="{href}" target="_blank" rel="noopener" '
            f'data-wa-id="{e(msg[0])}" data-wa-en="{e(msg[1])}">{t(label)}</a>')


def tl(pair):
    """Teks dua bahasa yang boleh berisi HTML milik kita sendiri (mis. <em>)."""
    return f'data-en="{e(pair[1])}">{pair[0]}'


def pengalaman():
    out = head("Senja, Kayak & Tur Pulau | SunaRi Beach Resort Selayar",
               "Panduan senja di Pantai Sunari (jam terbenam per bulan dan spot foto), sewa kayak dan snorkeling, ayunan raksasa, serta tur Pulau Gusung, Bahuluang, Polassi dan Tambolongan.",
               "pengalaman.html", "img/pg-hero.webp")
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Tur pulau dari SunaRi Beach Resort",
          "itemListElement": [{"@type": "ListItem", "position": i + 1,
                               "item": {"@type": "TouristTrip", "name": tr["name"][1], "description": tr["sub"][1],
                                        "provider": {"@type": "Resort", "name": "SunaRi Beach Resort Selayar", "url": DOMAIN}}}
                              for i, tr in enumerate(TOURS)]}
    out += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>\n<body>\n{nav("pengalaman")}<main id="top">\n'
    crumbs = '<a href="index.html" data-en="Home">Beranda</a><span>/</span><span data-en="Experiences">Pengalaman</span>'
    out += hero("img/pg-hero", crumbs, '<p class="eyebrow" data-en="Experiences">Pengalaman</p>',
                '<span data-en="From slow mornings &lt;em&gt;to sunset.&lt;/em&gt;">Dari pagi yang pelan <em>hingga senja.</em></span>',
                '<p class="lead" data-en="Sunset rituals, kayaks on golden water, a giant swing and the islands across the bay.">Ritual senja, kayak di air keemasan, ayunan raksasa, dan pulau-pulau di seberang teluk.</p>',
                "50% 60%")
    out += """<nav class="subnav reveal" aria-label="Bagian halaman">
  <a href="#senja" data-en="Sunset">Senja</a><a href="#kayak" data-en="Kayak &amp; snorkeling">Kayak &amp; snorkeling</a>
  <a href="#ayunan" data-en="Giant swing">Ayunan raksasa</a><a href="#tur" data-en="Island tours">Tur pulau</a>
</nav>
"""
    # --- senja
    steps = "".join(f'<li><b>{tm}</b><div>{t(ttl, "h3")}{t(d, "p")}</div></li>' for tm, ttl, d in TIMELINE)
    cal = "".join(f'<li class="s{sc}"><span data-en="{en}">{idm}</span><b>{tm}</b></li>' for idm, en, tm, sc in KALENDER)
    spots = ""
    for key, name, jam, desc in SPOTS:
        spots += (f'<figure class="spot reveal"><div class="ph"><img src="img/{key}.webp" alt="{e(name[0])}" data-en-alt="{e(name[1])}" loading="lazy">'
                  f'<span class="time">{jam}</span></div><figcaption>{t(name, "h3")}{t(desc, "p")}</figcaption></figure>')
    out += f"""<section class="section" id="senja">
  <div class="wrap two top">
    <div class="story-text reveal">
      <p class="eyebrow dark" data-en="The sunset ritual">Ritual senja</p>
      <h2 {tl(("Satu jam paling ditunggu <em>di Selayar.</em>", "The most awaited hour <em>in Selayar.</em>"))}</h2>
      <p data-en="Sunari Beach faces west, so the sun goes down straight into the open sea, right in front of the resort. Here is how to spend the afternoon so you catch every phase of the light.">Pantai Sunari menghadap barat, jadi matahari turun lurus ke laut lepas, tepat di depan resort. Begini cara menghabiskan sore supaya setiap fase cahayanya tidak terlewat.</p>
      <p class="note-sm" data-en="Times are approximate and shift a little through the year. Watch our #SenjaHariIni story for today's exact time.">Jam bersifat perkiraan dan bergeser sedikit sepanjang tahun. Pantau story #SenjaHariIni untuk jam hari ini.</p>
    </div>
    <ol class="timeline reveal">{steps}</ol>
  </div>
  <div class="wrap">
    <div class="cal-wrap reveal">
      <div class="cal-head">
        <h3 data-en="Sunset calendar">Kalender senja</h3>
        <p data-en="Approximate sunset time at Sunari Beach (WITA). Best season: April to December.">Perkiraan jam matahari terbenam di Pantai Sunari (WITA). Musim terbaik: April sampai Desember.</p>
      </div>
      <ol class="cal">{cal}</ol>
      <p class="cal-legend"><i class="s2"></i><span data-en="Clearest skies">Langit paling cerah</span><i class="s1"></i><span data-en="Good">Baik</span><i class="s0"></i><span data-en="Rainy season, more cloud">Musim hujan, lebih berawan</span></p>
    </div>
    <header class="sec-head reveal spots-head">
      <p class="eyebrow dark" data-en="Photo spots">Spot foto</p>
      <h2 {tl(("Enam tempat favorit <em>untuk menunggu senja.</em>", "Six favourite places <em>to wait for sunset.</em>"))}</h2>
    </header>
    <div class="spots">{spots}</div>
  </div>
</section>
"""
    # --- kayak
    prices = "".join(f'<div class="price">{t(n, "span", "k")}<b>{p}</b>{t(u, "span", "u")}</div>' for n, p, u in KAYAK_PRICES)
    tips = "".join(f"<li>{CHECK}{t(x)}</li>" for x in KAYAK_TIPS)
    out += f"""<section class="section tint" id="kayak">
  <div class="wrap two">
    <figure class="story-img reveal"><img src="img/pg-kayak.webp" alt="Dua tamu mendayung kayak saat senja" data-en-alt="Two guests kayaking at sunset" loading="lazy"></figure>
    <div class="story-text reveal">
      <p class="eyebrow dark" data-en="Kayak &amp; snorkeling">Kayak &amp; snorkeling</p>
      <h2 {tl(("Mendayung <em>menyongsong senja.</em>", "Paddle <em>into the sunset.</em>"))}</h2>
      <p data-en="The water in front of the resort is calm and the beach shelves gently, so kayaking here suits beginners and families. Rent at the beach in the late afternoon.">Air di depan resort tenang dan pantainya landai, jadi kayak di sini cocok untuk pemula dan keluarga. Sewa langsung di pantai pada sore hari.</p>
      <div class="prices">{prices}</div>
      <ul class="ticks">{tips}</ul>
      {wa_msg(("Halo SunaRi, saya ingin menyewa kayak untuk sore ini.", "Hello SunaRi, I would like to rent a kayak this afternoon."), "link", ("Pesan kayak lewat WhatsApp →", "Book a kayak on WhatsApp →"))}
    </div>
  </div>
</section>
"""
    # --- ayunan
    out += f"""<section class="band" id="ayunan">
  <div class="wrap two">
    <div class="story-text reveal">
      <p class="eyebrow" data-en="Giant swing">Ayunan raksasa</p>
      <h2 {tl(("Berayun di depan <em>matahari terbenam.</em>", "Swing in front <em>of the setting sun.</em>"))}</h2>
      <p data-en="Our giant swing stands on the beach facing west. It is the guests' favourite photo spot, and free for everyone staying with us.">Ayunan raksasa kami berdiri di pantai, menghadap barat. Ini spot foto favorit tamu, dan gratis untuk semua tamu yang menginap.</p>
      <p data-en="Best between 5:30 and 6:10 pm. Take the photo from behind the swing so the horizon sits low in the frame.">Paling bagus pukul 17.30–18.10. Ambil foto dari belakang ayunan supaya cakrawala ada di bagian bawah bingkai.</p>
      <p class="free" data-en="Free for guests">Gratis untuk tamu</p>
    </div>
    <figure class="story-img tall reveal"><img src="img/pg-ayunan.webp" alt="Siluet tamu bergaun merah di ayunan raksasa saat senja" data-en-alt="Silhouette of a guest in a red dress on the giant swing at sunset" loading="lazy"></figure>
  </div>
</section>
"""
    # --- tur
    tours = ""
    for i, tr in enumerate(TOURS):
        hl = "".join(f"<li>{t(x)}</li>" for x in tr["hl"])
        def th(tm):
            # "Hari 1" -> dua bahasa; jam tetap
            return t((tm, tm.replace("Hari", "Day")), "th", attrs=' scope="row"') if tm.startswith("Hari") else f'<th scope="row">{tm}</th>'
        rows = "".join(f'<tr>{th(tm)}<td data-en="{e(en)}">{idt}</td></tr>' for tm, idt, en in tr["itin"])
        incl = "".join(f"<li>{CHECK}{t(x)}</li>" for x in tr["incl"])
        msg = (f"Halo SunaRi, saya ingin menanyakan harga dan jadwal tur {tr['name'][0]}. Jumlah peserta: …, tanggal: …",
               f"Hello SunaRi, I would like to ask about prices and dates for the {tr['name'][1]} tour. Number of people: …, date: …")
        tours += f"""<article class="tour reveal{' flip' if i % 2 else ''}" id="tur-{tr['key']}">
  <div class="ph"><img src="img/{tr['img']}.webp" alt="{e(tr['name'][0])}" data-en-alt="{e(tr['name'][1])}" loading="lazy"></div>
  <div class="txt">
    {t(tr['kind'], 'p', 'kind')}
    {t(tr['name'], 'h3')}
    {t(tr['sub'], 'p', 'sub')}
    <ul class="hl">{hl}</ul>
    <details><summary data-en="See the itinerary">Lihat jadwal</summary><table class="itin">{rows}</table></details>
    <details><summary data-en="What's included">Yang termasuk</summary><ul class="ticks">{incl}</ul></details>
    {wa_msg(msg, "btn btn-dark", ("Tanyakan harga &amp; jadwal", "Ask for prices &amp; dates"))}
  </div>
</article>
"""
    out += f"""<section class="section tint" id="tur">
  <div class="wrap">
    <header class="sec-head reveal">
      <p class="eyebrow dark" data-en="Island tours">Tur pulau</p>
      <h2 {tl(("Pulau-pulau di seberang <em>pantai kami.</em>", "The islands across <em>our bay.</em>"))}</h2>
      <p data-en="Private tours run for 1 to 8 people. The price per person depends on group size and whether you want a guide, so we send you the details on WhatsApp.">Tur privat untuk 1 sampai 8 orang. Harga per orang tergantung jumlah rombongan dan pilihan pemandu, jadi rinciannya kami kirim lewat WhatsApp.</p>
    </header>
    <div class="tours">{tours}</div>
    <aside class="tour-note reveal">
      <h3 data-en="Before you go">Sebelum berangkat</h3>
      <p data-en="Breakfast is served from 7 am before departure. The captain and guide may adjust the route for weather, sea and tides. Bring swimwear, reef-safe sunscreen, a hat and a dry bag for your phone.">Sarapan tersedia mulai pukul 07.00 sebelum berangkat. Kapten dan pemandu dapat menyesuaikan rute mengikuti cuaca, kondisi laut, dan pasang-surut. Bawa baju renang, tabir surya ramah karang, topi, dan dry bag untuk ponsel.</p>
    </aside>
  </div>
</section>
"""
    out += FINAL + "</main>\n" + FOOT + '<script src="main.js"></script>\n</body>\n</html>\n'
    return out


def rp(k):
    return f"Rp {k}.000"


def bajoy():
    out = head("Bajoy Beach Resto & Senja Dinner | SunaRi Beach Resort Selayar",
               "Bajoy Beach Resto di tepi Pantai Sunari, Selayar: ikan bakar, seafood, nasi goreng, kopi dan jus segar. Buka 07.00–21.00 WITA untuk tamu menginap. Senja Dinner pesan H-1.",
               "bajoy.html", "img/bj-hero.webp")
    ld = {"@context": "https://schema.org", "@type": "Restaurant", "name": "Bajoy Beach Resto",
          "url": DOMAIN + "bajoy.html", "image": DOMAIN + "img/bj-hero.webp", "telephone": "+62 821-8903-3044",
          "servesCuisine": ["Indonesian", "Seafood"], "priceRange": "Rp 10.000 – Rp 50.000",
          "hasMenu": DOMAIN + "bajoy.html#menu", "openingHours": "Mo-Su 07:00-21:00",
          "containedInPlace": {"@type": "Resort", "name": "SunaRi Beach Resort Selayar", "url": DOMAIN}}
    out += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>\n<body>\n{nav("bajoy")}<main id="top">\n'
    crumbs = '<a href="index.html" data-en="Home">Beranda</a><span>/</span><span>Bajoy Beach Resto</span>'
    out += hero("img/bj-hero", crumbs, '<p class="eyebrow" data-en="Dining">Bersantap</p>', "Bajoy Beach Resto",
                '<p class="lead" data-en="Grilled fish, seafood and good coffee, with the sea right in front of you.">Ikan bakar, seafood, dan kopi, dengan laut tepat di depan mata.</p>',
                "50% 60%")
    out += f"""<section class="section">
  <div class="wrap two top">
    <div class="story-text reveal">
      <p class="eyebrow dark" data-en="By the beach">Di tepi pantai</p>
      <h2 {tl(("Makan dengan kaki <em>hampir menyentuh pasir.</em>", "Dine with your feet <em>almost in the sand.</em>"))}</h2>
      <p data-en="Bajoy is our open-air beach restaurant: breakfast in the morning, simple Indonesian dishes and fresh juice through the day, and string lights over the tables once the sun goes down.">Bajoy adalah restoran terbuka kami di tepi pantai: sarapan di pagi hari, hidangan Indonesia sederhana dan jus segar sepanjang hari, lalu lampu gantung di atas meja setelah matahari terbenam.</p>
      <p data-en="Grilled fish and seafood depend on the day's catch. Ask our team what is on today.">Ikan bakar dan seafood mengikuti hasil tangkapan hari itu. Tanyakan menu hari ini kepada tim kami.</p>
    </div>
    <aside class="times reveal">
      <h3 data-en="Opening hours">Jam buka</h3>
      <dl>
        <div><dt data-en="Hotel guests">Tamu menginap</dt><dd>07.00–21.00 WITA</dd></div>
        <div><dt data-en="Visitors">Tamu tidak menginap</dt><dd>07.00–19.00 WITA</dd></div>
        <div><dt data-en="Breakfast">Sarapan</dt><dd data-en="Included with your room">Termasuk dengan kamar</dd></div>
        <div><dt>Senja Dinner</dt><dd data-en="6:30 pm, book a day ahead">18.30, pesan H-1</dd></div>
      </dl>
    </aside>
  </div>
  <div class="wrap strip reveal">
    <img src="img/bj-grill.webp" alt="Cumi dan ayam di panggangan" data-en-alt="Squid and chicken on the grill" loading="lazy">
    <img src="img/bj-meja.webp" alt="Dua gelas teh di meja saat senja" data-en-alt="Two glasses of tea on a table at sunset" loading="lazy">
    <img src="img/bj-taman.webp" alt="Makan malam di taman tepi laut" data-en-alt="Dinner in the garden by the sea" loading="lazy">
  </div>
</section>
<section class="band dinner" id="senja-dinner">
  <div class="wrap two">
    <figure class="story-img reveal"><img src="img/bj-lampu.webp" alt="Meja di tepi pantai dengan lampu gantung" data-en-alt="Beachside table under string lights" loading="lazy"></figure>
    <div class="story-text reveal">
      <p class="eyebrow" data-en="Sunset Dinner">Senja Dinner</p>
      <h2 {tl(("Makan malam saat <em>langit berganti warna.</em>", "Dinner as <em>the sky changes colour.</em>"))}</h2>
      <p data-en="A table set on the sand, string lights overhead and the afterglow over the sea. Ideal for anniversaries, honeymoons or simply your last night on Selayar.">Meja di atas pasir, lampu gantung di atas kepala, dan afterglow di atas laut. Pas untuk ulang tahun pernikahan, bulan madu, atau sekadar malam terakhir Anda di Selayar.</p>
      <p data-en="Book at least one day ahead. We will send the menu and rate on WhatsApp.">Pesan paling lambat sehari sebelumnya. Menu dan tarifnya kami kirim lewat WhatsApp.</p>
      {wa_msg(("Halo SunaRi, saya ingin memesan Senja Dinner. Tanggal: …, jumlah orang: …. Boleh info menu dan tarifnya?", "Hello SunaRi, I would like to book a Sunset Dinner. Date: …, number of people: …. Could you share the menu and rate?"), "btn", ("Pesan Senja Dinner", "Book a Sunset Dinner"))}
    </div>
  </div>
</section>
"""
    cols = ""
    for g, items in MENU:
        lis = "".join(f'<li><span>{n}</span><i></i><b>{rp(p)}</b></li>' for n, p in items)
        cols += f'<div class="menu-col reveal">{t(g, "h3")}<ul>{lis}</ul></div>'
    out += f"""<section class="section tint" id="menu">
  <div class="wrap">
    <header class="sec-head reveal">
      <p class="eyebrow dark">Menu</p>
      <h2 {tl(("Dari nasi goreng <em>sampai jus segar.</em>", "From fried rice <em>to fresh juice.</em>"))}</h2>
      <p data-en="Prices in Indonesian rupiah. Menu and prices may change.">Harga dalam rupiah. Menu dan harga dapat berubah.</p>
    </header>
    <div class="menu">{cols}</div>
    <div class="drinks reveal">
      <img src="img/bj-kopi.webp" alt="Kopi hitam" data-en-alt="Black coffee" loading="lazy">
      <img src="img/bj-milkshake.webp" alt="Dua gelas milkshake cokelat" data-en-alt="Two chocolate milkshakes" loading="lazy">
      <img src="img/bj-esteh.webp" alt="Es teh lemon" data-en-alt="Iced lemon tea" loading="lazy">
      <img src="img/bj-greentea.webp" alt="Green tea, orange, dan milk tea" data-en-alt="Green tea, orange and milk tea" loading="lazy">
    </div>
  </div>
</section>
"""
    out += FINAL + "</main>\n" + FOOT + '<script src="main.js"></script>\n</body>\n</html>\n'
    return out


def lokasi():
    out = head("Rute ke Selayar & Antar-jemput | SunaRi Beach Resort Selayar",
               "Cara ke SunaRi Beach Resort, Selayar, dari Makassar: pesawat, feri Bira–Pamatata, atau kapal ke Benteng. Info antar-jemput, cara reservasi, dan FAQ.",
               "lokasi.html", "img/lk-hero.webp")
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q[0], "acceptedAnswer": {"@type": "Answer", "text": a[0]}} for q, a in FAQ]}
    out += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>\n<body>\n{nav("lokasi")}<main id="top">\n'
    crumbs = '<a href="index.html" data-en="Home">Beranda</a><span>/</span><span data-en="Getting here">Menuju SunaRi</span>'
    out += hero("img/lk-hero", crumbs, '<p class="eyebrow" data-en="Getting here">Menuju SunaRi</p>',
                '<span data-en="Selayar is closer &lt;em&gt;than you think.&lt;/em&gt;">Selayar lebih dekat <em>dari yang Anda kira.</em></span>',
                '<p class="lead" data-en="Three ways from Makassar, and a car waiting for you on the island.">Tiga jalan dari Makassar, dan mobil yang menunggu Anda di pulau.</p>',
                "50% 62%")
    out += """<nav class="subnav reveal" aria-label="Bagian halaman">
  <a href="#alamat" data-en="Address">Alamat</a><a href="#rute" data-en="Routes">Rute</a>
  <a href="#antar-jemput" data-en="Transfers">Antar-jemput</a><a href="#reservasi" data-en="How to book">Cara reservasi</a><a href="#faq">FAQ</a>
</nav>
"""
    # alamat + peta google
    out += f"""<section class="section" id="alamat">
  <div class="wrap two top">
    <div class="story-text reveal">
      <p class="eyebrow dark" data-en="Address">Alamat</p>
      <h2 {tl(("Di pesisir barat <em>Pulau Selayar.</em>", "On the west coast <em>of Selayar Island.</em>"))}</h2>
      <p data-en="We are at KM 14 on the Benteng–Appatana main road, about 10–15 minutes from H. Aroeppala Airport and 20–30 minutes from Benteng, the island's main town.">Kami berada di KM 14 jalan poros Benteng–Appatana, sekitar 10–15 menit dari Bandara H. Aroeppala dan 20–30 menit dari Benteng, kota utama di pulau ini.</p>
      <address>SunaRi Beach Resort Selayar<br>Jl. Poros Benteng – Appatana KM 14<br>Dusun Tile-Tile Utara, Desa Patikarya<br>Kec. Bontosikuyu, Kab. Kepulauan Selayar<br>Sulawesi Selatan, Indonesia</address>
      <p class="actions"><a class="btn btn-dark" href="https://maps.app.goo.gl/iUWWHNCT7Vyu4i537" target="_blank" rel="noopener" data-en="Open in Google Maps">Buka di Google Maps</a>
      {wa_msg(("Halo SunaRi, boleh kirimkan lokasi resort? Saya akan datang pada tanggal …", "Hello SunaRi, could you send me the resort's location? I'm arriving on …"), "link", ("Minta share location →", "Ask for a location pin →"))}</p>
    </div>
    <div class="map-embed reveal">
      <iframe title="Peta SunaRi Beach Resort Selayar" src="https://www.google.com/maps?q=SunaRi+Beach+Resort+Selayar&amp;z=11&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
    </div>
  </div>
</section>
"""
    # rute
    cards = ""
    for r in ROUTES:
        legs = "".join(f'<li>{t(a, "span", "leg")}{t(d, "b")}</li>' for a, d in r["legs"])
        cards += f"""<article class="route reveal" id="rute-{r['key']}">
  <header><span class="num n{r['n']}">{r['n']}</span><div>{t(r['name'], 'h3')}{t(r['tag'], 'p', 'kind')}</div></header>
  <ol>{legs}</ol>
  {t(r['note'], 'p', 'note-sm')}
</article>"""
    out += f"""<section class="section tint" id="rute">
  <div class="wrap">
    <header class="sec-head reveal">
      <p class="eyebrow dark" data-en="Routes from Makassar">Rute dari Makassar</p>
      <h2 {tl(("Tiga jalan <em>menuju senja.</em>", "Three ways <em>to the sunset.</em>"))}</h2>
      <p data-en="All routes start in Makassar. Arrive at the resort by 3 pm so you don't miss your first sunset.">Semua rute dimulai dari Makassar. Usahakan tiba di resort paling lambat 15.00 supaya senja pertama tidak terlewat.</p>
    </header>
    <div class="routes-wrap">
      <figure class="map reveal"><img src="img/peta-rute.webp" alt="Peta tiga rute dari Makassar ke SunaRi Beach Resort di Pulau Selayar" data-en-alt="Map of three routes from Makassar to SunaRi Beach Resort on Selayar Island" loading="lazy"></figure>
      <div class="routes">{cards}</div>
    </div>
    <div class="far reveal">
      <img src="img/peta-jakarta.webp" alt="Peta penerbangan Jakarta ke Makassar" data-en-alt="Flight map from Jakarta to Makassar" loading="lazy">
      <div>
        <h3 data-en="Coming from Jakarta, Bali or abroad?">Datang dari Jakarta, Bali, atau luar negeri?</h3>
        <p data-en="Fly to Sultan Hasanuddin International Airport in Makassar, then continue by one of the three routes above. Tell us your flight times and we will help you choose the connection.">Terbang ke Bandara Internasional Sultan Hasanuddin, Makassar, lalu lanjutkan dengan salah satu dari tiga rute di atas. Kirimkan jadwal penerbangan Anda dan kami bantu memilih sambungan yang pas.</p>
      </div>
    </div>
  </div>
</section>
"""
    # antar-jemput
    picks = "".join(f"<li>{CHECK}{t(p)}</li>" for p in PICKUPS)
    opts = "".join(f'<div class="opt">{t(n, "h4")}{t(d, "p")}</div>' for n, d in TRANSFER_OPTS)
    notes = "".join(f"<li>{CHECK}{t(x)}</li>" for x in TRANSFER_NOTES)
    out += f"""<section class="section" id="antar-jemput">
  <div class="wrap two top">
    <figure class="map small reveal"><img src="img/peta-selayar.webp" alt="Peta Pulau Selayar: Bandara H. Aroeppala, Pelabuhan Benteng, Pelabuhan Pamatata, dan SunaRi Beach Resort" data-en-alt="Map of Selayar Island: H. Aroeppala Airport, Benteng Port, Pamatata Port and SunaRi Beach Resort" loading="lazy"></figure>
    <div class="story-text reveal">
      <p class="eyebrow dark" data-en="Transfers">Antar-jemput</p>
      <h2 {tl(("Kami jemput <em>Anda.</em>", "We'll pick <em>you up.</em>"))}</h2>
      <p data-en="Private pickups are available at extra cost. We send full rates on WhatsApp.">Penjemputan privat tersedia dengan biaya tambahan. Tarif lengkap kami kirim lewat WhatsApp.</p>
      <h3 class="mini-h" data-en="On Selayar (one way)">Di Selayar (sekali jalan)</h3>
      <ul class="ticks">{picks}</ul>
      <h3 class="mini-h" data-en="From Makassar">Dari Makassar</h3>
      <div class="opts">{opts}</div>
      <ul class="ticks small">{notes}</ul>
      {wa_msg(("Halo SunaRi, saya ingin memesan antar-jemput. Dari: …, tanggal & jam tiba: …, jumlah tamu: …", "Hello SunaRi, I would like to book a transfer. From: …, arrival date & time: …, number of guests: …"), "btn", ("Pesan antar-jemput", "Book a transfer"))}
    </div>
  </div>
</section>
"""
    # cara reservasi
    steps = "".join(f'<li class="reveal"><span class="step">{i + 1}</span>{t(h, "h3")}{t(d, "p")}</li>' for i, (h, d) in enumerate(STEPS))
    out += f"""<section class="section tint" id="reservasi">
  <div class="wrap">
    <header class="sec-head reveal">
      <p class="eyebrow dark" data-en="How to book">Cara reservasi</p>
      <h2 {tl(("Cukup tiga langkah, <em>lewat WhatsApp.</em>", "Three steps, <em>all on WhatsApp.</em>"))}</h2>
    </header>
    <ol class="steps">{steps}</ol>
    <p class="center more reveal"><a class="btn" href="index.html#reservasi" data-en="Start a booking">Mulai reservasi</a>
      <a class="link" href="kebijakan.html" data-en="Payment &amp; cancellation policy →">Kebijakan pembayaran &amp; pembatalan →</a></p>
  </div>
</section>
"""
    # faq
    qs = "".join(f'<details class="qa reveal">{t(q, "summary")}<div>{t(a, "p")}</div></details>' for q, a in FAQ)
    out += f"""<section class="section" id="faq">
  <div class="wrap narrow">
    <header class="sec-head reveal">
      <p class="eyebrow dark">FAQ</p>
      <h2 {tl(("Yang sering <em>ditanyakan.</em>", "Frequently <em>asked.</em>"))}</h2>
    </header>
    <div class="faq">{qs}</div>
    <p class="center faq-more reveal"><span data-en="Still have a question?">Masih ada pertanyaan?</span> {wa_msg(("Halo SunaRi, saya ingin bertanya: ", "Hello SunaRi, I have a question: "), "link", ("Tanya kami di WhatsApp →", "Ask us on WhatsApp →"))}</p>
  </div>
</section>
"""
    out += FINAL + "</main>\n" + FOOT + '<script src="main.js"></script>\n</body>\n</html>\n'
    return out

# =====================================================================
# Halaman Tentang & Kebijakan Menginap
# =====================================================================
GMAPS = "https://maps.app.goo.gl/iUWWHNCT7Vyu4i537"

REVIEWS = f"""<section class="reviews" id="ulasan">
  <div class="wrap reviews-in reveal">
    <span class="quote-mark" aria-hidden="true">&ldquo;</span>
    <p class="eyebrow dark" data-en="Guest reviews">Ulasan tamu</p>
    <h2 {tl(("Cerita terbaik datang <em>dari tamu kami.</em>", "The best stories come <em>from our guests.</em>"))}</h2>
    <p data-en="Read what past guests say, in their own words, on Google Maps. Stayed with us before? We'd love to read your review.">Baca pengalaman tamu yang pernah menginap, dengan kata-kata mereka sendiri, di Google Maps. Pernah menginap di sini? Kami senang sekali membaca ulasan Anda.</p>
    <a class="btn btn-dark" href="{GMAPS}" target="_blank" rel="noopener" data-en="Read reviews on Google">Baca ulasan di Google</a>
  </div>
</section>
"""


def breadcrumb_ld(name, slug):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Beranda", "item": DOMAIN},
        {"@type": "ListItem", "position": 2, "name": name, "item": DOMAIN + slug}]}


def tentang():
    out = head("Tentang Kami | SunaRi Beach Resort Selayar",
               "SunaRi = Sun + Nari, matahari yang menari turun ke laut Selayar. Kenali cerita, visi, dan nilai SunaRi Beach Resort di pesisir barat Pulau Selayar.",
               "tentang.html", "img/tt-hero.webp")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "AboutPage", "name": "Tentang SunaRi Beach Resort Selayar", "url": DOMAIN + "tentang.html",
         "about": {"@type": "Resort", "name": "SunaRi Beach Resort Selayar", "url": DOMAIN}},
        breadcrumb_ld("Tentang", "tentang.html")]}
    out += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>\n<body>\n{nav()}<main id="top">\n'
    crumbs = '<a href="index.html" data-en="Home">Beranda</a><span>/</span><span data-en="About">Tentang</span>'
    out += hero("img/tt-hero", crumbs, '<p class="eyebrow" data-en="About SunaRi">Tentang SunaRi</p>',
                '<span data-en="Where every day &lt;em&gt;ends beautifully.&lt;/em&gt;">Tempat senja <em>pulang.</em></span>',
                '<p class="lead" data-en="A beachfront resort on the west coast of Selayar Island, built around one daily moment: the sunset.">Resort tepi pantai di pesisir barat Pulau Selayar, dibangun di sekitar satu momen setiap hari: matahari terbenam.</p>',
                "50% 58%")
    # nama
    out += f"""<section class="section" id="nama">
  <div class="wrap two">
    <div class="story-text reveal">
      <p class="eyebrow dark" data-en="Our name">Nama kami</p>
      <h2 class="name-eq">Sun <i>+</i> Nari</h2>
      <p data-en="&lt;em&gt;Sun&lt;/em&gt; is the sun, &lt;em&gt;nari&lt;/em&gt; means to dance. SunaRi is the sun dancing down into the Selayar sea, every evening, right in front of our beach.">
        <em>Sun</em> adalah matahari, <em>nari</em> berarti menari. SunaRi adalah matahari yang menari turun ke laut Selayar, setiap sore, tepat di depan pantai kami.</p>
      <p data-en="The palm leaf in our logo is the first welcome you see on a tropical beach. It shades you through the hot afternoon, then frames the sun as it sets.">Daun kelapa pada logo kami adalah sambutan pertama yang Anda lihat di pantai tropis. Ia menaungi siang yang terik, lalu membingkai matahari saat terbenam.</p>
    </div>
    <figure class="story-img reveal"><img src="img/tt-perahu.webp" alt="Perahu nelayan melintas di jalur cahaya matahari terbenam, dibingkai daun kelapa" data-en-alt="A fishing boat crossing the path of the setting sun, framed by palm leaves" loading="lazy"></figure>
  </div>
</section>
"""
    # selayar
    out += f"""<section class="band" id="selayar">
  <div class="wrap two rev">
    <figure class="story-img reveal"><img src="img/tt-nelayan.webp" alt="Perahu nelayan biru di laut tenang Selayar pada pagi hari" data-en-alt="A blue fishing boat on the calm Selayar sea in the morning" loading="lazy"></figure>
    <div class="story-text reveal">
      <p class="eyebrow" data-en="Why Selayar">Mengapa Selayar</p>
      <h2 {tl(("Senja yang <em>masih sunyi.</em>", "Sunsets that are <em>still quiet.</em>"))}</h2>
      <p data-en="The Selayar Islands in South Sulawesi have long white-sand beaches, clear water and few crowds. Taka Bonerate Marine National Park is here too.">Kepulauan Selayar di Sulawesi Selatan punya pantai pasir putih yang panjang, laut yang jernih, dan wisata yang belum ramai. Taman Nasional Laut Taka Bonerate juga ada di sini.</p>
      <p data-en="We chose this coast so your evenings can be spent on the sand, coffee in hand, waiting for the sun to go down, far from the crowds of the big destinations.">Kami memilih pesisir ini supaya sore Anda bisa dihabiskan di pasir, dengan secangkir kopi, menunggu matahari tenggelam, jauh dari keramaian destinasi besar.</p>
    </div>
  </div>
</section>
"""
    # visi
    out += f"""<section class="vision">
  <div class="wrap reveal">
    <p class="eyebrow dark" data-en="Our vision">Visi kami</p>
    <blockquote {tl(("Menjadi resort tepi pantai paling dikenang di Selayar <em>karena senjanya.</em>", "To be the most remembered beachfront resort in Selayar, <em>for its sunsets.</em>"))}</blockquote>
  </div>
</section>
"""
    # nilai
    vals = "".join(f'<li class="reveal"><span class="vn">0{i + 1}</span>{t(h, "h3")}{t(d, "p")}</li>' for i, (h, d) in enumerate(VALUES))
    out += f"""<section class="section tint" id="nilai">
  <div class="wrap">
    <header class="sec-head reveal">
      <p class="eyebrow dark" data-en="What we stand for">Yang kami pegang</p>
      <h2 {tl(("Lima nilai, <em>satu senja.</em>", "Five values, <em>one sunset.</em>"))}</h2>
    </header>
    <ol class="values">{vals}</ol>
  </div>
</section>
"""
    # misi
    mis = "".join(f'<li>{t(m)}</li>' for m in MISSION)
    out += f"""<section class="section" id="misi">
  <div class="wrap two">
    <figure class="story-img tall reveal"><img src="img/tt-taman.webp" alt="Taman SunaRi dengan bougenvil dan deretan pohon kelapa saat matahari terbenam" data-en-alt="The SunaRi garden with bougainvillea and a row of palms at sunset" loading="lazy"></figure>
    <div class="story-text reveal">
      <p class="eyebrow dark" data-en="Our promise">Janji kami</p>
      <h2 {tl(("Setiap hari di SunaRi <em>berakhir dengan indah.</em>", "Every day at SunaRi <em>ends beautifully.</em>"))}</h2>
      <p data-en="That promise guides four things we do:">Janji itu kami jaga lewat empat hal:</p>
      <ol class="mission">{mis}</ol>
      <p class="actions"><a class="btn" href="kamar.html" data-en="See our rooms">Lihat kamar</a> <a class="link" href="pengalaman.html#senja" data-en="Sunset guide →">Panduan senja →</a></p>
    </div>
  </div>
</section>
"""
    out += REVIEWS + FINAL + "</main>\n" + FOOT + '<script src="main.js"></script>\n</body>\n</html>\n'
    return out


def kebijakan():
    out = head("Kebijakan Menginap | SunaRi Beach Resort Selayar",
               "DP 50% lewat transfer bank, sisa saat check-in, ganti tanggal satu kali. Check-in 14.00, check-out 12.00, sarapan termasuk, dan ketentuan extra bed.",
               "kebijakan.html", "img/kb-hero.webp")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": "Kebijakan Menginap SunaRi Beach Resort Selayar", "url": DOMAIN + "kebijakan.html"},
        breadcrumb_ld("Kebijakan Menginap", "kebijakan.html")]}
    out += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>\n<body>\n{nav()}<main id="top">\n'
    crumbs = '<a href="index.html" data-en="Home">Beranda</a><span>/</span><span data-en="Stay policies">Kebijakan Menginap</span>'
    out += hero("img/kb-hero", crumbs, '<p class="eyebrow" data-en="Stay policies">Kebijakan Menginap</p>',
                '<span data-en="Clear &lt;em&gt;from the start.&lt;/em&gt;">Jelas <em>sejak awal.</em></span>',
                '<p class="lead" data-en="Everything you need to know before you book, on one page.">Semua yang perlu Anda tahu sebelum memesan, dalam satu halaman.</p>',
                "50% 60%")
    summ = [(("DP 50%", "50% deposit"), ("untuk mengunci kamar", "to secure your room")),
            (("Sisa 50%", "Remaining 50%"), ("dibayar saat check-in", "paid at check-in")),
            (("1× ganti tanggal", "1 date change"), ("sesuai ketersediaan", "subject to availability")),
            (("14.00 / 12.00", "2 pm / 12 pm"), ("check-in / check-out WITA", "check-in / check-out WITA"))]
    tiles = "".join(f'<li>{t(a, "b")}{t(b)}</li>' for a, b in summ)
    secs = ""
    for i, pol in enumerate(POLICIES):
        items = "".join(f"<li>{CHECK}{t(x)}</li>" for x in pol["items"])
        secs += f"""<article class="policy reveal" id="{pol['id']}">
  <span class="vn">0{i + 1}</span>
  <div>{t(pol['h'], 'h2')}<ul class="ticks">{items}</ul></div>
</article>"""
    links = "".join(f'<a href="#{p["id"]}" data-en="{e(p["h"][1])}">{p["h"][0]}</a>' for p in POLICIES)
    out += f"""<nav class="subnav reveal" aria-label="Bagian halaman">{links}</nav>
<section class="section">
  <div class="wrap narrow">
    <ul class="policy-sum reveal">{tiles}</ul>
    <div class="policies">{secs}</div>
    {t(POLICY_NOTE, 'p', 'policy-note reveal')}
    <p class="policy-note reveal" data-en="Last updated: December 2026">Terakhir diperbarui: Desember 2026</p>
    <div class="policy-ask reveal">
      <h3 data-en="Something not covered here?">Ada yang belum terjawab?</h3>
      <p data-en="Ask us before you book and we will answer on WhatsApp.">Tanyakan sebelum memesan, kami jawab lewat WhatsApp.</p>
      {wa_msg(("Halo SunaRi, saya ingin bertanya tentang kebijakan menginap: ", "Hello SunaRi, I have a question about your stay policies: "), "btn", ("Tanya lewat WhatsApp", "Ask on WhatsApp"))}
      <a class="link" href="lokasi.html#faq" data-en="Read the FAQ →">Baca FAQ →</a>
    </div>
  </div>
</section>
"""
    out += FINAL + "</main>\n" + FOOT + '<script src="main.js"></script>\n</body>\n</html>\n'
    return out


def not_found():
    """404.html: <base href="/"> supaya tautan tetap benar di alamat sedalam apa pun."""
    out = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<base href="/">
<title>Halaman tidak ditemukan | SunaRi Beach Resort Selayar</title>
<meta name="robots" content="noindex">
{HEAD_COMMON}</head>
<body>
{nav().replace('class="nav"', 'class="nav solid"', 1)}<main id="top">
<section class="nf">
  <div class="wrap reveal">
    <p class="eyebrow dark">404</p>
    <h1 {tl(("Senjanya ada, <em>halamannya tidak.</em>", "The sunset is here, <em>the page isn't.</em>"))}</h1>
    <p data-en="The page you are looking for has moved or no longer exists.">Halaman yang Anda cari sudah pindah atau tidak ada lagi.</p>
    <p class="actions"><a class="btn" href="index.html" data-en="Back to home">Kembali ke beranda</a> <a class="link" href="kamar.html" data-en="See our rooms →">Lihat kamar →</a></p>
  </div>
</section>
</main>
{FOOT}<script src="main.js"></script>
</body>
</html>
"""
    return out


PAGES = ["", "kamar.html"] + [f"kamar-{r['slug']}.html" for r in ROOMS] + [
    "pengalaman.html", "bajoy.html", "lokasi.html", "tentang.html", "kebijakan.html"]


def sitemap():
    import datetime
    today = datetime.date.today().isoformat()
    urls = "".join(f"  <url><loc>{DOMAIN}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in PAGES)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'


if __name__ == "__main__":
    open("kamar.html", "w").write(overview())
    for r in ROOMS:
        open(f"kamar-{r['slug']}.html", "w").write(detail(r))
    open("pengalaman.html", "w").write(pengalaman())
    open("bajoy.html", "w").write(bajoy())
    open("lokasi.html", "w").write(lokasi())
    open("tentang.html", "w").write(tentang())
    open("kebijakan.html", "w").write(kebijakan())
    open("404.html", "w").write(not_found())
    open("sitemap.xml", "w").write(sitemap())
    open("robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
    OG_JOBS.append(("index", "img/hero.webp"))  # beranda ditulis tangan
    make_og()
    import postbuild
    postbuild.run()
    print("dibuat: kamar.html +", ", ".join(f"kamar-{r['slug']}.html" for r in ROOMS))
