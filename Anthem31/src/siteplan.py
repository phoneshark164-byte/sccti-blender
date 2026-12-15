from kit import *
# Hand-traced on the 1302 x 1103 venue diagram, checked against flight 7528014336875334963.
R=random.Random(105)
lakebank="M 479 687 L 560 687 Q 590 706 621 717 L 662 730 L 694 731 Q 751 720 780 686 L 835 641 L 861 622 L 862 596 L 900 596 L 894 632 L 909 636 C 892 724 799 792 697 794 Q 554 789 479 687 Z"
routes=[
 (11,"M 688 383 C 819 383 924 477 924 594 C 924 711 819 806 688 806 C 556 806 450 711 450 594 C 450 477 556 383 688 383 Z"),
 (7,"M 303 649 L 449 649"),
 (12,"M 700 70 L 700 383"),
 (11,"M 917 538 L 1272 538"),
 (8,"M 912 665 L 1198 665"),
 (8,"M 1053 541 L 1053 802"),
 (9,"M 700 172 L 1113 185 Q 1152 192 1207 248 L 1207 535"),
 (8,"M 700 168 L 453 153 Q 377 214 276 249 Q 201 285 172 337"),
 (7,"M 264 367 L 281 435 L 286 502 L 270 552 L 290 642"),
 (5,"M 285 505 L 424 524 L 460 509"),
 (6,"M 281 637 L 284 732 L 270 764 Q 265 810 298 810 L 342 799 L 400 784 Q 430 789 471 761"),
 (6,"M 235 786 L 270 786"),
 (8,"M 407 785 L 515 875 Q 527 888 494 939 Q 483 954 425 951 L 411 991"),
 (8,"M 888 787 L 881 838 L 890 930 Q 892 953 945 953 L 974 1014"),
 (9,"M 1053 802 L 1053 943 Q 1046 982 998 986 L 842 1016"),
 (8,"M 1203 535 L 1196 922 Q 1193 975 1104 1010 L 995 1011"),
 (23,"M -390 18 L 226 61 L 699 92 L 1720 134"),
 (9,"M 613 851 Q 622 818 664 818 L 711 818 Q 745 818 760 851"),
 (7,"M 676 801 Q 688 812 688 830 L 688 848"),
 (6,"M 429 450 L 456 495"),
 (5,"M 546 401 L 618 370 L 698 368"),
 (5,"M 861 418 Q 903 412 961 412 L 1073 409 L 1075 264 L 1110 193"),
 (5,"M 280 385 L 360 372 L 406 401"),
 (6,"M 355 812 L 341 902 L 268 930"),
 (5,"M 289 513 L 242 519 L 158 512"),
 (5,"M 430 252 L 412 225 L 375 210")]
def parse(s):
 it=iter(s.split());v=[]
 for c in it:
  if c=='Z':v.append(v[0]);break
  pts=[Vector(xy(float(next(it)),float(next(it)))) for _ in range(dict(M=1,L=1,Q=2,C=3)[c])]
  if len(pts)==1:v.extend(pts);continue
  u=[v[-1]]+pts
  for j in range(1,17):
   q=u
   while len(q)>1:q=[a.lerp(b,j/16) for a,b in zip(q,q[1:])]
   v.append(q[0])
 return v
def strip(path,w,z,m,offset=0):
 vs=[];fs=[]
 for i,p in enumerate(path):
  d=(path[min(i+1,len(path)-1)]-path[max(i-1,0)]).normalized()
  for j in (-1,1):vs.append((* (p+Vector((-d.y,d.x))*(offset+j*w/2)),z))
  if i:fs.append((2*i-2,2*i,2*i+1,2*i-1))
 mesh(vs,fs,m)
def disk(path,z,m):
 v=[(*p,z) for p in path[:-1]]
 if sum(p.x*q.y-q.x*p.y for p,q in zip(path,path[1:]))<0:v.reverse()
 mesh(v,[tuple(range(len(v)))],m)
