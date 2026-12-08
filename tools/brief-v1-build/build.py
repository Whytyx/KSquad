#!/usr/bin/env python3
"""Build the Born East preview pages from Gayle's Website Update Brief v1.
Copy is taken word for word from the brief. Run: python3 build.py"""
import os, re, html as H
from content import ICON, ARROW, BOOK
OUT = '/workspace/KSquad/born-east/'
V = 'b1'

def q(s):
    """typographic apostrophes/quotes only, no wording changes"""
    s = re.sub(r"(\w)'(\w)", "\\1\u2019\\2", s)
    s = re.sub(r"'(\w)", "\u2019\\1", s) if False else s
    return s

def btn(label, href, kind='primary', extra=''):
    cls = 'btn btn-primary' if kind == 'primary' else 'btn btn-outline'
    return f'<a class="{cls}" href="{href}"{extra}><span>{label}</span>{ARROW}</a>'

def book_btn(en='Book a free 20-minute call', th='ปรึกษาฟรี 20 นาที', th_too=True):
    if not th_too:
        return btn(en, BOOK)
    return (f'<a class="btn btn-primary" href="{BOOK}"><span class="en">{en}</span>'
            f'<span class="th" lang="th">{th}</span>{ARROW}</a>')

PH = lambda t: f'<span class="ph">{H.escape(t)}</span>'

NAV = [('index.html', 'Home', 'หน้าแรก', 'home'), ('svc', 'Services', 'บริการ', 'svc'),
       ('how-we-work.html', 'How We Work', 'วิธีการทำงาน', 'how'), ('packages.html', 'Packages', 'แพ็กเกจ', 'packages'),
       ('about.html', 'About', 'เกี่ยวกับเรา', 'about'), ('contact.html', 'Contact', 'ติดต่อ', 'contact')]
SVC = [('people.html', 'People', 'HR &amp; Employment Support', 'people'),
       ('process.html', 'Process', 'Food Safety &amp; Systems', 'process'),
       ('profit.html', 'Profit', 'Operations &amp; Customer Growth', 'profit')]
FONTS = ('https://fonts.googleapis.com/css2?family=Prompt:wght@500;600&amp;'
         'family=Anuphan:wght@400;500;600&amp;display=swap')

def header(cur):
    items = []
    for href, en, th, key in NAV:
        if key == 'svc':
            sub = ''.join(f'<a href="{h}"{" aria-current=page" if k==cur else ""}>{ICON[k]}<span><b>{p}</b> {d}</span></a>' for h, p, d, k in SVC)
            on = ' cur' if cur in ('people', 'process', 'profit') else ''
            items.append(f'<div class="dd{on}"><button class="ddb" type="button" aria-expanded="false"><span class="en">{en}</span><span class="th" lang="th">{th}</span><svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button><div class="ddm">{sub}</div></div>')
        else:
            ac = ' aria-current="page"' if key == cur else ''
            items.append(f'<a href="{href}"{ac}><span class="en">{en}</span><span class="th" lang="th">{th}</span></a>')
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap hdr-in">
<a class="logo" href="index.html" aria-label="Born East Solutions home"><img src="img/logo/logo-light.svg" alt="Born East Solutions" width="1066" height="360"></a>
<nav class="nav" id="nav" aria-label="Main">{''.join(items)}</nav>
<div class="hdr-r"><div class="lang" role="group" aria-label="Language / ภาษา"><button type="button" data-lang="en" lang="en" aria-pressed="true">EN</button><button type="button" data-lang="th" lang="th" aria-pressed="false">TH</button></div>
<a class="btn btn-primary btn-sm hdr-cta" href="{BOOK}"><span class="en">Book a free call</span><span class="th" lang="th">ปรึกษาฟรี 20 นาที</span></a>
<button class="burger" type="button" aria-controls="nav" aria-expanded="false" aria-label="Menu"><span></span><span></span><span></span></button></div>
</div></header>'''

def footer():
    links = [('index.html', 'Home'), ('people.html', 'People'), ('process.html', 'Process'), ('profit.html', 'Profit'),
             ('how-we-work.html', 'How We Work'), ('packages.html', 'Packages'), ('about.html', 'About'),
             ('contact.html', 'Contact'), ('privacy.html', 'Privacy Policy')]
    la = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in links)
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr-top"><a class="logo" href="index.html" aria-label="Born East Solutions home"><img src="img/logo/logo-dark.svg" alt="Born East Solutions" width="1066" height="360"></a>
<p class="ftr-line">Born East Solutions · Outsourced HR, food safety and operations support for independent hospitality.</p></div>
<nav aria-label="Footer"><ul class="ftr-links">{la}</ul></nav>
<p class="ftr-contact">{PH('[email]')} · {PH('[phone]')} · London, UK.</p>
<p class="ftr-social">{PH('[Social media icons: LinkedIn / Instagram / Facebook, to confirm]')}</p>
<p class="ftr-legal">Born East Solutions is a trading name of Gayle Kevalin. We provide HR and compliance support, not legal advice. We are not solicitors, and we do not give immigration or visa advice.</p>
</div></footer>
<div class="mcta"><a class="btn btn-primary" href="{BOOK}"><span class="en">Book a free 20-minute call</span><span class="th" lang="th">ปรึกษาฟรี 20 นาที</span>{ARROW}</a></div>'''

