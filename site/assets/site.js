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
    var co=f.querySelector('.cf-colabel'),ci=f.querySelector('[name=unternehmen]');if(t==='kurs'){co.textContent=f.dataset.coreq;ci.setAttribute('data-req','')}else{co.textContent=f.dataset.co;ci.removeAttribute('data-req')}}
  var want=q.get('thema')||q.get('topic');var first=f.querySelector('input[name=thema][value="'+(want||'')+'"]')||f.querySelector('input[name=thema][value=sonstiges]');first.checked=true;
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
    fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)}).then(function(r){return r.json().catch(function(){return {ok:false}})}).then(function(r){if(!r.ok)throw 0;f.hidden=true;var ok=document.querySelector('.cf-ok');ok.hidden=false;ok.scrollIntoView({block:'center',behavior:'smooth'})}).catch(function(){msg.textContent=f.dataset.err;msg.hidden=false;b.disabled=false;sync()});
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
    else{var paint=function(){radios.forEach(function(r){r.closest('label').style.borderColor=r.checked?'#FF5A1A':'rgba(27,27,30,0.2)'})};radios.forEach(function(r,i){r.checked=i===0;r.addEventListener('change',paint)});paint()}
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
    var b=f.querySelector('.dl-b');f.insertBefore(l,b);f.appendChild(hp);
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
      b.disabled=false;b.style.opacity='';if(!r.ok)throw 0;f.closest('.dl').classList.add('dl-done');
    }).catch(function(){b.disabled=false;b.style.opacity='';var m=f.querySelector('.dl-err');if(!m){m=document.createElement('p');m.className='dl-err';m.style.cssText='margin:6px 0 0;font-size:13px;color:#FF5A1A';f.appendChild(m)}m.textContent=en?'That did not work. Please try again or write to hello@pitch-experts.com.':'Das hat nicht geklappt. Bitte versuch es noch einmal oder schreib an hello@pitch-experts.com.'});
  },true);
  // Rückkehr aus der Bestätigungsmail
  var q=new URLSearchParams(location.search);var st=q.get('download');if(!st)return;
  var n=document.createElement('div');n.setAttribute('role','status');n.style.cssText='position:fixed;left:50%;top:96px;transform:translateX(-50%);z-index:100;max-width:560px;width:calc(100% - 32px);box-sizing:border-box;background:#1B1B1E;color:#fff;border-radius:16px;padding:18px 44px 18px 22px;font:500 16px/1.5 "Rethink Sans",sans-serif;box-shadow:0 12px 40px rgba(0,0,0,.25)';
  if(st==='ok'&&q.get('dl')){n.innerHTML='<div>'+(en?'Thanks for confirming. Your download starts now. We have also sent you the link by email.':'Danke für die Bestätigung. Dein Download startet jetzt. Den Link haben wir dir auch per E-Mail geschickt.')+'</div><a href="" style="display:inline-block;margin-top:10px;color:#FF5A1A;font-weight:600;text-decoration:none">'+(en?'Start download manually →':'Download manuell starten →')+'</a>';n.querySelector('a').href=q.get('dl');setTimeout(function(){location.href=q.get('dl')},800)}
  else n.textContent=en?'This confirmation link has expired. Please request the template again.':'Dieser Bestätigungslink ist abgelaufen. Bitte fordere die Vorlage noch einmal an.';
  var x=document.createElement('button');x.textContent='×';x.setAttribute('aria-label',en?'Close':'Schließen');x.style.cssText='position:absolute;right:10px;top:6px;background:none;border:0;color:#fff;font-size:22px;cursor:pointer';x.onclick=function(){n.remove()};n.appendChild(x);document.body.appendChild(n);history.replaceState(null,'',location.pathname);
})();
