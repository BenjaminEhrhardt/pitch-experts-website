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
