"""The high pedestrian deck and the low north-south service road are independent meshes.
Scale estimated from the venue drawing, SCCC's ground view, and 2025 aerial at 00:13 and 00:18."""
from kit import *
X=0.0
H=11.52
def panel(a,b,c,d,m):
 mesh([a,b,c,d],[(0,1,2,3)],m)
def post(x,y,z):
 box(x,y,z+.645,.49,.49,1.33,'青灰石')
 box(x,y,z+1.314,.54,.54,.095,'青灰石')
 box(x,y,z+1.389,.394,.394,.071,'墨色扁钢')
 box(x,y,z+1.535,.351,.351,.25,'磨砂灯')
 box(x,y,z+1.67,.392,.392,.03,'墨色扁钢')
 for i in (-1,1):
  for j in (-1,1):box(x+i*.171,y+j*.171,z+1.53,.023,.023,.276,'墨色扁钢')
def rail(p,q,pipe=False):
 a,b=Vector(p),Vector(q);d=b-a;L=d.length;n=max(1,round(L/4.45))
 for z,w,h,m in [(.196,.34,.405,'青灰石'),(1.119,.153,.092,'墨色扁钢'),(.422,.205,.056,'墨色扁钢')]:
  v=Vector((0,0,z));beam(a+v,b+v,w,h,m)
 for i in range(n):post(*a.lerp(b,i/n))
 for j in range(1,int(L/.153)):
  v=a.lerp(b,j/int(L/.153))
  box(v.x,v.y,v.z+.764,.122,.038,.712,'墨色扁钢',atan2(d.y,d.x)+1.14)
 if pipe:
  v=Vector((.29 if a.x<0 else -.29,0,-1.32));rod(a+v,b+v,.096,'白色雨管')
  for k in range(n*2):
   t=a.lerp(b,(k+.5)/(2*n))+v;rod(t,t+d.normalized()*.115,.113,'白色雨管')
   box(t.x,t.y,t.z+.136,.052,.052,.22,'steel')
def run(y,Y,il,ir,Il,Ir,z,Z,edges=(0,1),steps=0):
 a,b=(il,y,z),(ir,y,z);c,d=(Il,Y,Z),(Ir,Y,Z)
 for j,(p,q) in enumerate([(a,c),(b,d)]):
  if j in edges:rail(p,q,True)
  beam((p[0],p[1],p[2]-.61),(q[0],q[1],q[2]-.61),.445,1.14,'梁灰')
 for x1,x2,h1,h2,yy in [(il,ir,z,z,y),(Il,Ir,Z,Z,Y)]:
  beam((x1,yy,h1-.526),(x2,yy,h1-.526),.18,1.04,'梁灰')
 panel((il,y,z-1.04),(Il,Y,Z-1.04),(Ir,Y,Z-1.04),(ir,y,z-1.04),'梁灰')
 n=steps or 1
 for i in range(n):
  t=i/n;s=(i+1)/n;h=z+(Z-z)*s;f=y+(Y-y)*t;g=y+(Y-y)*s
  l=il+(Il-il)*t;r=ir+(Ir-ir)*t;L=il+(Il-il)*s;B=ir+(Ir-ir)*s
  panel((l,f,h),(r,f,h),(B,g,h),(L,g,h),'踏步')
  if steps:
   panel((l,f,h),(l,f,h-(Z-z)/n),(r,f,h-(Z-z)/n),(r,f,h),'青灰石')
   beam((l,f,h),(r,f,h),.052,.013,'granite')
  else:
   for j in range(1,int((Y-y)/1.16)):
    A=Vector(a).lerp(Vector(c),j*1.16/(Y-y));B=Vector(b).lerp(Vector(d),j*1.16/(Y-y));beam(A,B,.015,.009,'granite')
   for j in range(1,int((ir-il)/1.15)):
    t=j/int((ir-il)/1.15);beam(Vector(a).lerp(Vector(b),t),Vector(c).lerp(Vector(d),t),.017,.009,'granite')
def pedestal(x,y,z):
 box(x,y,.14,3.9,4.27,.48,'青灰石');box(x,y,z*.5-.45,2.94,3.36,z-.64,'梁灰')
 box(x,y,z-1.18,5.21,3.95,.52,'梁灰')
def bunting(x,y,z):
 rod((x,y,z),(x,y,z+4.27),.037,'aluminium')
 rod((x,y,z+4.19),(x+1.03,y,z+4.19),.033,'steel')
 with motion('同心湖 · 道旗','cloth'):
  vs=[];fs=[]
  for i in range(11):
   for j in range(5):
    vs.append((x+j*.225+.048,y+.02*sin(i*.98+j*.43)*i,z+4.16-i*.236))
    k=i*5+j
    if i and j:fs.append((k-6,k-5,k,k-1))
  mesh(vs,fs,'道旗')
  for j in range(5):box(x+.5,y-.22,z+3.75-j*.304,.18 if j<4 else .44,.012,.054,'red')
