const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/story.html',{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:process.argv[2]});await b.close()})()
