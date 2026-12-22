"""Shared data, components and the page shell. Page bodies live in build.py."""
from pathlib import Path
from html import escape as esc, unescape
from urllib.parse import quote as q
from datetime import date
import json, re, shutil

D = Path('dist'); D.mkdir(exist_ok=True)
URL = 'https://boltonbathroomfitters.uk/'
AEROOT = 'https://aebathroomsandkitchensfittersltd.co.uk/'
ORG = 'AE Bathrooms and Kitchens Fitters Ltd'
TEL = 'tel:+447707768330'
REV = 'https://share.google/wWPUqAQqom1oaCDoS'
EMAIL = 'aebathroomsandkitchensfitters@gmail.com'
UPDATED = date(2026, 12, 22)  # Change when the copy changes.
# The tag container that was already on this domain. It loads only after a visitor accepts cookies.
GTM = 'GTM-5C66XMT6'
# Public Web3Forms key for this site. Leave empty to use the Cloudflare function in functions/api instead.
FORM_KEY = 'da2e71d8-545a-4a9b-80d9-38fd5791afdc'
# Published on AE's main site. The line disappears by itself when the policy runs out.
INSURED_UNTIL = date(2027, 10, 23)
INSURED = date.today() < INSURED_UNTIL
AREAS = ['Bolton', 'Westhoughton', 'Horwich', 'Farnworth', 'Bromley Cross', 'Egerton', 'Blackrod', 'Little Lever', 'Bury', 'Walkden', 'Worsley', 'Salford']

def data(n): return json.loads(Path('editorial', n + '.json').read_text(encoding='utf-8-sig'))
rooms, services, sizes, variants = data('rooms'), data('services'), data('sizes'), data('variants')
stories = {s['idx']: s for s in data('stories')}

# Short, factual names in the same order as editorial/rooms.json.
names = ['Patterned floor cloakroom', 'Bath out, walk-in shower in', 'En-suite with built-in shelves', 'P-shaped family bath',
 'Back to brick, then LED lighting', 'Black quadrant shower', 'Cloakroom with a hidden cistern', 'Brass fittings and two basins',
 'Olive tiles and brass taps', 'Copper shower and fluted glass', 'Marble-effect shower room', 'Grey tiles and a black vanity',
 'Marble-effect wall panels', 'Black-framed walk-in shower']
BATH, SHOWER, SMALL = 'With a bath', 'Shower rooms', 'Cloakrooms and en-suites'
kinds = [SMALL, SHOWER, SMALL, BATH, SHOWER, SHOWER, SMALL, SHOWER, BATH, BATH, SHOWER, SHOWER, BATH, SHOWER]
covers = [0, 0, 4, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0]
# Photos taken from a similar spot: room -> (earlier photo, finished photo).
pairs = {10: (2, 0), 12: (1, 0), 1: (1, 0), 0: (1, 0), 11: (1, 0), 5: (1, 0), 2: (1, 5), 4: (1, 0), 13: (1, 0)}

def days(i): return re.search(r'\d+ days', rooms[i]['copy']).group()
def place(i): return rooms[i]['area']
def media(i, j): return 'media/' + sizes[f'{i}-{j}'][0] + '.webp'
def alt(i, j):
    t = unescape(rooms[i]['photos'][j]['alt'])
    return t if place(i).lower() in t.lower() else f'{t}, {place(i)}'
def stage(i, j): return rooms[i]['photos'][j]['stage']
def wa(text='Hi Adrian, could we arrange a free visit to discuss my bathroom?'):
    return 'https://wa.me/447707768330?text=' + q(text)
def wa_room(i): return wa(f'Hi Adrian, could we discuss a bathroom like “{names[i]}” in {place(i)}?')

def img(i, j=None, sz='100vw', high=False):
    j = covers[i] if j is None else j
    base, w, h = sizes[f'{i}-{j}']
    v = variants[base]
    ss = ', '.join([f'~/media/{base}-{t}.webp {n}w' for t, n in v] + [f'~/media/{base}.webp {w}w'])
    src = f'~/media/{base}-{v[-1][0]}.webp' if v else f'~/media/{base}.webp'
    load = 'fetchpriority="high"' if high else 'loading="lazy" decoding="async"'
    return f'<img src="{src}" srcset="{ss}" sizes="{sz}" width="{w}" height="{h}" alt="{esc(alt(i, j))}" {load}>'