def build():
 mat('青灰石','b7bdbe',.56,texture='stone');mat('梁灰','828c94',.82,texture='concrete')
 mat('墨色扁钢','26333b',.29,.64);mat('磨砂灯','d5eeff',.37,.05,.55)
 mat('踏步','dadad5',.77,texture='stone');mat('白色雨管','deded9',.44);mat('道旗','c6e2f3',.69,texture='fabric')
 group('同心桥 01 · 下层车行桥与环路接点')
 with local(X,0):
  box(0,-144,-.28,8.8,114,.94,'梁灰');box(0,-144,.209,7.87,114,.051,'asphalt')
  panel((-3.94,-87,.235),(3.94,-87,.235),(4.14,-76,.059),(-4.14,-76,.059),'asphalt')
  for q in (-1,1):
   panel((q*3.94,-87,.235),(q*4.14,-76,.059),(q*4.14,-76,.005),(q*3.94,-87,.005),'梁灰')
   beam((q*3.72,-87,.24),(q*3.95,-76,.067),.1,.007,'white')
   mesh([(q*3.9,-87,.227),(q*3.9,-76,.06),(q*3.9,-87,.01)],[(0,1,2)],'梁灰')
  box(0,-144,.241,.126,113,.008,'yellow')
  for side in (-1,1):
   box(side*3.72,-144,.241,.122,113,.009,'white');box(side*4.12,-140,.296,.418,104,.191,'青灰石')
   for z in (.51,1.31):box(side*4.12,-140,z,.086,104,.073,'墨色扁钢')
   for k in range(432):box(side*4.12,-192+k*.24,.87,.043,.042,.92,'墨色扁钢')
   for j in range(5):box(side*4.12,-192+j*26,.84,.137,.136,1.06,'steel')
   for y in (-186,-156,-93):
    x=1.88*side;box(x,y,.245,.187,3.32,.01,'white')
    mesh([(x-.53,y+side*1.32,.251),(x+.53,y+side*1.32,.251),(x,y+side*2.78,.251)],[(0,1,2)],'white')
    if y==-186 and side==-1:
     for k in [-1,1]:beam((x,y,.252),(x+k*.84,y-1,.252),.204,.007,'white')
  group('同心桥 02 · 广场高台与南桥头')
  run(-233,-223,-21,21,-20,20,11.64,11.64)
  run(-223,-201,-20,20,-20,20,11.64,11.64)
  rail((-6.2,-201,11.64),(6.2,-201,11.64))
  post(6.2,-201,11.64)
  for j in range(1,12):
   box(0,-222+j*1.7,11.653,38,.087,.019,'青灰石')
  for s in [-1,1]:
   for y in (-231,-221,-207):pedestal(14*s,y,11.64)
  group('同心桥 03 · 长孔两翼 / 休息平台 / 管线')
  # All stairs face north. Consecutive landings and nosings share the same estimated section line.
  seq=[(-201,6.2,20,11.64,0),(-199,8.5,20,11.64,0),(-198,8.55,20.1,11.64,0),(-193,8.5,20.15,10.04,10),(-178,8.4,20.32,10.04,0),(-174,8.3,20.42,8.76,8),(-156,8.17,20.8,8.76,0),(-152,8.1,21.1,7.48,8),(-134,8.1,21.95,7.48,0),(-130,8.1,22.53,6.2,8),(-124,7.6,23.31,6.2,0),(-121,5.25,24,6.2,0)]
  for side in (-1,1):
   for (y,l,r,z,_),(Y,L,B,Z,n) in zip(seq,seq[1:]):
    if side==-1:l,r,L,B=-r,-l,-B,-L
    run(y,Y,l,r,L,B,z,Z,steps=n)
   for y,h in [(-202,11.64),(-184,10.04),(-162,8.76),(-141,7.48),(-124,6.2)]:
    pedestal(side*14.9,y,h)
   for y,x,h in [(-204,19,11.64),(-183,19,10.04),(-162,19.6,8.76),(-141,20.45,7.48),(-125,22,6.2)]:bunting(side*x-.46,y,h)
  group('同心桥 04 · 北横台 / 分叉梯道')
  run(-121,-107,-24,24,-27,27,6.2,6.2)
  for y,w in [(-121,5.25),(-107,9.6)]:
   rail((-w,y,6.2),(w,y,6.2));post(w,y,6.2)
  for side in (-1,1):
   for x in (7.8,20):pedestal(side*x,-114,6.2)
   for x in (8,15,23):bunting(side*x-.45,-109,6.2)
   seq=[(-107,9.6,27,6.2,0),(-101,11.6,29,6.2,0),(-96,13.8,31.2,4.28,12),(-90,16.7,34.1,4.28,0),(-85,19.9,37.3,2.36,12),(-80,22.7,40.1,2.36,0),(-74,26,43.4,.12,14),(-70,28,45.4,.12,0)]
   for (y,l,r,z,_),(Y,L,B,Z,n) in zip(seq,seq[1:]):
    if side==-1:l,r,L,B=-r,-l,-B,-L
    run(y,Y,l,r,L,B,z,Z,steps=n)
   for y,x,z in [(-102,20,6.2),(-93,24,4.28),(-82,31,2.36)]:pedestal(side*x,y,z)
   for y,x,z in [(-104,26,6.2),(-92,31,4.28),(-82,37,2.36)]:bunting(side*x-.47,y,z)
   box(side*34,-68,.038,22,10,.14,'tile')
  group('南门广场 · 草坪 / 台地 / 车行边坡')
  # Raised forecourt, bounded by the two roads descending toward the ring.
  run(-285,-233,-45,45,-21,21,11.64,11.64,edges=())
  # Seen in library tour 02:12. Two open rows beneath west parapet, behind the underpass.
  for z in (0.13,5.35,10.98):
   panel((-44,-285,z),(44,-285,z),(21,-233,z),(-21,-233,z),'concrete')
   box(0,-259,z-.15,40,52,.30,'梁灰')
  box(0,-262,5.15,31,45,10.4,'梁灰')
  for side in (-1,1):
   for i in range(8):
    y=-284+7.2*i;x=side*(44+(y+285)*(-23/52))
    box(x,y,5.55,.68,.65,11.05,'white')
    if i==7:continue
    X2=x-side*7.2*23/52
    for h in (5.26,10.94,11.9):
     beam((x,y,h),(X2,y+7.2,h),.45 if h<11 else .07,.62 if h<11 else .08,'white' if h<11 else 'steel')
    for j in range(28):
     t=j/28
     box(x+t*(X2-x),y+7.2*t,11.8,.044,.04,.68,'steel')
    for j in range(3):
     box(x-side*4.9,y+2.2,5.58+j*.38,3.9,3.45,.32,'granite')
   for j in range(4):
    y=-282+j*10;d=40-(y+285)*.442
    x=side*d
    rod((x,y,11.64),(x,y,17),.093,'steel')
    box(x,y,17,.93,.26,.15,'dark')
   pts=[(side*21,-299.5,11.66),(side*44,-285,11.66),(side*51,-274,9.5),(side*54,-251,5.5),(side*53,-230,1.9),(side*59,-208,.096)]
   for p,q in zip(pts,pts[1:]):
    for z in [-.46]:
     a,b=Vector(p)+Vector((0,0,z)),Vector(q)+Vector((0,0,z))
     beam(a,b,10,.92,'asphalt')
     if p[1]>-286:
      for t in (.18,.68):
       c=a.lerp(b,t)
       if c.z>1:
        box(c.x,c.y,c.z*.5-.18,2.74,3.02,c.z-.13,'梁灰')
     rod((p[0],p[1],p[2]-.96),p,5,'asphalt',24)
     for f in [-1,1]:
      v=(b-a).cross(Vector((0,0,1))).normalized()*4.82*f+Vector((0,0,.58));beam(a+v,b+v,.26,.32,'青灰石')
  panel((-26,-278,11.691),(26,-278,11.691),(6.8,-238,11.691),(-6.8,-238,11.691),'grass')
  for s in (-1,1):
   beam((26*s,-278,11.693),(6.8*s,-238,11.693),1.05,.155,'红叶石楠')
   for j in range(37):
    y=-278+j*1.075;x=s*(26-j*.516);ball(x,y,11.86,.61,.77,.36,'红叶石楠',7)
