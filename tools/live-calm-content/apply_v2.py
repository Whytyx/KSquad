#!/usr/bin/env python3
"""Website Update Brief v2 (Gayle, Dec 2026) on branch live-calm.
Reuses the page shell from apply.py (real site header/footer/head, rebuilt from BASE) and replaces
every page body with brief v2 copy. Company voice, no chat widget, no prices.
Run: python3 apply_v2.py"""
import re, os, json, html as H
import apply as A
from apply import k, ARR, ICON, write, orig

A.V = V = 'v4a'
TH = A.TH
SITE = A.SITE
PH = lambda t: f'<span class="ph">{t}</span>'

def btn(label, href, cls='btn', key=None):
    return A.btn(label, href, cls, key)

CALL_KEY = k('b2_call', 'ปรึกษาฟรี 20 นาที')
def call(cls='btn', label='Book a free 20-minute call', key=CALL_KEY, service=None):
    """Free 20-minute call button. Built as the brief asks, hidden by the existing rule .call-btn{display:none}
    until the owner switches booking on (one CSS line)."""
    q = 'contact.html?call=1' + (f'&amp;service={service}' if service else '')
    return f'<a class="{cls} call-btn" href="{q}" data-track="book-call"><span data-i18n="{key}">{label}</span> {ARR}</a>'

PRICE_BTN = lambda cls='btn alt': f'<a class="{cls}" href="packages.html#price-guide" data-track="price-guide"><span>Request our price guide</span> {ARR}</a>'
TH_NOTE = ''

# ---------------------------------------------------------------- footer (brief v2 section 10)
def footer_html(pfx=''):
    old = orig('index.html')
    logo = re.search(r'<footer class="ftr"><div class="wrap ftr-g"><div>(<a class="brand light.*?</a>)', old, re.S).group(1)
    logo = logo.replace('href="index.html"', f'href="{pfx}index.html"').replace('alt="Born East Solutions"', 'alt="Born East Solutions logo"')
    svc = ''.join(f'<a href="{pfx}{h}">{p}</a>' for h, p in (('people-employment.html', 'People'), ('food-safety.html', 'Process'), ('profit.html', 'Profit')))
    return (f'<footer class="ftr"><div class="wrap ftr-g"><div>{logo}'
        f'<p data-i18n="{k("b2_ft_line", "Born East Solutions · บริการ HR ความปลอดภัยด้านอาหาร และงานปฏิบัติการ สำหรับร้านอาหารอิสระ")}">Born East Solutions · Outsourced HR, food safety and operations support for independent hospitality</p>'
        f'<p class="ftr-contact"><a href="mailto:hello@borneastsolutions.com">hello@borneastsolutions.com</a><br>London, UK</p></div>'
        f'<div><h4 data-i18n="services_2">Services</h4>{svc}</div>'
        f'<div><h4 data-i18n="company">Company</h4><a data-i18n="how_we_work" href="{pfx}how-we-work.html">How We Work</a><a data-i18n="bc_nav_packages" href="{pfx}packages.html">Packages</a>'
        f'<a data-i18n="about" href="{pfx}about.html">About</a><a data-i18n="contact" href="{pfx}contact.html">Contact</a>'
        f'<a data-i18n="privacy_notice" href="{pfx}privacy.html">Privacy Notice</a><a href="https://www.linkedin.com/in/kevalin-kitiyanuphap-85b54170" target="_blank" rel="noopener">LinkedIn</a></div></div>'
        f'<div class="wrap ftr-b">© 2026 Born East Solutions.</div>'
        f'<div class="wrap"><p class="ftr-legal" data-i18n="{k("b2_ft_legal", "Born East Solutions เป็นชื่อทางการค้าของ Kevalin Kitiyanuphap เราให้บริการด้าน HR และการปฏิบัติตามกฎระเบียบ ไม่ใช่คำปรึกษาทางกฎหมาย เราไม่ใช่ทนายความ และไม่ให้คำปรึกษาเรื่องวีซ่าหรือการตรวจคนเข้าเมือง")}">Born East Solutions is a trading name of Kevalin Kitiyanuphap. We provide HR and compliance support, not legal advice. We are not solicitors, and we do not give immigration or visa advice.</p>'
        f'</div></footer>')
_footer_raw = footer_html
def footer_html(pfx=''):
    return autotag(_footer_raw(pfx))
A.footer_html = footer_html

# ---------------------------------------------------------------- Thai mirror: tag English text units with Thai from th_map.py
import hashlib
from bs4 import BeautifulSoup, NavigableString, Comment
from th_map import M as THM
MISSING = set()
IGNORE_EN = {'People', 'Process', 'Profit', 'EN', 'LinkedIn', 'Instagram', 'Facebook', 'BORN EAST', 'SOLUTIONS', '404', 'Born East',
             '© 2026 Born East Solutions.', 'hello@borneastsolutions.com', '£30,000', '£22,500', '£45,000', '£60,000', '1', '7'}
def _norm(t):
    t = re.sub(r'\s+', ' ', t).strip()
    return re.sub(r'\s+([,.;:!?)])', r'\1', t)
def _key(t): return 'v4_' + hashlib.md5(t.encode()).hexdigest()[:8]
def _plain(h): return re.sub(r'<[^>]+>', '', h)
def autotag(frag):
    soup = BeautifulSoup(frag, 'html.parser')
    for el in soup.select('.nd-c, .legend li, .ct-list li, .ftr-contact'):
        for c in list(el.children):
            if isinstance(c, NavigableString) and not isinstance(c, Comment) and c.strip():
                sp = soup.new_tag('span'); sp.string = c.strip(); c.replace_with(sp)
    def walk(el):
        if el.name in ('script', 'style', 'svg', 'noscript', 'title'): return
        cls = el.get('class', [])
        if el.has_attr('data-i18n') or {'en-only', 'th-only', 'hp', 'ph'} & set(cls) or el.get('lang') in ('en', 'th'): return
        direct = any(isinstance(c, NavigableString) and not isinstance(c, Comment) and c.strip() for c in el.children)
        if direct:
            t = _norm(el.get_text(' '))
            if t in THM and not el.find(['input', 'select', 'textarea']):
                key = _key(t); el['data-i18n'] = key; TH[key] = THM[t]
            elif re.search('[A-Za-z]', t) and t not in IGNORE_EN:
                MISSING.add(t)
            return
        for c in list(el.children):
            if hasattr(c, 'name') and c.name: walk(c)
    for c in list(soup.children):
        if hasattr(c, 'name') and c.name: walk(c)
    for el in soup.find_all(['td', 'th']):
        t = el.get('data-l')
        if t and t in THM:
            key = _key(t); el['data-i18n-attr'] = 'data-l:' + key; TH[key] = _plain(THM[t])
    return str(soup).replace('viewbox=', 'viewBox=')

# strings used by price-guide.js
for _k, _v in (('pg_missing', 'กรุณากรอกช่องที่จำเป็น: '), ('pg_l_name', 'ชื่อ'), ('pg_l_business', 'ชื่อร้านหรือธุรกิจ'), ('pg_l_email', 'อีเมล'),
               ('pg_l_staff', 'จำนวนพนักงาน'), ('pg_l_consent', 'การยินยอม'), ('pg_bad_email', 'กรุณาตรวจสอบอีเมลอีกครั้ง'),
               ('pg_no_ep', 'ระบบส่งแบบฟอร์มยังไม่เชื่อมต่อ จึงยังไม่ได้ส่งข้อมูล'), ('pg_sending', 'กำลังส่ง…'),
               ('pg_ok', 'ขอบคุณค่ะ เราจะส่งรายละเอียดราคาให้ทางอีเมลโดยเร็ว'), ('pg_rate', 'ส่งบ่อยเกินไป กรุณารอสักครู่แล้วลองใหม่'),
               ('pg_not_conf', 'ระบบส่งแบบฟอร์มยังไม่เปิดใช้งาน จึงยังไม่ได้ส่งข้อมูล'),
               ('pg_fail', 'ขออภัย ตอนนี้ส่งคำขอไม่ได้ จึงยังไม่ได้ส่งข้อมูล กรุณาลองใหม่ภายหลัง'), ('fl_consent', 'การยินยอม'), ('fl_msg', 'สิ่งที่กังวล')):
    k(_k, _v)

