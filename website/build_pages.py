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


def head(title, desc, canon, image):
    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{DOMAIN}{canon}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{DOMAIN}{image}">
<meta property="og:url" content="{DOMAIN}{canon}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#FBF4EC">
<link rel="icon" href="img/mark-sunari-cream.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&family=Playfair+Display:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
"""


NAV = """<header class="nav" id="nav">
  <a class="brand" href="index.html" aria-label="SunaRi Beach Resort Selayar">
    <img class="logo-dark" src="img/logo-sunari-color-dark.png" alt="SunaRi Beach Resort Selayar">
    <img class="logo-light" src="img/logo-sunari-color.png" alt="">
  </a>
  <nav class="links" id="links">
    <a href="kamar.html" class="active" data-i18n="nav_rooms">Kamar</a>
    <a href="index.html#senja" data-i18n="nav_sunset">Senja</a>
    <a href="index.html#pengalaman" data-i18n="nav_exp">Pengalaman</a>
    <a href="index.html#bajoy" data-i18n="nav_dine">Bajoy Resto</a>
    <a href="index.html#galeri" data-i18n="nav_gallery">Galeri</a>
    <a href="index.html#lokasi" data-i18n="nav_location">Lokasi</a>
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
    out += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>\n<body>\n{NAV}<main id="top">\n'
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
    out += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>\n<body>\n{NAV}<main id="top">\n'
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


if __name__ == "__main__":
    open("kamar.html", "w").write(overview())
    for r in ROOMS:
        open(f"kamar-{r['slug']}.html", "w").write(detail(r))
    print("dibuat: kamar.html +", ", ".join(f"kamar-{r['slug']}.html" for r in ROOMS))
