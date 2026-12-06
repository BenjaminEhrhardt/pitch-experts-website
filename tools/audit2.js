const {chromium}=require('playwright');const fs=require('fs');
const urls=[...fs.readFileSync('site/sitemap.xml','utf8').matchAll(/<loc>([^<]*)<\/loc>/g)].map(m=>m[1].replace('https://www.pitch-experts.com','')||'/');
(async()=>{const b=await chromium.launch();const out=[];
for(const [w,h,n] of [[1440,900,'D'],[820,1180,'T'],[390,844,'M']]){
 const ctx=await b.newContext({viewport:{width:w,height:h}});
 await ctx.addCookies([{name:'pe_consent',value:encodeURIComponent(JSON.stringify({s:0,m:0,v:1,t:1})),url:'http://localhost:8765'}]);
 await ctx.route(/youtube|google|clarity|licdn|cloudflareinsights/,r=>r.abort());
 const pool=[...urls];
 await Promise.all([0,1,2,3].map(async()=>{const p=await ctx.newPage();let errs=[];p.on('pageerror',e=>errs.push('JS:'+e.message.slice(0,120)));p.on('console',m=>{if(m.type()==='error'&&!/ERR_FAILED|net::/.test(m.text()))errs.push('C:'+m.text().slice(0,120))});p.on('response',r=>{if(r.status()>=400&&r.url().includes('localhost'))errs.push(r.status()+' '+r.url().replace('http://localhost:8765',''))});
  while(pool.length){const u=pool.shift();errs=[];
   try{await p.goto('http://localhost:8765'+(u.endsWith('/')?u:u+'/'),{waitUntil:'load',timeout:30000});await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,25))}window.scrollTo(0,0)});await p.waitForTimeout(250);
   const r=await p.evaluate(()=>{const vw=document.documentElement.clientWidth;const o={};
     o.overflow=document.documentElement.scrollWidth-vw;
     o.imgs=[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.getAttribute('src')).map(i=>i.getAttribute('src')).slice(0,5);
     const wide=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width>0&&r.right>vw+4&&r.left<vw&&!e.closest('.pe-sc,.hs,.uc-scroll,.cf,[style*="overflow-x"],[style*="overflow: hidden"],[style*="overflow:hidden"]')){let p=e.parentElement,clip=false;while(p&&p!==document.body){const s=getComputedStyle(p);if(/hidden|auto|scroll|clip/.test(s.overflowX)){clip=true;break}p=p.parentElement}if(!clip)wide.push(e.tagName+'.'+(e.className||'').toString().slice(0,20))}});o.wide=wide.slice(0,3);
     o.small=[...document.querySelectorAll('p,li,span,a,td')].filter(e=>e.children.length===0&&e.textContent.trim().length>20&&e.getBoundingClientRect().width>0&&parseFloat(getComputedStyle(e).fontSize)<12).length;
     o.tap=vw<500?[...document.querySelectorAll('a,button')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&(r.height<28)&&e.textContent.trim().length>0&&!e.closest('p,li,footer')}).map(e=>e.textContent.trim().slice(0,25)+':'+Math.round(e.getBoundingClientRect().height)).slice(0,4):[];
     o.h=[...document.querySelectorAll('h1,h2,h3,h4')].map(e=>e.tagName[1]).join('');
     o.emptyLinks=[...document.querySelectorAll('a')].filter(a=>!a.textContent.trim()&&!a.querySelector('img,svg')&&!a.getAttribute('aria-label')).length;
     o.noLabel=[...document.querySelectorAll('a,button')].filter(a=>!a.textContent.trim()&&!a.getAttribute('aria-label')&&!a.querySelector('img[alt]:not([alt=""])')).length;
     return o});
   const fl=[];if(r.overflow>2)fl.push('overflow '+r.overflow+' '+r.wide.join(','));if(r.imgs.length)fl.push('img kaputt '+r.imgs.join(','));if(errs.length)fl.push([...new Set(errs)].slice(0,3).join(' | '));if(r.small)fl.push('Schrift<12px: '+r.small);if(r.tap.length)fl.push('tap klein: '+r.tap.join(', '));if(n==='D'){if(/^[^1]*$/.test(r.h))fl.push('kein h1');const m=r.h.match(/13|24|14/);if(m)fl.push('Überschriften-Sprung '+m[0]+' in '+r.h.slice(0,30));if(r.noLabel)fl.push('Link/Button ohne Namen: '+r.noLabel)}
   if(fl.length)out.push(n+' '+u+' :: '+fl.join(' ;; '));}catch(e){out.push(n+' '+u+' :: FEHLER '+e.message.slice(0,80))}}
  await p.close()}));await ctx.close();}
await b.close();fs.writeFileSync('/home/claude/audit2.txt',out.sort().join('\n'));console.log(out.length)})();