TITLES_TH = {
 'people-employment.html': 'บริการ HR สำหรับร้านอาหารในลอนดอน | Born East Solutions',
 'food-safety.html': 'ความปลอดภัยด้านอาหารและระบบงานสำหรับร้านอาหารในลอนดอน | Born East Solutions',
 'profit.html': 'การบริหารร้านและการเพิ่มลูกค้าสำหรับร้านอาหารในลอนดอน | Born East Solutions',
 'how-we-work.html': 'วิธีทำงานของเรา | HR ความปลอดภัยด้านอาหาร และการบริหารร้านในลอนดอน | Born East Solutions',
 'packages.html': 'แพ็กเกจ | HR ความปลอดภัยด้านอาหาร และการบริหารร้านในลอนดอน | Born East Solutions',
 'contact.html': 'ติดต่อ Born East Solutions | HR ความปลอดภัยด้านอาหาร และการบริหารร้านในลอนดอน',
}
def page(name, src, cur, main, title, desc, tkey=None, dkey=None, pfx='', extra_js='', th_note=False):
    if th_note:
        main = TH_NOTE + '\n' + main
    if name != 'privacy.html':
        main = autotag(main)
    if tkey is None and name in TITLES_TH:
        tkey = k('v4_t_' + name[:-5], TITLES_TH[name])
    h = A.shell(src, cur, main, title, desc, tkey, dkey, pfx=pfx, extra_js=extra_js)
    return post(h, pfx)

def post(h, pfx=''):
    # remove the chat widget script (brief v2: no chat)
    h = re.sub(r'<script defer="" src="/?chat\.js\?v=\d+"></script>', '', h)
    # header: solid "Book a free 20-minute call" button, hidden until booking is switched on
    hb = f'<a class="pill hdr-call call-btn" href="{pfx}contact.html?call=1" data-track="book-call"><span data-i18n="{CALL_KEY}">Book a free 20-minute call</span></a>'
    h = h.replace('<a class="pill" href="contact.html">', hb + '<a class="pill" href="contact.html">', 1)
    h = h.replace('<a class="pill" href="/contact.html">', hb + '<a class="pill" href="/contact.html">', 1)
    h = h.replace('alt="Born East Solutions" height="52"', 'alt="Born East Solutions logo" height="52"')
    h = h.replace("style.css?v=calm4", f"style.css?v={V}").replace('i18n.js?v=27', 'i18n.js?v=29')
    return h

def closing():
    """Same closing section on every page (brief v2). Thai copy from the brief's Thai home ending."""
    return (f'<section class="cta"><div class="cta-txt">'
            f'<h2 data-i18n="{k("b2_cta_h", "ตอนนี้คุณกังวลเรื่องอะไรในร้านมากที่สุด?")}">What’s worrying you about your business right now?</h2>'
            f'<p class="cta-p" data-i18n="{k("b2_cta_p", "เล่าให้เราฟังในการโทรปรึกษาฟรี 20 นาที ไม่มีข้อผูกมัด")}">Tell us in a free 20-minute call, with no obligation.</p>'
            f'<div class="cta-btns">{call("pill light", "Book your call", k("b2_cta_b", "จองการโทร"))}{btn("Get in touch", "contact.html", "pill light", "get_in_touch")}</div></div></section>')

def table(head_cells, rows, cls='tbl', first_th=True):
    th = ''.join(f'<th scope="col">{c}</th>' for c in head_cells)
    body = ''
    for r in rows:
        cells = ''
        for i, c in enumerate(r):
            lab = H.escape(re.sub('<[^>]+>', '', head_cells[i]))
            if i == 0 and first_th:
                cells += f'<th scope="row" data-l="{lab}">{c}</th>'
            else:
                cells += f'<td data-l="{lab}">{c}</td>'
        body += f'<tr>{cells}</tr>'
    return f'<div class="tbl-wrap"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'

ICO_SVG = {
 'people': '<circle cx="9" cy="8" r="3.2"/><path d="M3.5 19.5c.6-3.3 2.8-5.2 5.5-5.2s4.9 1.9 5.5 5.2"/><circle cx="16.8" cy="9.2" r="2.5"/><path d="M15.9 14.4c2.5-.1 4.2 1.5 4.8 4.4"/>',
 'process': '<rect x="5" y="4.5" width="14" height="16" rx="1.6"/><path d="M9 4.5V3h6v1.5"/><path d="M8.6 12.6l2.3 2.3 4.6-4.8"/>',
 'profit': '<path d="M3.5 17.5l6-6 4 4 7-7.5"/><path d="M15 8h5.5v5.5"/>',
 'events': '<rect x="4" y="5.5" width="16" height="14.5" rx="1.6"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/>',
 'how': '<path d="M4 5.5h16v10.5H9.5L4 20z"/><path d="M8 10h8"/>',
 'scale': '<path d="M4 20V10M10 20V6M16 20v-8M22 20H2"/>',
 'hands': '<path d="M7 11V5.5a1.5 1.5 0 0 1 3 0V11M10 10V4.5a1.5 1.5 0 0 1 3 0V10M13 10V5.5a1.5 1.5 0 0 1 3 0V12M16 9.5a1.5 1.5 0 0 1 3 0V14c0 3.6-2.7 6.5-6.5 6.5S7 17.8 6 15.5l-2-4a1.5 1.5 0 0 1 2.6-1.4L7 11"/>',
 'case': '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
 'limit': '<path d="M12 3l8 3.5v5c0 4.6-3.3 8.3-8 9.5-4.7-1.2-8-4.9-8-9.5v-5z"/><path d="M12 8v5M12 16v.5"/>',
 'led': '<circle cx="12" cy="8" r="3.6"/><path d="M5 20c.8-3.8 3.6-6 7-6s6.2 2.2 7 6"/>',
}
def ico(name, cls='ab2-ico'):
    return f'<span class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24">{ICO_SVG[name]}</svg></span>'

def hbars(rows, unit_fmt, maxv):
    out = ''
    for lab, v in rows:
        out += (f'<div class="hb-row"><span class="hb-lab">{lab}</span><span class="hb-track"><span class="hb-bar" style="width:{v/maxv*100:.1f}%"></span></span>'
                f'<span class="hb-val">{unit_fmt(v)}</span></div>')
    return f'<div class="hbars">{out}</div>'

def faq():
    qa = [('Who is this for?', 'Independent restaurants, cafés and pubs that need HR, food safety or operations support without an in-house department.'),
          ('Are you a solicitor?', 'No. We provide hands-on HR and compliance support. If a matter needs formal legal advice or representation, we tell you early and work alongside your solicitor.'),
          ('Is the first call free?', 'Yes. The first call is 20 minutes, free and with no obligation.'),
          ('Can we talk in Thai?', 'Yes. We work in English or Thai, and all paperwork is provided in English.'),
          ('Do you cover my area?', 'Site visits across London are included. Further afield, travel is quoted.'),
          ('Can you guarantee a hygiene rating or a result?', 'No. Ratings are decided by the inspector, and results depend on your business. We agree what to measure and review progress at 3, 6 and 12 months.')]
    items = ''.join(f'<details class="faq-i"><summary>{q}</summary><p>{a}</p></details>' for q, a in qa)
    return f'<section class="sec"><div class="wrap split-i"><h2>Frequently asked questions</h2><div class="faq">{items}</div></div></section>'

def ways():
    w = [('Advice', 'Quick help when something comes up.'), ('Project', 'One piece of work done properly, such as a handbook or an investigation.'),
         ('Ongoing', 'Monthly support from a partner who knows your business.')]
    cards = ''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in w)
    return cards

