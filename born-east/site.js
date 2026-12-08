/* Born East: language switch (EN/TH), mobile menu and Services dropdown. No keys, no tracking. */
(function(){
  var d=document.documentElement;
  function setLang(l, save){
    var th=l==='th';
    d.classList.toggle('lang-th',th); d.lang=th?'th':'en-GB';
    var t=d.getAttribute(th?'data-title-th':'data-title-en'); if(t) document.title=t;
    document.querySelectorAll('.lang button').forEach(function(b){ b.setAttribute('aria-pressed', String(b.getAttribute('data-lang')===l)); });
    if(save){ try{ localStorage.setItem('be-lang',l); var u=new URL(location.href); if(th) u.searchParams.set('lang','th'); else u.searchParams.delete('lang'); history.replaceState(null,'',u); }catch(e){} }
  }
  setLang(d.classList.contains('lang-th')?'th':'en', false);
  document.querySelectorAll('.lang button').forEach(function(b){ b.addEventListener('click', function(){ setLang(b.getAttribute('data-lang'), true); }); });
  var burger=document.querySelector('.burger');
  if(burger) burger.addEventListener('click', function(){ var o=document.body.classList.toggle('nav-open'); burger.setAttribute('aria-expanded', String(o)); });
  document.querySelectorAll('.ddb').forEach(function(x){ x.addEventListener('click', function(e){ e.stopPropagation(); var o=x.parentNode.classList.toggle('show'); x.setAttribute('aria-expanded', String(o)); }); });
  document.addEventListener('click', function(e){ document.querySelectorAll('.dd.show').forEach(function(dd){ if(!dd.contains(e.target)){ dd.classList.remove('show'); dd.querySelector('.ddb').setAttribute('aria-expanded','false'); } }); });
  document.addEventListener('keydown', function(e){ if(e.key==='Escape'){ document.querySelectorAll('.dd.show').forEach(function(dd){ dd.classList.remove('show'); }); } });
  var h=document.querySelector('.hdr'); addEventListener('scroll', function(){ h.classList.toggle('scrolled', scrollY>8); }, {passive:true});
})();
