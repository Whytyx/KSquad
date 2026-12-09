#!/usr/bin/env python3
"""Apply Gayle's "Website Update Brief v1" copy to the REAL site (branch live-calm).
Layout, nav style, components, chat widget and forms stay as on the live site; only words/content change.
Re-runnable: always reads the pre-brief files from git commit BASE."""
import re, json, subprocess, os, html as H
ROOT = '/workspace/KSquad/'
SITE = ROOT + 'born-east/'
BASE = '09a997b'
V = 'calm3'

def orig(name):
    return subprocess.run(['git', '-C', ROOT, 'show', f'{BASE}:born-east/{name}'], capture_output=True, text=True, check=True).stdout

FONT_OLD = 'family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;0,6..72,500;1,6..72,400&amp;family=Inter:wght@400;500;600&amp;family=Noto+Sans+Thai:wght@400;500;600'
FONT_NEW = 'family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;0,6..72,700;1,6..72,500&amp;family=Inter:wght@400;500;600;700&amp;family=Noto+Sans+Thai:wght@400;500;600;700'
TH = {}   # new Thai strings: key -> text
def k(key, th):
    TH[key] = th
    return key

ICON = {
 'people': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="8" r="3.2"/><path d="M3.5 19.5c.6-3.3 2.8-5.2 5.5-5.2s4.9 1.9 5.5 5.2"/><circle cx="16.8" cy="9.2" r="2.5"/><path d="M15.9 14.4c2.5-.1 4.2 1.5 4.8 4.4"/></svg>',
 'process': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="4.5" width="14" height="16" rx="1.6"/><path d="M9 4.5V3h6v1.5"/><path d="M8.6 12.6l2.3 2.3 4.6-4.8"/></svg>',
 'profit': '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 20h17"/><path d="M5 15.5l4.4-4.4 3.4 3 6.2-6.6"/><path d="M14.8 7.5H19v4.2"/></svg>',
}
ARR = '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"/></svg>'
PH = '<span class="ph">%s</span>'

def btn(label, href, cls='btn', key=None):
    d = f' data-i18n="{key}"' if key else ''
    return f'<a class="{cls}" href="{href}"><span{d}>{label}</span> {ARR}</a>'

def hidden_call(service=None, pill=False):
    """Free-call button: kept in the markup with the brief's wording but hidden by the existing CSS rule
    (.call-btn{display:none}) until the calendar is ready."""
    q = 'contact.html?call=1' + (f'&amp;service={service}' if service else '')
    cls = 'pill light call-btn' if pill else 'btn call-btn lime'
    return btn('Book a free 20-minute call', q, cls, k('bc_call', 'ปรึกษาฟรี 20 นาที'))

THLINE = '<p class="th-only th-line" lang="th">คุยภาษาไทยได้ ปรึกษาฟรี 20 นาที</p>'

# ------------------------------------------------------------------ nav / footer
PAGES_NAV = [('index.html', 'Home', 'home', 'home'), ('SVC', 'Services', 'services', 'svc'),
             ('how-we-work.html', 'How We Work', 'how_we_work', 'how'), ('packages.html', 'Packages', k('bc_nav_packages', 'แพ็กเกจ'), 'packages'),
             ('about.html', 'About', 'about', 'about'), ('contact.html', 'Contact', 'contact', 'contact')]
SVC = [('people-employment.html', 'People', k('bc_nd_people', 'HR และเรื่องพนักงาน'), 'HR &amp; employment', 'people'),
       ('food-safety.html', 'Process', k('bc_nd_process', 'ความปลอดภัยด้านอาหารและระบบงาน'), 'Food safety &amp; systems', 'process'),
       ('profit.html', 'Profit', k('bc_nd_profit', 'งานปฏิบัติการและการหาลูกค้า'), 'Operations &amp; customer growth', 'profit')]

def nav_html(cur, pfx=''):
    out = []
    for href, label, key, c in PAGES_NAV:
        if c == 'svc':
            on = ' cur' if cur in ('people', 'process', 'profit') else ''
            items = ''.join(f'<a href="{pfx}{h}"><b>{p}</b><span class="dsub" data-i18n="{tk}">{d}</span></a>' for h, p, tk, d, _ in SVC)
            out.append(f'<div class="dd{on}"><button aria-expanded="false" class="ddb" data-i18n="services" type="button">Services <span aria-hidden="true">▾</span></button><div class="ddm">{items}</div></div>')
        else:
            cl = ' class="cur"' if c == cur else ''
            out.append(f'<a{cl} data-i18n="{key}" href="{pfx}{href}">{label}</a>')
    return '<nav class="nav" id="nav">' + ''.join(out)