def svc_hero(key, label, h1, intro, service):
    return (f'<section class="hero sub pad"><div class="wrap hero-g"><div class="hero-txt"><span class="eyebrow pl-tag">{ICON[key]}{label}</span>'
            f'<h1>{h1}</h1><div class="lead lead-multi"><p>{intro}</p></div>'
            f'<div class="ctas">{call(service=service)}{PRICE_BTN("btn")}{btn("Get in touch", f"contact.html?service={service}", "btn alt", "get_in_touch")}</div></div></div></section>')

def cover(rows):
    cards = ''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in rows)
    return f'<section class="sec"><div class="wrap"><h2>What we cover</h2><div class="cards cards-3">{cards}</div></div></section>'

def engagements(head, rows, note='These are examples of the kind of work, not client results.'):
    return (f'<section class="sec"><div class="wrap"><h2>Typical engagements</h2><p class="sec-note">{note}</p>'
            f'{table(head, rows, "tbl tbl-eng")}</div></section>')

def ways_sec(service):
    return (f'<section class="sec"><div class="wrap"><h2>Ways to work with us</h2><div class="cards cards-3">{ways()}</div>'
            f'<div class="ctas ctas-row">{call(service=service)}{PRICE_BTN("btn")}</div></div></section>')

# ================================================================ HOME
def home():
    strip = [('people', 'People', 'Stronger teams.'), ('process', 'Process', 'Safer, smoother operations.'), ('profit', 'Profit', 'Healthier margins.')]
    strip_h = ''.join(f'<li>{ico(c, "ps-ico")}<strong>{w}</strong><span>{t}</span></li>' for c, w, t in strip)
    cards = [
     ('people', 'People', 'Outsourced HR and employment support', 'Staff issues, contracts, handbooks, compliance and keeping good people.', 'Explore People', 'people-employment.html',
      'เรื่องพนักงาน อย่ารอให้เป็นปัญหา', 'หากจ้างคนที่ไม่มีสิทธิ์ทำงานหรือตรวจเอกสารไม่ถูกต้อง ร้านอาจถูกปรับ £45,000 ต่อคนสำหรับการกระทำผิดครั้งแรก และ £60,000 ต่อคนหากทำผิดซ้ำ สัญญาจ้าง เอกสาร และการจัดการพนักงานที่ถูกต้องช่วยปกป้องธุรกิจของคุณ (เราไม่ให้คำปรึกษาเรื่องวีซ่าหรือการตรวจคนเข้าเมือง)'),
     ('process', 'Process', 'Food safety and systems support', 'Hygiene visits, allergens, records and kitchens that are ready for inspection.', 'Explore Process', 'food-safety.html',
      'รักษาคะแนนสุขอนามัยของร้านคุณ', 'ตรวจร้านรายเดือน พร้อมรายงานและแผนแก้ไข เตรียมความพร้อมก่อน EHO มาตรวจ จัดการเรื่องสารก่อภูมิแพ้ (Allergen) และบันทึกต่าง ๆ ให้ครบถ้วน เราไม่สามารถรับประกันคะแนนได้ เพราะเป็นการตัดสินของเจ้าหน้าที่ตรวจ'),
     ('profit', 'Profit', 'Operations and customer growth', 'Reviewing waste and wage cost, smoother operations, reviews and social media.', 'Explore Profit', 'profit.html',
      'กำไรหายไปไหน?', 'ดูเรื่องของเสีย ต้นทุนค่าแรง และตารางงานให้สอดคล้องกับยอดขาย รวมถึงการตอบรีวิวและโซเชียลมีเดียของร้าน ตามที่ร้านต้องการ'),
    ]
    ch = ''
    for c, lab, h3, p, link, url, th_h, th_p in cards:
        ch += (f'<li class="pillar pillar-{c}"><p class="pillar-tag" lang="en">{ICON[c]}<span>{lab}</span></p>'
               f'<h3 data-i18n="{k("b2_h_"+c+"_h", th_h)}">{h3}</h3><p data-i18n="{k("b2_h_"+c+"_p", th_p)}">{p}</p>'
               f'<div class="pl-links"><a class="pl-link" href="{url}"><span data-i18n="{k("bc_h_more", "ดูรายละเอียด")}">{link}</span> {ARR}</a></div></li>')
    inh = [('The Financial Cost:', 'You carry the full fixed overhead: salary, employer National Insurance, pension contributions, recruitment fees, and ongoing training.'),
           ('Management Time:', 'You invest significant time managing, training, and supervising an internal employee rather than focusing on running your venue.')]
    out = [('Cost-Effective Flexibility:', 'You pay only for what you use, whether a flexible monthly retainer or a one-off project fee. No recruitment costs, no holiday cover worries, and no wasted payroll.'),
           ('Multi-Disciplinary Expertise:', 'You get 15+ years of hands-on, multi-site hospitality experience across <strong>People, Process, and Profit</strong> from day one.'),
           ('Targeted Support:', 'Get specialist help exactly when you need it (such as handling a complex staff grievance, prepping for an EHO inspection, or reviewing wage costs), without bloating your fixed overheads.')]
    li = lambda rows: ''.join(f'<li><strong>{a}</strong> {b}</li>' for a, b in rows)
    cmp_cards = (f'<div class="cmp2"><div class="cmp2-card cmp2-in"><h3>Hiring In-House</h3><ul>{li(inh)}</ul></div>'
                 f'<div class="cmp2-card cmp2-be"><h3>Outsourcing with Born East</h3><ul>{li(out)}</ul></div></div>')
    tiles = ''.join(f'<li>{t}</li>' for t in ('The right expertise without the hiring headache', '15+ years of hands-on hospitality experience', 'Flexible: One-off projects or monthly support', 'Bilingual support (English &amp; Thai) for your team'))
    donut_segs = [('Food and drink', 30, '#4E7461'), ('Staff', 33, '#1F3A2E'), ('Overheads', 29, '#D9CFA8'), ('Profit', 8, '#A8842F')]
    off = 25; circ = ''
    for lab, v, col in donut_segs:
        circ += f'<circle r="15.915" cx="21" cy="21" fill="none" stroke="{col}" stroke-width="7" stroke-dasharray="{v} {100-v}" stroke-dashoffset="{off}"/>'
        off -= v
    legend = ''.join(f'<li><i style="background:{col}"></i>{lab}<b>{v}p</b></li>' for lab, v, col in donut_segs)
    donut = (f'<div class="donut-wrap"><svg class="donut" viewBox="0 0 42 42" role="img" aria-label="Where £1 of sales goes: food and drink 30p, staff 33p, overheads 29p, profit 8p (illustrative)">{circ}</svg>'
             f'<ul class="legend">{legend}</ul></div>')
    gbp = lambda v: '£' + f'{v:,.0f}'
    charts = f'''<div class="charts">
<figure class="chart chart-wide"><p class="chart-tag" lang="en">Profit</p><h3>Small cost shifts create massive profit jumps</h3><p class="chart-sub">Where £1 of sales goes (pence, illustrative)</p>{donut}
<p class="chart-msg">Small cost improvements have a big effect on profit. Save 1p on staff cost and profit moves from 8p to 9p, which is 12.5% more profit.</p>
<figcaption>Illustrative example only. Actual cost splits vary by business.</figcaption></figure>
<figure class="chart"><p class="chart-tag" lang="en">People</p><h3>Stopping the revolving door of kitchen and front-of-house staff</h3><p class="chart-sub">Annual cost of staff turnover, team of 20 (£, illustrative)</p>
{hbars([('Today: 12 leavers a year', 30000), ('Keep 3 more people: 9 leavers', 22500)], gbp, 30000)}
<p class="chart-msg">A team of 20 with 60% turnover loses 12 people a year. Keeping just three more could save between £4,500 and £10,500 a year. The bars use a replacement cost of £2,500 per person, the midpoint of the £1,500 to £3,500 range for recruitment, training and lost productivity. Sources: intuitivestay and brik.</p>
<figcaption>Illustrative example based on industry estimates. Not a Born East result.</figcaption></figure>
<figure class="chart"><p class="chart-tag" lang="en">Process</p><h3>Compliance is always cheaper than a penalty</h3><p class="chart-sub">Civil penalty per illegal worker (£)</p>
{hbars([('First breach', 45000), ('Repeat breach', 60000)], gbp, 60000)}
<p class="chart-msg">Prevention costs far less than the penalty. Your hygiene rating is also public, on your door and online. Source: davidsonmorris.</p>
<figcaption>Born East does not give visa or immigration advice. We help you keep your records in order.</figcaption></figure>
<figure class="chart"><p class="chart-tag" lang="en">Profit</p><h3>Turning hidden kitchen waste into margin</h3><p class="chart-sub">Return from reducing kitchen food waste (per 1 invested, three years)</p>
{hbars([('Invested', 1), ('Saved', 7)], lambda v: f'{v:g}', 7)}
<p class="chart-msg">Restaurant research found a saving of about 7 for every 1 invested in reducing kitchen food waste, over three years. Source: wrap.</p>
<p class="chart-msg">Labour example: on £15,000 weekly sales (£780,000 a year), every 1-point improvement in wage cost as a percentage of sales is worth £7,800 a year.</p>
<figcaption>Research on restaurants in general. Not a Born East result.</figcaption></figure>
</div>'''
    need = [('People', 'people-employment.html', '“How could the new Employment Rights Act changes affect my business?”', 'Outdated contracts and compliance breaches.', 'We audit and update your terms to current law.'),
            ('People', 'people-employment.html', '“How do I set fair pay bands so staff stop leaving?”', 'High turnover and constant recruitment costs.', 'We structure clear pay banding and progression paths.'),
            ('Process', 'food-safety.html', '“Would we pass an EHO inspection if they walked in today?”', 'Dropped hygiene ratings and lost bookings.', 'Mock audits, fixed records, and inspection readiness.'),
            ('People', 'people-employment.html', '“What do I do when my manager handles a staff issue badly?”', 'Grievances, inconsistency, and tribunal risk.', 'Manager coaching and expert casework handling.'),
            ('Profit', 'profit.html', '“We’re busy, but where is all the money going?”', 'Profit leaks from waste and mismatched rotas.', 'We review ordering, prep, and wage-to-sales costs.'),
            ('Profit', 'profit.html', '“How do I stop bad reviews and poorly handled complaints?”', 'Damaged reputation and lost customer trust.', 'Professional review replies and complaint handling.')]
    need_h = ''.join(f'<li><a href="{u}"><span class="nd-tag" lang="en">{p}</span><span class="nd-c"><span class="nd-l">The owner’s worry</span><strong>{a}</strong></span>'
                     f'<span class="nd-c"><span class="nd-l">The exposure</span>{b}</span><span class="nd-c"><span class="nd-l">How Born East helps</span>{c}</span><span class="nd-go">{ARR}</span></a></li>' for p, u, a, b, c in need)
    steps = [('Talk', 'a free 20-minute call to understand what is going on.'), ('Review', 'a health check of where you are now.'),
             ('Plan', 'clear priorities for the months ahead.'), ('Support', 'a one-off project or ongoing monthly support.')]
    st = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in steps)
    why = [('scale', 'Experience at scale.', '13 years supporting a restaurant group as it grew from four sites to more than 45, across HR, compliance, openings and operations.'),
           ('hands', 'Hands-on.', 'Practical work such as investigations, letters, handbooks and site visits, not only phone advice.'),
           ('case', 'Case by case.', 'Every recommendation is based on a review of your business. There is no template library.'),
           ('limit', 'Honest about limits.', 'We tell you early when you need a solicitor or an IAA-registered immigration adviser.'),
           ('led', 'Led personally.', 'Every engagement is led by Gayle, so you know exactly who you are working with.')]
    why_h = ''.join(f'<div class="card">{ico(i)}<h3>{a}</h3><p>{b}</p></div>' for i, a, b in why)
    main = f'''<section class="hero hero-home hero-v2"><div class="wrap"><div class="hero-card">
<p class="hero-eyebrow"><span class="en-only">OUTSOURCED&nbsp;HR&nbsp;· FOOD&nbsp;SAFETY&nbsp;· OPERATIONS</span><span class="th-only" lang="en">PEOPLE · PROCESS · PROFIT</span></p>
<h1 data-i18n="{k("b2_h_h1", "ดูแลคะแนนสุขอนามัยและเรื่องพนักงานของร้านอาหารไทยในอังกฤษ ให้เป็นระบบ")}">Run better.<br>Grow stronger.</h1>
<p class="hero-sub">Your outsourced HR, food safety and operations partner for hospitality businesses.</p>
<p class="hero-body" data-i18n="{k("b2_h_body", "Born East Solutions ช่วยร้านอาหารขนาดเล็กด้านงาน HR ความปลอดภัยด้านอาหาร และการบริหารร้าน โดยไม่ต้องจ้างทีมงานประจำ เรามีประสบการณ์ในวงการร้านอาหารในอังกฤษกว่า 15 ปี")}">Practical support across your people, compliance and operations, tailored to your business, without the cost of an in-house team.</p>
<div class="ctas">{call()}<a class="btn" href="#what-we-do"><span data-i18n="{k("b2_h_explore", "ดูบริการของเรา")}">Explore our services</span> {ARR}</a><a class="btn alt" href="contact.html"><span data-i18n="{k("b2_h_talk", "คุยกับเรา")}">Let’s talk</span></a></div>
<p class="hero-trust" data-i18n="{k("b2_h_trust", "คุยภาษาไทยได้ เอกสารภาษาอังกฤษถูกต้องครบ")}">15+ years in UK hospitality · Grew with a 45+ site restaurant group · English and Thai · Free first call</p>
<ul class="pillar-strip">{strip_h}</ul>
</div></div></section>

<section class="sec pillars-sec" id="what-we-do"><div class="wrap"><h2>One partner. Three areas that keep your business running.</h2>
<ul class="pillars p3">{ch}</ul></div></section>

<section class="sec z-f bb-panel"><div class="wrap">
<h2 class="bb-h">Big-business support. Without the full-time payroll.</h2>
<p class="bb-p">Independent restaurants, cafés and pubs rarely need a full-time in-house HR or compliance manager. Here is how outsourcing compares to hiring on payroll:</p>
{cmp_cards}
<ul class="tiles">{tiles}</ul>
<p class="bb-statement"><strong>Built around your business, not downloaded.</strong> There is no template library and no call centre. Each engagement starts with a review of your venue, your team and your priorities. What we recommend is specific to your business.</p>
</div></section>

<section class="sec" id="roi"><div class="wrap">
<h2>Why you can’t afford to leave HR, compliance and operations to chance.</h2>
<div class="roi-wake"><p class="lead">In hospitality, small oversights become expensive crises.</p>
<ul class="wake-list"><li><strong>Ignoring People</strong> leads to high staff turnover, costly recruitment loops, and employment tribunals over mishandled grievances.</li>
<li><strong>Ignoring Process</strong> results in a 1- or 2-star hygiene rating, lost bookings, or massive civil penalties for unverified right-to-work records.</li>
<li><strong>Ignoring Profit</strong> means steady sales, but narrowing margins because waste and wage costs are leaking out behind the scenes.</li></ul>
<p>Born East steps in to protect your business, ensure compliance, and strengthen your bottom line. Here is what that looks like in real terms:</p></div>
{charts}
<div class="review-box acc-box"><h3>Accountability from day one</h3><p>We don’t just give advice and walk away. At the start of our work together, we agree on what we are trying to fix, whether that is reducing staff turnover, tightening food safety records, or protecting your margins. We track progress so you can clearly see the return on your investment.</p></div>
<p class="small-print">Illustrative examples. Results vary by business and are not guaranteed. Return on investment = (savings or extra profit minus cost of support) divided by cost of support.</p>
</div></section>

<section class="sec" id="typical-needs"><div class="wrap"><h2>When these problems hit, here is how we fix them.</h2><ul class="needs">{need_h}</ul></div></section>

<section class="sec" id="how-it-works"><div class="wrap"><h2>Simple from the first call</h2><ol class="hsteps">{st}</ol></div></section>

<section class="sec" id="why"><div class="wrap"><h2>Why Born East</h2><div class="cards cards-why">{why_h}</div></div></section>

<section class="sec" id="gayle"><div class="wrap ab-intro"><figure class="ab-fig"><img src="img/team/gayle-v3.jpg" alt="Gayle Kitiyanuphap, founder of Born East Solutions" width="800" height="1197"></figure>
<div class="ab-body"><h2>Hospitality experience, built from the inside.</h2><p>Born East was founded by Gayle Kitiyanuphap after more than 15 years in UK hospitality. For 13 of those years she worked with a leading UK Thai restaurant group as it grew from four restaurants to more than 45. Every engagement is led personally by Gayle.</p>
{btn("Read our story", "about.html", "btn alt")}</div></div></section>
<!-- Testimonials: hidden at launch. Add only quotes with the client's written permission. -->

{closing()}'''
    write('index.html', page('index.html', 'index.html', 'home', main,
        'Outsourced HR, Food Safety & Operations for Restaurants in London | Born East Solutions',
        'Born East Solutions is an outsourced HR, food safety and operations partner for independent restaurants, cafés and pubs in London. People, Process, Profit.',
        k('b2_t_home', 'ที่ปรึกษา HR ความปลอดภัยด้านอาหาร และการบริหารร้านอาหารไทยในลอนดอน | Born East Solutions'),
        k('b2_d_home', 'Born East Solutions ดูแลคะแนนสุขอนามัย เรื่องพนักงาน และการบริหารร้านอาหารไทยในอังกฤษ คุยภาษาไทยได้ เอกสารภาษาอังกฤษถูกต้องครบ')))

