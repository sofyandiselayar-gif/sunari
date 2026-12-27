// Render sampul highlight Senja 2026 (1080x1920).
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const d = path.join(__dirname, 'senja-2026');
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(d, 'highlight-senja-2026.html')); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(d, 'highlight-senja-2026.png') }); await b.close();
})();