TH_LINE = '<section class="th-line th" lang="th"><div class="wrap"><p>คุยภาษาไทยได้ ปรึกษาฟรี 20 นาที</p><a class="btn btn-primary" href="' + BOOK + '"><span>ปรึกษาฟรี 20 นาที</span>' + ARROW + '</a></div></section>'

def closing(th=False):
    return f'''<section class="closing"><div class="wrap closing-in">
<div><h2>What’s worrying you about your business right now?</h2><p>Tell me in a free 20-minute call, with no obligation.</p></div>
<div>{btn('Book your call', BOOK)}</div></div></section>'''

def page(slug, cur, title, desc, body_en, body_th=None, title_th=None, desc_th=None, extra_head='', extra_js=''):
    has_th = body_th is not None
    tdata = f' data-title-th="{H.escape(title_th)}"' if title_th else ''
    if has_th:
        main = f'<div class="en">{body_en}</div><div class="th" lang="th">{body_th}</div>'
    else:
        main = body_en + TH_LINE
    canon = 'https://borneastsolutions.com/' + ('' if slug == 'index' else slug)
    doc = f'''<!DOCTYPE html>
<html lang="en-GB"{tdata} data-title-en="{H.escape(title)}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{H.escape(title)}</title>
<meta name="description" content="{H.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Born East Solutions"><meta property="og:title" content="{H.escape(title)}"><meta property="og:description" content="{H.escape(desc)}"><meta property="og:url" content="{canon}">
<script>try{{var l=new URLSearchParams(location.search).get("lang")||localStorage.getItem("be-lang");if(l==="th"){{document.documentElement.lang="th";document.documentElement.classList.add("lang-th");var t=document.documentElement.getAttribute("data-title-th");if(t)document.title=t}}}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link href="style.css?v={V}" rel="stylesheet">
<link rel="icon" href="img/logo/favicon.svg?v=5ray" type="image/svg+xml"><link rel="alternate icon" href="img/logo/favicon.ico?v=5ray"><link rel="apple-touch-icon" href="img/logo/favicon-180.png?v=5ray">
{extra_head}</head><body>
{header(cur)}
<main id="main">
{main}
</main>
{footer()}
<script src="site.js?v={V}"></script>{extra_js}
</body></html>
'''
    open(OUT + slug + '.html', 'w').write(doc)
    return doc

# ---------- shared blocks ----------
def photo_slot(label, cls=''):
    return f'<figure class="photo-slot {cls}" role="img" aria-label="{H.escape(label)}"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1.5"/><circle cx="12" cy="12" r="3.2"/><path d="M8 5l1.4-2h5.2L16 5"/></svg><figcaption>{H.escape(label)}</figcaption></figure>'

def svc_hero(key, label, headline, intro):
    return f'''<section class="hero hero-svc"><div class="wrap">
<p class="pillar-tag">{ICON[key]}<span>{label}</span></p>
<h1>{headline}</h1>
<p class="lead">{intro}</p>
<div class="ctas">{book_btn(th_too=False)}</div>
</div></section>'''

def bullets(title, items, cls=''):
    li = ''.join(f'<li>{i}</li>' for i in items)
    return f'<section class="sec {cls}"><div class="wrap split"><h2>{title}</h2><ul class="ticks">{li}</ul></div></section>'

def situations(rows):
    tr = ''.join(f'<tr><th scope="row" data-l="The situation">{a}</th><td data-l="What I do">{b}</td><td data-l="The result">{c}</td></tr>' for a, b, c in rows)
    return f'''<section class="sec sec-alt"><div class="wrap"><h2>Common situations I help with</h2>
<table class="sit"><thead><tr><th scope="col">The situation</th><th scope="col">What I do</th><th scope="col">The result</th></tr></thead><tbody>{tr}</tbody></table></div></section>'''