# ================================================================ PEOPLE
def people():
    m = svc_hero('people', 'People', 'Outsourced HR for hospitality businesses without an HR department',
        'From a single staff issue to a full-year people plan, we help you manage your team fairly, stay compliant and keep good people.', 'people')
    m += cover([('Employee relations and investigations', 'Grievances, disciplinaries, absence and conduct. Fair, documented investigations.'),
        ('Compliance, policies and documentation', 'Contracts, handbooks and policies. Keeping up with employment law changes and right-to-work record keeping.'),
        ('Onboarding, performance and management', 'Onboarding new starters, performance management, and coaching for managers.'),
        ('Retention, engagement and wellbeing', 'Staff feedback and turnover review, with actions to improve retention, strengthen staff recognition, and review employee benefits and wellbeing support.'),
        ('People strategy and planning', 'HR audit with a 12-month action plan, HR input to the annual people budget, and workforce planning. Includes staffing levels, recruitment and retention, pay and employee benefits, career progression, manager development, succession planning and quarterly progress reviews.')])
    m += engagements(['Business issue', 'Exposure', 'Our approach', 'Designed to achieve'], [
        ('A senior-level grievance is formally raised', 'Legal, leadership and team-stability risk', 'Impartial, documented investigation with a clear evidence trail and a plan for communicating the outcome', 'A defensible decision and contained risk'),
        ('High staff turnover', 'Recruitment and training costs, and inconsistent service', 'Exit and retention analysis, improved onboarding and structured check-ins', 'Longer tenure and lower recruitment costs'),
        ('Employment contracts do not reflect Employment Rights Act changes', 'Contractual and compliance exposure', 'Audit contracts and update terms in line with the changes that apply', 'Consistent, current terms across the business'),
        ('New site opening', 'Management capacity and cost control', 'Staffing model, people budget and management structure', 'Planned, budgeted growth'),
        ('Managers uncertain on conduct and performance issues', 'Inconsistent decisions and escalation risk', 'Manager coaching and clear decision-making frameworks', 'Issues resolved earlier, at lower cost')])
    m += ways_sec('people')
    m += (f'<section class="sec"><div class="wrap split-i"><h2>Practical HR, with clear limits</h2><div><p class="lead">Born East provides hands-on HR and compliance support: fair processes, clear documentation and confident managers. Most workplace issues are resolved at this stage. If a matter requires formal legal advice or representation, such as a tribunal claim or a settlement agreement, we say so early, prepare a clear case file for your solicitor and stay involved on the people side.</p>'
          + table(['You need', 'Best fit'], [('Fair processes, policies, handbooks, manager support and retention', 'Born East'), ('Investigations and employee relations casework', 'Born East'),
                   ('Tribunal claims, settlement agreements, legal interpretation', 'A solicitor (we coordinate)'), ('Visa or sponsor licence advice', 'An IAA-registered immigration adviser')], 'tbl tbl-fit')
          + '</div></div></section>')
    m += closing()
    write('people-employment.html', page('people-employment.html', 'people-employment.html', 'people', m,
        'People: Outsourced HR & Employment Support for Hospitality in London | Born East Solutions',
        'Outsourced HR for independent restaurants, cafés and pubs in London: employee relations, investigations, contracts, handbooks, onboarding, retention and people planning.', th_note=True))

