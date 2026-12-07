/* ===== Einwilligung (Cookie-Banner) und Tracking =====
   IDs eintragen, sobald vorhanden. Leere IDs = Dienst wird nicht geladen. */
window.PE_TRACKING = window.PE_TRACKING || {
  ga4: 'G-MT35ZKPKDP', // Google Analytics 4 (bestehende Property Pitch Experts)
  ads: 'AW-18617755302', // Google Ads Konto 741-116-2998 (ben@pitch-experts.com)
  adsLabels: { lead: 'DQ5uCL2HssYdEKbN0a1F', download: '6GUYCMCHssYdEKbN0a1F', purchase: 'In2WCLqHssYdEKbN0a1F' }, // Conversion-Labels aus Google Ads
  clarity: 'zoseu4v60l', // Microsoft Clarity Projekt „Pitch Experts Website“
  linkedin: '11481345', // LinkedIn Insight Tag Partner-ID (Werbekonto Pitch Experts 562507342)
  liConv: { lead: '', download: '', purchase: '' }, // LinkedIn Conversion-IDs (optional)
  cfBeacon: ''        // Cloudflare Web Analytics Token (ohne Cookies, läuft immer)
};
(function(){
  var T=window.PE_TRACKING, en=document.documentElement.lang==='en', KEY='pe_consent', VER=1;
  // Cloudflare Web Analytics: ohne Cookies, keine Einwilligung nötig
  if(T.cfBeacon){var cf=document.createElement('script');cf.defer=true;cf.src='https://static.cloudflareinsights.com/beacon.min.js';cf.setAttribute('data-cf-beacon',JSON.stringify({token:T.cfBeacon}));document.head.appendChild(cf)}
  function read(){try{var m=document.cookie.match(/(?:^|; )pe_consent=([^;]+)/);if(!m)return null;var c=JSON.parse(decodeURIComponent(m[1]));return c.v===VER?c:null}catch(e){return null}}
  function save(c){c.v=VER;c.t=Date.now();document.cookie=KEY+'='+encodeURIComponent(JSON.stringify(c))+';path=/;max-age='+(182*86400)+';SameSite=Lax'+(location.protocol==='https:'?';Secure':'')}
  window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}window.gtag=window.gtag||gtag;
  gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',functionality_storage:'granted',security_storage:'granted',wait_for_update:500});
  var loaded={};
  function load(src,cb){var s=document.createElement('script');s.async=true;s.src=src;if(cb)s.onload=cb;document.head.appendChild(s)}
  function apply(c){
    gtag('consent','update',{analytics_storage:c.s?'granted':'denied',ad_storage:c.m?'granted':'denied',ad_user_data:c.m?'granted':'denied',ad_personalization:c.m?'granted':'denied'});
    if((c.s&&T.ga4)||(c.m&&T.ads)){if(!loaded.gtag){loaded.gtag=1;load('https://www.googletagmanager.com/gtag/js?id='+(T.ga4||T.ads));gtag('js',new Date())}
      if(c.s&&T.ga4&&!loaded.ga4){loaded.ga4=1;gtag('config',T.ga4,{anonymize_ip:true})}
      if(c.m&&T.ads&&!loaded.ads){loaded.ads=1;gtag('config',T.ads)}}
    if(c.s&&T.clarity&&!loaded.clarity){loaded.clarity=1;(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src='https://www.clarity.ms/tag/'+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y)})(window,document,'clarity','script',T.clarity);window.clarity('consent')}
    if(c.m&&T.linkedin&&!loaded.li){loaded.li=1;window._linkedin_partner_id=T.linkedin;window._linkedin_data_partner_ids=[T.linkedin];window.lintrk=window.lintrk||function(a,b){window.lintrk.q.push([a,b])};window.lintrk.q=[];load('https://snap.licdn.com/li.lms-analytics/insight.min.js')}
    window.PE_CONSENT=c;
  }
  // Ereignisse für Analytics/Ads (werden nur gesendet, wenn die Dienste geladen sind)
  window.peTrack=function(name,params,conv){var c=window.PE_CONSENT||{};params=params||{};
    if(c.s&&T.ga4)gtag('event',name,params);
    if(c.m&&T.ads&&conv&&T.adsLabels[conv])gtag('event','conversion',Object.assign({send_to:T.ads+'/'+T.adsLabels[conv]},params.value?{value:params.value,currency:params.currency||'EUR'}:{}));
    if(c.m&&T.linkedin&&conv&&T.liConv&&T.liConv[conv]&&window.lintrk)try{window.lintrk('track',{conversion_id:+T.liConv[conv]})}catch(e){}
  };
  var L=en?{t:'Cookies and statistics',d:'We use necessary cookies to make the site work. With your consent, we also use Google Analytics, Microsoft Clarity, Google Ads and LinkedIn. This shows us which content helps and which ads work. You can change your choice at any time via “Cookie settings” at the bottom of every page.',more:'Privacy policy',href:'/en/privacy',acc:'Accept all',rej:'Reject',set:'Settings',save:'Save selection',nec:'Necessary',necd:'Needed for the site and to store your choice. Always active.',st:'Statistics',std:'Google Analytics and Microsoft Clarity: which pages are visited, where people click and scroll.',mk:'Marketing',mkd:'Google Ads and LinkedIn: measuring and targeting our ads.',link:'Cookie settings'}
    :{t:'Cookies und Statistik',d:'Wir nutzen notwendige Cookies, damit die Seite funktioniert. Mit deiner Zustimmung setzen wir außerdem Google Analytics, Microsoft Clarity, Google Ads und LinkedIn ein. So sehen wir, welche Inhalte helfen und welche Werbung wirkt. Deine Auswahl kannst du jederzeit unten auf jeder Seite unter „Cookie-Einstellungen“ ändern.',more:'Datenschutzerklärung',href:'/datenschutz',acc:'Alle akzeptieren',rej:'Ablehnen',set:'Einstellungen',save:'Auswahl speichern',nec:'Notwendig',necd:'Für den Betrieb der Seite und um deine Auswahl zu speichern. Immer aktiv.',st:'Statistik',std:'Google Analytics und Microsoft Clarity: welche Seiten besucht werden, wo geklickt und gescrollt wird.',mk:'Marketing',mkd:'Google Ads und LinkedIn: Erfolg unserer Anzeigen messen und Anzeigen ausspielen.',link:'Cookie-Einstellungen'};
  var css='.pe-cb{position:fixed;z-index:2147483000;left:16px;right:16px;bottom:16px;max-width:560px;margin-left:auto;background:#1B1B1E;color:#fff;border-radius:20px;padding:22px 22px 18px;box-shadow:0 16px 48px rgba(0,0,0,.35);font:400 15px/1.55 "Rethink Sans",system-ui,sans-serif}.pe-cb .pe-cb-h{margin:0 0 8px;font-size:19px!important;line-height:1.3;font-weight:600;letter-spacing:-.01em}.pe-cb p{margin:0 0 14px;color:rgba(255,255,255,.78)}.pe-cb a{color:#fff;text-decoration:underline}.pe-cb-b{display:flex;gap:10px;flex-wrap:wrap}.pe-cb-b button{flex:1 1 140px;height:46px;border-radius:999px;border:0;font:600 15px "Rethink Sans",system-ui,sans-serif;cursor:pointer}.pe-cb .acc,.pe-cb .rej{background:#FF5A1A;color:#fff}.pe-cb .set{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.35)}.pe-cb-o{display:none;margin:4px 0 14px;border-top:1px solid rgba(255,255,255,.14)}.pe-cb.open .pe-cb-o{display:block}.pe-cb-r{display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px solid rgba(255,255,255,.14)}.pe-cb-r input{margin-top:4px;width:18px;height:18px;accent-color:#FF5A1A;flex:none}.pe-cb-r b{display:block;font-weight:600}.pe-cb-r span{color:rgba(255,255,255,.7);font-size:14px}@media(max-width:600px){.pe-cb{left:8px;right:8px;bottom:8px;padding:16px 16px 10px;font-size:13.5px;line-height:1.5;max-height:calc(100vh - 16px);overflow:auto}.pe-cb .pe-cb-h{font-size:17px!important;margin-bottom:6px}.pe-cb-b{gap:8px}.pe-cb-b button{flex:1 1 40%;height:46px}.pe-cb-b .rej{order:1}.pe-cb-b .acc{order:2}.pe-cb-b .set{order:3;flex:1 1 100%;height:38px;border:0;text-decoration:underline;font-weight:500;font-size:14px}.pe-cb p{margin-bottom:12px}}';
  function show(open){
    var old=document.querySelector('.pe-cb');if(old)old.remove();
    var c=read()||{s:false,m:false};
    var st=document.getElementById('pe-cb-css');if(!st){st=document.createElement('style');st.id='pe-cb-css';st.textContent=css;document.head.appendChild(st)}
    var d=document.createElement('div');d.className='pe-cb'+(open?' open':'');d.setAttribute('role','dialog');d.setAttribute('aria-modal','false');d.setAttribute('aria-labelledby','pe-cb-t');
    d.innerHTML='<div class="pe-cb-h" id="pe-cb-t">'+L.t+'</div><p>'+L.d+' <a href="'+L.href+'">'+L.more+'</a></p>'+
      '<div class="pe-cb-o"><label class="pe-cb-r"><input type="checkbox" checked disabled><div><b>'+L.nec+'</b><span>'+L.necd+'</span></div></label>'+
      '<label class="pe-cb-r"><input type="checkbox" name="s"'+(c.s?' checked':'')+'><div><b>'+L.st+'</b><span>'+L.std+'</span></div></label>'+
      '<label class="pe-cb-r"><input type="checkbox" name="m"'+(c.m?' checked':'')+'><div><b>'+L.mk+'</b><span>'+L.mkd+'</span></div></label></div>'+
      '<div class="pe-cb-b"><button type="button" class="rej">'+L.rej+'</button><button type="button" class="set">'+(open?L.save:L.set)+'</button><button type="button" class="acc">'+L.acc+'</button></div>';
    document.body.appendChild(d);
    function done(s,m){var n={s:!!s,m:!!m};save(n);apply(n);d.remove()}
    d.querySelector('.acc').onclick=function(){done(1,1)};
    d.querySelector('.rej').onclick=function(){done(0,0)};
    d.querySelector('.set').onclick=function(){if(!d.classList.contains('open')){d.classList.add('open');this.textContent=L.save;return}done(d.querySelector('[name=s]').checked,d.querySelector('[name=m]').checked)};
  }
  window.peConsent=function(){show(true)};
  var c=read();if(c)apply(c);else{if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){show(false)});else show(false)}
  // Link „Cookie-Einstellungen“ im Footer neben Datenschutz
  function addLink(){document.querySelectorAll('a[href="/datenschutz"],a[href="/en/privacy"]').forEach(function(a){var p=a.parentElement;if(!p||p.querySelector('.pe-cl')||!/Impressum|Imprint/.test(p.textContent))return;var b=document.createElement('a');b.href='#';b.className='pe-cl';b.textContent=L.link;b.style.cssText=a.style.cssText;b.onclick=function(e){e.preventDefault();show(true)};p.appendChild(b)})}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',addLink);else addLink();
  // Standard-Ereignisse
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a,button');if(!a)return;var h=a.getAttribute('href')||'';
    if(/^mailto:/.test(h))window.peTrack('contact_email',{link_url:h});
    else if(/^tel:/.test(h))window.peTrack('contact_phone',{link_url:h});
    else if(a.classList.contains('btn')||a.classList.contains('kb-btn'))window.peTrack('cta_click',{cta_text:(a.textContent||'').trim().slice(0,60),page_path:location.pathname});
    if(/Kurs buchen|Book (this |the )?course/i.test(a.textContent||'')&&a.closest('aside'))window.peTrack('begin_checkout',{item_name:(document.querySelector('h1')||{}).textContent});
  },true);
  if(/[?&]buchung=ok/.test(location.search)){var pr={498:/slidewriting|data|daten|essentials|powerpoint-schulung/,649:/storyl|storyt/,249:/online/};var v=0;for(var k in pr)if(pr[k].test(location.pathname))v=+k;setTimeout(function(){window.peTrack('purchase',{value:v,currency:'EUR',item_name:(document.querySelector('h1')||{}).textContent},'purchase')},1500)}
})();

