const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:2});
await p.goto('file://'+path.join(__dirname,'story.html'));await p.evaluate(()=>document.fonts.ready);
await p.locator('.s').screenshot({path:path.join(__dirname,'story.png')});await b.close()})();