# ================================================================ PROCESS
def process():
    m = svc_hero('process', 'Process', 'Food safety support that keeps you inspection-ready',
        'Your hygiene rating is on your door and online. We help you protect it with regular visits, clear records and a team that knows what to do.', 'food-safety')
    m += cover([('Inspection-readiness visits', 'Monthly or one-off visit, with a written report and action plan. Each monthly visit reviews actions from the previous visit.'),
        ('Records and documentation', 'Setting up and reviewing record keeping (SFBB or HACCP-based).'),
        ('Allergen management', 'Allergen matrix and front-of-house process.'),
        ('Cleaning, storage and staff briefings', 'Cleaning schedules, food storage and short team briefings.'),
        ('EHO preparation and re-inspection support', 'Mock audit, preparation and follow-up after an inspection.')])
    m += engagements(['Business issue', 'Exposure', 'Our approach', 'Designed to achieve'], [
        ('Inspection readiness', 'Public hygiene rating and trading reputation', 'Mock audit, record review, staff briefing', 'A team prepared for the day'),
        ('Menu change alters the allergen profile', 'Customer safety and liability', 'Updated allergen matrix and front-of-house process', 'Clear, consistent guest information'),
        ('Hygiene rating below target', 'Revenue and brand', 'Gap analysis against the inspector’s report, prioritised plan, monthly verification', 'An evidence-based route to re-inspection')])
    m += ways_sec('food-safety')
    m += ('<section class="sec"><div class="wrap split-i"><h2>Note on site visits &amp; ratings</h2><p class="legal-help">Hygiene ratings are decided solely by the local authority inspector. While we work closely with your team to ensure you are fully prepared, we cannot guarantee a specific rating. Site visits across London are included.</p></div></section>')
    m += closing()
    write('food-safety.html', page('food-safety.html', 'food-safety.html', 'process', m,
        'Process: Food Safety & Systems Support for Hospitality in London | Born East Solutions',
        'Food safety support for London restaurants, cafés and pubs: inspection-readiness visits, SFBB and HACCP-based records, allergen management and EHO preparation.', th_note=True))

