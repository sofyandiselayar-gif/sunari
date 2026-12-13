(function () {
  'use strict';
  var WA = '6282189033044';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- i18n ---------- */
  var T = {
    id: {
      nav_rooms: 'Kamar', nav_sunset: 'Senja', nav_exp: 'Pengalaman', nav_dine: 'Bajoy Resto', nav_gallery: 'Galeri', nav_location: 'Lokasi', nav_book: 'Reservasi',
      hero_eyebrow: 'Pantai Sunari · Kepulauan Selayar',
      hero_title: 'Tempat senja <em>pulang.</em>',
      hero_lead: 'Lima bungalow kayu di tepi pantai, dan matahari yang tenggelam tepat di depan teras Anda.',
      f_in: 'Check-in', f_out: 'Check-out', f_guests: 'Tamu', f_room: 'Tipe kamar', f_any: 'Belum menentukan', f_send: 'Pesan via WhatsApp',
      book_note: 'Tanpa biaya pemesanan. Kami membalas langsung lewat WhatsApp untuk konfirmasi ketersediaan dan tarif.',
      story_eyebrow: 'Tentang SunaRi',
      story_title: 'Matahari yang <em>menari</em> turun ke laut.',
      story_p1: 'SunaRi lahir dari dua kata: Sun dan Nari. Setiap sore, matahari menari pelan menuju cakrawala, tepat di depan pantai kami.',
      story_p2: 'Di pesisir barat Kepulauan Selayar, pantainya landai, lautnya jernih, dan suasananya masih sunyi. Tidak ada keramaian yang perlu Anda lewati untuk menikmati langit yang berubah warna.',
      fact_rooms: 'tipe bungalow kayu', fact_in: 'check-in', fact_resto: 'Bajoy Beach Resto',
      rooms_eyebrow: 'Menginap',
      rooms_title: 'Lima rumah kayu, <em>satu pantai.</em>',
      rooms_sub: 'Setiap tipe memiliki teras pribadi, AC, Wi-Fi, dan sarapan. Pilih yang paling cocok dengan cara Anda berlibur.',
      r1_meta: '2 tamu · Queen bed · Laut & taman', r1_desc: 'Bungalow kayu yang sejuk dengan teras luas menghadap laut dan kamar mandi bernuansa bambu.',
      r2_meta: '2 tamu · King bed · Laut atau taman', r2_desc: 'Rumah panggung beratap rumbia di tepi pantai, lebih luas, dengan senja tepat di depan teras.',
      r3_meta: '2 tamu · King bed · Loteng · TV', r3_desc: 'A-frame di antara pohon kelapa dengan loteng dan kamar mandi semi-outdoor ber-rain shower.',
      r4_tag: 'Kelas tertinggi', r4_meta: '2 tamu · King bed · Bathtub · Air panas', r4_desc: 'Berendam air hangat di kamar mandi beratap kaca dengan pohon kelapa tepat di atas kepala.',
      r5_meta: '6 tamu (maks. 8) · Dua lantai · 2 kamar mandi', r5_desc: 'Satu rumah, dua lantai, semua bersama. Tipe terbesar kami untuk keluarga besar, dengan teras untuk berkumpul sebelum senja.',
      r_cta: 'Tanyakan ketersediaan →', rooms_all: 'Lihat semua kamar & bandingkan',
      sun_eyebrow: 'Ritual harian',
      sun_title: 'Setiap hari berakhir <em>dengan indah.</em>',
      sun_p: 'Matahari terbenam tepat di depan pantai kami. Tiba sekitar satu jam sebelumnya, ambil kursi kayu, dan biarkan langit melakukan sisanya.',
      sun_cta: 'Lihat cara menikmatinya',
      exp_eyebrow: 'Pengalaman',
      exp_title: 'Dari pagi yang pelan <em>hingga senja.</em>',
      e1_t: 'Kayak saat senja', e1_d: 'Dayung di atas air keemasan. Pantai landai, aman untuk keluarga.',
      e2_t: 'Ayunan senja', e2_d: 'Spot foto favorit tamu.',
      e3_t: 'Tur pulau', e3_d: 'Gusung, Bahuluang, Polassi & Tambolongan.',
      bj_title: 'Ikan bakar, <em>laut di depan mata.</em>',
      bj_p: 'Ikan bakar dan seafood segar, disajikan setiap hari pukul 07.00 sampai 21.00 WITA di tepi pantai. Untuk makan malam saat matahari terbenam, pesan Senja Dinner sehari sebelumnya.',
      bj_cta: 'Pesan Senja Dinner →', bj_more: 'Lihat menu & Senja Dinner', exp_more: 'Semua pengalaman & tur pulau',
      g_eyebrow: 'Galeri', g_title: 'SunaRi dalam <em>cahaya.</em>',
      loc_eyebrow: 'Menuju SunaRi',
      loc_title: 'Selayar lebih dekat <em>dari yang Anda kira.</em>',
      loc_p: 'Kami berada di KM 14 jalan poros Benteng–Appatana. Antar-jemput dari Bandara H. Aroeppala dan pelabuhan tersedia dengan biaya tambahan. Hubungi kami untuk mengatur jemputan dan rute dari Makassar.',
      loc_map: 'Buka di Google Maps', loc_transfer: 'Tanya antar-jemput →', loc_guide: 'Panduan rute lengkap →',
      t_title: 'Informasi singkat', t_bf: 'Sarapan', t_bf_v: 'Termasuk di semua kamar', t_wifi: 'Gratis', t_resto: 'Restoran',
      fin_title: 'Senja menunggu <em>Anda.</em>', fin_p: 'Ceritakan rencana Anda, kami bantu mengaturnya.', fin_cta: 'Chat WhatsApp'
    },
    en: {
      nav_rooms: 'Rooms', nav_sunset: 'Sunset', nav_exp: 'Experiences', nav_dine: 'Bajoy Resto', nav_gallery: 'Gallery', nav_location: 'Location', nav_book: 'Book',
      hero_eyebrow: 'Sunari Beach · Selayar Islands',
      hero_title: 'Where every day <em>ends beautifully.</em>',
      hero_lead: 'Five wooden bungalows by the sea, and a sun that sets right in front of your terrace.',
      f_in: 'Check-in', f_out: 'Check-out', f_guests: 'Guests', f_room: 'Room type', f_any: 'Not decided yet', f_send: 'Book via WhatsApp',
      book_note: 'No booking fee. We reply directly on WhatsApp to confirm availability and rates.',
      story_eyebrow: 'About SunaRi',
      story_title: 'The sun that <em>dances</em> into the sea.',
      story_p1: 'SunaRi comes from two words: Sun and Nari, to dance. Every evening the sun glides slowly toward the horizon, right in front of our beach.',
      story_p2: 'On the west coast of the Selayar Islands the beach is shallow, the water clear and the atmosphere still quiet. There is no crowd to push through to enjoy a sky that changes colour.',
      fact_rooms: 'wooden bungalow types', fact_in: 'check-in', fact_resto: 'Bajoy Beach Resto',
      rooms_eyebrow: 'Stay',
      rooms_title: 'Five wooden houses, <em>one beach.</em>',
      rooms_sub: 'Every type has a private terrace, air conditioning, Wi-Fi and breakfast. Choose the one that suits the way you travel.',
      r1_meta: '2 guests · Queen bed · Sea & garden', r1_desc: 'A cool wooden bungalow with a spacious terrace facing the sea and a bamboo-walled bathroom.',
      r2_meta: '2 guests · King bed · Sea or garden', r2_desc: 'A thatched stilt house on the shoreline, more spacious, with the sunset right in front of the terrace.',
      r3_meta: '2 guests · King bed · Loft · TV', r3_desc: 'An A-frame among coconut palms with a loft and a semi-outdoor bathroom with rain shower.',
      r4_tag: 'Top category', r4_meta: '2 guests · King bed · Bathtub · Hot water', r4_desc: 'Soak in warm water in a glass-roofed bathroom with coconut palms right above you.',
      r5_meta: '6 guests (max. 8) · Two floors · 2 bathrooms', r5_desc: 'One house, two floors, everyone together. Our largest type for big families, with a terrace to gather before sunset.',
      r_cta: 'Check availability →', rooms_all: 'View all rooms & compare',
      sun_eyebrow: 'Daily ritual',
      sun_title: 'Every day ends <em>beautifully.</em>',
      sun_p: 'The sun sets right in front of our beach. Arrive about an hour early, take a wooden chair and let the sky do the rest.',
      sun_cta: 'See how to enjoy it',
      exp_eyebrow: 'Experiences',
      exp_title: 'From slow mornings <em>to sunset.</em>',
      e1_t: 'Sunset kayaking', e1_d: 'Paddle across golden water. Shallow beach, safe for families.',
      e2_t: 'Sunset swing', e2_d: 'A guest-favourite photo spot.',
      e3_t: 'Island tours', e3_d: 'Gusung, Bahuluang, Polassi & Tambolongan.',
      bj_title: 'Grilled fish, <em>the sea in front of you.</em>',
      bj_p: 'Fresh grilled fish and seafood, served daily from 7 am to 9 pm WITA by the beach. For dinner at sunset, book a Sunset Dinner one day ahead.',
      bj_cta: 'Book a Sunset Dinner →', bj_more: 'See the menu & Sunset Dinner', exp_more: 'All experiences & island tours',
      g_eyebrow: 'Gallery', g_title: 'SunaRi in <em>light.</em>',
      loc_eyebrow: 'Getting to SunaRi',
      loc_title: 'Selayar is closer <em>than you think.</em>',
      loc_p: 'We are at KM 14 on the Benteng–Appatana main road. Paid transfers from H. Aroeppala Airport and the ferry port are available. Contact us to arrange pickup and the route from Makassar.',
      loc_map: 'Open in Google Maps', loc_transfer: 'Ask about transfers →', loc_guide: 'Full route guide →',
      t_title: 'At a glance', t_bf: 'Breakfast', t_bf_v: 'Included in all rooms', t_wifi: 'Free', t_resto: 'Restaurant',
      fin_title: 'The sunset <em>is waiting.</em>', fin_p: 'Tell us your plans and we will help arrange them.', fin_cta: 'Chat on WhatsApp'
    }
  };
  var lang = 'id';
  try { var s = localStorage.getItem('sunari-lang'); if (s === 'en' || s === 'id') lang = s; else if ((navigator.language || '').toLowerCase().indexOf('id') !== 0) lang = 'en'; } catch (e) {}

  function setLang(l) {
    lang = l;
    var d = T[l];
    document.documentElement.lang = l;
    $$('[data-i18n]').forEach(function (el) { if (d[el.dataset.i18n] != null) el.textContent = d[el.dataset.i18n]; });
    $$('[data-i18n-html]').forEach(function (el) { if (d[el.dataset.i18nHtml] != null) el.innerHTML = d[el.dataset.i18nHtml]; });
    $$('[data-en]').forEach(function (el) {
      if (el.dataset.id == null) el.dataset.id = el.innerHTML;
      el.innerHTML = l === 'en' ? el.dataset.en : el.dataset.id;
    });
    $$('[data-en-alt]').forEach(function (el) {
      if (el.dataset.idAlt == null) el.dataset.idAlt = el.alt;
      el.alt = l === 'en' ? el.dataset.enAlt : el.dataset.idAlt;
    });
    $$('[data-wa-room]').forEach(function (a) {
      var r = a.dataset.waRoom;
      var m = l === 'en' ? 'Hello SunaRi Beach Resort, I would like to ask about availability and rates for the ' + r + '.'
                         : 'Halo SunaRi Beach Resort, saya ingin menanyakan ketersediaan dan tarif ' + r + '.';
      a.href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(m);
    });
    $$('[data-wa-id]').forEach(function (a) {
      a.href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(l === 'en' ? a.dataset.waEn : a.dataset.waId);
    });
    $$('.lang button').forEach(function (b) { b.classList.toggle('on', b.dataset.lang === l); });
    if (document.body.dataset.page === 'home') document.title = l === 'en' ? 'SunaRi Beach Resort Selayar | Where Every Day Ends Beautifully' : 'SunaRi Beach Resort Selayar | Tempat Senja Pulang';
    try { localStorage.setItem('sunari-lang', l); } catch (e) {}
  }
  $$('.lang button').forEach(function (b) { b.addEventListener('click', function () { setLang(b.dataset.lang); }); });
  setLang(lang);

  /* ---------- nav ---------- */
  var nav = $('#nav');
  var alwaysSolid = nav.classList.contains('solid');  // halaman tanpa foto hero (404)
  function onScroll() { nav.classList.toggle('solid', alwaysSolid || window.scrollY > 60); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  var burger = $('#burger');
  burger.addEventListener('click', function () {
    var o = nav.classList.toggle('open'); burger.setAttribute('aria-expanded', o);
  });
  $$('.links a').forEach(function (a) { a.addEventListener('click', function () { nav.classList.remove('open'); burger.setAttribute('aria-expanded', false); }); });

  /* ---------- reveal ---------- */
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: .12, rootMargin: '0px 0px -40px 0px' });
    $$('.reveal').forEach(function (el, i) { el.style.transitionDelay = (i % 3) * 90 + 'ms'; io.observe(el); });
  } else { $$('.reveal').forEach(function (el) { el.classList.add('in'); }); }

  /* ---------- booking -> WhatsApp (beranda) ---------- */
  var inEl = $('#in'), outEl = $('#out'), guests = $('#guests'), room = $('#room');
  if (inEl) {
  function iso(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  var today = new Date(); inEl.min = iso(today); outEl.min = iso(today);
  inEl.addEventListener('change', function () {
    if (!inEl.value) return;
    var d = new Date(inEl.value + 'T00:00'); d.setDate(d.getDate() + 1);
    outEl.min = iso(d);
    if (!outEl.value || outEl.value <= inEl.value) outEl.value = iso(d);
  });
  function fmt(v) {
    var d = new Date(v + 'T00:00');
    return d.toLocaleDateString(lang === 'en' ? 'en-GB' : 'id-ID', { day: 'numeric', month: 'long', year: 'numeric' });
  }
  function open(text) { window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(text), '_blank', 'noopener'); }
  $('#bookForm').addEventListener('submit', function (e) {
    e.preventDefault();
    var bad = false;
    [inEl, outEl].forEach(function (el) { el.classList.remove('invalid'); if (!el.value) { el.parentNode.classList.add('invalid'); bad = true; } else el.parentNode.classList.remove('invalid'); });
    if (bad) return;
    var r = room.value, n = guests.value, msg;
    if (lang === 'en') {
      msg = 'Hello SunaRi Beach Resort, I would like to book:\n• Check-in: ' + fmt(inEl.value) + '\n• Check-out: ' + fmt(outEl.value) + '\n• Guests: ' + n + '\n• Room: ' + (r || 'not decided yet') + '\n\nIs it available? Thank you.';
    } else {
      msg = 'Halo SunaRi Beach Resort, saya ingin reservasi:\n• Check-in: ' + fmt(inEl.value) + '\n• Check-out: ' + fmt(outEl.value) + '\n• Jumlah tamu: ' + n + '\n• Kamar: ' + (r || 'belum menentukan') + '\n\nApakah tersedia? Terima kasih.';
    }
    open(msg);
  });
  [inEl, outEl].forEach(function (el) { el.addEventListener('change', function () { el.parentNode.classList.remove('invalid'); }); });

  /* shortcut links that preselect a room or open a prefilled chat */
  $$('[data-room]').forEach(function (a) { a.addEventListener('click', function () { room.value = a.dataset.room; }); });
  $$('[data-msg]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      var m = {
        dinner: { id: 'Halo SunaRi, saya ingin memesan Senja Dinner di Bajoy Beach Resto. Boleh info menu dan ketersediaannya?', en: 'Hello SunaRi, I would like to book a Sunset Dinner at Bajoy Beach Resto. Could you share the menu and availability?' },
        transfer: { id: 'Halo SunaRi, saya ingin menanyakan antar-jemput dan rute menuju resort.', en: 'Hello SunaRi, I would like to ask about transfers and the route to the resort.' }
      }[a.dataset.msg];
      open(m[lang]);
    });
  });

  }

  /* ---------- lightbox galeri kamar ---------- */
  var lb = $('#lb');
  if (lb) {
    var items = $$('.gal-item'), idx = 0, lbImg = $('img', lb), lbCap = $('figcaption', lb), lastFocus;
    function show(i) {
      idx = (i + items.length) % items.length;
      var it = items[idx];
      lbImg.src = it.dataset.full;
      lbImg.alt = lbCap.textContent = (lang === 'en' ? it.dataset.capEn : it.dataset.cap) + '  ·  ' + (idx + 1) + ' / ' + items.length;
    }
    function openLb(i) { lastFocus = document.activeElement; show(i); lb.hidden = false; document.body.style.overflow = 'hidden'; $('.lb-close', lb).focus(); }
    function closeLb() { lb.hidden = true; document.body.style.overflow = ''; lbImg.removeAttribute('src'); if (lastFocus) lastFocus.focus(); }
    items.forEach(function (it, i) { it.addEventListener('click', function () { openLb(i); }); });
    $('.lb-close', lb).addEventListener('click', closeLb);
    $('.lb-prev', lb).addEventListener('click', function () { show(idx - 1); });
    $('.lb-next', lb).addEventListener('click', function () { show(idx + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) closeLb(); });
    document.addEventListener('keydown', function (e) {
      if (lb.hidden) return;
      if (e.key === 'Escape') closeLb();
      else if (e.key === 'ArrowLeft') show(idx - 1);
      else if (e.key === 'ArrowRight') show(idx + 1);
    });
    var x0 = null;
    lb.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) {
      if (x0 == null) return;
      var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1));
    });
  }

  var yr = $('#yr'); if (yr) yr.textContent = new Date().getFullYear();
})();
