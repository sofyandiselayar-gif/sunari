// Ekstrak foto & ilustrasi poster ke snorkeling/foto/. Usage: node snorkeling/extract.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1620 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'poster.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  const out = n => path.join(__dirname, 'foto', n);
  // foto hero tanpa overlay/teks
  await p.addStyleTag({ content: '#poster>*:not(.hero){display:none!important}.hero:after{display:none!important}#poster{background:none}' });
  await p.locator('.hero').screenshot({ path: out('01-hero-snorkeling.png') });
  await p.reload(); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  const names = ['02-thumb-snorkeling', '03-thumb-tur-pulau', '04-thumb-pasir-timbul', '05-thumb-senja'];
  await p.addStyleTag({ content: '.t:after,.t span{display:none!important}' });
  const ts = await p.$$('.t'); for (let i = 0; i < ts.length; i++) await ts[i].screenshot({ path: out(names[i] + '.png') });
  // ilustrasi alat transparan
  await p.addStyleTag({ content: '#poster>*:not(.gear){display:none!important}#poster{background:none!important}body{background:none}.gear{left:0!important;top:0!important}' });
  await p.locator('.gear').screenshot({ path: out('06-ilustrasi-alat-snorkeling.png'), omitBackground: true });
  await b.close(); console.log('ok');
})();