/* Pitch Experts – kleine Zusatzfunktionen der Live-Seite */
(function(){
  // Zähler "Kapital eingesammelt": zählt hoch, sobald er sichtbar ist
  document.querySelectorAll('.cnt').forEach(function(el){
    var target=parseInt((el.getAttribute('aria-label')||'').replace(/\D/g,''),10); if(!target) return;
    var fmt=function(n){return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g,'.')+' €'};
    el.classList.add('cnt-js'); el.textContent=fmt(0);
    var run=function(){var t0=null,dur=2200;function step(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/dur);var e=1-Math.pow(1-p,3);var v=target*e;v=p<1?Math.floor(v/100000)*100000:target;el.textContent=fmt(v);if(p<1)requestAnimationFrame(step)}requestAnimationFrame(step)};
    if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches){el.textContent=fmt(target);return}
    if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.disconnect();setTimeout(run,300)}})},{threshold:.4});io.observe(el)}else run();
  });
})();

(function(){
  // Balken unter horizontalen Wisch-Leisten (statt Pfeil-Buttons)
  var SEL='.sf-track,.hs,.uc-scroll,.svc-scroll,[style*="repeat(4"],[style*="repeat(3"]';
  function upd(el){var b=el._sb;if(!b)return;var sw=el.scrollWidth,cw=el.clientWidth;var t=b.firstChild;t.style.width=Math.max(12,cw/sw*100)+'%';t.style.left=(el.scrollLeft/sw*100)+'%'}
  function scan(){document.querySelectorAll(SEL).forEach(function(el){
    var cs=getComputedStyle(el);var can=(cs.overflowX==='auto'||cs.overflowX==='scroll')&&el.scrollWidth>el.clientWidth+8;
    if(can&&!el._sb){var b=document.createElement('div');b.className='pe-sb';b.setAttribute('aria-hidden','true');b.appendChild(document.createElement('i'));el.insertAdjacentElement('afterend',b);el._sb=b;el.classList.add('pe-sc');
      el.addEventListener('scroll',function(){upd(el)},{passive:true});
      var down=false,sx=0,sl=0,moved=false;
      el.addEventListener('mousedown',function(e){down=true;moved=false;sx=e.pageX;sl=el.scrollLeft});
      window.addEventListener('mousemove',function(e){if(!down)return;var d=e.pageX-sx;if(Math.abs(d)>5){moved=true;el.style.scrollSnapType='none';el.scrollLeft=sl-d;e.preventDefault()}});
      window.addEventListener('mouseup',function(){if(down){down=false;el.style.scrollSnapType=''}});
      el.addEventListener('click',function(e){if(moved){e.preventDefault();e.stopPropagation();moved=false}},true);
      el.addEventListener('dragstart',function(e){e.preventDefault()});
    }
    if(el._sb){el._sb.style.display=can?'':'none';upd(el)}
  })}
  var tm;function later(){clearTimeout(tm);tm=setTimeout(scan,150)}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',scan);else scan();
  window.addEventListener('load',scan);window.addEventListener('resize',later);setTimeout(scan,1500);
})();

