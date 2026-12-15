from kit import *
import kit
R=random.Random(2026);u=R.uniform
def shrub():
 group('灌木原型')
 for i in range(430):
  az=u(0,tau);a=u(.05,1.76);r=u(.7,1.06)
  ctr=Vector((r*sin(a)*cos(az),r*sin(a)*sin(az),r*cos(a)*.79+.32))
  r=u(0,tau);d=Vector((cos(r),sin(r),u(-.2,1)))*.177;b=Vector((-sin(r),cos(r),u(-.4,.4)))*.087
  mesh([ctr-d,ctr-b,ctr+d,ctr+b],[(0,1,2,3)],R.choice(['新梢','女贞','黄杨','红叶'] if i%9==0 else ['新梢','女贞','黄杨']))
 flush();o=kit.col.objects[0];d=o.data;bpy.data.objects.remove(o,do_unlink=True);bpy.data.collections.remove(kit.col)
 return d
def bench(x,y,a):
 with local(x,y,0,a):
  for i in [-1,1]:
   box(i*.86,0,.34,.1,.61,.51,'dark');box(i*.86,.283,.77,.079,.07,.71,'steel')
  for j in range(6):box(0,j*.108-.27,.58,2.3,.09,.08,'wood')
  for j in range(3):box(0,.275,.78+j*.117,2.3,.075,.098,'wood')
  for h in [-1,1]:
   box(2+.25*h,0,.55,.45,.48,.91,'granite');box(2+.25*h,0,1.01,.35,.38,.036,'black')
  box(2,0,1.21,1.17,.64,.096,'steel')
def enrich(wine):
 mat('新梢','789432');mat('女贞','455d17');mat('黄杨','35451c');mat('红叶','af2310')
 sd=shrub()
 group('绿篱 · 林下植被与广场家具')
 def bush(x,y,s):
  o=bpy.data.objects.new('绿篱',sd);link(o);o.location=(x,y,.08);o.scale=(s,s,s*u(.71,1.1));o.rotation_euler.z=u(0,tau)
 if wine:
  return
 group('桥头两侧 · 球形灌木和林下绿篱')
 for s in (-1,1):
  for x,y in ((9.2,-104),(11.3,-101),(13,-98),(15.1,-95),(16.5,-92),(17.3,-89)):
   bush(s*x,y,u(.58,1.19))
 # Library film 02:12 and 02:28, clipped hedges and staked willow trees.
 group('湖岸 · 柳树支架与灌木列')
 for a in range(56):
  t=pi*(1.16+a*.0122)
  x,y=177*cos(t),(162 if abs(177*cos(t))<75 else 165)*sin(t)
  if abs(x)<48 or x>63 or x<-92:continue
  for j in range(6):bush(x+u(-1.75,1.75),y+u(-1.3,1.3),u(.72,1.33))
  if a%3:continue
  for j in range(3):
   q=tau*j/3
   rod((x+1.04*cos(q),y+1.04*sin(q),0),(x,y,2.2),.053,'green')
  rod((x,y,.03),(x,y,4.71),.134,'wood')
  for j in range(12):
   q=tau*j/12
   p=(x+2.61*cos(q),y+2.61*sin(q),5+u(-.51,.51))
   rod((x,y,3.6),p,.053,'wood')
   for k in range(23):
    v=(p[0]+u(-.56,.56),p[1]+u(-.53,.53),p[2]+u(-.32,.37))
    ball(*v,.148,.161,u(.41,1.11),R.choice(['黄杨','女贞','新梢']),6)
 group('南门广场 · 路桩和花池')
 for s in [-1,1]:
  for j in range(25):
   bush(anchor('south')[0]+s*(34+j),-363+u(-.32,.32),u(.6,.98))
   bush(anchor('south')[0]+s*(48+.36*j),(-359 if s>0 else -351)+u(-.4,.4),u(.88,1.33))
  for j in range(16):
   x=anchor('south')[0]+s*(13+j*2.92)
   for y in (-371,-369.4):
    if j%3==2:
     box(x,y,.375,1.68,.71,.61,'ivory')
     for p in range(6):bush(x-.61+p*.24,y+.13*sin(p*3),.36)
     for k in range(32):ball(x+u(-.78,.78),y+u(-.3,.3),u(.8,1.04),.1,.08,.086,'红叶',6)
    else:
     rod((x,y,.13),(x,y,.66),.088,'steel');rod((x,y,.51),(x,y,.6),.09,'yellow')
  for j in range(7):
   x=anchor('south')[0]+s*(30.5+1.6*j)
   box(x,-361.6,.156,.77,4.3,.026,'white')
 box(anchor('south')[0],-366,.029,116,24,.128,'tile')
 for i in [-1,1]:
  x=anchor('south')[0]+i*21;box(x,-368,.078,12.5,18,.067,'concrete')
  for j in range(11):box(x-6+j*1.2,-368,.116,.035,18,.01,'granite')
  box(anchor('south')[0]+i*14,-367,.108,.65,20,.028,'granite')
  for j in range(13):
   box(anchor('south')[0]+i*(j+1),-367,.101,.019,19,.012,'granite')
 for i in range(48):box(anchor('south')[0],-357.9-.407*i,.096,27,.01,.009,'granite')
 flush()
 for o in kit.col.objects:o.location.z+=11.52;o.location.y+=33.489
 group('南门弯道 · 绿岛栽植')
 import lowroad42
 for x,y,z,r in lowroad42.shrubs:
  o=bpy.data.objects.new('南门路畔灌木',sd);link(o);o.location=(x,y,z);o.scale=(r,r,r*u(.61,.88));o.rotation_euler.z=u(0,tau)
def glass():
 for m in ('glass','blueglass','shadowpane'):
  if m not in M:continue
  p=M[m].node_tree.nodes.get('Principled BSDF')
  p.inputs['Base Color'].default_value={'glass':(.124,.186,.219,1),'blueglass':(.103,.202,.264,1),'shadowpane':(.069,.098,.123,1)}[m]
  p.inputs['Roughness'].default_value=.078;p.inputs['Metallic'].default_value=.78;p.inputs['Coat Weight'].default_value=.91

