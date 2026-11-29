// Render setiap .t di file HTML -> PNG 2x (tajam). Usage: node social/render_ig.js social/<file>.html social/<folder>
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [html, outDir] = process.argv.slice(2).map(p => path.resolve(p)); fs.mkdirSync(outDir, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 2100 }, deviceScaleFactor: 2 });
  await p.goto('file://' + html); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; }))));
  const ids = await p.$$eval('.t', ts => ts.map(t => t.id));
  for (const id of ids) await p.locator('#' + id).screenshot({ path: path.join(outDir, id + '.png') });
  await b.close(); console.log(ids.length, 'slide ->', path.relative(process.cwd(), outDir));
})();
