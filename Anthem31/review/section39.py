"""Read-only geometry audit. blender -b review/Huguo.blend -t 4 -P review/section39.py"""
import bpy,json,math
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from collections import defaultdict
from math import hypot,sqrt
import numpy as np
sc=bpy.context.scene;sc.cycles.device='CPU'
dg=bpy.context.evaluated_depsgraph_get()
dest=Path(__file__).with_suffix('.json')
R={'source':bpy.data.filepath,'unit':'m','scale':sc.unit_settings.scale_length,'buildings':{},'bridges':{},'roads':{}}
data={}; bounds={}
def geo(o):
 if o.name not in data:
  me=o.data;vert=np.empty((len(me.vertices),3),'f');me.vertices.foreach_get('co',vert.ravel())
  m=np.asarray(o.matrix_world);v=vert@m[:3,:3].T+m[:3,3]
  tri=np.empty((len(me.loop_triangles),3),np.int32);me.loop_triangles.foreach_get('vertices',tri.ravel())
  mat=np.empty(len(tri),np.int32);me.loop_triangles.foreach_get('material_index',mat)
  data[o.name]=(v,tri,mat)
 return data[o.name]
def tree(name,materials=(),under=None,above=None):
 vs=[];ts=[]
 for obj in sc.objects:
  if obj.type!='MESH' or not obj.name.startswith(name) or obj.hide_render:continue
  v,t,m=geo(obj)
  if materials:
   ids=[i for i,mat in enumerate(obj.data.materials) if mat and mat.name in materials]
   t=t[np.isin(m,ids)]
  if under is not None:t=t[np.max(v[t,2],axis=1)<=under]
  if above is not None:t=t[np.min(v[t,2],axis=1)>=above]
  if len(t)==0:continue
  ts.extend((t+len(vs)).tolist());vs.extend(v.tolist())
 if not ts:return None
 return BVHTree.FromPolygons(vs,ts,all_triangles=True)
def cast(b,p,z=40,up=False):
 if b is None:return -1.
 hit=b.ray_cast((p[0],p[1],z),(0,0,1 if up else -1))[0]
 return hit.z if hit else -1.
def top(bvs,p,z=40):return max(cast(b,p,z) for b in bvs)
def pt(p):return [round(float(i),3) for i in p]
def interp(a,b,t):return [x+(y-x)*t for x,y in zip(a,b)]
def edgepoints(a,b,dist=.25):
 n=max(1,math.ceil(hypot(b[0]-a[0],b[1]-a[1])/dist))
 for k in range(n+1):yield interp(a,b,k/n)
def extremes(record):
 if not record:return None
 return {'samples':len(record),'max':round(float(max(record)[0]),4),'where':pt(max(record)[1]),'min':round(float(min(record)[0]),4),'from':pt(record[0][1]),'to':pt(record[-1][1])}
def coord(x,y):
 k=sqrt(600000/907777)
 return ((x-687)*k,(595-y)*k)
