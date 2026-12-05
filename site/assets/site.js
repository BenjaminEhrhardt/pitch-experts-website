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