# ================= HOME =================
pillars = [
 ('people', 'PEOPLE', 'HR &amp; employment support', 'Staff issues, contracts, handbooks, compliance and keeping good people.', 'Explore People', 'people.html'),
 ('process', 'PROCESS', 'Food safety &amp; systems', 'Hygiene visits, allergens, records and kitchens that are ready for inspection.', 'Explore Process', 'process.html'),
 ('profit', 'PROFIT', 'Operations &amp; customer growth', 'Less waste, sensible wage costs, better reviews and more customers.', 'Explore Profit', 'profit.html'),
]
pill_html = ''.join(f'''<li class="pillar"><p class="pillar-tag">{ICON[k]}<span>{t}</span></p><h3>{h}</h3><p>{p}</p>{btn(b, u, 'outline')}</li>''' for k, t, h, p, b, u in pillars)
problems = [
 ('“A staff member has raised a grievance and I don’t know what to do next.”', 'People', 'people.html', 'people'),
 ('“We keep losing good staff.”', 'People', 'people.html', 'people'),
 ('“The EHO could visit any day, and our records are behind.”', 'Process', 'process.html', 'process'),
 ('“We’re busy, but the profit isn’t there.”', 'Profit', 'profit.html', 'profit'),
 ('“We’ve had a bad review and don’t know how to reply.”', 'Profit', 'profit.html', 'profit'),
]
prob_html = ''.join(f'<li><a href="{u}"><span class="pq">{t}</span><span class="pl">{ICON[k]}{p}{ARROW}</span></a></li>' for t, p, u, k in problems)
steps = [('Talk', 'a free 20-minute call to understand what’s going on.'), ('Review', 'a health check of where you are now.'),
         ('Plan', 'clear priorities for the months ahead.'), ('Support', 'a one-off project or ongoing monthly support.')]
steps_html = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in steps)
why = [('No salaries or recruitment.', 'You only pay for the support you use.'),
       ('Hospitality experience.', 'I’ve worked in hospitality myself, not just advised it.'),
       ('Flexible.', 'Book one project or get ongoing monthly support.'),
       ('English and Thai.', 'Talk it through in the language you’re most comfortable with.')]
why_html = ''.join(f'<li><strong>{a}</strong> {b}</li>' for a, b in why)

home_en = f'''<section class="hero hero-home"><div class="wrap">
<p class="brandline" aria-label="People, Process, Profit"><span>PEOPLE</span><i aria-hidden="true">·</i><span>PROCESS</span><i aria-hidden="true">·</i><span>PROFIT</span></p>
<h1>Outsourced HR, food safety and operations support for independent restaurants, cafés and pubs.</h1>
<p class="lead">You don’t need a full HR, food safety or operations team. You need the right support when it matters, from someone who has worked in hospitality for 15 years.</p>
<div class="ctas">{book_btn(th_too=False)}{btn('See our services', '#what-we-do', 'outline')}</div>
</div></section>
<section class="sec" id="what-we-do"><div class="wrap"><h2 class="h-wide">One partner. Three areas that keep your business running.</h2>
<ul class="pillars">{pill_html}</ul></div></section>
<section class="sec sec-alt"><div class="wrap split"><div><h2>Big-business support, without the <span class="nw">big-business cost.</span></h2>
<p class="lead">Large chains have HR, compliance and operations departments. Most independent restaurants don’t, and don’t need to. Born East gives you that expertise when you need it, for as long as you need it.</p></div>
<ul class="why">{why_html}</ul></div></section>
<section class="sec"><div class="wrap split"><h2>Sound familiar?</h2><div><ul class="probs">{prob_html}</ul>
<div class="ctas">{btn('Talk it through: free 20-minute call', BOOK)}</div></div></div></section>
<section class="sec sec-alt"><div class="wrap"><h2 class="h-wide">Simple from the first call</h2><ol class="steps">{steps_html}</ol></div></section>
<section class="sec"><div class="wrap teaser">{photo_slot('Photo of Gayle (to be supplied)')}
<div><p class="lead">Hi, I’m Gayle. I spent 13 years helping Rosa’s Thai grow from 4 restaurants to more than 45, working closely with operations teams and managers on HR, compliance and new openings. Now I bring that experience to independent hospitality businesses.</p>
{btn('Read my story', 'about.html', 'outline')}</div></div></section>
<!-- Testimonials section goes here (between About teaser and Closing) once client quotes are available. Not shown while empty. -->
{closing()}'''

