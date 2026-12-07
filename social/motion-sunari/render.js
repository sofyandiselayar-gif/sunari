const { chromium } = require('playwright');
const path=require('path'), fs=require('fs');
(async()=>{
  const out=process.argv[2]||'frames'; fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto('file://'+path.resolve(__dirname,'wordmark.html'));
  console.log(JSON.stringify(await p.evaluate(()=>window.META)));
  const only=process.argv[3]?process.argv[3].split(',').map(Number):null;
  const N=300;
  for(let f=0;f<N;f++){
    if(only && !only.includes(f)) continue;
    const t=f/30;
    const data=await p.evaluate(t=>{draw(t);return document.getElementById('c').toDataURL('image/png').split(',')[1];},t);
    fs.writeFileSync(path.join(out,String(f).padStart(4,'0')+'.png'),Buffer.from(data,'base64'));
  }
  await b.close();
})();
