const {chromium}=require('playwright');const fs=require('fs');
const [,, vp, ...urls]=process.argv;const [w,h]=vp==='m'?[390,844]:vp==='t'?[820,1180]:[1440,900];
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:w,height:h}});
await ctx.addCookies([{name:'pe_consent',value:encodeURIComponent(JSON.stringify({s:0,m:0,v:1,t:1})),url:'http://localhost:8765'}]);
await ctx.route(/youtube|google|clarity|licdn/,r=>r.abort());
for(const u of urls){const p=await ctx.newPage();await p.goto('http://localhost:8765'+u,{waitUntil:'load'});await p.waitForTimeout(500);
 const H=await p.evaluate(()=>document.documentElement.scrollHeight);const dir='/home/claude/sh2/'+vp+u.replace(/\//g,'_');fs.mkdirSync(dir,{recursive:true});let i=0;
 for(let y=0;y<H;y+=h){await p.evaluate(y=>window.scrollTo(0,y),y);await p.waitForTimeout(700);await p.screenshot({path:dir+'/'+String(i++).padStart(3,'0')+'.png'});}
 await p.close();console.log(dir,i)}
await b.close()})();