th_secs = [
 ('process', 'process.html', 'รักษาคะแนน 5 ดาวของร้านคุณ', 'ตรวจร้านรายเดือน รายงานพร้อมแผนแก้ไข เตรียมตัวก่อน EHO มาตรวจ จัดการเรื่องสารก่อภูมิแพ้ (Allergen) และบันทึกต่าง ๆ ให้ครบ'),
 ('people', 'people.html', 'เรื่องพนักงาน อย่ารอให้เป็นปัญหา', 'หากจ้างคนที่ไม่มีสิทธิ์ทำงาน ร้านอาจถูกปรับสูงสุด £60,000 ต่อคน สัญญาจ้าง เอกสาร และการจัดการพนักงานที่ถูกต้อง ช่วยปกป้องธุรกิจของคุณ (เราไม่ให้คำปรึกษาเรื่องวีซ่าหรือการตรวจคนเข้าเมือง)'),
 ('profit', 'profit.html', 'กำไรหายไปไหน?', 'ลดของเสีย จัดตารางงานให้คุ้มค่า ตอบรีวิว และดูแลโซเชียลมีเดียของร้าน'),
]
th_names = {'people': 'PEOPLE', 'process': 'PROCESS', 'profit': 'PROFIT'}
th_html = ''.join(f'<li class="pillar"><p class="pillar-tag">{ICON[k]}<span lang="en">{th_names[k]}</span></p><h3><a href="{u}">{h}{ARROW}</a></h3><p>{p}</p></li>' for k, u, h, p in th_secs)
home_th = f'''<section class="hero hero-home"><div class="wrap">
<p class="brandline" lang="en" aria-label="People, Process, Profit"><span>PEOPLE</span><i aria-hidden="true">·</i><span>PROCESS</span><i aria-hidden="true">·</i><span>PROFIT</span></p>
<h1>ผู้ช่วยร้านอาหารไทยในอังกฤษ ดูแลคะแนนสุขอนามัย และเรื่องพนักงานให้ถูกต้อง</h1>
<p class="lead">ไม่ต้องจ้างทีม HR หรือผู้ดูแลมาตรฐานอาหารเอง เรามีประสบการณ์ในวงการร้านอาหารกว่า 15 ปี คุยภาษาไทยได้ เอกสารภาษาอังกฤษถูกต้องครบ</p>
<div class="ctas">{btn('ปรึกษาฟรี 20 นาที', BOOK)}</div>
</div></section>
<section class="sec"><div class="wrap"><ul class="pillars">{th_html}</ul></div></section>
<section class="closing"><div class="wrap closing-in"><div><h2>คุยภาษาไทยได้ ปรึกษาฟรี 20 นาที</h2></div><div>{btn('ปรึกษาฟรี 20 นาที', BOOK)}</div></div></section>'''

page('index', 'home', 'Outsourced HR, Food Safety & Operations for Hospitality in London | Born East Solutions',
     'Born East Solutions is an outsourced HR, food safety and operations partner for independent restaurants, cafés and pubs in London and the UK. People, Process, Profit.',
     home_en, home_th,
     title_th='ที่ปรึกษา HR ความปลอดภัยอาหาร และการบริหารร้านอาหารไทยในลอนดอน | Born East Solutions')

# ================= PEOPLE =================
people = svc_hero('people', 'People', 'HR support for hospitality businesses without an HR department',
   'From a single staff issue to a full year’s people plan, I’ll help you manage your team fairly, stay compliant and keep good people.')
people += bullets('What’s included', ['Employee relations: grievances, disciplinaries, absence and conduct', 'Investigations, run fairly and documented properly',
  'Contracts, policies and employee handbooks, written or reviewed', 'Keeping up with employment law changes, including the Employment Rights Act and the Fair Work Agency',
  'Onboarding new starters properly from day one', 'Performance management and support for managers', 'Benefits and wellbeing',
  'Retention and engagement strategy', 'Annual people planning and people budgets', 'HR audit and 12-month action plan',
  'Right-to-work record keeping (we don’t give visa or immigration advice)'])
people += situations([
  ('A chef has raised a grievance against the head chef', 'Guide you through a fair process, run the investigation, prepare letters and notes', 'A defensible decision and less risk of a tribunal claim'),
  ('Staff leave within their first 3 months', 'Review why people are leaving, fix onboarding, set up check-ins', 'People stay longer and you spend less on recruiting'),
  ('Your contracts and handbook are years out of date', 'Audit the documents, then rewrite them to current law', 'Clear rules, and protection for both sides'),
  ('You’re opening a second site', 'Plan staffing, a people budget and a structure for managers', 'Growth that’s planned, not chaotic')])