def terrace():
 group('护国大道 · 南门台地与两侧接坡')
 mat('红叶石楠','782929',.86,texture='grass')
 with local(X,33.489):
  box(0,-348.5,H/2,124,61,H,'concrete')
  box(0,-347,H-.012,123.9,62,.086,'tile')
  for side in [-1,1]:
   for j in range(7):
    a=-318-j*9;b=a-9;w=62;v=w+17+j*1.5
    panel((side*w,a,H),(side*w,b,H),(side*(v+1.5),b,0),(side*v,a,0),'grass')
  path=[(-950,0),(-183,0),(-62,H),(62,H),(183,0),(820,0)]
  for (x,z),(q,r) in zip(path,path[1:]):
   for a,b,m,v in [(-405,-376,'tile',.032),(-403,-378,'asphalt',.066),(-390.6,-390.4,'yellow',.082),(-402.7,-402.5,'white',.085),(-378.5,-378.3,'white',.085)]:
    panel((x,a,z+v),(q,a,r+v),(q,b,r+v),(x,b,z+v),m)
   for j in range(int((q-x)//8)):
    for y in (-397,-384):
     a=x+j*8;b=a+4
     beam((a,y,z+(r-z)*(a-x)/(q-x)+.083),(b,y,z+(r-z)*(b-x)/(q-x)+.083),.116,.013,'white')
   for y,d in [(-405,-48),(-376,0)]:
    if y==-376 and abs(x)<64 and abs(q)<64:continue
    panel((x,y,z+.032),(q,y,r+.032),(q,y+d,0),(x,y+d,0),'grass' if d else 'concrete')