def footer_html(pfx=''):
    old = orig('index.html')
    logo = re.search(r'<footer class="ftr"><div class="wrap ftr-g"><div>(<a class="brand light.*?</a>)', old, re.S).group(1)
    logo = logo.replace('href="index.html"', f'href="{pfx}index.html"')
    svc = ''.join(f'<a href="{pfx}{h}">{p}</a>' for h, p, tk, d, _ in SVC)
    return (f'<footer class="ftr"><div class="wrap ftr-g"><div>{logo}'
        f'<p data-i18n="{k("bc_ft_line", "บริการ HR ความปลอดภัยด้านอาหาร และงานปฏิบัติการ สำหรับร้านอาหารอิสระ")}">Outsourced HR, food safety and operations support for independent hospitality.</p>'
        f'<p class="stk" lang="en">people · process · profit</p></div>'
        f'<div><h4 data-i18n="services_2">Services</h4>{svc}</div>'
        f'<div><h4 data-i18n="company">Company</h4><a data-i18n="how_we_work" href="{pfx}how-we-work.html">How We Work</a><a data-i18n="bc_nav_packages" href="{pfx}packages.html">Packages</a><a data-i18n="about" href="{pfx}about.html">About</a><a data-i18n="contact" href="{pfx}contact.html">Contact</a>'
        f'<a data-i18n="{k("bc_privacy", "นโยบายความเป็นส่วนตัว")}" href="{pfx}privacy.html">Privacy Policy</a></div></div>'
        f'<div class="wrap ftr-b" data-i18n="2026_born_east_solutions_contact">© 2026 Born East Solutions. <a href="mailto:hello@borneastsolutions.com">hello@borneastsolutions.com</a></div>'
        f'<div class="wrap"><p class="ftr-legal" data-i18n="{k("bc_ft_legal", "Born East Solutions เป็นชื่อทางการค้าของ Gayle Kevalin เราให้บริการด้าน HR และการปฏิบัติตามกฎระเบียบ ไม่ใช่คำปรึกษาทางกฎหมาย เราไม่ใช่ทนายความ และไม่ให้คำปรึกษาเรื่องวีซ่าหรือการตรวจคนเข้าเมือง")}">Born East Solutions is a trading name of Gayle Kevalin. We provide HR and compliance support, not legal advice. We are not solicitors, and we do not give immigration or visa advice.</p></div>'
        f'</footer>')

def head(h, title, desc, tkey=None, dkey=None):
    t = H.escape(title, quote=False)
    d = H.escape(desc)
    ta = f' data-i18n="{tkey}"' if tkey else ''
    h = re.sub(r'<title[^>]*>.*?</title>', f'<title{ta}>{t}</title>', h, count=1, flags=re.S)
    da = f' data-i18n-attr="content:{dkey}"' if dkey else ''
    h = re.sub(r'<meta content="[^"]*"(?: data-i18n-attr="[^"]*")? name="description"/>', f'<meta content="{d}"{da} name="description"/>', h, count=1)
    h = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{H.escape(title)}" property="og:title"/>', h, count=1)
    h = re.sub(r'<meta content="[^"]*" property="og:description"/>', f'<meta content="{d}" property="og:description"/>', h, count=1)
    return h

def shell(name, cur, main, title, desc, tkey=None, dkey=None, pfx='', canon=None, extra_js='', body_class=None):
    h = orig(name)
    h = head(h, title, desc, tkey, dkey)
    # nav links
    h = re.sub(r'<nav class="nav" id="nav">.*?(?=<div aria-label="Language / ภาษา" class="lang lang-nav")', lambda m: nav_html(cur, pfx), h, count=1, flags=re.S)
    h = re.sub(r'<footer class="ftr">.*?</footer>', lambda m: footer_html(pfx), h, count=1, flags=re.S)
    if main is not None:
        h = re.sub(r'<main>.*?</main>', lambda m: '<main>\n' + main + '\n</main>', h, count=1, flags=re.S)
    h = h.replace('style.css?v=calm1', f'style.css?v={V}').replace('i18n.js?v=26', 'i18n.js?v=27').replace(FONT_OLD, FONT_NEW)
    if extra_js:
        h = h.replace('<script src="i18n.js', extra_js + '<script src="i18n.js', 1)
    if canon:
        for a in ('https://borneastsolutions.com/', ):
            pass
        h = re.sub(r'https://borneastsolutions\.com/[a-z-]*(?=")', lambda m: m.group(0), h)
    return h

def write(name, h):
    open(SITE + name, 'w').write(h)

# ------------------------------------------------------------------ shared blocks
def closing(h2, p, href='contact.html', th=None):
    """Real .cta closing block. th=(h2_key, p_key_or_None) when the Thai copy exists."""
    if th:
        hk, pk = th
        h2h = f'<h2 data-i18n="{hk}">{h2}</h2>'
        ph = f'<p class="cta-p en-only">{p}</p>'
    else:
        h2h = f'<h2>{h2}</h2>'; ph = f'<p class="cta-p">{p}</p>'
    gt = btn('Get in touch', href, 'pill light', 'get_in_touch').replace('<a class="pill light"', '<a class="pill light"')
    tl = '' if th else THLINE
    return (f'<section class="cta"><div class="cta-txt">{h2h}{ph}{tl}'
            f'<div class="cta-btns">{gt}{hidden_call(pill=True)}</div></div></section>')

def svc_hero(key, label, h1, intro, service):
    return (f'<section class="hero sub"><div class="wrap hero-g"><div class="hero-txt"><span class="eyebrow pl-tag">{ICON[key]}{label}</span>'
            f'<h1>{h1}</h1><div class="lead lead-multi"><p>{intro}</p></div>'
            f'<div class="ctas">{btn("Get in touch", f"contact.html?service={service}", "btn", "get_in_touch")}{hidden_call(service)}</div></div></div></section>')

def incl(title, items, extra=''):
    li = ''.join(f'<li>{i}</li>' for i in items)
    return f'<section class="sec"><div class="wrap split-i"><h2>{title}</h2><ul class="ph-list incl">{li}</ul></div></section>'

def sits(rows, title='Common situations I help with'):
    r = ''.join(f'<li><div><span class="sg-lab">The situation</span><h3 class="sg-q">{a}</h3></div><div><span class="sg-lab">What I do</span><p>{b}</p></div><div><span class="sg-lab">The result</span><p>{c}</p></div></li>' for a, b, c in rows)
    return (f'<section class="sec sec-line"><div class="wrap"><h2>{title}</h2>'
            f'<div class="sits3-h" aria-hidden="true"><span>The situation</span><span>What I do</span><span>The result</span></div><ul class="sits3">{r}</ul></div></section>')

def note(text):
    return f'<section class="sec sec-tight"><div class="wrap split-i"><span></span><p class="legal-help">{text}</p></div></section>'