people += '<section class="sec"><div class="wrap split"><h2>When you need a solicitor</h2><p class="note">If a case goes to tribunal or needs formal legal advice, I’ll help you find the right legal support.</p></div></section>'
people += closing()
page('people', 'people', 'People: Outsourced HR & Employment Support for Hospitality in London | Born East Solutions',
     'Outsourced HR for independent restaurants, cafés and pubs in London: grievances, investigations, contracts, handbooks, onboarding and employment law changes.', people)

# ================= PROCESS =================
proc = svc_hero('process', 'Process', 'Food safety support that keeps you inspection-ready',
   'Your hygiene rating is on your door and online. I’ll help you protect it with regular visits, clear records and a team that knows what to do.')
proc += bullets('What’s included', ['Food safety and hygiene visits (internal audits)', 'A written report and action plan after every visit',
  'Checking progress against the previous visit’s actions', 'Setting up and reviewing record keeping (SFBB / HACCP-based)',
  'Allergen management, including an allergen matrix and front-of-house process', 'Cleaning schedules and food storage',
  'Preparing for an EHO inspection', 'Staff briefings and toolbox talks'])
proc += situations([
  ('You’re due an EHO inspection and the records are patchy', 'Run a mock audit, organise records, brief staff', 'You go into the inspection prepared and confident'),
  ('You’ve changed the menu and the allergen information is out of date', 'Update the allergen matrix and train front-of-house', 'Clear answers for customers and less risk'),
  ('Your rating dropped to 3', 'Turn the inspector’s report into an action plan, then follow up monthly', 'A clear route to re-inspection')])
proc += '''<section class="sec"><div class="wrap split"><h2>Ways to work together</h2><ul class="ways">
<li><h3>Monthly visits</h3><p>Regular check, report and action plan</p></li>
<li><h3>One-off</h3><p>An EHO preparation review, an allergen set-up or a records overhaul</p></li></ul></div></section>'''
proc += '<section class="sec sec-tight"><div class="wrap split"><span></span><p class="note">I can’t guarantee a hygiene rating. That’s the inspector’s decision. What I can do is make sure you’re as prepared as possible. Site visits across London included. Further afield, travel is quoted.</p></div></section>'
proc += closing()
page('process', 'process', 'Process: Food Safety & Systems Support for Hospitality in London | Born East Solutions',
     'Outsourced food safety support for London restaurants, cafés and pubs: hygiene visits, SFBB and HACCP-based records, allergen matrix and EHO inspection preparation.', proc)

# ================= PROFIT =================
prof = svc_hero('profit', 'Profit', 'Run smoother. Waste less. Win more customers.',
   'Being busy doesn’t always mean being profitable. I’ll help you find where money is leaking out, and help you bring more customers in.')
prof += '''<section class="sec"><div class="wrap"><h2 class="h-wide">What’s included</h2><div class="two">
<div><h3>Part 1: Operations</h3><ul class="ticks"><li>Processes and routines that run smoothly every day</li><li>Reviewing waste: ordering, prep and portions</li><li>Wage costs: matching rotas to how busy you are</li><li>Practical tools: a rota template and a wage-cost tracker</li><li>Day-to-day staff and operational problems</li></ul></div>
<div><h3>Part 2: Customer &amp; Marketing Support</h3><ul class="ticks"><li>Social media strategy and regular posts</li><li>Replying to reviews, complaints and enquiries</li><li>Sending enquiries to the right person in your team</li><li>Working alongside your in-house marketing person</li></ul></div>
</div></div></section>'''
prof += situations([
  ('Food waste is high and margins are thin', 'Review stock, prep and ordering', 'Less waste and better margins'),
  ('The rota is full but the quiet shifts don’t pay', 'Compare staff costs with sales by shift', 'The right people on at the right time'),
  ('Reviews come in with no replies', 'Set up review replies and complaint handling', 'A better reputation and more trust online'),
  ('Your social media is quiet and posts are random', 'Create a content plan and post regularly', 'More visibility and more bookings')])
prof += closing()
page('profit', 'profit', 'Profit: Operations & Customer Growth for Hospitality in London | Born East Solutions',
     'Outsourced operations support for independent London restaurants, cafés and pubs: less waste, wage costs matched to sales, review replies and social media.', prof)

