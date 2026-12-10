/* "Request our price guide" form (brief v2). Uses the site's existing enquiry service (Worker POST /contact,
   delivered by email). No keys in this file. Prices are never shown on the site. */
(function(){
  var form=document.getElementById('pg-form'); if(!form) return;
  var EP=(window.BORN_EAST_CHAT_ENDPOINT||'').replace(/\/+$/,'');
  var msg=document.getElementById('pg-msg');
  function T(k,en){ return window.BE_I18N ? window.BE_I18N.t(k,en) : en; }
  function say(t, cls){ msg.hidden=false; msg.className='note'+(cls?' '+cls:''); msg.setAttribute('role', cls==='err'?'alert':'status'); msg.textContent=t; }
  var LABEL={name:T('pg_l_name','Name'),business:T('pg_l_business','Business name'),email:T('pg_l_email','Email'),staff:T('pg_l_staff','Number of staff'),consent:T('pg_l_consent','Consent')};
  form.addEventListener('submit', function(e){
    e.preventDefault(); var f=form.elements, bad=[];
    ['name','business','email','staff'].forEach(function(n){ if(!String(f[n].value).trim()) bad.push(n); });
    if(!f.consent.checked) bad.push('consent');
    form.querySelectorAll('[aria-invalid]').forEach(function(x){ x.removeAttribute('aria-invalid'); });
    bad.forEach(function(n){ var el=f[n]; if(el && el.setAttribute) el.setAttribute('aria-invalid','true'); });
    if(bad.length){ say(T('pg_missing','Please complete the required fields: ')+bad.map(function(n){return LABEL[n];}).join(', ')+'.','err'); if(f[bad[0]].focus) f[bad[0]].focus(); return; }
    if(!f.email.checkValidity()){ f.email.setAttribute('aria-invalid','true'); say(T('pg_bad_email','Please check your email address.'),'err'); return; }
    if(!EP){ say(T('pg_no_ep','Preview: the form service is not connected, so nothing was sent.'),'err'); return; }
    var text='PRICE GUIDE REQUEST\nNumber of staff: '+f.staff.value+'\nConsent to be contacted: yes';
    var b=form.querySelector('button[type=submit]'); b.disabled=true; say(T('pg_sending','Sending…'));
    fetch(EP+'/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:f.name.value,business:f.business.value,email:f.email.value,phone:'',service:'general',message:text,website:f.website.value,lang:document.documentElement.classList.contains('lang-th')?'th':'en'})})
      .then(function(r){ return r.json().catch(function(){ return {}; }); })
      .then(function(j){
        if(j.ok===true){ say(T('pg_ok','Thank you. We will email our price guide to you shortly.'),'ok'); form.reset(); }
        else if(j.reason==='rate_limited') say(T('pg_rate','Too many attempts. Please wait a minute and try again.'),'err');
        else if(j.reason==='not_configured') say(T('pg_not_conf','Preview: the form service is not switched on yet, so nothing was sent.'),'err');
        else say(T('pg_fail','Sorry, the request could not be sent right now, so nothing was sent. Please try again later.'),'err');
      }).catch(function(){ say(T('pg_fail','Sorry, the request could not be sent right now, so nothing was sent. Please try again later.'),'err'); })
      .then(function(){ b.disabled=false; });
  });
})();