PATHS = {
 'tel': 'M8 3H4Q2 3 3 8Q6 19 17 21Q21 22 21 19V16L16 14 14 16Q10 14 8 10L10 8Z',
 'wa': 'M3.3 20.7 4.7 16a9 9 0 1 1 3.4 3.6Z M9 7.5 10 10l-1 1a9 9 0 0 0 4 4l1-1 2.5 1q0 2.4-2.7 2C10 16.3 6.5 12.6 7 9q.3-1.6 2-1.5Z',
 'next': 'M4 12h15M13 6l6 6-6 6', 'prev': 'M20 12H5M11 6l-6 6 6 6', 'down': 'M6 9l6 6 6-6',
 'close': 'M5 5l14 14M5 19 19 5', 'plus': 'M5 12h14M12 5v14', 'bars': 'M3 7h18M3 17h18'}
def ic(n): return f'<svg class="ico i-{n}" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square" aria-hidden="true"><path d="{PATHS[n]}"/></svg>'

(D / 'icon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="8" fill="#14213f"/><rect x="5" y="5" width="54" height="54" rx="4" fill="none" stroke="#fff" stroke-width="2.5"/><path d="M22 15h12q10 0 10 8.500 0 5.500-5 7.500 7 2 7 9 0 10-12 10H22ZM29 21v7.500h4.500q3.500 0 3.500-3.800 0-3.700-3.500-3.700ZM29 34v9.500h5q5 0 5-4.800 0-4.700-5-4.700Z" fill="#fff" fill-rule="evenodd"/></svg>', encoding='utf-8')

def brand(): return '<a class="sign" href="~/" aria-label="Bolton Bathroom Fitters home"><span>Bolton Bathroom Fitters</span></a>'
def btn(href, txt, c='', icon=''): return f'<a class="btn {c}" href="{href}">{ic(icon) if icon else ""}{txt}</a>'
def visit(txt='Request a free visit', href='~/contact/#quote'): return btn(href, txt, 'red')
def whats(href=None): return btn(href or wa(), 'WhatsApp Adrian', 'line', 'wa')
def phone(): return f'<a class="phone" href="{TEL}">{ic("tel")}<span>07707 768 330</span></a>'
def link(slug, text): return f'<a class="u" href="~/{slug}/">{esc(text)}</a>'

def pair(i, sz='(min-width:900px) 27vw, 50vw', high=False, caption=True, hero=False):
    """Two photos of one job, both visible. Labels come from the recorded photo stage."""
    b, a = pairs[i]
    def half(j, cls):
        return f'<a class="{cls}" href="~/{media(i, j)}" data-room="{rooms[i]["id"]}" data-photo="{j}">{img(i, j, sz, high)}<b>{stage(i, j)}</b></a>'
    cap = f'<figcaption>{names[i]}. {place(i)}, {days(i)}.</figcaption>' if caption else ''
    return f'<figure class="pair"{" id=pair" if hero else ""}><div class="two">{half(b, "was")}{half(a, "now")}</div>{cap}</figure>'

def shot(i, j, sz='(min-width:900px) 38vw, 100vw', note=''):
    return f'<figure class="shot"><a href="~/{media(i, j)}" data-room="{rooms[i]["id"]}" data-photo="{j}">{img(i, j, sz)}</a><figcaption>{esc(note)}<b>{stage(i, j)}.</b> {esc(alt(i, j))}.</figcaption></figure>'

def card(i, sz='(min-width:1000px) 30vw, (min-width:600px) 46vw, 92vw', h='h3', cover=None):
    r = rooms[i]; c = covers[i] if cover is None else cover
    first = next((j for j, p in enumerate(r['photos']) if p['stage'] != 'After'), None)
    early = '' if first is None else f'<a class="u" href="~/{media(i, first)}" data-room="{r["id"]}" data-photo="{first}">{"See it before" if stage(i, first) == "Before" else "See the work"}</a>'
    story = f'<a class="u" href="~/projects/{stories[i]["slug"]}/">Read about this job</a>' if i in stories else ''
    return f'''<article class="room" id="{r['id']}" data-kind="{kinds[i]}" data-place="{place(i)}"><a class="cover" href="~/{media(i, c)}" data-room="{r['id']}" data-photo="{c}" aria-label="Open {len(r['photos'])} photos: {names[i]}, {place(i)}">{img(i, c, sz)}</a><{h}>{names[i]}</{h}><p>{place(i)}, {days(i)}. {len(r['photos'])} photos.</p><div class="links">{story}{early}<a class="u" href="~/contact/?room={r['id']}#quote">Ask about this room</a></div></article>'''