# ================= HOW WE WORK =================
how = f'''<section class="hero hero-svc"><div class="wrap"><h1>How we work</h1><p class="lead lead-strong">Understand first. Then work together.</p></div></section>
<section class="sec"><div class="wrap"><ol class="steps steps-4">
<li><h3>Free 20-minute call.</h3><p>Tell me what’s going on. There’s no obligation.</p></li>
<li><h3>Health check.</h3><p>I review where you stand in HR, food safety or operations, whichever matters most.</p></li>
<li><h3>Plan.</h3><p>You get clear priorities, not a 50-page report.</p></li>
<li><h3>Choose how we work (three options below).</h3></li></ol></div></section>
<section class="sec sec-alt"><div class="wrap"><ul class="options">
<li><h3>Advice</h3><p>Quick help when something comes up.</p><p class="eg">For example: one staff issue.</p></li>
<li><h3>Project</h3><p>One piece of work, done properly.</p><p class="eg">For example: a new handbook or an EHO preparation.</p></li>
<li><h3>Ongoing</h3><p>A monthly partner who knows your business.</p><p class="eg">For example: monthly HR support and site visits.</p></li></ul>
<div class="ctas">{btn('Request our price guide', 'packages.html#price-guide', 'outline')}{btn('Book a free call', BOOK)}</div></div></section>
{closing()}'''
page('how-we-work', 'how', 'How We Work: Outsourced HR, Food Safety & Operations Support in London | Born East Solutions',
     'How Born East works with London hospitality businesses: a free 20-minute call, a health check, a clear plan, then advice, a project or ongoing monthly support.', how)

# ================= PACKAGES =================
pk = [('HR Essentials', 'Day-to-day HR support for small teams'), ('People Support', 'Fuller HR support for growing teams'),
      ('Food Safety Monthly', 'Monthly visit, report and action plan'), ('Hospitality Support', 'HR, food safety and operations together'),
      ('One-off projects', 'Handbook, investigation, EHO preparation, allergen set-up, operations set-up')]
pk_rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in pk)
form = '''<form class="form" id="pg-form" novalidate>
<p class="f-req">Fields marked * are required.</p>
<div class="f-grid">
<label><span>Name *</span><input name="name" autocomplete="name" maxlength="100" required></label>
<label><span>Business name *</span><input name="business" autocomplete="organization" maxlength="120" required></label>
<label><span>Email *</span><input name="email" type="email" autocomplete="email" maxlength="200" required></label>
<label><span>Phone (optional)</span><input name="phone" type="tel" autocomplete="tel" maxlength="40"></label>
<label><span>Number of staff *</span><input name="staff" type="number" min="1" max="5000" inputmode="numeric" required></label>
<label><span>Number of sites *</span><input name="sites" type="number" min="1" max="500" inputmode="numeric" required></label>
</div>
<fieldset><legend>Area of interest *</legend><div class="radios">
<label><input type="radio" name="area" value="people" required> People</label><label><input type="radio" name="area" value="food-safety"> Process</label>
<label><input type="radio" name="area" value="planning"> Profit</label><label><input type="radio" name="area" value="general"> Not sure</label></div></fieldset>
<fieldset><legend>Preferred language (optional)</legend><div class="radios">
<label><input type="radio" name="plang" value="English"> English</label><label><input type="radio" name="plang" value="Thai"> Thai</label></div></fieldset>
<label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
<label class="consent"><input type="checkbox" name="consent" required> <span>I agree that Born East Solutions can use these details to send me the price guide, as set out in the <a href="privacy.html">Privacy Policy</a>. *</span></label>
<button class="btn btn-outline" type="submit"><span>Request our price guide</span></button>
<p class="note" id="pg-msg" role="status" aria-live="polite" hidden></p>
</form>'''
pack = f'''<section class="hero hero-svc"><div class="wrap"><h1>Packages</h1><p class="lead lead-strong">Support that fits the size of your business</p>
<p class="lead">Every business is different, so I tailor each package to your team size, number of sites and needs.</p></div></section>
<section class="sec"><div class="wrap"><table class="pk"><thead><tr><th scope="col">Package</th><th scope="col">Description</th></tr></thead><tbody>{pk_rows}</tbody></table></div></section>
<section class="sec sec-alt" id="price-guide"><div class="wrap split"><div><h2>Want to see prices?</h2><p class="lead">Request our price guide and I’ll send it straight over.</p>
<button class="btn btn-outline" type="button" id="pg-open" aria-controls="pg-wrap" aria-expanded="false"><span>Request our price guide</span>{ARROW}</button></div>
<div id="pg-wrap" class="pg-wrap">{form}</div></div></section>
<section class="closing"><div class="wrap closing-in"><div><h2>What’s worrying you about your business right now?</h2><p>Tell me in a free 20-minute call, with no obligation.</p></div><div>{btn('Book a free 20-minute call', BOOK)}</div></div></section>'''
page('packages', 'packages', 'Packages: Outsourced HR, Food Safety & Operations for London Hospitality | Born East Solutions',
     'Born East packages for independent hospitality in London: HR Essentials, People Support, Food Safety Monthly, Hospitality Support and one-off projects. Request the price guide.',
     pack, extra_js='\n<script>window.BORN_EAST_CHAT_ENDPOINT="https://born-east-chat.borneast.workers.dev";</script><script src="price-guide.js?v=' + V + '"></script>')

