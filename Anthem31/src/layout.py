"""Digitised from school venue map p.6, 1302 x 1103 pixels. Approximate metres."""
from math import sqrt
SOUTH_RISE=11.53  # inferred from the through lane at +0.107 and forecourt at +11.64
SCALE=sqrt(600000/907777)
def xy(x,y):
    return ((x-687)*SCALE,(595-y)*SCALE)

points={'library':(529,930),'qin':(842,930),'office':(468,890),'le':(906,891),'yixiang':(355,753),'qinxiang':(472,418),'gym':(784,224),'pool':(837,260),'red':(463,267),'blue':(974,297),'northstand':(635,338),'chem':(1125,741),'machines':(1134,884),'materials':(1138,342),'d6':(1012,606),'d7':(990,723),'d8':(1120,606),'d9':(1124,477),'canteen10':(985,471),'F':(733,443),'E':(662,443),'hall':(785,660),'L':(687,595),'south':(688,973),'north':(700,159),'west':(119,649),'hotel':(217,763)}
for i in range(6,11):
    points[f'phase{i}']=points['d'+str(i) if i!=10 else 'canteen10']
def anchor(name):
    return xy(*points[name])