# ================================================================ PROFIT
def profit():
    m = svc_hero('profit', 'Profit', 'Run smoother. Waste less. Win more customers.',
        'Being busy does not always mean being profitable. We help you see where margin is lost and help you bring more customers in.', 'planning')
    m += (f'<section class="sec"><div class="wrap"><h2>Practical support shaped around your priorities</h2>'
          f'<p class="lead">Every business needs something different. After an initial review, we agree which of the following support you need, and nothing more.</p>'
          + table(['Area', 'Options we can agree together'], [
              ('Operations and processes', 'Documented routines, such as opening and closing procedures, written to suit your venue and prepared as your business requires them.'),
              ('Cost and margin', 'Review of waste, rota and wage cost against your sales, with a clear summary of what we find.'),
              ('Social media', 'Choose strategy only (a plan your team delivers) or strategy plus posting (we create and publish).'),
              ('Reviews and enquiries', 'Choose reply templates your team uses, or we review and respond on your behalf, with complaints routed to the right person.')], 'tbl tbl-fit')
          + '<p class="sec-note">We work alongside your in-house marketing or management team where you have one.</p></div></section>')
    m += engagements(['Opportunity', 'Focus', 'Our approach', 'Designed to achieve'], [
        ('Margin improvement', 'Food waste', 'Review ordering, prep and portion control', 'Lower waste and healthier gross margin'),
        ('Labour efficiency', 'Rota against demand', 'Compare labour cost with sales by day and shift', 'Staffing aligned to trade'),
        ('Midweek capacity', 'Visibility', 'Content calendar, consistent posting, review activity', 'Greater awareness and stronger midweek bookings'),
        ('Guest feedback', 'Reputation', 'Timely, professional replies and complaint routing', 'A stronger public reputation')])
    m += ways_sec('planning')
    m += closing()
    h = page('profit.html', 'business-planning.html', 'profit', m,
        'Profit: Operations & Customer Growth for Hospitality in London | Born East Solutions',
        'Operations and customer growth support for independent London restaurants, cafés and pubs: waste and wage cost review, documented routines, reviews and social media.', th_note=True)
    write('profit.html', h.replace('business-planning', 'profit'))

# ================================================================ HOW WE WORK
def how():
    steps = [('Free 20-minute call.', 'Tell us what is going on. No obligation.'), ('Health check.', 'A review of where you stand in HR, food safety or operations, whichever matters most.'),
             ('Plan.', 'Clear priorities, not a 50-page report.'), ('Choose how we work.', 'Advice, project or ongoing.')]
    st = ''.join(f'<li><span class="st-txt"><strong>{a}</strong><span>{b}</span></span></li>' for a, b in steps)
    opts = [('Advice', 'Quick help when something comes up', 'For example: one staff issue'),
            ('Project', 'One piece of work, done properly', 'For example: a new handbook or an EHO preparation'),
            ('Ongoing', 'A monthly partner who knows your business', 'For example: monthly HR support and site visits')]
    oc = ''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p><p class="m-eg">{c}</p></div>' for a, b, c in opts)
    m = (f'<section class="hero sub pad"><div class="wrap hero-g"><div class="hero-txt"><span class="eyebrow">How we work</span><h1>Understand first. Then work together.</h1></div></div></section>\n'
         f'<section class="sec green"><div class="wrap"><ol class="fsteps st2">{st}</ol></div></section>\n'
         f'<section class="sec"><div class="wrap"><h2>Three ways to work together</h2><div class="cards cards-3">{oc}</div></div></section>\n'
         f'<section class="sec"><div class="wrap split-i"><h2>Working together. Measuring what matters.</h2><div><div class="wt-block"><h3>For One-Off Projects</h3><p>Whether we’re updating your contracts, running a mock EHO audit, or reviewing your wage costs, we work to a clear, agreed scope. You get expert execution, actionable recommendations, and immediate results you can put straight into practice, with no ongoing commitment required.</p></div><div class="wt-block"><h3>For Ongoing Clients</h3><p>For ongoing clients, we don’t just hand over advice and walk away. At the start, we agree on what success looks like, whether that’s lowering staff turnover, tightening compliance, or protecting your margins. We track progress together through structured check-ins at 3, 6, and 12 months, so you can clearly see the tangible impact our support is having on your business.</p></div>'
         f'<div class="ctas">{PRICE_BTN("btn")}{call("btn alt", "Book a free call")}</div></div></div></section>\n'
         + faq() + closing())
    write('how-we-work.html', page('how-we-work.html', 'how-we-work.html', 'how', m,
        'How We Work: Outsourced HR, Food Safety & Operations Support in London | Born East Solutions',
        'How Born East works with London hospitality businesses: a free 20-minute call, a health check, a clear plan, then advice, a project or ongoing support.', th_note=True))

# ================================================================ PACKAGES
def packages():
    pk = [('HR Essentials', 'Day-to-day HR support for small teams'), ('People Support', 'Fuller HR support for growing teams'),
          ('Food Safety Monthly', 'Monthly visit, report and action plan'), ('Hospitality Support', 'HR, food safety and operations together'),
          ('One-off projects', 'Handbook, investigation, EHO preparation, allergen set-up, operations set-up'),
          ('Guest Experience &amp; Reviews', 'Review response protocols, customer feedback management, and social media presence support.')]
    rows = ''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in pk)
    form = '''<form class="form" id="pg-form" novalidate>
<p class="f-req">Fields marked * are required.</p>
<div class="f-grid">
<label><span>Name *</span><input name="name" autocomplete="name" maxlength="100" required></label>
<label><span>Business name *</span><input name="business" autocomplete="organization" maxlength="120" required></label>
<label><span>Email *</span><input name="email" type="email" autocomplete="email" maxlength="200" required></label>
<label><span>Number of staff *</span><select name="staff" required><option value="">Choose</option><option>1 to 10</option><option>11 to 25</option><option>26 to 50</option><option>50+</option></select></label>
</div>
<label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
<label class="consent"><input type="checkbox" name="consent" required> <span>I agree to Born East Solutions contacting me about my enquiry. See the <a href="privacy.html">Privacy Notice</a>. *</span></label>
<p class="f-hint">Please do not include staff names or sensitive personal details.</p>
<button class="btn" type="submit" data-track="price-guide-submit"><span>Request our price guide</span></button>
<p class="note" id="pg-msg" role="status" aria-live="polite" hidden></p>
</form>'''
    m = (f'<section class="hero sub pad"><div class="wrap hero-g"><div class="hero-txt"><span class="eyebrow">Packages</span><h1>Support that fits the size of your business.</h1>'
         f'<div class="lead lead-multi"><p>Every business is different, so we tailor each package to your team size, number of sites and needs. Prices are sent by email on request.</p></div></div></div></section>\n'
         f'<section class="sec"><div class="wrap"><div class="cards cards-3">{rows}</div></div></section>\n'
         f'<section class="sec" id="price-guide"><div class="wrap split-i"><div><h2>Request our price guide</h2><p class="lead">Tell us a little about your business and we will email the price guide to you.</p></div>'
         f'<div>{form}</div></div></section>\n' + faq() + closing())
    js = '<script>window.BORN_EAST_CHAT_ENDPOINT="https://born-east-chat.borneast.workers.dev";</script><script src="price-guide.js?v=%s"></script>\n' % V
    h = page('packages.html', 'how-we-work.html', 'packages', m,
        'Packages: Outsourced HR, Food Safety & Operations for Hospitality in London | Born East Solutions',
        'Born East packages for independent hospitality in London: HR Essentials, People Support, Food Safety Monthly, Hospitality Support and one-off projects. Request the price guide.',
        extra_js=js, th_note=True)
    write('packages.html', h.replace('https://borneastsolutions.com/how-we-work', 'https://borneastsolutions.com/packages'))