(function(){
  // Kontaktformular: Themenwahl, Zusatzfelder, Versand
  var f=document.querySelector('form.cf'); if(!f) return;
  var q=new URLSearchParams(location.search);
  function topic(){var r=f.querySelector('input[name=thema]:checked');return r?r.value:''}
  function sync(){var t=topic();f.querySelectorAll('.cf-cond').forEach(function(g){var on=g.getAttribute('data-for')===t;g.hidden=!on;g.querySelectorAll('input,select,textarea').forEach(function(e){e.disabled=!on})});
    var b=f.querySelector('.cf-btn');b.textContent=t==='kurs'?f.dataset.sendkurs:f.dataset.send;
    var co=f.querySelector('.cf-colabel'),ci=f.querySelector('[name=unternehmen]');co.textContent=f.dataset.co;ci.removeAttribute('data-req')}
  var want=q.get('thema')||q.get('topic');var first=f.querySelector('input[name=thema][value="'+(want||'')+'"]')||f.querySelector('input[name=thema]:checked')||f.querySelector('input[name=thema][value=sonstiges]');first.checked=true;
  f.querySelectorAll('input[name=thema]').forEach(function(r){r.addEventListener('change',sync)});sync();
  ['kurs','termin','umfang'].forEach(function(k){var v=q.get(k);if(!v)return;var e=f.querySelector('[name='+k+']');if(!e)return;if(e.tagName==='SELECT'){[].forEach.call(e.options,function(o){if(o.textContent.trim().toLowerCase()===v.trim().toLowerCase())e.value=o.value})}else e.value=v});
  f.addEventListener('input',function(e){e.target.classList&&e.target.classList.remove('cf-bad');var c=e.target.closest&&e.target.closest('.cf-check');c&&c.classList.remove('cf-bad')});
  f.addEventListener('submit',function(ev){ev.preventDefault();var msg=f.querySelector('.cf-msg');msg.hidden=true;var bad=0;
    f.querySelectorAll('[data-req]').forEach(function(e){if(e.disabled)return;var ok=e.type==='checkbox'?e.checked:(e.value.trim()!==''&&(e.type!=='email'||/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e.value.trim())));var box=e.type==='checkbox'?e.closest('.cf-check'):e;box.classList.toggle('cf-bad',!ok);if(!ok)bad++});
    if(bad){msg.textContent=f.dataset.req;msg.hidden=false;var fb=f.querySelector('.cf-bad');fb&&fb.scrollIntoView({block:'center',behavior:'smooth'});return}
    var data={lang:f.dataset.lang,seite:location.pathname,herkunft:document.referrer||''};new FormData(f).forEach(function(v,k){data[k]=v});
    var labels={};f.querySelectorAll('label.cf-l').forEach(function(l){var e=l.querySelector('[name]');if(e&&!e.disabled)labels[e.name]=(l.firstChild.textContent||l.textContent).replace('*','').trim()});data._labels=labels;
    var tr=f.querySelector('input[name=thema]:checked');data.thema_label=tr?tr.nextElementSibling.textContent:'';
    var b=f.querySelector('.cf-btn');b.disabled=true;b.textContent=f.dataset.sending;
    fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)}).then(function(r){return r.json().catch(function(){return {ok:false}})}).then(function(r){if(!r.ok)throw 0;window.peTrack&&window.peTrack('generate_lead',{lead_type:data.thema||'kontakt'},'lead');f.hidden=true;var ok=document.querySelector('.cf-ok');ok.hidden=false;ok.scrollIntoView({block:'center',behavior:'smooth'})}).catch(function(){msg.textContent=f.dataset.err;msg.hidden=false;b.disabled=false;sync()});
  });
})();

