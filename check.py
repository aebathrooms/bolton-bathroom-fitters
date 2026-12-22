"""Static verification, no web requests. Run after building."""
import json,re,xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin,urlsplit,unquote
from collections import Counter
ROOT=Path("dist");SITE='https://boltonbathroomfitters.uk/'
def source(path):return Path(path).read_text(encoding="utf-8-sig")
class Inspect(HTMLParser):
 def __init__(self):
  super().__init__();self.ids=[];self.refs=[];self.counts=Counter();self.images=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  self.counts[tag]+=1
  if a.get('id'):self.ids.append(a['id'])
  if tag=='img' and a.get('id')!='photo':assert a.get('alt') and a.get('src') and a.get('width') and a.get('height');self.images+=1
  if tag=='a':self.refs.append(a['href'])
  if tag in ('img','script') and a.get('src'):self.refs.append(a['src'])
  if tag=='link' and a.get('rel') in ('stylesheet','preload','icon'):self.refs.append(a['href'])
pages={};titles=set();metas=set();canon=set();refs=0
for f in ROOT.rglob('*.html'):
 rel=f.relative_to(ROOT).as_posix().replace('index.html','')
 h=source(f)
 assert '~/' not in h
 t=Inspect();t.feed(h)
 assert len(t.ids)==len(set(t.ids)),(rel,t.ids)
 assert all(t.counts[tag]==1 for tag in ['main','h1','header','title','footer']),rel
 title=re.search('<title>(.*?)</title>',h).group(1)
 desc=re.search('<meta name="description" content="([^"]+)"',h).group(1)
 assert title not in titles and desc not in metas,rel
 titles.add(title);metas.add(desc)
 j=json.loads(re.search('<script type="application/ld\\+json">(.+?)</script>',h).group(1))
 assert j['@graph'][0]['name']=='AE Bathrooms and Kitchens Fitters Ltd'
 assert j['@graph'][1]['url']==SITE+rel or rel=='404.html'
 if rel in ['quote/','404.html']:assert 'noindex' in h
 else:
  assert '<link rel="canonical" href="'+SITE+rel+'">' in h
  canon.add(SITE+rel)
 assert not re.search(r'£\s*\d|priceRange|access_key|aggregateRating',h.replace('for £1 million',''))
 assert set(re.findall('GTM-[A-Z0-9]+',h))=={'GTM-5C66XMT6'}
 pages[rel]=t
for rel,doc in pages.items():
 for dest in doc.refs:
  u=urlsplit(urljoin(SITE+rel,dest))
  if u.hostname!='boltonbathroomfitters.uk':continue
  path=unquote(u.path[1:])
  assert path in pages or (ROOT/path).is_file(),(rel,dest,path)
  if u.fragment:assert u.fragment in pages[path].ids,(rel,dest)
  refs+=1
xml=ET.parse(ROOT/'sitemap.xml')
smap=[loc.text for loc in xml.findall('{*}url/{*}loc')]
assert len(smap)==len(canon)==19 and set(smap)==canon
assert len(pages)==21
assert 'Disallow' not in source(ROOT/'robots.txt') and SITE in source(ROOT/'llms.txt')
rooms=json.loads(source(ROOT/'photos.js').split('=',1)[1].strip().rstrip(';'))
assert len(rooms)==14 and sum(len(r['photos']) for r in rooms)==67
for r in rooms:
 for p in r['photos']:
  assert (ROOT/p['src']).read_bytes()[8:12]==b'WEBP'
  assert p['stage'] in {'Before','After','During'} and p['alt']
 for p in r['photos']:assert (ROOT/p['mid']).is_file()
 assert r['id'] in pages['projects/'].ids
 if r['pair']:assert r['photos'][r['pair'][0]]['stage']!='After' and r['photos'][r['pair'][1]]['stage']=='After'
for pair in re.findall(r'url\((media/[^)]+)\)',source(ROOT/'site.css')):assert (ROOT/pair).exists()
js=source(ROOT/'site.js')
# Old ad sitelinks need real, case-sensitive ids on the homepage and the paid page.
for page in ['','quote/']:
 for key in ['quick','quality','best','freeQ','quote']:assert key in pages[page].ids,(page,key)
# Room ids used by the finder must exist.
for rid in re.findall(r"'((?:bathroom|cloakroom|ensuite)-[a-z-]+)'",js):
 if rid not in ('bathroom-refits','bathroom-panels'):assert rid in [r['id'] for r in rooms],rid
for h in ROOT.rglob('*.html'):
 for u in re.findall(r'media/[\w-]+\.webp',source(h)):assert (ROOT/u).is_file(),u
for key in ['quick:','quality:','best:','freeQ:','quote:']:assert key in js
assert 'window.portable' in js and 'generate_lead' in js
assert all(x['name'] in source('functions/api/enquiry.js') for x in json.loads(source('editorial/services.json')))
print(f'{len(pages)} documents, {len(smap)} sitemap destinations, {refs} internal references, {len(rooms)} projects, 67 images. All static checks passed.')
