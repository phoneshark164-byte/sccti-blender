"""从人行道向东的西门，按取件短片第47至50秒重构。局部 x 轴向南，y 轴向东。"""
from kit import *
import kit
from pathlib import Path
from layout import xy,anchor
X,Y=anchor('west')
PARCEL=xy(268,649)
LANE=xy(209,664)[1]
# The venue plan has no height data. The deck level is a visual estimate.

H=8.3
def gate(turn,panel):
 group('03 西门 · 校名原石与菱形地标')
 mat('青灰花岗岩','aba9a2',.69,texture='stone')
 mat('深蓝楣板','162d66',.33,.24)
 mat('门廊顶棚','5c6568',.36,.68)
 mat('网格标线','e5b64d',.69,texture='concrete')
 mat('字漆','bc2121',.28,.15)
 with local(X,Y,H,-pi/2):
  box(0,.5,-H/2,53,17,H+.19,'concrete')
  box(0,0,.1,53,16,.074,'asphalt')
  box(0,-9.4,.104,37,4.9,.072,'asphalt')
  for s in (-1,1):
   for j in range(-8,9):
    a=max(-11.5,2*j-4.4);b=min(11.5,2*j+4.4)
    if a<b:beam((s*a,-6.64+a-2*j,.148),(s*b,-6.64+b-2*j,.148),.104,.009,'网格标线')
   box(0,-6.64+s*4.4,.149,23,.115,.009,'网格标线')
   box(s*11.5,-6.64,.149,.114,8.8,.009,'网格标线')
   for j in range(6):box(s*(7+j*.61),5.6,.146,.31,4,.009,'white')
  # A broad split-faced monolith, with a softly crowned top and bevelled outer rim.
  p=[(-5.09,.25),(5.08,.25),(5.13,.83),(5.04,1.25),(5.09,2.12),(4.78,2.38),(3.22,2.51),(2.62,2.49),(1.14,2.63),(-.42,2.72),(-1.88,2.71),(-3.91,2.57),(-4.94,2.43),(-5.15,1.94),(-5.03,1.11)]
  vs=[];fs=[];n=len(p)
  for i,(a,y) in enumerate([(.925,-1.13),(.99,-.98),(1,-.51),(.972,.29),(.936,.47)]):
   for j,(x,z) in enumerate(p):
    vs.append((x*a,y,1.5+(z-1.5)*a))
    if i:
     k=i*n+j;l=i*n+(j+1)%n;fs.append((k-n,k,l,l-n))
  mesh(vs,fs+[tuple(range(n)),tuple(reversed(range(n*4,n*5)))],'青灰花岗岩')
  sign('四川化工职业技术学院',0,-1.176,1.55,.949,'字漆')
  o=kit.col.objects[-1];fp=Path('C:/Windows/Fonts/simkai.ttf')
  if fp.exists():o.data.font=bpy.data.fonts.load(str(fp))
  o.data.bevel_depth=.018;o.data.bevel_resolution=3;o.data.offset=.009
  box(0,-.4,.236,11.63,3.12,.207,'granite')
  R=random.Random(377)
  for j in range(470):
   x=R.uniform(-5.65,5.65);y=R.uniform(-1.89,-1.12)
   ball(x,y,.44,.197,.216,R.uniform(.095,.244),R.choice(['女贞叶','女贞叶','女贞叶','黄绿枝梢']),6)
  # Irregular clipped hedges at the monument and both side walls.
  for i in range(9800):
   if i<5000:x=R.uniform(-5.82,5.82);y=R.uniform(-2.03,-1.12);z=R.uniform(.39,.72)
   else:x=R.choice([-1,1])*R.uniform(12.85,20.07);y=R.uniform(-2.52,-1.67);z=R.uniform(.28,.91)
   a=R.random()*tau;u=Vector((cos(a),sin(a),R.uniform(-1.2,1.2)))*.093
   v=Vector((-sin(a),cos(a),.44))*.036
   p=Vector((x,y,z+.053*sin(x*2.2)))
   mesh([p-u,p-v,p+u,p+v],[(0,1,2,3)],R.choice(['女贞叶','黄绿枝梢','leaf','女贞叶','myrtle']))
  for s in (-1,1):
   with local(13.4*s,-10):
    rod((0,0,.13),(0,0,5.2),.089,'dark')
    for dx in [-1,1]:
     box(0,dx*.18,4.37,.461,.371,1.48,'dark')
     for n in range(3):
      z=4.824-n*.445
      rod((0,dx*.36,z),(0,dx*.402,z),.138,'red' if n==0 else 'black',16)
      box(0,dx*.46,z+.171,.307,.234,.042,'dark')
   group('03 西门 · '+('北侧值班室' if s<0 else '南侧值班室')+'与步行闸道')
   with local(16.47*s,1.55):
    box(0,0,2.03,7.54,5.41,3.79,'青灰花岗岩')
    for i in [-1,0,1]:
     x=i*1.86
     box(x,-2.724,1.77,1.13,.14,2.25,'dark')
     panel(x,-2.826,1.01,2.15,1.79,'blueglass',1.21)
     box(x,-2.92,.694,1.19,.36,.086,'granite')
    for i in range(7):box(i*1.12-3.36,-2.711,1.66,.018,.018,3.01,'granite')
    box(.1,0,4.01,7.79,5.64,.185,'granite')
    for h in [-1,1]:
     with local(3.32*h,-2.67,0):
      v=[(a,b,c) for c,t in [(.14,0),(4.08,.96)] for a,b in [(-.53,-.3-t),(.53,-.3-t),(.53,.58),(-.53,.58)]]
      mesh(v,[(0,1,5,4),(1,2,6,5),(3,7,6,2),(0,4,7,3),(4,5,6,7)],'青灰花岗岩')
      for j in range(4):box(0,-.3-j*.235,.16+j*.967,1.07,.027,.012,'granite')
    box(0,-3.415,3.58,7.49,.29,.922,'深蓝楣板')
    if s==-1:
     sign('公 安     POLICE',0,-3.584,3.61,.632,'white')
     ball(-.15,-3.6,3.63,.217,.033,.247,'gold',16);ball(-.15,-3.62,3.63,.17,.032,.195,'red',16)
    else:sign('四川化院     西门',0,-3.59,3.59,.549,'white')
    for j in range(3):box(-3.79*s,-1.48+j*1.49,1.91,.088,.64,1.59,'glass')
    box(0,2.756,3.36,7.15,.11,.64,'深蓝楣板')
    sign('四川化工职业技术学院',0,2.845,3.36,.41,'white',pi)
    for j in range(24):ball(j*.31-3.49,-3.58,.46,.295,.317,.4,'女贞叶',8)
   with local(s*10.88,0):
    turn(3)
    # Light steel, shallow barrel-vault rain cover.
    def arc(i,y):return (-2.27+i*.227,y,3.22+.449*sin(i*pi/20))
    for j in range(21):
     if j:mesh([arc(j-1,-2.71),arc(j,-2.71),arc(j,2.44),arc(j-1,2.44)],[(0,1,2,3)],'门廊顶棚')
     if j%4==0:rod(arc(j,-2.71),arc(j,2.44),.04,'steel')
    for y in [-2.71,-1.83,1.74,2.44]:
     for j in range(20):rod(arc(j,y),arc(j+1,y),.063,'steel')
     if abs(y)<2:
      for i in [1,19]:
       x,_,z=arc(i,y);rod((x,y,.13),(x,y,z),.071,'steel')
       beam((x,y,z-.56),(x*.69,y,z+.09),.051,.051,'steel')
      box(0,y,3.401,2.11,.104,.075,'light')
   for i in range(4):
    x=(6.24+i*.79)*s;rod((x,.5,.13),(x,.5,.943),.09,'steel');rod((x,.5,.71),(x,.5,.788),.092,'yellow')
   box(5.85*s,0,.81,.348,.512,1.34,'dark')
   for i in range(10):box((6.166+i*.294)*s,-.24,1.19,.296,.079,.098,'white' if i%2 else 'red')
   for d in [9.02,12.67]:
    for i in range(3):
     y=-1.24-i*2.78
     box(d*s,y,.253,.36,.36,.234,'蓝标');rod((d*s,y,.25),(d*s,y,.945),.063,'花青')
     if i:
      for z in [.412,.845]:rod((d*s,y,z),(d*s,y+2.78,z),.037,'steel')
    for z,r in [(.25,.15),(.4,.119),(.55,.087),(.7,.063)]:
     rod((d*s,-7.36,z-.092),(d*s,-7.36,z+.092),r,'white' if z==.55 else '圆点橘')
   for k in range(13):
    x=s*(20.25+k*2.33)
    box(x,0,1.24,.26,.46,2.34,'limestone')
    box(x+1.16*s,0,.36,2.33,.41,.46,'granite')
    box(x+1.16*s,0,1.96,2.36,.11,.089,'steel')
    for j in range(12):box(x+j*.194*s,0,1.23,.04,.047,1.39,'dark')
   # Stepped topiary on the inner side.
   x,y=s*10.98,6.14
   rod((x,y,.14),(x,y,.6),1.42,'granite',28);rod((x,y,.6),(x,y,.69),1.49,'wood',28)
   rod((x,y,.66),(x,y,3.58),.132,'wood')
   for k in range(4):
    for j in range(130):
     a=j*2.399;r=(1.16-k*.19)*sqrt(R.random())
     ball(x+r*cos(a),y+r*sin(a),1.24+.708*k+.29*(1-r)+R.uniform(-.08,.08),.281,.243,.264,'女贞叶',7)

