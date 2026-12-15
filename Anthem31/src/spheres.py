"""Build a self-contained offline panorama viewer. A draft is never shipped."""
import base64,sys,json
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[1]
src=root/'review/sphere'
draft='draft' in sys.argv
poses=json.loads((src/'poses.json').read_bytes())
assert len(poses)==19 and len(set(i[0] for i in poses))==19
from guide import read_rows
rows={r['img'][:3]:r for r in read_rows()}
links=json.loads((root/'src/tour_links.json').read_bytes())
assert set(links)==set(row[0] for row in poses)
for key,(code,chapter,label,ref) in links.items():
    assert key[0]==code[0] and code in rows and 1<=chapter<=121
    if isinstance(ref,int):
        links[key][3]=rows[code]['refs'][ref][1]
    assert links[key][3].startswith("https://")
images={}
for key,*_ in poses:
    p=src/(key+('_sm' if draft else '')+'.jpg')
    with Image.open(p) as im:
        assert im.size==((1024,512) if draft else (4608,2304))
        im.verify()
    images[key]=base64.b64encode(p.read_bytes()).decode()
html=(root/'src/spheres.html').read_text('utf8').replace('__POSES__',json.dumps(poses,ensure_ascii=False)).replace('__IMAGES__',json.dumps(images))
html=html.replace('__LINKS__',json.dumps(links,ensure_ascii=False))
dest=root/('draft39.html' if draft else '模型全景.html')
dest.write_text(html,'utf8')
print('Viewer verified',len(poses),dest.stat().st_size)
