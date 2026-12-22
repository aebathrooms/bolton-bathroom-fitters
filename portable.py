from pathlib import Path
import base64,json,re,mimetypes
from urllib.parse import urljoin
D=Path('dist')
text=lambda p:p.read_text(encoding='utf-8')
def encode(f):
 mime={'.webp':'image/webp','.svg':'image/svg+xml','.woff2':'font/woff2','.png':'image/png'}[f.suffix]
 return "data:"+mime+";base64,"+base64.b64encode(f.read_bytes()).decode('ascii')
media={f.relative_to(D).as_posix():encode(f) for f in [*(D/'media').glob('*'),D/'icon.svg'] if f.suffix in ('.webp','.svg','.woff2','.png')}
pg={}
for f in D.rglob('*.html'):
 if f.name=='404.html':continue
 key='/'+f.relative_to(D).as_posix().replace('index.html','')
 h=text(f)
 h=re.sub(r'<link rel="(?:canonical|preload|icon|stylesheet)"[^>]+>','',h)
 h=re.sub(r'<script defer [^>]+></script>','',h)
 h=re.sub(r'<script type="application/ld\+json">.*?</script>','',h)
 h=re.sub(r' srcset="[^"]*" sizes="[^"]*"','',h)
 h=h.replace('<head>','<head><meta name="robots" content="noindex,nofollow">')
 h=h.replace('action="/api/enquiry"','action="#"')
 def sub(m):
  asset=urljoin(key,m.group(1)).lstrip('/')
  assert asset in media,asset
  return 'src="__ASSET__'+asset+'__END__"'
 h=re.sub(r'src="([^"]+)"',sub,h)
 pg[key]=h
used=set(re.findall(r'media/[\w-]+\.(?:webp|png|woff2)',text(D/'photos.js')+text(D/'site.css')+''.join(pg.values())))
media={k:v for k,v in media.items() if k in used}
css=re.sub(r'url\((media/[^)]+)\)',lambda m:'url('+media[m.group(1)]+')',text(D/'site.css'))
js=text(D/'site.js').replace('location.search','window.portableSearch').replace('location.hash.slice(1)','window.portableHash.slice(1)')
script=text(D/'photos.js')+js
shell="""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Bolton Bathroom Fitters · Private preview</title><style>body{margin:0;background:#b9d3ea}iframe{display:block;width:100%;height:100vh;height:100dvh;border:0}</style></head>
<body><iframe title="Bolton Bathroom Fitters preview" id="app"></iframe>
<noscript>Open the developer ZIP to use individual pages without JavaScript.</noscript><script>"""
startup=r"""
const frame=document.getElementById('app');
const originBase='https://boltonbathroomfitters.uk';
const scEnd='<\/script>';
const hooks=function(){
 document.addEventListener('click',e=>{
  if(e.defaultPrevented)return;
  const a=e.target.closest('a[href]');if(!a)return;
  const h=a.getAttribute('href');
  if(h.startsWith('#')){e.preventDefault();document.getElementById(h.slice(1))?.scrollIntoView();return}
  if(/^(https?:|mailto:|tel:)/.test(h)){
   if(/^https?:/.test(h)){a.target='_blank';a.rel='noopener noreferrer'}
   return
  }
  e.preventDefault();parent.go(h);
 });
 document.querySelectorAll('form').forEach(f=>f.addEventListener('submit',e=>e.preventDefault()));
};
function go(h){
 const u=new URL(h,originBase+active.pathname);
 if(!Object.hasOwn(pages,u.pathname))return;
 const hash='#!'+u.pathname+u.search+u.hash;
 if(location.hash===hash)mount();else location.hash=hash;
}
let active;
function mount(){
 const relative=location.hash.startsWith('#!/')?location.hash.slice(2):'/';
 active=new URL(relative,originBase);
 if(active.origin!==originBase || !Object.hasOwn(pages,active.pathname))active=new URL(originBase+'/');
 const serial=s=>JSON.stringify(s).replaceAll('<','\\u003c');
 const pre='window.portable=true;window.portableSearch='+serial(active.search)+';window.portableHash='+serial(active.hash)+';window.asset=s=>parent.files[s];';
 const src=pages[active.pathname].replace(/__ASSET__(.*?)__END__/g,(_,name)=>files[name])
  .replace('</head>',()=>'<style>'+styles+'</style></head>')
  .replace('</body>',()=>'<script>'+pre+script+'\n;('+hooks.toString()+')();'+scEnd+'</body>');
 frame.onload=()=>{
  const doc=frame.contentDocument;if(!doc)return;
  document.title=doc.title+' · Preview';
  const id=active.hash.slice(1);
  if(id)doc.getElementById(id)?.scrollIntoView();
 };
 frame.srcdoc=src;
}
window.files=files;
addEventListener('hashchange',mount);
mount();
"""
enc=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
variables='const pages='+enc(pg)+',files='+enc(media)+',styles='+enc(css)+',script='+enc(script)+';\n'
Path('Bolton-Bathroom-Fitters-Preview.html').write_text(shell+variables+startup+'</script></body></html>',encoding='utf8')
print('Offline preview',len(pg),'pages',len(media),'media files')