# ================================================================== HOME
def home():
    pill_defs = [
     ('people', 'PEOPLE', 'HR &amp; employment support', 'Staff issues, contracts, handbooks, compliance and keeping good people.', 'Explore People', 'people-employment.html',
      'เรื่องพนักงาน อย่ารอให้เป็นปัญหา', 'หากจ้างคนที่ไม่มีสิทธิ์ทำงาน ร้านอาจถูกปรับสูงสุด £60,000 ต่อคน สัญญาจ้าง เอกสาร และการจัดการพนักงานที่ถูกต้อง ช่วยปกป้องธุรกิจของคุณ (เราไม่ให้คำปรึกษาเรื่องวีซ่าหรือการตรวจคนเข้าเมือง)'),
     ('process', 'PROCESS', 'Food safety &amp; systems', 'Hygiene visits, allergens, records and kitchens that are ready for inspection.', 'Explore Process', 'food-safety.html',
      'รักษาคะแนน 5 ดาวของร้านคุณ', 'ตรวจร้านรายเดือน รายงานพร้อมแผนแก้ไข เตรียมตัวก่อน EHO มาตรวจ จัดการเรื่องสารก่อภูมิแพ้ (Allergen) และบันทึกต่าง ๆ ให้ครบ'),
     ('profit', 'PROFIT', 'Operations &amp; customer growth', 'Less waste, sensible wage costs, better reviews and more customers.', 'Explore Profit', 'profit.html',
      'กำไรหายไปไหน?', 'ลดของเสีย จัดตารางงานให้คุ้มค่า ตอบรีวิว และดูแลโซเชียลมีเดียของร้าน'),
    ]
    pl = ''
    for key, tag, h, p, link, url, th_h, th_p in pill_defs:
        pl += (f'<li class="pillar pillar-{key}"><p class="pillar-tag" lang="en">{ICON[key]}<span>{tag}</span></p>'
               f'<h3 data-i18n="{k("bc_h_"+key+"_h", th_h)}">{h}</h3><p data-i18n="{k("bc_h_"+key+"_p", th_p)}">{p}</p>'
               f'<div class="pl-links"><a class="pl-link" href="{url}"><span data-i18n="{k("bc_h_more", "ดูรายละเอียด")}">{link}</span> {ARR}</a></div></li>')
    why = [('No salaries or recruitment.', 'You only pay for the support you use.'),
           ('Hospitality experience.', 'I’ve worked in hospitality myself, not just advised it.'),
           ('Flexible.', 'Book one project or get ongoing monthly support.'),
           ('English and Thai.', 'Talk it through in the language you’re most comfortable with.')]
    why_l = ''.join(f'<li><strong>{a}</strong> {b}</li>' for a, b in why)
    probs = [('“A staff member has raised a grievance and I don’t know what to do next.”', 'People', 'people-employment.html', 'people'),
             ('“We keep losing good staff.”', 'People', 'people-employment.html', 'people'),
             ('“The EHO could visit any day, and our records are behind.”', 'Process', 'food-safety.html', 'process'),
             ('“We’re busy, but the profit isn’t there.”', 'Profit', 'profit.html', 'profit'),
             ('“We’ve had a bad review and don’t know how to reply.”', 'Profit', 'profit.html', 'profit')]
    pr = ''.join(f'<li><a href="{u}"><span class="pq">{t}</span><span class="pl-to" lang="en">{ICON[c]}{p} {ARR}</span></a></li>' for t, p, u, c in probs)
    steps = [('Talk', 'a free 20-minute call to understand what’s going on.'), ('Review', 'a health check of where you are now.'),
             ('Plan', 'clear priorities for the months ahead.'), ('Support', 'a one-off project or ongoing monthly support.')]
    st = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in steps)
    main = f'''<section class="hero hero-home"><div class="wrap hero-g"><div class="hero-txt">
<p class="brandline" lang="en" aria-label="People, Process, Profit"><span>PEOPLE</span><i aria-hidden="true">·</i><span>PROCESS</span><i aria-hidden="true">·</i><span>PROFIT</span></p>
<h1 data-i18n="{k("bc_h_h1", "ผู้ช่วยร้านอาหารไทยในอังกฤษ ดูแลคะแนนสุขอนามัย และเรื่องพนักงานให้ถูกต้อง")}">Outsourced HR, food safety and operations support for independent restaurants, cafés and pubs.</h1>
<div class="lead lead-multi"><p data-i18n="{k("bc_h_lead", "ไม่ต้องจ้างทีม HR หรือผู้ดูแลมาตรฐานอาหารเอง เรามีประสบการณ์ในวงการร้านอาหารกว่า 15 ปี คุยภาษาไทยได้ เอกสารภาษาอังกฤษถูกต้องครบ")}">You don’t need a full HR, food safety or operations team. You need the right support when it matters, from someone who has worked in hospitality for 15 years.</p></div>
<div class="ctas">{btn("Let’s Talk About Your Business", "contact.html", "btn", "v2_talk_business")}{btn("See our services", "#services", "btn alt en-only")}{hidden_call()}</div></div></div></section>

<section class="sec pillars-sec" id="services"><div class="wrap"><div class="sec-head"><div><h2 class="en-only">One partner. Three areas that keep your business running.</h2></div></div>
<ul class="pillars p3">{pl}</ul></div></section>

<div aria-hidden="true" class="marquee"><div class="mq-in">{('<span lang="en">People</span><b aria-hidden="true">✦</b><span lang="en">Process</span><b aria-hidden="true">✦</b><span lang="en">Profit</span><b aria-hidden="true">✦</b><span data-i18n="restaurants">Restaurants</span><b aria-hidden="true">✦</b><span data-i18n="caf_s">Cafés</span><b aria-hidden="true">✦</b><span data-i18n="pubs">Pubs</span><b aria-hidden="true">✦</b>') * 3}</div></div>

<section class="who en-only" id="why"><div class="who-txt"><h2 class="big">Big-business support, without the <span class="u">big-business cost.</span></h2>
<p>Large chains have HR, compliance and operations departments. Most independent restaurants don’t, and don’t need to. Born East gives you that expertise when you need it, for as long as you need it.</p>
<ul class="why-l">{why_l}</ul></div></section>

<section class="sec en-only" id="problems"><div class="wrap"><h2>Sound <span class="u">familiar?</span></h2><ul class="probs">{pr}</ul></div></section>

<section class="sec sec-line en-only" id="how-it-works"><div class="wrap"><h2>Simple from the first call</h2><ol class="hsteps">{st}</ol></div></section>

<section class="sec sec-line en-only" id="gayle"><div class="wrap ab-intro"><figure class="ab-fig"><img src="img/team/gayle-v3.jpg" alt="Gayle Kevalin, Founder of Born East Solutions" width="800" height="1197"></figure>
<div class="ab-body"><p class="lead-quote">Hi, I’m Gayle. I spent 13 years helping Rosa’s Thai grow from 4 restaurants to more than 45, working closely with operations teams and managers on HR, compliance and new openings. Now I bring that experience to independent hospitality businesses.</p>
{btn("Read my story", "about.html", "btn alt")}</div></div></section>

{closing("What’s worrying you about your business right now?", "Tell me in a free 20-minute call, with no obligation.", th=(k("bc_h_cta", "คุยภาษาไทยได้ ปรึกษาฟรี 20 นาที"), None))}'''
    h = shell('index.html', 'home', main,
        'Outsourced HR, Food Safety & Operations for Hospitality in London | Born East Solutions',
        'Born East Solutions is an outsourced HR, food safety and operations partner for independent restaurants, cafés and pubs in London and the UK. People, Process, Profit.',
        k('bc_t_home', 'ที่ปรึกษา HR ความปลอดภัยอาหาร และการบริหารร้านอาหารไทยในลอนดอน | Born East Solutions'),
        k('bc_d_home', 'Born East Solutions ผู้ช่วยด้าน HR ความปลอดภัยอาหาร และงานปฏิบัติการสำหรับร้านอาหารไทยในอังกฤษ คุยภาษาไทยได้'))
    write('index.html', h)