# ================================================================ ABOUT
def about():
    hl = [('15+ years', 'in UK hospitality'), ('4 to 45+', 'restaurants in the group we grew with'),
          ('Multi-site', 'HR, operations and compliance'), ('English and Thai', 'support in your language')]
    hl_h = ''.join(f'<li class="ab2-card ab2-stat"><strong>{a}</strong><span>{b}</span></li>' for a, b in hl)
    bring = [('people', 'People', 'HR strategy and HR input to the people budget, policies and handbooks, complex employee relations, manager coaching.'),
             ('process', 'Operations and compliance', 'New openings, health and safety, food safety, licensing, induction and training, audits.'),
             ('events', 'Customers', 'Hands-on background managing events, bookings, and customer service across busy London independent restaurants, so we understand the real pace of your floor.')]
    bring_h = ''.join(f'<div class="ab2-card">{ico(i)}<h3>{a}</h3><p>{b}</p></div>' for i, a, b in bring)
    m = f'''<section class="sec z-a ab2-hero"><div class="wrap ab2-grid"><div class="ab2-txt">
<span class="eyebrow" data-i18n="about">About</span>
<h1 class="ab2-h1" data-i18n="{k("b2_a_h1", "ประสบการณ์ในวงการร้านอาหาร จากภายในธุรกิจ")}">Hospitality experience, built from the inside.</h1>
<p class="lead" data-i18n="{k("b2_a_p1", "Born East Solutions ก่อตั้งโดย Gayle Kitiyanuphap หลังจากทำงานในวงการร้านอาหารในอังกฤษมากว่า 15 ปี โดย 13 ปีทำงานกับกลุ่มร้านอาหารไทยชั้นนำในสหราชอาณาจักร ซึ่งเติบโตจาก 4 สาขาเป็นกว่า 45 สาขา")}">Born East Solutions was founded by Gayle Kitiyanuphap after more than 15 years in UK hospitality. For 13 of those years she worked with a leading UK Thai restaurant group as it grew from four restaurants to more than 45.</p>
<div class="ctas">{call()}{btn("Get in touch", "contact.html", "btn", "get_in_touch")}</div></div>
<figure class="ab2-fig"><img src="img/team/gayle-v3.jpg" alt="Gayle Kitiyanuphap, founder of Born East Solutions" width="800" height="1197" fetchpriority="high"></figure></div></section>

<section class="sec z-f ab2-hl"><div class="wrap"><ul class="ab2-cards4">{hl_h}</ul></div></section>

<section class="sec z-a"><div class="wrap ab2-split"><div><h2 data-i18n="{k("b2_a_story_h", "เรื่องราวของเรา")}">Our story</h2></div><div class="ab2-prose">
<p data-i18n="{k("b2_a_p2", "งานครอบคลุมการดำเนินงานด้าน HR ความสัมพันธ์กับพนักงาน การปฏิบัติตามกฎหมาย กลยุทธ์ HR และข้อมูลด้าน HR สำหรับงบประมาณบุคลากรประจำปี ทำงานใกล้ชิดกับทีมปฏิบัติการและผู้จัดการร้าน รวมถึงมีส่วนร่วมในการเปิดสาขาใหม่ ความปลอดภัยด้านอาหาร สุขภาพและความปลอดภัย ใบอนุญาต และการอบรมพนักงาน")}">Her work covered HR operations, employee relations and compliance, as well as HR strategy and HR input to the annual people budget, alongside the People Director, learning and development and recruitment. She worked closely with operations teams and restaurant managers, with regular updates at management level. She also contributed to new openings, food safety, health and safety, licensing and training.</p>
<p class="ab2-big" data-i18n="{k("b2_a_p3", "ทุกโครงการดูแลโดย Gayle เอง")}">Every Born East engagement is led personally by Gayle.</p>
<p data-i18n="{k("b2_a_p4", "เราก่อตั้ง Born East เพราะร้านอิสระควรได้รับการสนับสนุนในระดับเดียวกับเครือร้านใหญ่ โดยไม่ต้องจ้างแผนกงานเอง")}">We built Born East because independent venues deserve the same quality of support that large groups take for granted, without paying for a full department.</p>
<p class="strong-line th-only" lang="th">คุยภาษาไทยได้ เอกสารภาษาอังกฤษถูกต้องครบ</p></div></div></section>

<section class="sec z-b"><div class="wrap"><h2 class="ab2-h2">What we bring</h2><div class="ab2-cards3">{bring_h}</div></div></section>

<section class="sec z-a"><div class="wrap"><div class="ab2-card ab2-card-lg ab2-approach">{ico("how")}<div><h3>Our approach</h3><p>Understand first, then work together. We learn how your business really runs before recommending anything. You get practical advice you can use, not a 50-page report. We work in English or Thai, and all paperwork is in English.</p></div></div></div></section>

{closing()}'''
    write('about.html', page('about.html', 'about.html', 'about', m,
        'About Born East Solutions: Hospitality HR, Food Safety & Operations in London',
        'Born East Solutions was founded by Gayle Kitiyanuphap after more than 15 years in UK hospitality. Outsourced HR, food safety and operations support for independent London venues.',
        k('b2_t_about', 'เกี่ยวกับ Born East Solutions | ประสบการณ์ในวงการร้านอาหารในลอนดอน'),
        k('b2_d_about', 'Born East Solutions ก่อตั้งโดย Gayle Kitiyanuphap หลังจากทำงานในวงการร้านอาหารในอังกฤษมากว่า 15 ปี')))

# ================================================================ CONTACT (layout kept)
def contact():
    h = A.shell('contact.html', 'contact', None, 'Contact Born East Solutions: Outsourced HR, Food Safety & Operations in London',
        'Contact Born East Solutions about outsourced HR, food safety or operations support for your London restaurant, café or pub. Free 20-minute call in English or Thai.')
    i = h.index('<main>'); j = h.index('</main>')
    main = h[i:j]
    main = re.sub(r' data-i18n="[^"]*"', '', main)       # contact page has no Thai yet: English plus the Thai note
    line = '<p class="ct-line lead">Free 20-minute call. No obligation. Speak in English or Thai.</p>'
    main = main.replace('<section class="hero sub"><div class="wrap hero-g"><div class="hero-txt">', '<section class="hero sub"><div class="wrap hero-g"><div class="hero-txt">' + line, 1)
    form = '''<form class="form" id="lead-form" novalidate=""><p class="note warn" hidden="" id="fnote">Preview: the enquiry service is not switched on yet, so messages cannot be sent from this page.</p><p class="f-alt" hidden id="callnote"><strong>Prefer to write to us instead?</strong> <span>Send us a short message and we’ll reply by email.</span></p><p class="f-req">Fields marked * are required.</p>
<label><span>Name *</span><input autocomplete="name" maxlength="100" name="name" required=""/></label>
<label><span>Business name *</span><input autocomplete="organization" maxlength="120" name="business" required=""/></label>
<label><span>Email address *</span><input autocomplete="email" maxlength="200" name="email" required="" type="email"/></label>
<label><span>What is worrying you? *</span><textarea maxlength="2000" name="msg" required="" rows="6" aria-describedby="f-msg-hint"></textarea></label>
<p class="f-hint" id="f-msg-hint">Please do not include staff names or sensitive personal details.</p>
<input type="hidden" name="service" value="general"/><input type="hidden" name="phone" value=""/>
<label aria-hidden="true" class="hp">Website<input autocomplete="off" name="website" tabindex="-1"/></label>
<label class="consent"><input type="checkbox" name="consent" required=""/> <span>I agree to Born East Solutions contacting me about my enquiry. See the <a href="privacy.html">Privacy Notice</a>. *</span></label>
<button class="btn" type="submit"><span>Send Enquiry</span> ''' + ARR + '''</button><p aria-live="polite" class="note" hidden="" id="fmsg"></p></form>'''
    main = re.sub(r'<form class="form" id="lead-form".*?</form>', lambda m_: form, main, count=1, flags=re.S)
    aside = ('<aside class="side"><h2 class="side-h">Contact details</h2><ul class="ct-list">'
             '<li><span>Email</span><a href="mailto:hello@borneastsolutions.com">hello@borneastsolutions.com</a></li>'
             '<li><span>Area</span>London, UK</li>'
             f'<li><span>Social</span><span class="ct-soc"><a href="https://www.linkedin.com/in/kevalin-kitiyanuphap-85b54170" target="_blank" rel="noopener">LinkedIn</a> <a href="https://www.instagram.com/borneastsolutions/" target="_blank" rel="noopener">Instagram</a> <a href="https://www.facebook.com/people/Born-East-Solutions/61596396041074/" target="_blank" rel="noopener">Facebook</a></span></li></ul>'
             '<p class="side-note">Any fees and scope of work are agreed before work begins. How we handle your details: <a href="privacy.html">Privacy Notice</a>.</p></aside>')
    main = re.sub(r'<aside class="side">.*?</aside>', lambda m_: aside, main, count=1, flags=re.S)
    main = autotag(main)
    h = h[:i] + main + h[j:]
    h = h.replace('<script defer="" src="contact.js?v=6"></script>', '<script>window.BORN_EAST_CHAT_ENDPOINT="https://born-east-chat.borneast.workers.dev";</script><script defer="" src="contact.js?v=7"></script>')
    h = h.replace('<title>', '<title data-i18n="%s">' % k('v4_t_contact', TITLES_TH['contact.html']), 1)
    write('contact.html', post(h))