(function(){
  // Kursseiten: Terminwahl und Buchungslink
  var radios=[].slice.call(document.querySelectorAll('input[type=radio][name=termin]'));
  var en=document.documentElement.lang==='en';var contact=en?'/en/contact':'/kontakt';
  var h1=document.querySelector('h1');var kurs=h1?h1.textContent.trim():'';
  var placeholder=radios.length&&radios.every(function(r){return /\[(Datum|Date)/.test(r.closest('label').textContent)});
  if(radios.length){var fs=radios[0].closest('fieldset');
    if(placeholder){fs.innerHTML='<p style="margin:0;font-size:15px;line-height:1.5;color:rgba(27,27,30,.72)">'+(en?'Dates on request. Tell us when suits you and we will send you the next dates.':'Termine auf Anfrage. Sag uns, wann es dir passt, wir schicken dir die nächsten Termine.')+'</p>';radios=[]}
    else{var paint=function(){radios.forEach(function(r){r.closest('label').style.borderColor=r.checked?'#FF5A1A':'rgba(27,27,30,0.2)'})};radios.forEach(function(r,i){r.checked=i===0;r.addEventListener('change',paint)});paint();
      fetch('/api/plaetze').then(function(x){return x.json()}).then(function(j){if(!j||!j.frei)return;var k=kurs.toLowerCase();
        radios.forEach(function(r){var lab=r.closest('label'),sp=lab.querySelector('span span');if(!sp)return;var d=sp.textContent.trim().toLowerCase();
          Object.keys(j.frei).forEach(function(key){var e=j.frei[key];if(e.frei==null)return;if(e.datum.map(function(x){return x.toLowerCase()}).indexOf(d)<0)return;if(!e.kurs.some(function(x){x=x.toLowerCase();return k.indexOf(x)>=0||x.indexOf(k)>=0}))return;
            var note=document.createElement('span');note.style.cssText='display:block;font-size:13px;color:#FF5A1A;margin-top:2px';
            if(e.frei<=0){r.disabled=true;r.checked=false;lab.style.opacity='.45';lab.style.cursor='not-allowed';note.textContent=en?'Fully booked':'Ausgebucht';sp.parentNode.appendChild(note)}
            else if(e.frei<=5){note.textContent=en?('Only '+e.frei+' places left'):('Noch '+e.frei+' Plätze frei');sp.parentNode.appendChild(note)}})});
        if(!radios.some(function(r){return r.checked})){var f=radios.filter(function(r){return !r.disabled})[0];if(f)f.checked=true}paint()}).catch(function(){})}
    var aside=fs.closest('aside')||fs.parentElement;
    aside.querySelectorAll('a').forEach(function(a){var t=a.textContent;var full=/Kurs buchen|Book (the|this|a)? ?course|Book course/i.test(t),mod=/Einzelmodul|single module/i.test(t);if(!full&&!mod)return;
      a.addEventListener('click',function(e){e.preventDefault();var r=radios.filter(function(x){return x.checked})[0];var termin=r?r.closest('label').querySelector('span span').textContent.trim():'';var p=new URLSearchParams({thema:'kurs',kurs:kurs,umfang:mod?(en?'Single module':'Einzelmodul'):(en?'Full course':'Ganzer Kurs')});if(termin)p.set('termin',termin);var fallback=function(){location.href=contact+'?'+p.toString()};
      if(mod||!termin||a.dataset.busy)return mod||!termin?fallback():0;a.dataset.busy='1';a.style.opacity='.6';
      fetch('/api/checkout',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kurs:kurs,termin:termin,lang:en?'en':'de'})}).then(function(x){return x.json()}).then(function(j){if(j&&j.ok&&j.url)location.href=j.url;else throw 0}).catch(function(){a.dataset.busy='';a.style.opacity='';fallback()})})});
    aside.querySelectorAll('a').forEach(function(a){if(/Firmenseminar|company|team/i.test(a.textContent)&&!/buchen|book/i.test(a.textContent))a.href=contact+'?thema=training'});
  }
  // sticky Buchungsleiste unten
  document.querySelectorAll('a').forEach(function(a){if(/^(Kurs buchen|Book (this |the )?course)$/i.test(a.textContent.trim())&&!a.closest('aside')){var tgt=radios.length?radios[0].closest('aside')||radios[0].closest('fieldset'):null;if(tgt)a.addEventListener('click',function(e){e.preventDefault();tgt.scrollIntoView({behavior:'smooth',block:'center'})});else a.href=contact+'?thema=kurs&kurs='+encodeURIComponent(kurs)}});
  // Rückkehr von Stripe
  if(/[?&]buchung=ok/.test(location.search)){var n=document.createElement('div');n.setAttribute('role','status');n.style.cssText='position:fixed;left:50%;top:96px;transform:translateX(-50%);z-index:100;max-width:560px;width:calc(100% - 32px);box-sizing:border-box;background:#1B1B1E;color:#fff;border-radius:16px;padding:18px 22px;font:500 16px/1.5 "Rethink Sans",sans-serif;box-shadow:0 12px 40px rgba(0,0,0,.25)';n.textContent=en?'Thank you for your booking. You will receive the Teams links and the calendar file by email in a few minutes.':'Danke für deine Buchung. Die Teams-Links und die Kalenderdatei bekommst du in ein paar Minuten per E-Mail.';var x=document.createElement('button');x.textContent='×';x.setAttribute('aria-label',en?'Close':'Schließen');x.style.cssText='position:absolute;right:10px;top:6px;background:none;border:0;color:#fff;font-size:22px;cursor:pointer';x.onclick=function(){n.remove()};n.appendChild(x);document.body.appendChild(n);history.replaceState(null,'',location.pathname)}
})();