# ================================================================== PEOPLE
def people():
    m = svc_hero('people', 'People', 'HR support for hospitality businesses without an HR department',
        'From a single staff issue to a full year’s people plan, I’ll help you manage your team fairly, stay compliant and keep good people.', 'people')
    m += incl('What’s included', ['Employee relations: grievances, disciplinaries, absence and conduct', 'Investigations, run fairly and documented properly',
        'Contracts, policies and employee handbooks, written or reviewed', 'Keeping up with employment law changes, including the Employment Rights Act and the Fair Work Agency',
        'Onboarding new starters properly from day one', 'Performance management and support for managers', 'Benefits and wellbeing',
        'Retention and engagement strategy', 'Annual people planning and people budgets', 'HR audit and 12-month action plan',
        'Right-to-work record keeping (we don’t give visa or immigration advice)'])
    m += sits([
        ('A chef has raised a grievance against the head chef', 'Guide you through a fair process, run the investigation, prepare letters and notes', 'A defensible decision and less risk of a tribunal claim'),
        ('Staff leave within their first 3 months', 'Review why people are leaving, fix onboarding, set up check-ins', 'People stay longer and you spend less on recruiting'),
        ('Your contracts and handbook are years out of date', 'Audit the documents, then rewrite them to current law', 'Clear rules, and protection for both sides'),
        ('You’re opening a second site', 'Plan staffing, a people budget and a structure for managers', 'Growth that’s planned, not chaotic')])
    m += '<section class="sec sec-line"><div class="wrap split-i"><h2>When you need a solicitor</h2><p class="legal-help">If a case goes to tribunal or needs formal legal advice, I’ll help you find the right legal support.</p></div></section>'
    m += closing('What’s worrying you about your business right now?', 'Tell me in a free 20-minute call, with no obligation.')
    write('people-employment.html', shell('people-employment.html', 'people', m,
        'People: Outsourced HR & Employment Support for Hospitality in London | Born East Solutions',
        'Outsourced HR for independent restaurants, cafés and pubs in London: grievances, investigations, contracts, handbooks, onboarding and employment law changes.'))

# ================================================================== PROCESS
def process():
    m = svc_hero('process', 'Process', 'Food safety support that keeps you inspection-ready',
        'Your hygiene rating is on your door and online. I’ll help you protect it with regular visits, clear records and a team that knows what to do.', 'food-safety')
    m += incl('What’s included', ['Food safety and hygiene visits (internal audits)', 'A written report and action plan after every visit',
        'Checking progress against the previous visit’s actions', 'Setting up and reviewing record keeping (SFBB / HACCP-based)',
        'Allergen management, including an allergen matrix and front-of-house process', 'Cleaning schedules and food storage',
        'Preparing for an EHO inspection', 'Staff briefings and toolbox talks'])
    m += sits([
        ('You’re due an EHO inspection and the records are patchy', 'Run a mock audit, organise records, brief staff', 'You go into the inspection prepared and confident'),
        ('You’ve changed the menu and the allergen information is out of date', 'Update the allergen matrix and train front-of-house', 'Clear answers for customers and less risk'),
        ('Your rating dropped to 3', 'Turn the inspector’s report into an action plan, then follow up monthly', 'A clear route to re-inspection')])
    m += ('<section class="sec sec-line"><div class="wrap split-i"><h2>Ways to work together</h2><ul class="legal grid4 ways">'
          '<li><h3>Monthly visits</h3><p>Regular check, report and action plan</p></li>'
          '<li><h3>One-off</h3><p>An EHO preparation review, an allergen set-up or a records overhaul</p></li></ul></div></section>')
    m += note('I can’t guarantee a hygiene rating. That’s the inspector’s decision. What I can do is make sure you’re as prepared as possible. Site visits across London included. Further afield, travel is quoted.')
    m += closing('What’s worrying you about your business right now?', 'Tell me in a free 20-minute call, with no obligation.')
    write('food-safety.html', shell('food-safety.html', 'process', m,
        'Process: Food Safety & Systems Support for Hospitality in London | Born East Solutions',
        'Outsourced food safety support for London restaurants, cafés and pubs: hygiene visits, SFBB and HACCP-based records, allergen matrix and EHO inspection preparation.'))

