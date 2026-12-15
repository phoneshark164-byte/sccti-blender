"""护国南北轴，据校方短片 00:03 / 00:13 / 01:05 / 02:13 校正。"""
from kit import *
import kit
def lawn():
 group('同心广场 · I ♥ 四川化院')
 mat('烤漆白','fafaf8',.28,.19);mat('烤漆中国红','bd1021',.24,.27)
 with local(0,-64.7,.08):
  box(0,0,.105,13.54,.98,.22,'烤漆白')
  box(0,0,.234,13.31,.92,.05,'烤漆白')
  for x in [-5.8,-3.83,-1.42,.81,3.04,5.27]:
   box(x,0,.294,.41,.33,.14,'steel')
  # Roman slab I
  box(-5.8,0,1.42,.53,.47,2.31,'烤漆白')
  for z in (.41,2.43):box(-5.8,0,z,1.1,.48,.30,'烤漆白')
  vs=[];fs=[];n=80
  for j in range(11):
   a=pi*j/10;scale=.88+.12*sin(a)
   for i in range(n):
    t=tau*i/n
    vs.append((-3.85+scale*1.19*sin(t)**3,.352*cos(a),1.56+scale*.076*(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t))))
    if j:
     k=j*n+i;l=j*n+(i+1)%n;fs.append((k-n,l-n,l,k))
  fs.extend([tuple(range(n)),tuple(reversed(range(n*10,n*11)))])
  mesh(vs,fs,'烤漆中国红')
  sign('四川化院',1.93,0,1.46,2.44,'烤漆白')
  ob=kit.col.objects[-1];ob.scale.y=1.21;ob.data.extrude=.221;ob.data.bevel_depth=.014;ob.data.bevel_resolution=3
  bpy.context.view_layer.update()
  v=[ob.matrix_world@Vector(p) for p in ob.bound_box];ob.location.z+=.378-min(p.z for p in v)
  for j in range(5):
   x=-5.9+j*2.97;box(x,-.57,.045,.46,.15,.08,'steel');box(x,-.58,.09,.4,.12,.025,'light')
 group('博学楼环路 · 矮栏与三色跑步线')
 for m,c in [('朱红线','bc685a'),('浅蓝线','61959f'),('浅绿线','7eac8c')]:mat(m,c)
 from plaza40 import loop
 def xy(a,r=75.6,z=.08):
  x,y=loop(a,r)
  return x,y,z
 for j in range(552):
  t=tau*j/552;u=tau*(j+1)/552
  if abs(t-1.5*pi)>.22:
   for k in range(4):
    a=t+(u-t)*k/4
    box(*xy(a,z=.204),.042,.049,.28,'white',a)
   for h in [.14,.25]:beam(xy(t,z=h),xy(u,z=h),.037,.035,'white')
  if abs(t-1.5*pi)>.11:
   for k,m in enumerate(['朱红线','浅蓝线','浅绿线']):
    beam(xy(t,84+.15*k,.068),xy(u,84+.15*k,.068),.109,.007,m)
 # Short clipped blades along the arc in the close camera.
 R=random.Random(772)
 mat('草甸亮梢','87a748');mat('草甸暗梢','4b652d')
 for j in range(17500):
  t=R.uniform(4.18,5.43);r=76-(.91 if 4.65<t<5.11 else 3.8)*R.random()**2
  x,y,z=xy(t,r,.061)
  if -7<x<7 and abs(y+64.7)<.67:continue
  h=R.uniform(.036,.106);u=R.uniform(.007,.019)
  mesh([(x-u,y,z),(x+u,y,z),(x+.03,y+.018,z+h),(x,y-u,z),(x,y+u,z),(x-.03,y+.012,z+h*.84)],[(0,1,2),(3,4,5)],'草甸亮梢' if j%3 else '草甸暗梢')
 for x in (-18.4,14.65):
  rod((x,-78.8,.08),(x,-78.8,5.6),.07,'steel')
  box(x,-78.8,5.61,1.12,.25,.13,'steel')
  box(x+.46,-78.8,3.67,.8,.08,1.6,'浅蓝线')
def eye():
 group('南门广场 · 化院之睛')
 mat('镜面钢','b2bdc6',.16,.94)
 with local(0,-268,11.7):
  rod((0,0,0),(0,0,.19),1.02,'granite',36)
  for side in (-1,1):
   v=[];f=[]
   for i in range(81):
    t=i/80;a=t*2.69
    x=side*3.2*sin(a);z=.28+5.4*(1-cos(a))
    w=.16+.64*exp(-((t-.86)/.092)**2)
    for j in range(12):
     b=tau*j/12;v.append((x+side*w*cos(b)*sin(a),(.54-.45*t)*sin(b),z-w*cos(b)*cos(a)))
     if i:
      k=i*12+j;l=i*12+(j+1)%12;face=(k-12,l-12,l,k);f.append(face if side>0 else face[::-1])
   f.append(tuple(range(960,972)));mesh(v,f,'镜面钢')
   for j in (-1,1):rod((side*1.53*cos(pi/6),-.085,5.53+j*.765),(side*3.2*(1-(2.22/5.4)**2)**.5,0,5.68+j*2.22),.042,'镜面钢')
  def node(j):return (1.53*cos(j*tau/12),.085*(-1)**j,5.53+1.53*sin(j*tau/12))
  for j in range(12):
   x,y,z=node(j);rod((x,y,z),node(j+1),.065,'镜面钢')
   ball(x,y,z,.235,.235,.235,'镜面钢',18)
   for h in (-1,1):
    p=(x*1.22,y+h*.32,5.53+(z-5.53)*1.22)
    rod((x,y,z),p,.046,'镜面钢');ball(*p,.124,.124,.124,'镜面钢',14)