# ================= ABOUT =================
hl = [('15+ years', 'in UK hospitality'), ('4 to 45+', 'restaurants I helped a business grow through'),
      ('Multi-site', 'HR, operations &amp; compliance'), ('English &amp; Thai', 'support in your language')]
hl_html = ''.join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a, b in hl)
def ul(items): return '<ul class="ticks">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
about_en = f'''<section class="hero hero-about"><div class="wrap about-top">
<div><h1>Hi, I’m Gayle Kevalin.</h1><p class="lead lead-strong">Founder of Born East Solutions</p></div>
{photo_slot('Professional photo of Gayle (to be supplied)', 'tall')}</div></section>
<section class="hl-sec"><div class="wrap"><ul class="highlights">{hl_html}</ul></div></section>
<section class="sec"><div class="wrap split"><h2>My story</h2><div class="prose">
<p>I’ve spent more than 15 years in UK hospitality. For 13 of them I was at Rosa’s Thai, which I joined in 2013 when it had four restaurants. I helped it grow to more than 45 across the UK, and by the time I left I was leading HR.</p>
<p>I’ve worked side by side with operations teams and restaurant managers in a busy, fast-paced environment. That means I understand a restaurant from every side. I know what a kitchen feels like on a Saturday night, what an inspector looks for, and how to handle a difficult staff issue fairly while service keeps running.</p></div></div></section>
<section class="sec sec-alt"><div class="wrap"><div class="exp">
<div><h2 class="h3">My experience: People and HR</h2>{ul(['Set the yearly HR strategy and people budget','Ran monthly updates and briefings with the operations team and restaurant managers','Wrote and updated policies and handbooks','Handled complex staff issues, including grievances, disciplinaries and investigations','Planned staffing levels, onboarding, payroll support and day-to-day people management across many sites','Led staff wellbeing and compliance projects','Coached managers so they could deal with people issues confidently themselves'])}</div>
<div><h2 class="h3">My experience: Operations and compliance</h2>{ul(['Helped open new restaurants: set-up, staffing, training and processes','Kept standards high in health and safety, food safety and licensing','Built induction programmes, training materials and service standards for front- and back-of-house teams','Helped roll out audits, online ordering systems and operational controls'])}
<h2 class="h3">My experience: Customers and events</h2><div class="prose"><p>Before Rosa’s, I managed bookings and events for a London Thai restaurant group, from weddings to private dinners. I also handled customer enquiries and helped with social media.</p><p>I then spent 18 months supporting the managing director of another Thai restaurant business.</p></div></div>
</div></div></section>
<section class="sec"><div class="wrap split"><h2>Why I started Born East</h2><div class="prose">
<p>Big chains have HR, compliance and operations teams. Independent restaurants usually have an owner doing everything at once.</p>
<p>I’ve seen what the right support makes possible: calmer teams, fewer problems, and businesses that can grow with confidence. I started Born East Solutions in November 2026 to bring that support to independent restaurants, cafés and pubs, without the cost of a full department.</p></div></div></section>
<section class="sec sec-alt"><div class="wrap split"><h2>How I work</h2><div class="prose">
<p>Understand first, then work together. I’ll take time to learn how your business really runs before suggesting anything. You’ll get practical advice you can actually use, not a 50-page report. We can talk in English or Thai, and all your paperwork will be done properly in English.</p></div></div></section>
<section class="sec"><div class="wrap split"><h2>Education</h2><div class="prose"><p>MA International Business, University of Greenwich (2010)</p></div></div></section>
<section class="closing"><div class="wrap closing-in"><div><h2>What’s worrying you about your business right now?</h2><p>Tell me in a free 20-minute call, with no obligation.</p></div><div>{btn('Book a free 20-minute call', BOOK)}</div></div></section>'''
about_th = f'''<section class="hero hero-about"><div class="wrap about-top">
<div><h1>สวัสดีค่ะ ดิฉัน Gayle Kevalin ผู้ก่อตั้ง Born East Solutions</h1></div>
{photo_slot('รูปถ่ายของ Gayle (รอรูปจริง)', 'tall')}</div></section>
<section class="sec"><div class="wrap split"><span></span><div class="prose">
<p>ดิฉันอยู่ในวงการร้านอาหารในอังกฤษมากว่า 15 ปี ร่วมงานกับ Rosa’s Thai ตั้งแต่ปี 2013 ตอนที่มีเพียง 4 สาขา และมีส่วนช่วยให้เติบโตจนมีมากกว่า 45 สาขาทั่วสหราชอาณาจักร</p>
<p>ทำงานใกล้ชิดกับทีมปฏิบัติการและผู้จัดการร้านในสภาพแวดล้อมที่เร่งรีบ วางกลยุทธ์และงบประมาณด้านบุคลากรประจำปี สื่อสารกับผู้จัดการทุกเดือน ร่างนโยบายและคู่มือพนักงาน จัดการปัญหาพนักงานที่ซับซ้อน รวมถึงดูแลความปลอดภัยด้านอาหาร สุขภาพและความปลอดภัย ใบอนุญาต และการเปิดสาขาใหม่</p>
<p>ดิฉันเข้าใจดีว่าเจ้าของร้านอิสระต้องรับมือทุกอย่างเอง จึงก่อตั้ง Born East ขึ้นเพื่อให้ร้านอาหารไทยได้รับการดูแลแบบเดียวกับเครือร้านใหญ่ โดยไม่ต้องจ้างทีมเอง</p>
<p class="strong">คุยภาษาไทยได้ เอกสารภาษาอังกฤษถูกต้องครบ</p>
<p class="edu">การศึกษา: ปริญญาโท International Business, University of Greenwich (2010)</p></div></div></section>
<section class="closing"><div class="wrap closing-in"><div><h2>คุยภาษาไทยได้ ปรึกษาฟรี 20 นาที</h2></div><div>{btn('ปรึกษาฟรี 20 นาที', BOOK)}</div></div></section>'''
page('about', 'about', 'About Gayle Kevalin: Hospitality HR, Food Safety & Operations in London | Born East Solutions',
     'Gayle Kevalin has 15+ years in UK hospitality, including 13 years at Rosa’s Thai. She now gives independent London restaurants outsourced HR, food safety and operations support.',
     about_en, about_th, title_th='เกี่ยวกับ Gayle Kevalin ผู้ก่อตั้ง Born East Solutions')

