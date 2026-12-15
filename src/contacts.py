from PIL import Image,ImageDraw
from pathlib import Path
import sys
src=Path(sys.argv[1]);paths=sorted(src.glob('*.jpg'))
if len(sys.argv)>2:paths=[src/((n.zfill(4) if n.isdigit() else n)+'.jpg') for n in sys.argv[2:]]
n=3;w,h=448,252
sheet=Image.new('RGB',(w*n,h*((len(paths)+n-1)//n)))
for i,p in enumerate(paths):
 a=Image.open(p).resize((w,h));d=ImageDraw.Draw(a);d.text((5,1),p.stem,fill='white',stroke_width=2,stroke_fill='black');sheet.paste(a,((i%n)*w,(i//n)*h))
sheet.save('review/'+src.name+'.jpg',quality=92)

