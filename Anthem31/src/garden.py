from kit import *
from mathutils import noise
import kit
R=random.Random(489)
U=R.uniform
def sapling(typ):
 group('树种 '+str(typ))
 mat('树皮','69533e',.92,texture='wood')
 pal=[['38521a','6b822a','8a9a36','546d1e'],['254729','3b6224','668238','527236'],['495821','827625','b79731','838434'],['3c511e','4c671c','688226','8b972b']][typ%4]
 leaves=[mat('叶片'+v,v,.73) for v in pal]
 def limb(p,q,r):
  rod(p,q,r,'树皮',6)
 limb((0,0,0),(.07,.06,3.64),.162)
 for i in range(11):
  a=i*2.4;v=Vector((cos(a),sin(a),.44));p=Vector((0,0,U(1.8,3.4)));q=Vector((0,0,2.8+.235*i))+v*U(.67,1.53)
  limb(p,q,.074)
  for j in range(5):
   b=a+U(-1.48,1.48);end=q+Vector((cos(b),sin(b),U(.26,1.23)))*U(.5,1.21)
   limb(q,end,.037)
   for k in range(4):
    ang=b+U(-1.5,1.5)
    center=end+Vector((cos(ang)*.61,sin(ang)*.61,U(-.18,.66)))
    limb(end,center,.016)
    for t in range(25):
     o=center+Vector((U(-.53,.53),U(-.53,.53),U(-.42,.42)))
     az=U(0,tau);e=U(-1,1)
     v=Vector((cos(az),sin(az),e))*U(.115,.24)
     w=Vector((-sin(az),cos(az),U(-1,1)))*U(.07,.136)
     mesh([o-v,o-w,o+v,o+w],[(0,1,2,3)],R.choice(leaves))
 flush();o=kit.col.objects[0];d=o.data;bpy.data.objects.remove(o,do_unlink=True);bpy.data.collections.remove(kit.col)
 return d
def flora(wine):
 scene=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
 def free(x,y):
  return not scene.ray_cast(dg,(x,y,80),(0,0,-1),distance=81)[0]
 spots=[]
 def row(x,y,X,Y,h=1):
  n=int(hypot(X-x,Y-y)/8.15)
  for i in range(n+1):
   t=i/max(n,1);spots.append((x+t*(X-x),y+t*(Y-y),U(.86,1.2)*h))
 if wine:
  for x,y,z in __import__('wine').trees:spots.append((x,y,z))
 else:
  for k in [-1,1]:
   if k<0:row(anchor('north')[0]+k*11,216,anchor('north')[0]+k*11,330,1.1)
   else:
    row(22.8,271,22.8,331,1.11)
    row(22.8,189,22.8,199,.77)
    row(22.8,239,22.8,248,.71)
  for i in range(4100):
   x=U(-462,434);y=U(-337,353)
   if (x<-255 and -45<y<-19) or (x<-295 and -190<y<-20) or (x>300 and y<220) or hypot(x,y*1.18)<85 or (-345<y<-191 and abs(x)<83) or abs(x)<47 and -185<y<120:continue
   if -27<x<57 and 115<y<214:continue
   if 17<x<118 and 183<y<277:continue
   if free(x,y) and all(free(x+dx,y+dy) for dx,dy in [(2,0),(0,2),(-2,0),(0,-2)]):spots.append((x,y,U(.65,1.68)))
 w,h=(245,216) if wine else (520,415)
 for i in range(2210):
  x=U(-w-210,w+210);y=U(-h-190,h+190)
  if (abs(x)<w and abs(y)<h) or (abs(x)<125 and y<0 and y>-485):continue
  spots.append((x,y,U(1.3,2.65)))
 for i in range(1770):
  a=U(0,tau);r=U(405,515) if wine else U(623,798)
  spots.append((r*cos(a),r*sin(a),U(1.41,3.63)))
 trees=[sapling(i) for i in range(5)]
 group('景观 · 香樟 林荫行道与山林')
 for x,y,s in spots:
  if not wine and abs(x)<23 and -224<y<-172:
   # Preserve the planting sequence, relocate a stray sapling off the bay.
   x,y=49,-192.6
  o=bpy.data.objects.new('乔木',R.choice(trees));link(o);o.location=(x,y,__import__('wine').height(x,y) if wine else 0);o.rotation_euler.z=U(0,tau);o.scale=(s,s,s*U(.93,1.29))
 if not wine:
  for side in (-1,1):
   for j in range(7):
    y=-283+j*5.48;x=side*(38-(y+285)*.57)
    o=bpy.data.objects.new('广场行道树',trees[j%4]);link(o);o.location=(x,y,11.64);o.scale=(.86,.86,1.08)
   for j in range(11):
    x=side*(65+j*5.4);k=.68+.065*sin(j*2.62)
    o=bpy.data.objects.new('校界行道树',trees[(j+1)%4]);link(o);o.location=(x,-336.78,0);o.rotation_euler.z=j*2.37;o.scale=(k,k,k*1.27)
  from layout import SOUTH_RISE
  from verified_wings import wings
  for s in (-1,1):
   center,t,_,_,_=wings(-s)
   for j,(x,y) in enumerate([(142,-233),(145,-274),(177,-282),(186,-282),(211,-282),(204,-266),(194,-281),(154,-240),(174,-279),(227,-285)]):
    k=.68+.137*sin(j*2.41)
    o=bpy.data.objects.new('南台地 · 庭院乔木',trees[(j+1)%4]);link(o)
    o.location=(s*x,y,SOUTH_RISE-.07);o.rotation_euler.z=j*2.417;o.scale=(k,k,k*1.149)
   for j in range(6):
    dr=(1 if j<3 else -1)
    xy0=center+Vector((t.y,-t.x))*s*(-16.25 if dr<0 else -15.63)+t*((9+5.1*(j%3))*dr)
    o=bpy.data.objects.new('南台地 · 云廊小乔木',trees[(j+3)%4]);link(o)
    o.location=(*xy0,SOUTH_RISE-.09);o.rotation_euler.z=j*1.81;o.scale=(.385,.385,.526)
 print('Trees',len(spots))
def environs(wine):
 group('浅丘 · 城市边缘与远山')
 box(0,0,-.55,5500,5500,1.1,'grass')
 mat('林海','445a39',.93,texture='grass')
 vs=[];fs=[]
 for j in range(79):
  for i in range(300):
   a=i*tau/300;r=(375 if wine else 620)+j*29;x=r*cos(a);y=r*sin(a)
   f=noise.fractal(Vector((x*.0027,y*.0027,4.35)),.88,2.03,6)
   vs.append((x,y,(52+f*57)*min(1,j/17)+max(j-22,0)*1.5-7))
   k=j*300+i;v=j*300+(i+1)%300
   if j:fs.append((k-300,k,v,v-300))
 mesh(vs,fs,'林海')
 for i in range(94):
  a=U(0,tau);r=U(440,645) if wine else U(645,845);x=r*cos(a);y=r*sin(a)
  if abs(x)<230 or abs(y)<180 or y>0:continue
  with local(x,y,0,R.choice([0,0,.24,-.6])):
   h=R.randint(4,17)
   box(0,0,1.6*h,36,15,3.2*h,'concrete')
   for j in range(h):
    box(0,0,3.2*j+1.51,36.02,15.03,1.59,'glass')
   for k in range(-4,5):box(k*4,0,h*1.6,.69,15.24,3.2*h,'white')
   box(0,0,3.2*h+.64,9,6,2.3,'granite')