(function(){
  // Use-Case-Übersicht: Filter-Reiter
  var data=window.__peTabs;var tabs=[].slice.call(document.querySelectorAll('[role=tablist] [role=tab]'));if(!data||!tabs.length)return;
  var list=tabs[0].closest('[role=tablist]').nextElementSibling;var cards=[].slice.call(list.querySelectorAll(':scope > a'));
  var sel=tabs.filter(function(t){return t.getAttribute('aria-selected')==='true'})[0]||tabs[0];var other=tabs.filter(function(t){return t!==sel})[0]||sel;
  var on={b:sel.style.borderBottom,c:sel.style.color},off={b:other.style.borderBottom,c:other.style.color};
  function pick(t){var hrefs=data[t.textContent.trim()]||[];tabs.forEach(function(x){var s=x===t;x.setAttribute('aria-selected',s?'true':'false');x.style.borderBottom=s?on.b:off.b;x.style.color=s?on.c:off.c});
    cards.forEach(function(c){c.style.display=hrefs.indexOf(c.getAttribute('href'))>-1?'':'none'})}
  tabs.forEach(function(t){t.addEventListener('click',function(){pick(t)})});
})();

(function(){
  // Kostenlose Vorlagen: Formular an /api/download, Einwilligung, Rückmeldung
  var en=document.documentElement.lang==='en';
  document.querySelectorAll('.dl-f').forEach(function(f){
    if(f.querySelector('[name=newsletter]'))return;
    var l=document.createElement('label');l.className='dl-nl';l.style.cssText='display:flex;gap:10px;align-items:flex-start;font-size:13px;line-height:1.45;color:inherit;opacity:.75;cursor:pointer;margin:2px 0 4px';
    l.innerHTML='<input type="checkbox" name="newsletter" style="margin-top:2px;accent-color:#FF5A1A;flex:none"><span>'+(en?'Yes, send me slide tips, new templates and course dates by email. You can unsubscribe at any time.':'Ja, schickt mir Folien-Tipps, neue Vorlagen und Kurstermine per E-Mail. Abmeldung jederzeit möglich.')+'</span>';
    var hp=document.createElement('input');hp.type='text';hp.name='website';hp.tabIndex=-1;hp.autocomplete='off';hp.setAttribute('aria-hidden','true');hp.style.cssText='position:absolute;left:-9999px;width:1px;height:1px;opacity:0';
    var b=f.querySelector('.dl-b');f.insertBefore(l,b);f.appendChild(hp);var ds=document.createElement('p');ds.className='dl-ds';ds.style.cssText='margin:6px 0 0;font-size:12.5px;line-height:1.45;opacity:.65';ds.innerHTML=en?'How we handle your data: <a href="/en/privacy" style="color:inherit">privacy policy</a>.':'So gehen wir mit deinen Daten um: <a href="/datenschutz" style="color:inherit">Datenschutzerklärung</a>.';f.appendChild(ds);
  });
  document.querySelectorAll('.dl p, .dl div').forEach(function(p){if(p.children.length===0&&/Abmeldung jederzeit möglich\.$|unsubscribe at any time\.$/.test(p.textContent.trim())&&!p.closest('.dl-nl'))p.textContent=p.textContent.replace(/ ?Abmeldung jederzeit möglich\./,'').replace(/ ?You can unsubscribe at any time\./,'')});
  document.addEventListener('submit',function(e){
    var f=e.target.closest&&e.target.closest('.dl-f');if(!f)return;
    e.preventDefault();e.stopPropagation();
    if(!f.checkValidity()){f.reportValidity();return}
    var b=f.querySelector('.dl-b');if(b.disabled)return;b.disabled=true;b.style.opacity='.6';
    var g=function(n){var x=f.querySelector('[name='+n+']');return x?(x.type==='checkbox'?x.checked:x.value):''};
    var data={vorname:g('vorname'),email:g('email'),firma:g('firma'),position:g('position'),vorlage:g('vorlage')||(document.querySelector('[data-tb]')||{dataset:{}}).dataset.tb,newsletter:g('newsletter'),website:g('website'),lang:en?'en':'de',herkunft:(document.referrer||'')+' -> '+location.pathname+location.search};
    fetch('/api/download',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)}).then(function(r){return r.json().catch(function(){return{ok:false}})}).then(function(r){
      b.disabled=false;b.style.opacity='';if(!r.ok)throw 0;window.peTrack&&window.peTrack('generate_lead',{lead_type:'download',item_name:data.vorlage},'download');f.closest('.dl').classList.add('dl-done');
    }).catch(function(){b.disabled=false;b.style.opacity='';var m=f.querySelector('.dl-err');if(!m){m=document.createElement('p');m.className='dl-err';m.style.cssText='margin:6px 0 0;font-size:13px;color:#FF5A1A';f.appendChild(m)}m.textContent=en?'That did not work. Please try again or write to hello@pitch-experts.com.':'Das hat nicht geklappt. Bitte versuch es noch einmal oder schreib an hello@pitch-experts.com.'});
  },true);
  // Rückkehr aus der Bestätigungsmail
  var q=new URLSearchParams(location.search);var st=q.get('download');if(!st)return;
  var n=document.createElement('div');n.setAttribute('role','status');n.style.cssText='position:fixed;left:50%;top:96px;transform:translateX(-50%);z-index:100;max-width:560px;width:calc(100% - 32px);box-sizing:border-box;background:#1B1B1E;color:#fff;border-radius:16px;padding:18px 44px 18px 22px;font:500 16px/1.5 "Rethink Sans",sans-serif;box-shadow:0 12px 40px rgba(0,0,0,.25)';
  if(st==='ok'&&q.get('dl')){n.innerHTML='<div>'+(en?'Thanks for confirming. Your download starts now. We have also sent you the link by email.':'Danke für die Bestätigung. Dein Download startet jetzt. Den Link haben wir dir auch per E-Mail geschickt.')+'</div><a href="" style="display:inline-block;margin-top:10px;color:#FF5A1A;font-weight:600;text-decoration:none">'+(en?'Start download manually →':'Download manuell starten →')+'</a>';n.querySelector('a').href=q.get('dl');setTimeout(function(){location.href=q.get('dl')},800)}
  else n.textContent=en?'This confirmation link has expired. Please request the template again.':'Dieser Bestätigungslink ist abgelaufen. Bitte fordere die Vorlage noch einmal an.';
  var x=document.createElement('button');x.textContent='×';x.setAttribute('aria-label',en?'Close':'Schließen');x.style.cssText='position:absolute;right:10px;top:6px;background:none;border:0;color:#fff;font-size:22px;cursor:pointer';x.onclick=function(){n.remove()};n.appendChild(x);document.body.appendChild(n);history.replaceState(null,'',location.pathname);
})();
/* YouTube erst nach Klick laden */
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.yt-play');if(!b)return;var f=b.parentNode.querySelector('iframe[data-yt-src]');if(f){f.src=f.getAttribute('data-yt-src');f.removeAttribute('data-yt-src')}b.remove()});
/* Mobil: kleine Textlinks bekommen eine größere Tippfläche */
(function(){if(!window.matchMedia||!matchMedia('(max-width:820px)').matches)return;var run=function(){document.querySelectorAll('a,button').forEach(function(e){if(e.closest('p,li,footer,nav,label,.pe-cb'))return;var r=e.getBoundingClientRect();if(r.height>0&&r.height<32&&e.textContent.trim()){var cs=getComputedStyle(e);if(cs.display==='inline')e.style.display='inline-block';var mt=parseFloat(cs.marginTop)||0,mb=parseFloat(cs.marginBottom)||0;e.style.paddingTop='10px';e.style.paddingBottom='10px';e.style.marginTop=(mt-10)+'px';e.style.marginBottom=(mb-10)+'px'}})};if(document.readyState==='complete')run();else window.addEventListener('load',run)})();

