// node output/2026-12-14-senja-minggu-lalu-tiktok/render.js  -> overlay/oNN.png (transparan, 1080x1920)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+path.join(__dirname,'overlay.html'));await p.evaluate(()=>document.fonts.ready);
await p.waitForFunction(()=>[...document.images].every(i=>i.complete));
const out=path.join(__dirname,'overlay');fs.mkdirSync(out,{recursive:true});
for(const el of await p.$$('.o')){await el.screenshot({path:path.join(out,(await el.getAttribute('id'))+'.png'),omitBackground:true})}
await b.close()})();