# ================================================================== PROFIT
def profit():
    m = svc_hero('profit', 'Profit', 'Run smoother. Waste less. Win more customers.',
        'Being busy doesn’t always mean being profitable. I’ll help you find where money is leaking out, and help you bring more customers in.', 'planning')
    def ul(items): return '<ul class="ph-list incl">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
    m += ('<section class="sec"><div class="wrap"><h2>What’s included</h2><div class="two">'
          '<div><h3>Part 1: Operations</h3>' + ul(['Processes and routines that run smoothly every day', 'Reviewing waste: ordering, prep and portions', 'Wage costs: matching rotas to how busy you are', 'Practical tools: a rota template and a wage-cost tracker', 'Day-to-day staff and operational problems']) + '</div>'
          '<div><h3>Part 2: Customer &amp; Marketing Support</h3>' + ul(['Social media strategy and regular posts', 'Replying to reviews, complaints and enquiries', 'Sending enquiries to the right person in your team', 'Working alongside your in-house marketing person']) + '</div></div></div></section>')
    m += sits([
        ('Food waste is high and margins are thin', 'Review stock, prep and ordering', 'Less waste and better margins'),
        ('The rota is full but the quiet shifts don’t pay', 'Compare staff costs with sales by shift', 'The right people on at the right time'),
        ('Reviews come in with no replies', 'Set up review replies and complaint handling', 'A better reputation and more trust online'),
        ('Your social media is quiet and posts are random', 'Create a content plan and post regularly', 'More visibility and more bookings')])
    m += closing('What’s worrying you about your business right now?', 'Tell me in a free 20-minute call, with no obligation.')
    h_ = shell('business-planning.html', 'profit', m,
        'Profit: Operations & Customer Growth for Hospitality in London | Born East Solutions',
        'Outsourced operations support for independent London restaurants, cafés and pubs: less waste, wage costs matched to sales, review replies and social media.')
    write('profit.html', h_.replace('business-planning', 'profit'))

# ================================================================== HOW WE WORK
def how():
    old = orig('how-we-work.html')
    icons = re.findall(r'<span class="ico">(<svg.*?</svg>)</span>', old, re.S)
    steps = [('Free 20-minute call.', 'Tell me what’s going on. There’s no obligation.'),
             ('Health check.', 'I review where you stand in HR, food safety or operations, whichever matters most.'),
             ('Plan.', 'You get clear priorities, not a 50-page report.'),
             ('Choose how we work (three options below).', '')]
    st = ''.join(f'<li><span class="st-txt"><strong>{a}</strong>' + (f'<span>{b}</span>' if b else '') + '</span></li>' for a, b in steps)
    opts = [('Advice', 'Quick help when something comes up.', 'For example: one staff issue.'),
            ('Project', 'One piece of work, done properly.', 'For example: a new handbook or an EHO preparation.'),
            ('Ongoing', 'A monthly partner who knows your business.', 'For example: monthly HR support and site visits.')]
    mo = ''.join(f'<div class="model"><div class="mtop"><span class="nb{" t" if i == 1 else ""}">0{i+1}</span><span class="ico">{icons[i]}</span></div><h3>{a}</h3><p>{b}</p><p class="m-eg">{c}</p></div>' for i, (a, b, c) in enumerate(opts))
    m = (f'<section class="hero sub pad"><div class="wrap hero-g"><div class="hero-txt"><h1>How we work</h1><div class="lead lead-multi"><p>Understand first. Then work together.</p></div></div></div></section>\n'
         f'<section class="sec green"><div class="wrap"><ol class="fsteps st2">{st}</ol></div></section>\n'
         f'<section class="sec"><div class="wrap"><h2>Three ways to work together</h2><div class="models">{mo}</div>'
         f'<div class="ctas ctas-row">{btn("Request our price guide", "packages.html#price-guide", "btn alt")}{hidden_call()}</div></div></section>\n'
         + closing('What’s worrying you about your business right now?', 'Tell me in a free 20-minute call, with no obligation.'))
    write('how-we-work.html', shell('how-we-work.html', 'how', m,
        'How We Work: Outsourced HR, Food Safety & Operations Support in London | Born East Solutions',
        'How Born East works with London hospitality businesses: a free 20-minute call, a health check, a clear plan, then advice, a project or ongoing monthly support.'))