# ================= CONTACT (kept as is + one line) =================
SRC = open('/workspace/born-east-brief/build/contact-main.html').read()
page('contact', 'contact', 'Contact Born East Solutions: Outsourced HR, Food Safety & Operations in London',
     'Contact Born East Solutions about outsourced HR, food safety or operations support for your London restaurant, café or pub. Free 20-minute call in English or Thai.',
     SRC, extra_js='\n<script>window.BORN_EAST_CHAT_ENDPOINT="https://born-east-chat.borneast.workers.dev";</script><script src="contact.js?v=' + V + '"></script>')

# ================= PRIVACY (placeholder) =================
priv = f'''<section class="hero hero-svc"><div class="wrap"><h1>Privacy Policy</h1></div></section>
<section class="sec"><div class="wrap"><div class="placeholder-box"><p><strong>{PH('[Privacy Policy text to be supplied]')}</strong></p>
<p>This page will hold Born East Solutions’ Privacy Policy, explaining how personal data sent through the contact and price guide forms is used. The final text is still to be supplied.</p></div></div></section>'''
page('privacy', 'privacy', 'Privacy Policy | Born East Solutions', 'Privacy Policy for Born East Solutions, outsourced HR, food safety and operations support for hospitality businesses in London.', priv)

# ================= 404 =================
nf = f'''<section class="hero hero-svc"><div class="wrap"><h1>Page not found</h1><p class="lead">This page has moved or no longer exists.</p><div class="ctas">{btn('Home', 'index.html', 'outline')}{book_btn(th_too=False)}</div></div></section>'''
page('404', '', 'Page not found | Born East Solutions', 'Born East Solutions: outsourced HR, food safety and operations support for hospitality in London.', nf)
print('built')