def connect():
 # The upper road descends toward the bridge over the parcel area.
 group('03 西门 · 廊桥上层 / 分子市高差')
 with local(X,Y):
  box(-47,-8,H*.5-.04,93,337,H-.07,'concrete')
  box(0,0,H*.5,1.01,336,H,'concrete')
  # The parcel centre roof itself forms the crossing; do not lay a second slab through it.
  mid=PARCEL[0]-X
  L,R=mid-5.945,mid+5.945
  end=xy(380,649)[0]-X
  def z(x):
   if x<14:return H+.139
   if x<=L:return 5.2565+(L-x)/(L-14)*(H+.139-5.2565)
   if x<=R:return 5.2565
   return .13+(end-x)/(end-R)*(5.2565-.13)
  for a,b in [(8,14),(14,L),(R,end)]:
   for d,e,t,m in [(-7.1,7.1,0,'tile'),(-9,-7.1,.13,'tile'),(7.1,9,.13,'tile')]:
    mesh([(a,d,z(a)+t),(b,d,z(b)+t),(b,e,z(b)+t),(a,e,z(a)+t)],[(0,1,2,3)],m)
   for s in [-1,1]:
    for y,h in [(6.84,.009)]:beam((a,y*s,z(a)+h),(b,y*s,z(b)+h),.105,.008,'yellow' if y<1 else 'white')
    for y in [7.1*s,9*s]:beam((a,y,z(a)-.34),(b,y,z(b)-.34),.153,.93,'granite')
    if b<=L or a>=R:
     for h in [.43,1.04]:beam((a,8.76*s,z(a)+h),(b,8.76*s,z(b)+h),.14,.149,'concrete')
     for k in range(ceil((b-a)/2.5)):
      x=a+(b-a)*k/ceil((b-a)/2.5)
      box(x,8.76*s,z(x)+.69,.229,.229,1.24,'granite')
      box(x,8.76*s,z(x)+1.29,.28,.28,.065,'white')
   beam((a,0,z(a)-.418),(b,0,z(b)-.418),17.99,.8,'concrete')
  for x in range(15,int(end)-7,7):
   if x<L<x+7 or x<R<x+7 or L<=x<=R:continue
   for s in [-1,1]:beam((x,5.92*s,z(x)+.011),(x+7,5.92*s,z(x+7)+.011),.25,.01,'granite')
  for x in range(12,int(end)-5,14):
   for s in [-1,1]:
    if (x<L-1 or x>R+1) and z(x)>1.61:
     box(x,6.52*s,z(x)/2-.29,1.14,1.08,z(x)-.61,'concrete')
     box(x,6.52*s,z(x)-1.071,1.8,1.82,.644,'granite')
    if x%28==12 and (x<L-1 or x>R+1):
     rod((x,s*7.92,z(x)),(x,s*7.92,z(x)+5.3),.071,'steel')
     beam((x,s*7.92,z(x)+5.3),(x,s*6.53,z(x)+5.66),.129,.115,'steel')
  # 连接步行门的高架段，改用分缝铺地
  for i in range(9,int(end),2):
   beam((i,-7.06,z(i)+.004),(i,7.06,z(i)+.004),.034,.007,'granite')
  for s in [-1,1]:
   for x in (10,12,14,16):
    rod((x,s*6.41,z(x)),(x,s*6.41,z(x)+.93),.086,'steel')
  for j in range(7):
   box(11,(j-3)*1.79,z(11)+.38,.49,.49,.76,'granite')
  for s in (-1,1):
   a=s*9
   for i in range(40):
    x=11.83+i*.305;h=H+.13-(i+1)*(H+.04)/40
    box(x,a-2.04 if s<0 else a+2.04,h/2,.31,3.8,h,'concrete')
    box(x,a-2.04 if s<0 else a+2.04,h,.306,3.84,.052,'tile')
   for d in [9.21,12.83]:beam((11.66,d*s,H+1.05),(23.88,d*s,1.23),.069,.068,'steel')
   box(9.1,11*s,4.19,5.27,4.33,8.36,'concrete')

   # Shallow landing to connect the lower street on foot.
   box(27.85,11*s,.058,8.05,4.2,.094,'tile')
  # Ground-level link to the hotel forecourt. Keep it east of the shop block.
  south=anchor('hotel')[1]+40.46-Y
  north=-20.0
  with local(mid-.85,(south+north)*.5):
   box(0,0,.045,10.6,north-south,.074,'tile')
   for k in range(30):box(0,(k-14.5)*(north-south)/30,.085,10.53,.015,.006,'concrete')
  # Turn west just before the end of the hotel driveway.
  hx,hy=anchor('hotel')
  l=hx+32-X;r=mid+4.45
  box((l+r)*.5,south-1.606,.064,r-l,3.27,.082,'tile')
  for j in range(3):box((l+r)*.5,south-.484-j*1.1,.108,r-l,.016,.006,'concrete')
  # The eastern fork from the parcel counter to the marked clinic.
  box(mid+17.04,-14.32,.042,23.23,5.48,.074,'tile')
  flush()