def circle(r,h=0):
 return [Vector((r*cos(j*tau/96),r*sin(j*tau/96)+(h if j<=48 else -h))) for j in range(49)]+[Vector((r*cos(j*tau/96),r*sin(j*tau/96)-h)) for j in range(48,97)]+[Vector((r,h))]
def lamp(x,y):
 rod((x,y,0),(x,y,.6),.135,'dark',8);rod((x,y,.6),(x,y,5.9),.074,'steel',7)
 box(x,y,5.94,1.07,.35,.13,'dark');box(x,y,5.86,1,.30,.03,'light')
def roads():
 group('路网 · 护国大道 / 北环 / 同心环线')
 for i,(w,s) in enumerate(routes):
  if i in (12,13,17,18):continue  # relocated to the contoured south approaches
  p=parse(s);z=.038+i*.0012
  strip(p,w+5,.009+i*.00125,'tile')
  strip(p,w,z,'asphalt' if i!=1 else 'concrete')
  if i==1 or w<8:continue
  if i==0:
   for a,b in zip(p,p[1:]):
    if max(a.y,b.y)<-148 and min(abs(a.x),abs(b.x))<76:continue
    for d in (-1,1):strip([a,b],.115,z+.002,'white',d*(w/2-.35))
  else:
   for d in (-1,1):strip(p,.115,z+.002,'white',d*(w/2-.35))
  strip(p,.142,z+.002,'yellow')
  dist=0
  for a,b in zip(p,p[1:]):
   delta=b-a;ln=delta.length;dr=delta.normalized();perp=Vector((-dr.y,dr.x))
   while dist<ln:
    c=a+dist*dr
    if i in (0,2,3,5,6,8,13,14) and abs(c.x)>22 and not(i in (5,14) and c.y<-58) and not (i==0 and c.y<-140 and abs(c.x)<77):lamp(*(c+(w/2+1)*perp))
    dist+=27
   dist-=ln
   if w>=20:
    for j in range(int(ln//8)):
     for t in (-1,1):strip([a+8*j*dr,a+(8*j+3.75)*dr],.15,z+.002,'white',t*w/4)
 for x,y in [(700,365),(700,189),(940,538),(933,665)]:
  with local(*xy(x,y),0,0 if x<900 else pi/2):
   for k in range(-6,7):box(k*.75,0,.083,.41,3.55,.012,'white')
def plaza():
 group('同心湖 · 沿岸与亲水步道')
 lake=parse(lakebank)
 mat('同心湖水','416c61',.145,.21,texture='water')
 disk(lake,.079,'同心湖水')
 # Stop the quayside at the two faces of the road bridge, leaving an open lane.
 for p,q in zip(lake,lake[1:]):
  if abs((p.x+q.x)*.5)<59 and (p.y+q.y)*.5>-124:continue
  lo,hi=sorted([p,q],key=lambda a:a.x)
  if lo.x>=4.23 or hi.x<=-4.23:
   pieces=[[p,q]]
  else:
   pieces=[]
   if lo.x<-4.23:pieces.append([lo,lo.lerp(hi,(-4.23-lo.x)/(hi.x-lo.x))])
   if hi.x>4.23:pieces.append([lo.lerp(hi,(4.23-lo.x)/(hi.x-lo.x)),hi])
  for pts in pieces:
   strip(pts,3.6,.103,'tile');strip(pts,.32,.147,'white')
 for p,q in zip(lake,lake[1:]):
  n=int((p-q).length/2)+1
  for i in range(n):
   a=p.lerp(q,i/n);b=p.lerp(q,(i+1)/n)
   if abs(a.x)<58 or (a.x-80)**2+(a.y+53)**2<63**2:continue
   box(*a,.56,.16,.16,1.1,'granite')
   for z in (.36,.68,1.07):rod((*a,z),(*b,z),.041,'steel',6)
 import plaza40
 plaza40.court()
 plaza40.promenade()
 import landmarks
 landmarks.lawn();landmarks.eye()
 group('南门广场 · 升旗台')
 with local(0,-241,11.64):
  for j in range(3):box(0,10,j*.18+.14,15-1*j,5-.63*j,.18,'granite')
  for x in [-5,0,5]:
   h=14 if x else 16;rod((x,10,0),(x,10,h),.095,'aluminium')
   ball(x,10,h,.16,.16,.16,'gold')
   if x:continue
   with motion('南门 · 国旗','cloth'):
    vs=[];fs=[]
    for i in range(26):
     for j in range(13):
      vs.append((x+i*.16,10+sin(i*.51+j*.15)*i*.015,h-.24-j*.22-i*.019))
      k=i*13+j
      if i and j:fs.append((k-14,k-13,k,k-1))
    mesh(vs,fs,'red')
    for u,v,r in [(.7,.62,.36),(1.28,.25,.104),(1.51,.49,.105),(1.51,.81,.103),(1.28,1,.103)]:
     mesh([(u+cos(pi/2+i*pi/5)*r*(.4 if i%2 else 1),9.989+sin((u+cos(pi/2+i*pi/5)*r*(.4 if i%2 else 1))/.16*.51+v*.69)*u*.09375,h-.24-v+sin(pi/2+i*pi/5)*r*(.4 if i%2 else 1)-u*.12) for i in range(10)],[tuple(range(10))],'yellow')
 import tongxin
 tongxin.terrace()
 tongxin.build()
 import terraces
 terraces.build()
 import lowroad42
 lowroad42.build()
def field(x,y,a=0,label='标准田径场'):
 group(label)
 mat('跑道','a94a35',.79,texture='concrete');mat('草皮','49733a');mat('草纹','537c40')
 blue='二期' in label
 if blue:
  mat('二期蓝跑道','2058ab',.73,texture='concrete');mat('红色半圆','a43f43',.81,texture='concrete')
  mat('人工深草','1c5a38',.86,texture='grass');mat('人工浅草','287246',.89,texture='grass')
 with local(x,y,0,a):
  for i,(r,m) in enumerate([(50,'granite'),(47.1,'二期蓝跑道' if blue else '跑道'),(36.5,'红色半圆' if blue else '草皮')]):disk(circle(r,42.195),.079+i*.01,m)
  for i in range(9):strip(circle(36.5+1.22*i,42.195),.086,.112,'white')
  for j in range(14):
   box(0,(j-6.5)*7.5,.106,68,7.5,.005,('人工浅草' if j%2 else '人工深草') if blue else ('草纹' if j%2 else '草皮'))
  for k in (-1,1):
   for u in range(10):box(k*41.45,39-1.2*u,.129,9.75,.1,.025,'white')
   box(34*k,0,.121,.145,105,.01,'white');box(0,k*52.5,.121,68,.145,.01,'white')
   for w,d in [(40.32,16.5),(18.32,5.5)]:
    box(0,k*(52.5-d),.121,w,.145,.01,'white')
    for h in (-1,1):box(h*w/2,k*(52.5-d/2),.121,.145,d,.01,'white')
   for h in (-1,1):
    box(h*3.66,k*52.5,1.32,.12,.12,2.44,'white');box(h*3.66,k*54,1,.065,.065,1.85,'white')
    beam((h*3.66,k*52.5,2.54),(h*3.66,k*54,1.89),.075,.075,'white')
   box(0,k*52.5,2.54,7.45,.12,.12,'white')
   for i in range(-18,19):rod((i*.2,k*54,.12),(i*.2,k*52.5,2.54),.014,'white',4)
   for y1 in (-54,0,54):
    # Keep mast footings outside all eight lanes and clear of the step seating.
    mast_x=k*(48 if y1 else (60 if '博毅' in label else 50))
    rod((mast_x,y1,0),(mast_x,y1,.87),.44,'concrete')
    rod((mast_x,y1,.86),(mast_x,y1,23),.23,'steel')
    box(mast_x,y1,23,.39,4,2.7,'dark')
    for u in range(5):
     for v in range(3):box(mast_x-k*.22,y1+u*.73-1.45,22.19+v*.76,.09,.6,.57,'ivory')
  box(0,0,.122,68,.142,.01,'white');strip(circle(9.15),.135,.132,'white')
  if blue:
   for v in [-1,1]:
    for i in range(8):
     for j in range(4):
      box((37.1+i*1.22)*v,(22+j*2)*v,.126,.67,.092,.01,'white')
   return
def sports():
 field(*anchor('red'),radians(-28),'博毅运动场');field(*anchor('blue'),radians(-28),'400 m 田径场 · 二期')
 group('篮球场与乒乓球区')
 mat('球架绿','126150',.45,.68)
 mat('球场','357d71',.76,texture='concrete')
 for x,y,n,d in [(598,277,3,4),(807,339,2,2)]:
  with local(*xy(x,y),0,radians(-28)):
   box(0,0,.025,n*19+3,d*32+3,.12,'tile')
   for i in range(n):
    for j in range(d):
     if x==807 and i==1 and j==0:continue
     with local((i-(n-1)/2)*19,(j-(d-1)/2)*32):
      box(0,0,.081,17,30,.03,'球场')
      strip(circle(1.8),.09,.117,'white')
      box(0,0,.11,15,.09,.015,'white')
      for k in [-1,1]:
       box(7.5*k,0,.11,.09,28,.015,'white');box(0,14*k,.11,15,.09,.015,'white')
       box(0,11.1*k,.103,4.9,5.77,.009,'跑道')
       box(0,14.5*k,1.55,.22,.22,3.1,'球架绿');box(0,13*k,3.6,1.8,.09,1.09,'glass');box(0,k*13.75,3.05,.18,1.5,.18,'球架绿')
       beam((0,k*14.5,2.09),(0,k*13.26,3.05),.093,.11,'球架绿')
       for a in (-1,1):
        beam((0,k*14.5,3.07),(.73*a,k*13.06,4.09),.065,.065,'球架绿')
        box(.88*a,k*12.961,3.6,.05,.072,1.12,'球架绿')
        box(0,k*12.961,3.6+a*.536,1.805,.072,.052,'球架绿')
       with local(0,12.7*k):strip(circle(.28),.045,3.05,'red')
 import verified_wings
 verified_wings.athletics()
 group('运动场 · 售货机与遮雨檐')
 mat('机器蓝','2595d5',.28,.15,.15)
 with local(*anchor('northstand'),0,radians(-28)):
  with local(0,-12.02,.098,pi):
   box(0,.01,2.94,5.29,2.39,.129,'white')
   for i in range(3):
    with local(1.33*(i-1),0):
     box(0,.06,1.035,1.298,.717,1.968,'ivory')
     box(-.152,-.321,1.216,.913,.097,1.461,'dark')
     for j in range(6):
      z=.564+j*.226
      box(-.152,-.413,z,.898,.239,.036,'steel')
      for a in range(8):
       x=-.533+a*.109
       rod((x,-.438,z+.02),(x,-.438,z+.181),.041,'steel',8)
       rod((x,-.438,z+.039),(x,-.438,z+.154),.042,R.choice(['red','机器蓝','green','yellow','black']),8)
     box(-.152,-.506,1.216,.906,.012,1.442,'glass')
     box(-.152,-.36,.302,.844,.165,.202,'机器蓝')
     sign('取货口',-.152,-.451,.315,.101,'white')
     box(.478,-.328,1.362,.208,.096,.337,'dark')
     box(.478,-.38,1.362,.182,.016,.266,'机器蓝')
     box(.478,-.339,.728,.193,.081,.665,'机器蓝')
