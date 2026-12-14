// node output/2026-12-14-senja-minggu-lalu-carousel/render.js [dsf=2]
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const dsf=+process.argv[2]||2;const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:dsf});
await p.goto('file://'+path.join(__dirname,'carousel.html'));await p.evaluate(()=>document.fonts.ready);
await p.waitForFunction(()=>[...document.images].every(i=>i.complete));
const out=path.join(__dirname,dsf>1?'png':'preview');fs.mkdirSync(out,{recursive:true});
for(const el of await p.$$('.s')){const id=await el.getAttribute('id');await el.screenshot({path:path.join(out,`feed_${id.slice(1)}.png`)})}
await b.close()})();