def faq(items, title='Before you book', more=True, wash=False):
    rows = ''.join(f'<details><summary>{esc(a)}{ic("plus")}</summary><p>{esc(b)}</p></details>' for a, b in items)
    return f'<section class="faq{" sky" if wash else ""}"><div class="wrap cols"><h2>{title}</h2><div>{rows}{link("faqs", "More questions answered") if more else ""}</div></div></section>'

def closing(title='Show Adrian the room', text='He’ll measure up, tell you what will and won’t fit, and leave you with a free quote.', room=None):
    href = '~/contact/' + (f'?room={rooms[room]["id"]}' if room is not None else '') + '#quote'
    return f'<section class="closing"><div class="wrap"><div><h2>{title}</h2><p>{text}</p></div><div class="acts">{visit(href=href)}{whats(wa_room(room) if room is not None else None)}</div></div></section>'

def topbar(p):
    nav = [('services', 'Services'), ('projects', 'Our work'), ('about', 'About us'), ('faqs', 'FAQs'), ('contact', 'Contact')]
    slugs = [x['slug'] for x in services]
    def on(s): return ' aria-current="page"' if p == s or (s == 'services' and p in slugs) or (s == 'projects' and p.startswith('projects/')) else ''
    if p == 'quote':  # Paid landing page: fewer ways to wander off.
        return f'<a href="#main" class="skip">Skip to content</a><header><div class="wrap bar">{brand()}<div class="acts">{phone()}</div></div></header>'
    links = ''.join(f'<a href="~/{s}/"{on(s)}>{t}</a>' for s, t in nav)
    return f'<a href="#main" class="skip">Skip to content</a><header><div class="wrap bar">{brand()}<nav id="nav" aria-label="Main">{links}</nav><div class="acts">{phone()}{visit("Free quote")}</div><button type="button" class="menu" aria-label="Menu" aria-expanded="false" aria-controls="nav">{ic("bars")}{ic("close")}</button></div></header>'

def footer(p):
    nav = ''.join(f'<a href="~/{x["slug"]}/">{x["name"]}</a>' for x in services) + '<a href="~/fitting-your-own-suite/">Fitting your own suite</a>'
    here = '#quote' if p in ('', 'quote', 'contact') else '~/contact/#quote'
    return f'''<footer><div class="wrap"><div class="foot"><div>{brand()}<p>Bathroom plumbing, tiling and fitting by a small Bolton team.</p></div><div><h2>Fitting</h2>{nav}</div><div><h2>Have a look</h2><a href="~/projects/">All 14 rooms</a><a href="~/about/">Who does the work</a><a href="~/faqs/">Questions</a><a href="{REV}">Google reviews</a></div><div><h2>Talk to Adrian</h2><a href="{TEL}">07707 768 330</a><a href="{wa()}">WhatsApp</a><a href="mailto:{EMAIL}">Email</a><p>Every day, 8am to 6pm</p></div></div><div class="legal"><span>{ORG}. Registered in England and Wales, company number 11965776.</span><span>Page updated {UPDATED:%d %B %Y}</span><a href="~/privacy/">Privacy notice</a><button type="button" class="u" id="cookies" hidden>Cookie choices</button></div></div></footer>
<div class="dock">{btn(TEL, "Call", "", "tel")}{btn(wa(), "WhatsApp", "", "wa")}{btn(here, "Free quote", "red")}</div>
<section class="consent" aria-label="Cookies" hidden><p>May we use Google cookies to see which adverts lead to enquiries? <a class="u" href="~/privacy/#cookies-used">What they do</a></p><div><button type="button" class="btn line" data-consent="no">No thanks</button><button type="button" class="btn line" data-consent="yes">Yes, that’s fine</button></div></section>
<dialog id="viewer" aria-labelledby="vtitle"><div class="vbar"><strong id="vtitle"></strong><button type="button" data-close aria-label="Close photos">{ic("close")}</button></div><div class="stage"><img id="photo" alt=""></div><div class="vbar"><button type="button" data-nav="-1" aria-label="Previous photo">{ic("prev")}</button><p id="caption" aria-live="polite"></p><button type="button" data-nav="1" aria-label="Next photo">{ic("next")}</button></div><a class="btn red" id="discuss" href="~/contact/#quote">Ask about this room</a></dialog>'''

