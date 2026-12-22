"""Rebuild the responsive copies of each project photo (needs Pillow). Run from the project root."""
import json
from pathlib import Path
from PIL import Image
M=Path('dist/media');out={}
sizes=json.loads(Path('editorial/sizes.json').read_text(encoding='utf-8-sig'))
for name,w,h in sizes.values():
    im=Image.open(M/f'{name}.webp');assert not im.getexif(),name
    im=im.convert('RGB');have=[]
    for tag,tw in (('sm',480),('md',900)):
        f=M/f'{name}-{tag}.webp';f.unlink(missing_ok=True)
        if im.width>tw*1.12:
            im.resize((tw,round(im.height*tw/im.width)),Image.LANCZOS).save(f,quality=76,method=6);have.append([tag,tw])
    out[name]=have
Path('editorial/variants.json').write_text(json.dumps(out),encoding='utf-8')
print(len(out),'photos')
