// Potong panorama carousel (10 slide 4:5) & grid profil (9 postingan 3:4).
// Nomor grid = urutan unggah: grid-1 kanan bawah, grid-9 kiri atas.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const out = path.join(__dirname, 'senja-2026/bersambung'); fs.mkdirSync(out, { recursive: true });
  const p = await b.newPage({ viewport: { width: 10800, height: 1350 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'senja_2026_bersambung.html'));
  const q = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await q.goto(p.url()); await p.close();
  await q.evaluate(() => { document.body.style.cssText = 'margin:0;overflow:hidden;background:#0d0a09'; });
  const potong = async (id, x, y, h, nama) => {
    await q.evaluate(([id, x, y]) => { for (const s of document.querySelectorAll('.s')) s.style.display = s.id === id ? 'block' : 'none';
      const s = document.getElementById(id); s.style.position = 'absolute'; s.style.left = -x + 'px'; s.style.top = -y + 'px'; }, [id, x, y]);
    await q.evaluate(() => Promise.all([...document.images].map(i => i.decode().catch(() => {}))));
    await q.screenshot({ path: path.join(out, nama + '.jpg'), type: 'jpeg', quality: 88, clip: { x: 0, y: 0, width: 1080, height: h } });
  };
  const mau = n => !process.argv[2] || process.argv[2] === n; // opsional: carousel | grid | teks | story
  if (mau('story')) for (let i = 0; i < 10; i++) await potong('story', i * 1080, 0, 1920, `story-${String(i + 1).padStart(2, '0')}`);
  if (mau('teks')) for (let i = 0; i < 11; i++) await potong('teks', i * 1080, 0, 1350, `teks-carousel-${String(i + 1).padStart(2, '0')}`);
  if (mau('carousel')) for (let i = 0; i < 10; i++) await potong('carousel', i * 1080, 0, 1350, `carousel-${String(i + 1).padStart(2, '0')}`);
  if (mau('grid')) for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) await potong('grid', c * 1080, r * 1440, 1440, `grid-${9 - (r * 3 + c)}`);
  await b.close();
})();