pages = []
def render(p, title, desc, body, pic=(10, 0), article=None, service=None, private=False, questions=False):
    rel = '/' if p == '404' else ('../' * len(p.split('/')) if p else './')
    address = URL + (p + '/' if p else '')
    if not private: pages.append(address)
    folder = D if p == '404' else D / p
    folder.mkdir(exist_ok=True, parents=True)
    image = URL + media(*pic)
    company = {'@type': 'HomeAndConstructionBusiness', '@id': AEROOT + '#business', 'name': ORG, 'alternateName': 'Bolton Bathroom Fitters', 'url': AEROOT, 'telephone': '+447707768330', 'email': EMAIL, 'address': {'@type': 'PostalAddress', 'addressLocality': 'Bolton', 'addressRegion': 'Greater Manchester', 'addressCountry': 'GB'},
        'areaServed': [{'@type': 'Place', 'name': a} for a in AREAS], 'foundingDate': '2019', 'identifier': {'@type': 'PropertyValue', 'propertyID': 'Companies House', 'value': '11965776'},
        'sameAs': ['https://find-and-update.company-information.service.gov.uk/company/11965776', REV],
        'founder': {'@type': 'Person', '@id': AEROOT + '#adrian', 'name': 'Adrian Ivanov', 'jobTitle': 'Owner and bathroom fitter', 'hasCredential': 'ProQual Level 4 NVQ Diploma in Construction Site Supervision (Construction) – Building and Civil Engineering'},
        'openingHours': 'Mo-Su 08:00-18:00', 'image': image,
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Bathroom fitting', 'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['name'], 'url': URL + s['slug'] + '/'}} for s in services]}}
    page = {'@type': 'WebPage', '@id': address + '#page', 'name': title, 'description': desc, 'url': address, 'inLanguage': 'en-GB', 'dateModified': UPDATED.isoformat(), 'isPartOf': {'@id': URL + '#website'}, 'publisher': {'@id': company['@id']}}
    graph = [company, page, {'@type': 'WebSite', '@id': URL + '#website', 'name': 'Bolton Bathroom Fitters', 'url': URL, 'inLanguage': 'en-GB', 'publisher': {'@id': company['@id']}}]
    if questions:
        found = re.findall(r'<summary>(.*?)<svg.*?</summary><p>(.*?)</p>', body)
        graph.append({'@type': 'FAQPage', '@id': address + '#faq', 'mainEntity': [{'@type': 'Question', 'name': unescape(a), 'acceptedAnswer': {'@type': 'Answer', 'text': unescape(re.sub('<[^>]+>', '', b))}} for a, b in found]})
    if service:
        graph.append({'@type': 'Service', '@id': address + '#service', 'serviceType': service, 'provider': {'@id': company['@id']}, 'areaServed': 'Bolton', 'description': desc})
        page['mainEntity'] = {'@id': address + '#service'}
    if article: page.update({'@type': 'Article', 'headline': article['title'], 'image': image, 'author': {'@id': AEROOT + '#adrian'}})
    if p and not private:
        trail = [('Home', URL)] + ([('Our work', URL + 'projects/')] if article else [('Services', URL + 'services/')] if service or p == 'fitting-your-own-suite' else []) + [(unescape(re.search('<h1>(.*?)</h1>', body).group(1)), address)]
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': l, 'item': u} for n, (l, u) in enumerate(trail)]})
    struct = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False)
    canon = '<meta name="robots" content="noindex,follow">' if private else f'<link rel="canonical" href="{address}">'
    doc = f'''<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">{canon}<meta name="theme-color" content="#b9d3ea">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{address}"><meta property="og:image" content="{image}"><meta property="og:site_name" content="Bolton Bathroom Fitters"><meta property="og:locale" content="en_GB"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="~/icon.svg"><link rel="preload" href="~/media/display.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="~/media/body.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="~/site.css"><script type="application/ld+json">{struct}</script><script defer src="~/photos.js"></script><script defer src="~/site.js"></script></head>
<body data-root="{rel}" data-route="{p or 'home'}" data-gtm="{GTM}" data-form-key="{FORM_KEY}">{topbar(p)}<main id="main">{body}</main>{footer(p)}</body></html>'''
    (folder / ('404.html' if p == '404' else 'index.html')).write_text(doc.replace('~/', rel), encoding='utf8')
