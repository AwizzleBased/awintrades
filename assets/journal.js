/* Month page: show one month at a time, forward old #YYYY-MM-DD links, mark today. */
(function () {
  var secs = [].slice.call(document.querySelectorAll('section.jr-month'));
  if (!secs.length) return;
  var days = [];
  try { days = JSON.parse(document.getElementById('jr-days').textContent); } catch (e) {}

  function show(month) {
    var target = secs.filter(function (s) { return s.dataset.month === month; })[0] || secs[0];
    secs.forEach(function (s) { s.hidden = s !== target; });
    return target;
  }

  function route(fromHashChange) {
    var h = decodeURIComponent(location.hash.slice(1));
    if (/^\d{4}-\d{2}-\d{2}$/.test(h)) {
      for (var i = 0; i < days.length; i++) {
        if (days[i][0] === h) { location.replace(days[i][1]); return; }
      }
      show(h.slice(0, 7));
      return;
    }
    var t = show(/^\d{4}-\d{2}$/.test(h) ? h : '');
    if (fromHashChange && t) { var hd = t.querySelector('h1'); if (hd) { hd.tabIndex = -1; hd.focus({ preventScroll: true }); } window.scrollTo(0, 0); }
  }

  route(false);
  window.addEventListener('hashchange', function () { route(true); });

  try {
    var today = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Los_Angeles', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
    var c = document.querySelector('.jr-cell[data-day="' + today + '"]');
    if (c) { c.classList.add('is-today'); c.setAttribute('aria-current', 'date'); }
  } catch (e) {}
})();

(function(){const detail=document.getElementById('jr-detail'),calendar=document.querySelector('.jr-calendar-panel'),session=document.querySelector('.jr-session');if(!detail||!calendar||!session)return;let selected=null;function back(){session.hidden=true;calendar.hidden=false;if(selected)selected.focus({preventScroll:true});}function select(a){const t=document.getElementById('session-'+a.dataset.day);if(!t)return;selected=a;detail.replaceChildren(t.content.cloneNode(true));calendar.hidden=true;session.hidden=false;enhance(detail);session.querySelector('.jr-return').focus({preventScroll:true});window.scrollTo(0,0);}document.querySelectorAll('a.jr-cell[data-day]').forEach(a=>{const t=document.getElementById('session-'+a.dataset.day),img=t?.content.querySelector('img'),preview=a.querySelector('.jr-card-preview');if(img&&preview){const thumb=document.createElement('img');thumb.src=img.getAttribute('src');thumb.alt='';thumb.loading='lazy';preview.append(thumb);}});document.addEventListener('click',e=>{const a=e.target.closest('a.jr-cell[data-day]');if(!a||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;e.preventDefault();select(a);});session.querySelector('.jr-return').onclick=back;window.addEventListener('hashchange',back);})();

function enhance(detail){
 const body=detail.querySelector('.jr-entry-content');if(!body)return;
 const img=body.querySelector('img');if(img){
 const shell=document.createElement('figure');shell.className='jr-viewer';shell.innerHTML='<div class="jr-tools"><button type="button" aria-label="Zoom out">−</button><button type="button" aria-label="Reset zoom">100%</button><button type="button" aria-label="Zoom in">+</button><button type="button" aria-label="Fullscreen">⤢</button></div><div class="jr-viewport" tabindex="0" aria-label="Chart viewer"></div><figcaption>Click and drag to pan · Scroll to zoom</figcaption>';
 const vp=shell.querySelector('.jr-viewport'),[minus,reset,plus,full]=shell.querySelectorAll('button');const parent=img.parentElement;img.before(shell);if(parent.tagName==='A'){parent.before(shell);parent.remove();}vp.append(img);body.before(shell);img.draggable=false;let z=1,x=0,y=0,drag=null;
 function paint(){const bx=Math.max(0,(img.clientWidth*z-vp.clientWidth)/2),by=Math.max(0,(img.clientHeight*z-vp.clientHeight)/2);x=Math.max(-bx,Math.min(bx,x));y=Math.max(-by,Math.min(by,y));img.style.transform='translate('+x+'px,'+y+'px) scale('+z+')';reset.textContent=Math.round(z*100)+'%';}
 function zoom(n,cx,cy){const old=z;z=Math.max(1,Math.min(5,n));if(Number.isFinite(cx)){const r=vp.getBoundingClientRect(),px=cx-r.left-r.width/2,py=cy-r.top-r.height/2;x=px-(px-x)*z/old;y=py-(py-y)*z/old;}paint();}
 minus.onclick=()=>zoom(z/1.25);plus.onclick=()=>zoom(z*1.25);reset.onclick=()=>{x=y=0;zoom(1);};full.onclick=async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await shell.requestFullscreen();}catch{shell.classList.toggle('jr-expanded');}};vp.addEventListener('wheel',e=>{e.preventDefault();zoom(z*Math.exp(-e.deltaY*.002),e.clientX,e.clientY);},{passive:false});vp.ondblclick=e=>zoom(z>=4?1:z*1.5,e.clientX,e.clientY);vp.ondragstart=e=>e.preventDefault();vp.onpointerdown=e=>{if(e.button!==0||!e.isPrimary)return;e.preventDefault();drag={id:e.pointerId,x:e.clientX,y:e.clientY};vp.setPointerCapture(e.pointerId);};vp.onpointermove=e=>{if(!drag||drag.id!==e.pointerId)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y;if(Math.hypot(dx,dy)<2)return;x+=dx;y+=dy;drag.x=e.clientX;drag.y=e.clientY;vp.classList.add('panning');paint();};vp.onpointerup=vp.onpointercancel=vp.onlostpointercapture=()=>{drag=null;vp.classList.remove('panning');};img.addEventListener('load',paint);paint();
 }
 const nodes=Array.from(body.childNodes);if(nodes.some(n=>n.nodeType===1&&/^H[23]$/.test(n.tagName))){let card=null;for(const n of nodes){if(n.nodeType===1&&/^H[23]$/.test(n.tagName)){card=document.createElement('section');card.className='jr-breakdown-card';body.append(card);card.append(n);}else if(card)card.append(n);}}
}
