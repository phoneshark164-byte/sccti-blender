import bpy,random,numpy as np
from math import *
from mathutils import Vector,Matrix
from contextlib import contextmanager
from layout import xy,anchor
M={}
def mat(name,hexcolor,rough=.7,metal=0,emit=0,texture='plain'):
 if name in M:return name
 b=bpy.data.materials.new(name);M[name]=b;b.use_nodes=True
 b['type']=texture
 c=[(v/255.)**2.2 for v in bytes.fromhex(hexcolor.strip('#'))]+[1]
 b.diffuse_color=c;b.roughness=rough;b.metallic=metal
 nt=b.node_tree;n=nt.nodes;l=nt.links.new
 p=n.get('Principled BSDF');s=p.inputs
 s['Base Color'].default_value=c;s['Roughness'].default_value=rough;s['Metallic'].default_value=metal
 if emit:s['Emission Color'].default_value=c;s['Emission Strength'].default_value=emit
 b['emit']=float(emit)
 if texture in ('water','glass'):
  s['Coat Weight'].default_value=.65;s['Coat Roughness'].default_value=.07
  s['Transmission Weight'].default_value=.24 if texture=='water' else .15
  s['IOR'].default_value=1.333 if texture=='water' else 1.51
 if texture not in ('plain','glass'):
  uv=n.new('ShaderNodeTexCoord');uv.location=(-950,20)
  f=n.new('ShaderNodeTexNoise');f.location=(-730,120);l(uv.outputs['Object'],f.inputs[0]);f.inputs['Scale'].default_value={'water':3.5,'grass':.52,'rust':2,'asphalt':2.4,'wood':7,'steel':6,'stone':4}.get(texture,1.32)
  f.inputs['Detail'].default_value=7;f.inputs['Roughness'].default_value=.68
  r=n.new('ShaderNodeValToRGB');r.location=(-485,360);l(f.outputs[0],r.inputs[0]);l(r.outputs[0],s['Base Color'])
  e=r.color_ramp.elements;e[0].position=.26;e[1].position=.74
  e[0].color=[v*(.29 if texture in ('grass','rust','asphalt') else .63) for v in c[:3]]+[1]
  e[1].color=[min(1,v*1.38) for v in c[:3]]+[1]
  if texture=='rust':e[0].color=(.18,.048,.01,1)
  h=n.new('ShaderNodeBump');h.location=(-410,-250);h.inputs['Strength'].default_value=.45;h.inputs['Distance'].default_value=.04 if texture in ('grass','water') else .008;l(f.outputs[0],h.inputs['Height']);l(h.outputs[0],s['Normal'])
 return name
for k,v in dict(white='edece4',ivory='dfd6be',concrete='b0ada4',granite='797573',dark='343b3e',steel='899598',aluminium='cccecb',black='171b20',wood='925633',brick='ae6650',red='c1281a',gold='d7a253',glass='364952',blueglass='305062',warmglass='eeb37a',light='fff5d5',amber='ffa756',water='32726b',grass='5a7737',asphalt='555453',tile='c6bda9',yellow='edac21',blue='1b6194',green='327058').items():
 gl='glass' in k;t=k in ('steel','gold','aluminium')
 mat(k,v,.13 if gl or k=='water' else .27 if t else .72,.58 if gl else .74 if t else .15 if k=='water' else 0,3 if k in ('light','amber') else .7 if k=='warmglass' else 0,'glass' if gl else 'steel' if t else 'stone' if k in ('tile','granite') else 'concrete' if k in ('white','ivory') else k if k in ('grass','concrete','wood','brick','water','asphalt') else 'plain')
T=Matrix.Identity(4)
V=[];F=[];ids=[];ms={}
col=None;mode=None
def link(o):col.objects.link(o)
def flush():
 if not F:return
 d=bpy.data.meshes.new(col.name);d.from_pydata(V,[],F)
 for m in ms:d.materials.append(M[m])
 d.polygons.foreach_set('material_index',np.asarray(ids,dtype=np.int32))
 d.update()
 o=bpy.data.objects.new(col.name,d);link(o)
 if mode:
  o.name=mode[0];o['movement']=mode[1]
  q=o.driver_add('location',2 if mode[1]=='car' else 1).driver
  q.expression=('0.008*sin(frame*0.12+' if mode[1]=='car' else '0.023*sin(frame*0.17+')+str(len(col.objects))+')'
 V.clear();F.clear();ids.clear();ms.clear()
def group(name):
 global col
 flush();col=bpy.data.collections.new(name);bpy.context.scene.collection.children.link(col)
@contextmanager
def motion(name,mode='car'):
 globals()['mode']=None;flush();globals()['mode']=(name,mode)
 try:yield
 finally:flush();globals()['mode']=None
@contextmanager
def local(x,y,z=0,a=0):
 global T
 old=T;T=T@Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')
 try:yield
 finally:T=old
def mesh(verts,faces,m):
 i=len(V);j=ms.setdefault(m,len(ms));V.extend(tuple(T@Vector(p)) for p in verts)
 for face in faces:
  F.append(tuple(i+k for k in face));ids.append(j)
def prism(p,q,u,v,m):
 mesh([w+i*u+j*v for w in (p,q) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
def box(x,y,z,w,d,h,m,a=0):
 prism(Vector((x,y,z-abs(h)*.5)),Vector((x,y,z+abs(h)*.5)),Vector((cos(a),sin(a),0))*abs(w)*.5,Vector((-sin(a),cos(a),0))*abs(d)*.5,m)
def basis(p,q):
 t=(q-p).normalized();u=t.cross(Vector((0,0,1) if abs(t.z)<.99 else (0,1,0))).normalized()
 return u,t.cross(u)
def beam(p,q,w,h,m):
 p,q=Vector(p),Vector(q);u,v=basis(p,q);prism(p,q,u*w*.5,v*h*.5,m)
def rod(p,q,r,m,n=10):
 p,q=Vector(p),Vector(q);u,v=basis(p,q)
 ring=[r*(cos(i*tau/n)*u+sin(i*tau/n)*v) for i in range(n)]
 mesh([c+w for c in (p,q) for w in ring],[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)
def ball(x,y,z,rx,ry,rz,m,n=12):
 h=max(2,n//2)
 vs=[(x+rx*sin(j*pi/h)*cos(i*tau/n),y+ry*sin(j*pi/h)*sin(i*tau/n),z-rz*cos(j*pi/h)) for j in range(1,h) for i in range(n)]+[(x,y,z-rz),(x,y,z+rz)]
 fs=[];k=len(vs)-2
 for i in range(n):
  l=(i+1)%n;fs.extend([(k,l,i),(k+1,k-n+i,k-n+l)])
  for j in range(h-2):
   t=j*n;fs.append((t+i,t+l,t+l+n,t+i+n))
 mesh(vs,fs,m)
font=bpy.data.fonts.load('C:/Windows/Fonts/msyhbd.ttc')
def sign(text,x,y,z,size,m='gold',a=0):
 d=bpy.data.curves.new(text,'FONT');d.body=text;d.size=size;d.align_x='CENTER';d.align_y='CENTER';d.font=font;d.extrude=.024*size;d.resolution_u=3
 d.materials.append(M[m]);o=bpy.data.objects.new(text,d);link(o)
 o.matrix_world=T@Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(pi/2,4,'X')