/* Sprachhinweis: zeigt Besuchern mit anderer Browsersprache einen Link zur passenden Fassung. Keine automatische Umleitung (SEO). */
(function(){
  try{
    var KEY='pe_lang_hint', html=document.documentElement, en=html.lang==='en';
    try{if(localStorage.getItem(KEY))return}catch(e){}
    if(/bot|crawl|spider|slurp|lighthouse|headless/i.test(navigator.userAgent)||navigator.webdriver)return;
    var langs=(navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||'']).map(function(l){return String(l).toLowerCase()});
    var first=langs[0]||'', wantsDe=first.indexOf('de')===0;
    if(en===!wantsDe)return; // Browser passt zur Seite
    var alt=document.querySelector('link[rel="alternate"][hreflang="'+(en?'de':'en')+'"]');
    if(!alt)return;
    var href=alt.getAttribute('href'); try{var u=new URL(href,location.href);if(u.pathname.replace(/\/$/,'')===location.pathname.replace(/\/$/,''))return;href=u.pathname+location.search+location.hash}catch(e){}
    var t=en?{m:'Diese Seite gibt es auch auf Deutsch.',a:'Auf Deutsch lesen',x:'Hinweis schließen'}:{m:'This page is also available in English.',a:'Switch to English',x:'Close'};
    var st=document.createElement('style');
    st.textContent='.pe-lh{position:absolute;left:50%;transform:translateX(-50%);top:96px;z-index:59;display:flex;align-items:center;justify-content:center;gap:14px;flex-wrap:wrap;width:max-content;max-width:calc(100% - 32px);box-sizing:border-box;background:#F3F3E9;color:#1B1B1E;font:400 15px/1.4 "Rethink Sans",system-ui,sans-serif;padding:12px 52px 12px 20px;border-radius:999px;box-shadow:0 12px 32px rgba(0,0,0,.28);text-align:center}.pe-lh a{color:#1B1B1E;font-weight:600;text-decoration:underline;text-underline-offset:3px}.pe-lh a:hover{color:#FF5A1A}.pe-lh button{position:absolute;right:10px;top:50%;transform:translateY(-50%);width:36px;height:36px;border:0;border-radius:50%;background:transparent;color:#1B1B1E;font-size:22px;line-height:1;cursor:pointer}.pe-lh button:hover{background:rgba(27,27,30,.08)}@media(max-width:767px){.pe-lh{font-size:14px;gap:4px 10px;padding:10px 46px 10px 18px;border-radius:20px}}';
    document.head.appendChild(st);
    var b=document.createElement('div'); b.className='pe-lh'; b.setAttribute('role','region'); b.setAttribute('aria-label',en?'Sprache':'Language');
    b.innerHTML='<span>'+t.m+'</span><a href="'+href+'" hreflang="'+(en?'de':'en')+'">'+t.a+' →</a><button type="button" aria-label="'+t.x+'">×</button>';
    function remember(){try{localStorage.setItem(KEY,'1')}catch(e){}}
    b.querySelector('a').addEventListener('click',remember);
    b.querySelector('button').addEventListener('click',function(){remember();b.remove()});
    // Wer selbst über die Flaggen wechselt, hat seine Sprache gewählt
    document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[aria-label="English"],a[aria-label="Deutsch"]');if(a&&!b.contains(a)&&a.closest('.nv-wrap,.nv-mob'))remember()},true);
    var place=function(){var n=document.querySelector('.nv-bar');var y=n?n.getBoundingClientRect().bottom:84;b.style.top=Math.max(12,Math.round(y+12+(window.scrollY||0)))+'px'};var go=function(){document.body.appendChild(b);place();setTimeout(place,300)};
    if(document.body)go();else document.addEventListener('DOMContentLoaded',go);
  }catch(e){}
})();