base=tree('护国大道 · 南门台地',('tile','grass','concrete'))
gate=tree('01 南门',('tile','asphalt'))
network=tree('路网 · 护国大道',('tile','asphalt','concrete'))
for s in (-1,1):
 left=s<0;side='西' if left else '东'
 bench='南区'+side+'台地'
 bridge='南门'+side+'引桥'
 link=('图书馆' if left else '勤学楼')+' · 三层窗廊'
 names=['图书馆 B','图书馆 A','综合办公楼 · 端墙'] if left else ['11 勤学楼 A','11 勤学楼 B','乐学楼 · 端墙']
 shape=tree(bench,('grass',))
 deck=tree(bridge,('concrete',),under=13)
 lane=tree(link,('concrete',))
 road=tree(bench,('asphalt',));curb=tree(bench,('tile',))
 wings=tree(tuple(names),under=17)
 center=coord(529 if left else 842,930)
 tang=Vector((.476,.879) if left else (-.539,.842)).normalized()
 forward=Vector((s*tang.y,-s*tang.x));lateral=Vector((-forward.y,forward.x))
 def pos(d,w=0):return tuple(Vector(center)+d*forward+w*lateral)
 h=cast(lane,center)
 print(side,'axis',center,'level',h,flush=True)
 for n in names:
  o=next(o for o in sc.objects if o.type=='MESH' and o.name.startswith(n))
  v,t,m=geo(o)
  def mattris(name):
   return v[t[m==o.data.materials.find(name)]]
  gran=mattris('granite'); membrane=mattris('roofmem')
  floor=gran[(gran[:,:,2].min(1)>h-.06)&(gran[:,:,2].max(1)<h+.35)]
  floor=floor[np.ptp(floor[:,:,2],axis=1)<.005]
  floor=floor[floor[:,0,2]>h+.10]
  roofhigh=float(np.max(membrane[:,:,2])); first=float(np.median(floor[:,0,2]))
  apron=mattris('tile');apron=apron[(apron[:,:,2].min(1)>h-.17)&(apron[:,:,2].max(1)<h+.02)]
  wall=mattris('翼楼 · 暖白铝板')
  def sample(tris,bottom):
   issues=[];gross=[];count=0;length=0.
   for a,b,c in tris:
    for p,q in [(a,b),(b,c),(c,a)]:
     for x,y,z in edgepoints(p,q,.28):
      ground=cast(shape,(x,y))
      gap=bottom-ground
      if gap>.03:issues.append((gap,(x,y,ground)))
      if gap>.20:gross.append((gap,(x,y,ground)))
      count+=1
   return dict(tested=count,over_3cm=extremes(issues),over_20cm=extremes(gross))
  R['buildings'][o.name]=dict(first_floor=round(first,3),roof=round(roofhigh,3),wall_top=round(float(wall[:,:,2].max()),3),foundation=sample(floor,first-.283),apron=sample(apron,h-.092))
  print(o.name,R['buildings'][o.name],flush=True)

 # Sample the actual generated cross-sections, not the v39 straight extension.
 col=next(c for c in bpy.data.collections if c.name.startswith(bridge))
 axis=json.loads(col['40_approach'])
 walk=json.loads(col['40_walk'])
 gate_y=float(col['40_gate_y'])
 full_sections=[[*pos(u),forward.y,-forward.x,h,5.75] for u in (30,15,0)]+axis
 walktree=tree(bridge,('tile',))
 vertlist=[geo(x)[0] for x in col.objects if x.type=='MESH']
 foot=np.vstack(vertlist)
 inside=float(foot[:,1].min())-gate_y
 assert inside>0,('outside gate',side,inside)
 stats=[];gaps=[];intrusions=[];crossing=[];obstacles=defaultdict(list)
 maxgrade=0.;deck_missing=[];walking=[]
 for k in (-.86,-.50,0,.50,.86):
  last=None;run=0.;ordinal=0
  for i,(a,b) in enumerate(zip(full_sections,full_sections[1:])):
   def point(c):return (c[0]+k*c[2]*c[5],c[1]+k*c[3]*c[5],c[4])
   p0,p1=point(a),point(b);length=hypot(p0[0]-p1[0],p0[1]-p1[1])
   maxgrade=max(maxgrade,abs(p1[2]-p0[2])/max(.001,length))
   count=max(1,math.ceil(length/.10))
   for j in range(count):
    x,y,nom=interp(p0,p1,(j+.5)/count);p=(x,y);d=run+(j+.5)*length/count
    ground=top((shape,gate,base),p)
    roadz=top((deck,lane),p)
    z=max(roadz,ground)
    if roadz<nom-.025:deck_missing.append((nom-roadz,(x,y,d,k)))
    if z<nom-.045:gaps.append((nom-z,(x,y,d,k)))
    if ground>nom+.035:intrusions.append((ground-nom,(x,y,d,k)))
    if last is not None and abs(z-last)>.05:crossing.append((abs(z-last),(x,y,d,k)))
    last=z
    if k==0 and j==0:
     stats.append(dict(chainage=round(d,3),xy=pt(p),grade=round(ground,3),deck=round(roadz,3),surface=round(z,3),width=round(a[5]*2,3)))
    if ordinal%16==0:
     hit=sc.ray_cast(dg,(*p,nom+.12),(0,0,1),distance=3.6)
     if hit[0]:obstacles[hit[4].name].append((hit[1].z-nom,(x,y,d,k)))
    ordinal+=1
   run+=length
 for a,b in zip(walk,walk[1:]):
  for p in edgepoints(a,b,.26):
   wh=cast(walktree,p)
   if wh<0:continue
   ok,x,n,fi,obj,ma=sc.ray_cast(dg,(*p,wh+.05),(0,0,1),distance=2.25)
   if ok:obstacles[obj.name].append((x.z-wh,tuple([*p,-1,0])))
   grounded=top((gate,base,deck,lane),p)
   if wh>grounded+.065:walking.append((wh-grounded,tuple(p)))
 # A conservative envelope around the gate pillars and guard posts.
 wall_min=float(foot[(np.abs(foot[:,0]-.813)<48.1),1].min())-gate_y-3.5
 R['bridges'][side]=dict(axis_samples=stats,center=pt(center),direction=pt(forward),z=round(h,3),gate_y=round(gate_y,3),
    end=pt(axis[-1][:2]),building_farther_north=bool(center[1]>axis[-1][1]),minimum_y=round(float(foot[:,1].min()),3),
    inside_gate_m=round(inside,3),pier_clearance_lower_bound=round(wall_min,3),max_grade_pct=round(maxgrade*100,3),
    missing_deck=extremes(deck_missing),walk_step=extremes(walking),gaps=extremes(gaps),grade_overlap=extremes(intrusions),
    steps=extremes(crossing),obstacles={n:extremes(v) for n,v in obstacles.items()})
 print('Bridge',side,{k:v for k,v in R['bridges'][side].items() if k!='axis_samples'},flush=True)

 # Identify the lane strips and turn pads from actual asphalt polygons.
 # Use their width and topology, without relying on the order of mesh objects.
 sections=defaultdict(list);lamps=[];pads=[]
 for ob in sc.objects:
  if not ob.name.startswith(bench) or ob.type!='MESH':continue
  v,t,m=geo(ob)
  for poly in ob.data.polygons:
   mat=ob.data.materials[poly.material_index].name
   if mat not in ('asphalt','steel'):continue
   verts=v[list(poly.vertices)]
   if mat=='steel':
    if np.ptp(verts[:,2])>3.9 and len(verts)==4:
     center3=verts.mean(0)
     if all(np.linalg.norm(center3-q)>.25 for q in lamps):lamps.append(center3)
    continue
   if len(verts)>8 and np.ptp(verts[:,2])<.001 and 0<verts[0,2]<.2:
    pads.append(verts.mean(0));continue
   if len(verts)!=4:continue
   x=verts
   width_choices=[(8.8,'court'),(7.75,'apron'),(7.12,'turn'),(8.96,'ramp')]
   err,n,kind,width=min((abs(np.linalg.norm(x[n,:2]-x[n+1,:2])-w)+abs(np.linalg.norm(x[(n+2)%4,:2]-x[(n+3)%4,:2])-w),n,kind,w) for n in (0,1) for w,kind in width_choices)
   if err>.02:continue
   if kind=='ramp' and np.max(np.abs(verts[:,2]-.066))<.001:kind='spur'
   a,b,d,c=np.roll(x,-n,axis=0)
   sections[kind].append((a,b,c,d))
 def roadcheck(kind,quads):
  over=[];inter=[];interrupt=[];hits=[];others=defaultdict(list);steep=[];samples=[];masked=[];sup=[];grade=[];points=0
  pathlength=0.
  for i,(a,b,c,d) in enumerate(quads):
   root=(a+b)*.5;end=(c+d)*.5
   length=np.linalg.norm((end-root)[:2]);pathlength+=length
   if length>1.e-5:grade.append((float(abs(end[2]-root[2])/length),root))
   if i%6==0 or i==len(quads)-1:samples.append(dict(xyz=pt(root),ground=round(cast(shape,root),3)))
   for lateral_t in (.05,.24,.50,.76,.95):
    start=interp(a,b,lateral_t);finish=interp(c,d,lateral_t)
    last=None
    steps=max(1,math.ceil(hypot(finish[0]-start[0],finish[1]-start[1])/.29))
    for j in range(steps):
     # Half-step prevents rays directly on the shared boundary between quads.
     x,y,ref=interp(start,finish,(j+.5)/steps);xy=(x,y)
     z=cast(road,xy);ground=cast(shape,xy);points+=1
     if z<0:
      if lateral_t==.50:interrupt.append((1.,xy))
      continue
     if ground>ref+.006:
      over.append((ground-ref,(x,y,ref)))
      if lateral_t==.5:masked.append((ground-ref,(x,y,ref)))
     if z>ref+.08:inter.append((z-ref,(x,y,ref)))
     if last is not None and abs(z-last)>.105:steep.append((abs(z-last),(x,y,z)))
     last=z
     wz=cast(wings,xy,14)
     if wz>z+.1:hits.append((wz-z,(x,y,z)))
     if j%8==0 and .2<lateral_t<.8 and (length>2 or i%2==0):
      ok,point,normal,index,obj,ma=sc.ray_cast(dg,(*xy,z+.145),(0,0,1),distance=3.75)
      if ok:others[obj.name].append((point.z-z,(x,y,z)))
   if kind=='ramp':
    # Two vertical cheek walls are expected below the elevated portion.
    for p,q in [(a,c),(b,d)]:
     m=(p+q)*.5;z=m[2]
     if z<.3 or cast(shape,m)>z-.3:continue
     toward=(root+end)*.5-m;toward[2]=0
     if np.linalg.norm(toward)<.01:continue
     toward=toward/np.linalg.norm(toward)
     if cheeks is None or cheeks.ray_cast(tuple(m+toward*.4-np.array([0,0,.22])),tuple(-toward),.8)[0] is None:sup.append((float(z),tuple(m)))
  return dict(anchor_samples=samples,sample_count=points,axis_length=round(float(pathlength),3),buried=extremes(over),axis_buried=extremes(masked),overlaid=extremes(inter),axis_gaps=extremes(interrupt),steps=extremes(steep),building_intersection=extremes(hits),headroom={n:extremes(v) for n,v in others.items()},missing_wall=extremes(sup),max_slope_pct=round(max(grade,key=lambda p:p[0])[0]*100,2) if grade else None)
 cheeks=tree(bench,('concrete',))
 for kind,quads in sections.items():
  r=R['roads'][side+kind]=roadcheck(kind,quads)
  min_y=min(float(p[1]) for quad in quads for p in quad)
  r.update(minimum_y=round(min_y,3),inside_gate_m=round(min_y-gate_y,3))
  assert min_y>gate_y,('road outside gate',side,kind,min_y)
  print(side,kind,{k:v for k,v in r.items() if v and k!='anchor_samples'},flush=True)
 R['bridges'][side]['lamps']=[]
 for x,y,z in lamps:
  asphalt=cast(road,(x,y));way=cast(lane,(x,y))
  R['bridges'][side]['lamps'].append({'xy':pt((x,y)),'in_lane':max(asphalt,way)>10})
 R['bridges'][side]['turn_pads']=[]
 for p in pads:
  tests=[]
  for k in range(32):
   for rr in (1,3,5,7,9):
    xy=(p[0]+math.cos(k*math.tau/32)*rr,p[1]+math.sin(k*math.tau/32)*rr)
    tests.append((cast(road,xy)-p[2],xy))
  R['bridges'][side]['turn_pads'].append(dict(center=pt(p),cross_level=extremes(tests)))
 print('Additional',side,'lamps',R['bridges'][side]['lamps'],'pads',R['bridges'][side]['turn_pads'],flush=True)
R['notes']='World metres. Foundation uses construction skirt underside, with nominal 26 mm ground gap. Bridge sampled at 0.10 m pitch. Road tests use the actual quads for court, apron, return loop, ramp and spur with 5 rays every 0.29 m and sparse headroom tests. Check max_slope_pct on the smoothed centerline. Turn pads radius 9.1 m sampled at 5 radii. Negative -1 indicates no surface.'
dest.write_text(json.dumps(R,ensure_ascii=False,indent=1),encoding='utf8')