# ================================================================== PACKAGES
def packages():
    pk = [('HR Essentials', 'Day-to-day HR support for small teams'), ('People Support', 'Fuller HR support for growing teams'),
          ('Food Safety Monthly', 'Monthly visit, report and action plan'), ('Hospitality Support', 'HR, food safety and operations together'),
          ('One-off projects', 'Handbook, investigation, EHO preparation, allergen set-up, operations set-up')]
    rows = ''.join(f'<li><h3 class="sg-q">{a}</h3><p>{b}</p></li>' for a, b in pk)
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
<button class="btn" type="submit"><span>Request our price guide</span></button>
<p class="note" id="pg-msg" role="status" aria-live="polite" hidden></p>
</form>'''
    m = (f'<section class="hero sub pad"><div class="wrap hero-g"><div class="hero-txt"><h1>Packages</h1><div class="lead lead-multi"><p><strong>Support that fits the size of your business</strong></p>'
         f'<p>Every business is different, so I tailor each package to your team size, number of sites and needs.</p></div></div></div></section>\n'
         f'<section class="sec"><div class="wrap"><ul class="pk-list">{rows}</ul></div></section>\n'
         f'<section class="sec sec-line" id="price-guide"><div class="wrap split-i"><div><h2>Want to see prices?</h2><p class="lead">Request our price guide and I’ll send it straight over.</p>'
         f'<button class="btn" type="button" id="pg-open" aria-controls="pg-wrap" aria-expanded="false"><span>Request our price guide</span> {ARR}</button></div>'
         f'<div id="pg-wrap" class="pg-wrap">{form}</div></div></section>\n'
         + closing('What’s worrying you about your business right now?', 'Tell me in a free 20-minute call, with no obligation.'))
    js = '<script>window.BORN_EAST_CHAT_ENDPOINT="https://born-east-chat.borneast.workers.dev";</script><script src="price-guide.js?v=%s"></script>\n' % V
    # packages.html has no pre-brief original; build from the how-we-work shell
    h = shell('how-we-work.html', 'packages', m,
        'Packages: Outsourced HR, Food Safety & Operations for London Hospitality | Born East Solutions',
        'Born East packages for independent hospitality in London: HR Essentials, People Support, Food Safety Monthly, Hospitality Support and one-off projects. Request the price guide.', extra_js=js)
    h = h.replace('https://borneastsolutions.com/how-we-work', 'https://borneastsolutions.com/packages')
    write('packages.html', h)

# ================================================================== ABOUT (blocks: hero, highlight cards, story, experience cards, icon cards, education, CTA)
def ico(d):
    return f'<span class="ab2-ico" aria-hidden="true"><svg viewBox="0 0 24 24">{d}</svg></span>'
IC = {
 'people': '<circle cx="9" cy="8" r="3.2"/><path d="M3.5 19.5c.6-3.3 2.8-5.2 5.5-5.2s4.9 1.9 5.5 5.2"/><circle cx="16.8" cy="9.2" r="2.5"/><path d="M15.9 14.4c2.5-.1 4.2 1.5 4.8 4.4"/>',
 'process': '<rect x="5" y="4.5" width="14" height="16" rx="1.6"/><path d="M9 4.5V3h6v1.5"/><path d="M8.6 12.6l2.3 2.3 4.6-4.8"/>',
 'events': '<rect x="4" y="5.5" width="16" height="14.5" rx="1.6"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/>',
 'why': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
 'how': '<path d="M4 5.5h16v10.5H9.5L4 20z"/><path d="M8 10h8"/>',
 'edu': '<path d="M2.5 9.5L12 5l9.5 4.5L12 14z"/><path d="M6.5 11.5v4.5c1.5 1.6 3.4 2.5 5.5 2.5s4-.9 5.5-2.5v-4.5"/>',
}
def about():
    hl = [('15+ years', 'in UK hospitality'), ('4 to 45+', 'restaurants I helped a business grow through'),
          ('Multi-site', 'HR, operations &amp; compliance'), ('English &amp; Thai', 'support in your language')]
    hl_h = ''.join(f'<li class="ab2-card ab2-stat"><strong>{a}</strong><span>{b}</span></li>' for a, b in hl)
    def ul(items): return '<ul class="ph-list incl1">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
    th1 = 'ดิฉันอยู่ในวงการร้านอาหารในอังกฤษมากว่า 15 ปี ร่วมงานกับ Rosa’s Thai ตั้งแต่ปี 2013 ตอนที่มีเพียง 4 สาขา และมีส่วนช่วยให้เติบโตจนมีมากกว่า 45 สาขาทั่วสหราชอาณาจักร'
    th2 = 'ทำงานใกล้ชิดกับทีมปฏิบัติการและผู้จัดการร้านในสภาพแวดล้อมที่เร่งรีบ วางกลยุทธ์และงบประมาณด้านบุคลากรประจำปี สื่อสารกับผู้จัดการทุกเดือน ร่างนโยบายและคู่มือพนักงาน จัดการปัญหาพนักงานที่ซับซ้อน รวมถึงดูแลความปลอดภัยด้านอาหาร สุขภาพและความปลอดภัย ใบอนุญาต และการเปิดสาขาใหม่'
    th3 = 'ดิฉันเข้าใจดีว่าเจ้าของร้านอิสระต้องรับมือทุกอย่างเอง จึงก่อตั้ง Born East ขึ้นเพื่อให้ร้านอาหารไทยได้รับการดูแลแบบเดียวกับเครือร้านใหญ่ โดยไม่ต้องจ้างทีมเอง'
    m = f"""<section class="sec z-a ab2-hero"><div class="wrap ab2-grid"><div class="ab2-txt">
<span class="eyebrow" data-i18n="about">About</span>
<h1 class="ab2-h1" data-i18n="{k("bc_a_h1", "สวัสดีค่ะ ดิฉัน Gayle Kevalin ผู้ก่อตั้ง Born East Solutions")}">Hi, I’m Gayle Kevalin.</h1>
<p class="ab2-role en-only">Founder of Born East Solutions</p>
<p class="lead en-only">I spent 13 years helping Rosa’s Thai grow from 4 restaurants to more than 45, working closely with operations teams and managers on HR, compliance and new openings.</p>
<p class="lead th-only" lang="th">{th1}</p>
<div class="ctas">{btn("Get in touch", "contact.html", "btn", "get_in_touch")}{hidden_call()}</div></div>
<figure class="ab2-fig"><img src="img/team/gayle-v3.jpg" alt="Gayle Kevalin, Founder of Born East Solutions" width="800" height="1197" fetchpriority="high"></figure></div></section>

<section class="sec z-f ab2-hl en-only"><div class="wrap"><ul class="ab2-cards4">{hl_h}</ul></div></section>

<section class="sec z-a en-only"><div class="wrap ab2-split"><div><h2>My story</h2></div><div class="ab2-prose">
<p class="ab2-big">I’ve spent more than 15 years in UK hospitality. For 13 of them I was at Rosa’s Thai, which I joined in 2013 when it had four restaurants. I helped it grow to more than 45 across the UK, and by the time I left I was leading HR.</p>
<p>I’ve worked side by side with operations teams and restaurant managers in a busy, fast-paced environment. That means I understand a restaurant from every side. I know what a kitchen feels like on a Saturday night, what an inspector looks for, and how to handle a difficult staff issue fairly while service keeps running.</p></div></div></section>

<section class="sec z-b en-only"><div class="wrap"><h2 class="ab2-h2">My experience</h2><div class="ab2-cards3">
<div class="ab2-card">{ico(IC["people"])}<h3>People and HR</h3>{ul(['Set the yearly HR strategy and people budget', 'Ran monthly updates and briefings with the operations team and restaurant managers', 'Wrote and updated policies and handbooks', 'Handled complex staff issues, including grievances, disciplinaries and investigations', 'Planned staffing levels, onboarding, payroll support and day-to-day people management across many sites', 'Led staff wellbeing and compliance projects', 'Coached managers so they could deal with people issues confidently themselves'])}</div>
<div class="ab2-card">{ico(IC["process"])}<h3>Operations and compliance</h3>{ul(['Helped open new restaurants: set-up, staffing, training and processes', 'Kept standards high in health and safety, food safety and licensing', 'Built induction programmes, training materials and service standards for front- and back-of-house teams', 'Helped roll out audits, online ordering systems and operational controls'])}</div>
<div class="ab2-card">{ico(IC["events"])}<h3>Customers and events</h3><p>Before Rosa’s, I managed bookings and events for a London Thai restaurant group, from weddings to private dinners. I also handled customer enquiries and helped with social media.</p><p>I then spent 18 months supporting the managing director of another Thai restaurant business.</p></div>
</div></div></section>

<section class="sec z-a en-only"><div class="wrap"><div class="ab2-cards2">
<div class="ab2-card ab2-card-lg">{ico(IC["why"])}<h3>Why I started Born East</h3><p>Big chains have HR, compliance and operations teams. Independent restaurants usually have an owner doing everything at once.</p>
<p>I’ve seen what the right support makes possible: calmer teams, fewer problems, and businesses that can grow with confidence. I started Born East Solutions in November 2026 to bring that support to independent restaurants, cafés and pubs, without the cost of a full department.</p></div>
<div class="ab2-card ab2-card-lg">{ico(IC["how"])}<h3>How I work</h3><p>Understand first, then work together. I’ll take time to learn how your business really runs before suggesting anything. You’ll get practical advice you can actually use, not a 50-page report. We can talk in English or Thai, and all your paperwork will be done properly in English.</p></div>
</div></div></section>

<section class="sec z-b en-only"><div class="wrap"><div class="ab2-card ab2-edu">{ico(IC["edu"])}<div><h3>Education</h3><p>MA International Business, University of Greenwich (2010)</p></div></div></div></section>

<section class="sec z-b th-only"><div class="wrap"><div class="ab2-cards2" lang="th">
<div class="ab2-card ab2-card-lg">{ico(IC["people"])}<p>{th2}</p></div>
<div class="ab2-card ab2-card-lg">{ico(IC["why"])}<p>{th3}</p></div></div></div></section>
<section class="sec z-f th-only"><div class="wrap"><p class="ab2-statement" lang="th">คุยภาษาไทยได้ เอกสารภาษาอังกฤษถูกต้องครบ</p></div></section>
<section class="sec z-a th-only"><div class="wrap"><div class="ab2-card ab2-edu" lang="th">{ico(IC["edu"])}<div><p>การศึกษา: ปริญญาโท International Business, University of Greenwich (2010)</p></div></div></div></section>

{closing("What’s worrying you about your business right now?", "Tell me in a free 20-minute call, with no obligation.", th=(k("bc_h_cta", "คุยภาษาไทยได้ ปรึกษาฟรี 20 นาที"), None))}"""
    write('about.html', shell('about.html', 'about', m,
        'About Gayle Kevalin: Hospitality HR, Food Safety & Operations in London | Born East Solutions',
        'Gayle Kevalin has 15+ years in UK hospitality, including 13 years at Rosa’s Thai. She now gives independent London restaurants outsourced HR, food safety and operations support.',
        k('bc_t_about', 'เกี่ยวกับ Gayle Kevalin ผู้ก่อตั้ง Born East Solutions'), k('bc_d_about', 'Gayle Kevalin มีประสบการณ์ในวงการร้านอาหารในอังกฤษกว่า 15 ปี ปัจจุบันดูแลเรื่อง HR ความปลอดภัยด้านอาหาร และงานปฏิบัติการให้ร้านอาหารอิสระในลอนดอน')))

# ================================================================== CONTACT (kept, plus one line, Process/Profit labels)
def contact():
    h = shell('contact.html', 'contact', None, 'Contact Born East Solutions: Outsourced HR, Food Safety & Operations in London | Born East Solutions'.replace(' | Born East Solutions', ''),
        'Contact Born East Solutions about outsourced HR, food safety or operations support for your London restaurant, café or pub. Free 20-minute call in English or Thai.')
    line = f'<p class="ct-line lead" data-i18n="{k("bc_ct_line", "ปรึกษาฟรี 20 นาที ไม่มีข้อผูกมัด คุยภาษาไทยหรืออังกฤษได้")}">Free 20-minute call. No obligation. Speak in English or Thai.</p>'
    a = '<div class="ctas"><a class="btn" href="#lead-form">'
    assert a in h
    h = h.replace(a, line + '\n\n' + a, 1)
    old_opts = re.search(r'<option data-i18n="people_employment" value="people">.*?<option data-i18n="not_sure_other" value="general">', h, re.S).group(0)
    new_opts = ('<option value="people">People</option><option value="food-safety">Process</option><option value="planning">Profit</option>'
                '<option data-i18n="not_sure_other" value="general">')
    h = h.replace(old_opts, new_opts)
    write('contact.html', h)

def other():
    for f in ('privacy.html', 'terms.html'):
        h = orig(f)
        h = re.sub(r'<nav class="nav" id="nav">.*?(?=<div aria-label="Language / ภาษา" class="lang lang-nav")', lambda m: nav_html(''), h, count=1, flags=re.S)
        h = re.sub(r'<footer class="ftr">.*?</footer>', lambda m: footer_html(), h, count=1, flags=re.S)
        h = h.replace('style.css?v=calm1', f'style.css?v={V}').replace('i18n.js?v=26', 'i18n.js?v=27').replace(FONT_OLD, FONT_NEW)
        write(f, h)
    h = orig('404.html')
    h = re.sub(r'<nav class="nav" id="nav">.*?(?=<div aria-label="Language / ภาษา" class="lang lang-nav")', lambda m: nav_html('', '/'), h, count=1, flags=re.S)
    h = re.sub(r'<footer class="ftr">.*?</footer>', lambda m: footer_html('/'), h, count=1, flags=re.S)
    h = h.replace('style.css?v=calm1', f'style.css?v={V}').replace('i18n.js?v=26', 'i18n.js?v=27').replace(FONT_OLD, FONT_NEW)
    write('404.html', h)

# ------------------------------------------------------------------ site files
def site_files():
    urls = ['', 'people-employment', 'food-safety', 'profit', 'how-we-work', 'packages', 'about', 'contact', 'privacy', 'terms']
    old = orig('sitemap.xml')
    tail = old[old.index('</urlset>'):]
    head_ = old[:old.index('<url>')]
    bodies = []
    for u in urls:
        loc = 'https://borneastsolutions.com/' + u
        bodies.append(f'  <url><loc>{loc}</loc>\n    <xhtml:link rel="alternate" hreflang="en" href="{loc}"/>\n    <xhtml:link rel="alternate" hreflang="th" href="{loc}?lang=th"/>\n    <xhtml:link rel="alternate" hreflang="x-default" href="{loc}"/>\n  </url>\n')
    if 'privacy' not in old: pass
    write('sitemap.xml', head_ + ''.join(bodies) + tail)
    write('llms.txt', '''# Born East Solutions