# ================================================================ PRIVACY (brief v2 section 12)
def privacy():
    S = [('Who we are', '<p>The controller of your personal information is Kevalin Kitiyanuphap, trading as Born East Solutions, London, UK. Contact: <a href="mailto:hello@borneastsolutions.com">hello@borneastsolutions.com</a>.</p>'),
         ('What this notice covers', '<p>This notice covers visitors to this website and people who send us an enquiry. Personal data about a client’s employees that we handle during an engagement is covered by the client agreement, not by this notice.</p>'),
         ('What we collect and why', '<p><strong>Enquiry form:</strong> your name, business name, email address and your message. <strong>Price guide form:</strong> your name, business name, email address and number of staff.</p>'
          '<p>We use these details to reply to your enquiry, to send the price guide you asked for, and to discuss whether and how we can help. Our lawful basis is legitimate interests in responding to enquiries, or steps you ask us to take before entering into a contract. We do not sell your information.</p>'),
         ('Emails about our services', '<p>If you request the price guide, we may follow up by email about your enquiry. Every follow-up email includes a clear way to unsubscribe, and you can ask us to stop at any time.</p>'),
         ('Please do not send sensitive information', '<p>Please do not include staff names, medical details or other sensitive personal information in the website forms. We will agree a suitable way to share anything like that if it is needed.</p>'),
         ('Who processes it', '<p>The website is hosted on Cloudflare. Form messages pass through our Cloudflare service to Web3Forms, which delivers them to our business email. Fonts are loaded from Google Fonts.</p>'
          '<p>Cloudflare automatically logs technical data such as IP addresses to run and protect the website.</p>'),
         ('International transfers', '<p>Providers such as Cloudflare, Google and our form provider may process data outside the UK.</p>'),
         ('How long we keep it', '<p>We keep enquiries only as long as needed to deal with them, and delete them after 12 months. If you become a client, we keep your business records for 6 years to meet UK tax rules, then delete them. You can ask us to delete your data sooner at any time.</p>'),
         ('Your rights', '<p>Under UK data protection law you can ask to see, correct or delete your information, ask us to restrict how we use it, object to how we use it, and withdraw your consent at any time where we rely on consent. We reply within one month. We do not make decisions about you by automated means.</p>'),
         ('Complaints', '<p>If you are unhappy with how we handle your information, please contact us first so we can put it right. You can also complain to the Information Commissioner’s Office (ico.org.uk).</p>'),
         ('Cookies', '<p>This website does not use advertising or tracking cookies. It stores your language choice (EN/TH) in your browser.</p>')]
    body = ''.join(f'<h2>{a}</h2>{b}' for a, b in S)
    th = ('<section class="sec th-sum" lang="th"><div class="wrap prose"><h2>สรุปภาษาไทย</h2>'
          '<p>Kevalin Kitiyanuphap (ดำเนินธุรกิจในชื่อ Born East Solutions) เป็นผู้ดูแลข้อมูลส่วนบุคคลที่คุณส่งผ่านเว็บไซต์นี้ เราเก็บเฉพาะข้อมูลที่คุณกรอกในแบบฟอร์มติดต่อหรือแบบฟอร์มขอรายละเอียดราคา เช่น ชื่อ ชื่อร้าน อีเมล จำนวนพนักงาน และข้อความ เพื่อใช้ตอบกลับและส่งข้อมูลที่คุณขอเท่านั้น เราไม่ขายข้อมูลของคุณ</p>'
          '<p>ข้อมูลการติดต่อจะถูกลบภายใน 12 เดือน คุณขอดู แก้ไข หรือลบข้อมูลได้ทุกเมื่อ โดยติดต่อ hello@borneastsolutions.com เราจะตอบภายในหนึ่งเดือน หากยังไม่พอใจ ร้องเรียนต่อ ICO ได้ที่ ico.org.uk</p></div></section>')
    m = ('<section class="hero sub"><div class="wrap hero-g"><div class="hero-txt"><span class="eyebrow">Privacy Notice</span><h1>Privacy Notice</h1>'
         '<p class="lead">How Born East Solutions handles the details you send us through this website.</p></div></div></section>'
         f'<section class="sec legal"><div class="wrap prose privacy">{body}</div></section>' + th)
    write('privacy.html', page('privacy.html', 'privacy.html', None, m, 'Privacy Notice | Born East Solutions, London',
        'How Born East Solutions handles the personal information you send through this website.'))

def others():
    for f in ('terms.html',):
        h = orig(f)
        h = re.sub(r'<nav class="nav" id="nav">.*?(?=<div aria-label="Language / ภาษา" class="lang lang-nav")', lambda m: A.nav_html(''), h, count=1, flags=re.S)
        h = re.sub(r'<footer class="ftr">.*?</footer>', lambda m: footer_html(), h, count=1, flags=re.S)
        h = h.replace('style.css?v=calm1', f'style.css?v={V}').replace('i18n.js?v=26', 'i18n.js?v=27').replace(A.FONT_OLD, A.FONT_NEW)
        h = h.replace('<title data-i18n="t_privacy">Privacy Notice | Born East Solutions</title>', '<title>Terms of Service | Born East Solutions, London</title>')
        write(f, post(h))
    h = orig('404.html')
    h = re.sub(r'<nav class="nav" id="nav">.*?(?=<div aria-label="Language / ภาษา" class="lang lang-nav")', lambda m: A.nav_html('', '/'), h, count=1, flags=re.S)
    h = re.sub(r'<footer class="ftr">.*?</footer>', lambda m: footer_html('/'), h, count=1, flags=re.S)
    h = h.replace('style.css?v=calm1', f'style.css?v={V}').replace('i18n.js?v=26', 'i18n.js?v=27').replace(A.FONT_OLD, A.FONT_NEW)
    write('404.html', post(h, '/'))

if __name__ == '__main__':
    home(); people(); process(); profit(); how(); packages(); about(); contact(); privacy(); others()
    A.site_files(); A.i18n()
    write('llms.txt', """# Born East Solutions

> Born East Solutions is an outsourced HR, food safety and operations partner for independent restaurants, cafés and pubs in London and the UK. People, Process, Profit. Founded by Gayle Kitiyanuphap after more than 15 years in UK hospitality. Every engagement is led personally by Gayle. Support is available in English and Thai.

## Services

- [People](https://borneastsolutions.com/people-employment): Outsourced HR for hospitality businesses without an HR department: employee relations, investigations, contracts, handbooks, onboarding, retention and people planning.
- [Process](https://borneastsolutions.com/food-safety): Food safety support: inspection-readiness visits, SFBB or HACCP-based records, allergen management and EHO preparation.
- [Profit](https://borneastsolutions.com/profit): Operations and customer growth: waste and wage cost review, documented routines, reviews and social media.

## About and working together

- [About](https://borneastsolutions.com/about): Gayle's background in UK hospitality, including 13 years with a leading UK Thai restaurant group as it grew from four restaurants to more than 45.
- [How we work](https://borneastsolutions.com/how-we-work): A free 20-minute call, a health check, a clear plan, then advice, a project or ongoing monthly support.
- [Packages](https://borneastsolutions.com/packages): HR Essentials, People Support, Food Safety Monthly, Hospitality Support and one-off projects. A price guide is sent by email on request.
- [Contact](https://borneastsolutions.com/contact): Tell us about your business and what you need help with.

## Optional

- [Privacy Notice](https://borneastsolutions.com/privacy)
- [Terms](https://borneastsolutions.com/terms)
""")
    for f in ('business-planning.html', 'customer-experience.html', 'chat.js'):
        if os.path.exists(SITE + f): os.remove(SITE + f)
    for t in sorted(MISSING): print('MISSING:', t)
    print('ok', len(TH))
