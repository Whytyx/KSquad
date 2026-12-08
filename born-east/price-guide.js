/* "Request our price guide" form. Uses the site's existing enquiry service (Worker POST /contact,
   delivered by email). No keys in this file. Prices are never shown on the site. */
(function(){
  var form=document.getElementById('pg-form'), wrap=document.getElementById('pg-wrap'), open=document.getElementById('pg-open');
  if(!form) return;
  var EP=(window.BORN_EAST_CHAT_ENDPOINT||'').replace(/\/+$/,'');
  var msg=document.getElementById('pg-msg');
  // Form is visible without JavaScript; with JavaScript it opens from the button (or from a #price-guide link).
  function show(focus){ wrap.classList.add('open'); open.setAttribute('aria-expanded','true'); if(focus){ var f=form.querySelector('input'); if(f) f.focus({preventScroll:true}); } }
  wrap.classList.add('js'); open.addEventListener('click', function(){ show(true); wrap.scrollIntoView({behavior:'smooth',block:'start'}); });
  if(location.hash==='#price-guide') show(false);
  function say(t, cls){ msg.hidden=false; msg.className='note'+(cls?' '+cls:''); msg.textContent=t; }
  var LABEL={name:'Name',business:'Business name',email:'Email',staff:'Number of staff',sites:'Number of sites',area:'Area of interest',consent:'Consent'};
  form.addEventListener('submit', function(e){
    e.preventDefault(); var f=form.elements, bad=[];
    ['name','business','email','staff','sites'].forEach(function(n){ if(!String(f[n].value).trim()) bad.push(n); });
    if(!form.querySelector('input[name=area]:checked')) bad.push('area');
    if(!f.consent.checked) bad.push('consent');
    form.querySelectorAll('[aria-invalid]').forEach(function(x){ x.removeAttribute('aria-invalid'); });
    bad.forEach(function(n){ var el=f[n]; if(el && el.setAttribute) el.setAttribute('aria-invalid','true'); });
    if(bad.length){ say('Please complete the required fields: '+bad.map(function(n){return LABEL[n];}).join(', ')+'.','err'); return; }
    if(!f.email.checkValidity()){ f.email.setAttribute('aria-invalid','true'); say('Please check your email address.','err'); return; }
    if(!EP){ say('Preview: the form service is not connected, so nothing was sent.','err'); return; }
    var area=form.querySelector('input[name=area]:checked').value, pl=form.querySelector('input[name=plang]:checked');
    var names={people:'People','food-safety':'Process',planning:'Profit',general:'Not sure'};
    var text='PRICE GUIDE REQUEST\nNumber of staff: '+f.staff.value+'\nNumber of sites: '+f.sites.value+'\nArea of interest: '+names[area]+'\nPreferred language: '+(pl?pl.value:'(not given)')+'\nConsent to be contacted: yes';
    var b=form.querySelector('button[type=submit]'); b.disabled=true; say('Sending…');
    fetch(EP+'/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:f.name.value,business:f.business.value,email:f.email.value,phone:f.phone.value,service:area,message:text,website:f.website.value,lang:document.documentElement.classList.contains('lang-th')?'th':'en'})})
      .then(function(r){ return r.json().catch(function(){ return {}; }); })
      .then(function(j){
        if(j.ok===true){ say('Thank you. I’ll send our price guide to you shortly. Gayle, Born East Solutions.','ok'); form.reset(); }
        else if(j.reason==='rate_limited') say('Too many attempts. Please wait a minute and try again.','err');
        else if(j.reason==='not_configured') say('Preview: the form service is not switched on yet, so nothing was sent.','err');
        else say('Sorry, the request could not be sent right now, so nothing was sent. Please try again later.','err');
      }).catch(function(){ say('Sorry, the request could not be sent right now, so nothing was sent. Please try again later.','err'); })
      .then(function(){ b.disabled=false; });
  });
})();