> Born East Solutions is an outsourced HR, food safety and operations partner for independent restaurants, cafés and pubs in London and the UK. People, Process, Profit. Founded by Gayle Kevalin, who has more than 15 years in UK hospitality. Support is available in English and Thai.

## Services

- [People](https://borneastsolutions.com/people-employment): HR support for hospitality businesses without an HR department: grievances, investigations, contracts, handbooks, onboarding and employment law changes.
- [Process](https://borneastsolutions.com/food-safety): Food safety support: hygiene visits, written reports and action plans, SFBB / HACCP-based records, allergen matrix and EHO inspection preparation.
- [Profit](https://borneastsolutions.com/profit): Operations and customer growth: less waste, wage costs matched to sales, review replies and social media.

## About and working together

- [About Gayle Kevalin](https://borneastsolutions.com/about): Background in UK hospitality, including 13 years at Rosa's Thai.
- [How we work](https://borneastsolutions.com/how-we-work): A free 20-minute call, a health check, a clear plan, then advice, a project or ongoing monthly support.
- [Packages](https://borneastsolutions.com/packages): HR Essentials, People Support, Food Safety Monthly, Hospitality Support and one-off projects. A price guide is available on request.
- [Contact](https://borneastsolutions.com/contact): Tell us about your business and what you need help with.

## Optional

- [Privacy policy](https://borneastsolutions.com/privacy)
- [Terms](https://borneastsolutions.com/terms)
''')
    hd = orig('_headers')
    hd = hd.replace('/business-planning\n', '/profit\n').replace('/customer-experience\n', '/packages\n')
    write('_headers', hd)
    write('_redirects', '/pricing /packages 301\n/pricing.html /packages 301\n/customer-experience /profit 301\n/customer-experience.html /profit 301\n/business-planning /profit 301\n/business-planning.html /profit 301\n')

def i18n():
    s = orig('i18n.js')
    marker = '\n};\nvar KEY='
    i = s.index(marker)
    pre = s[:i].rstrip()
    add = ',\n'.join(f' {json.dumps(kk, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for kk, v in TH.items())
    if not pre.endswith(','): pre += ','
    write('i18n.js', pre + '\n' + add + s[i:])

if __name__ == '__main__':
    home(); people(); process(); profit(); how(); packages(); about(); contact(); other(); site_files(); i18n()
    for f in ('business-planning.html', 'customer-experience.html'):
        if os.path.exists(SITE + f): os.remove(SITE + f)
    print('ok', len(TH), 'new TH keys')
