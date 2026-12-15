"""Read-only geometric audit for the Huguo loop, underpass and bridge stairs.
blender -b Huguo.blend -t 5 --python-exit-code 1 -P review/ring_check40.py -- 40
Requires the matching src/plaza40.py. Results: review/ring40.json.
"""
import sys, math, json, time, re
from pathlib import Path
from collections import Counter
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

started = time.monotonic()
base = Path(__file__).resolve().parent
arg = sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else '40'
if not re.fullmatch(r'[0-9]+[a-zA-Z0-9_-]*', arg):
    raise ValueError('Expected audit number, e.g. -- 40')
output = base / ('ring' + arg + '.json')
sys.dont_write_bytecode = True
sys.path.insert(0, str(base.parent / 'src'))
from plaza40 import loop, stairs
# Read only the route coordinates and interpolation function. Importing the
# full procedural site generator would unnecessarily create Blender materials.
import ast
from layout import xy
def get_south():
    src = base.parent / 'src' / 'siteplan.py'
    tree = ast.parse(src.read_text(encoding='utf-8-sig'))
    commands = [n for n in tree.body if (isinstance(n,ast.FunctionDef) and n.name=='parse')
                or (isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='routes')]
    ctx = {'Vector':Vector, 'xy':xy}
    exec(compile(ast.Module(body=commands,type_ignores=[]),str(src),'exec'),ctx)
    width, route = ctx['routes'][0]
    pts = ctx['parse'](route)
    # Match the same discrete centre points and strip normals used by siteplan.
    out = []
    for i,p in enumerate(pts):
        if p[1] < -135:
            d = (pts[i+1] - pts[i-1]).normalized()
            n = Vector((-d[1], d[0]))
            if n[1] < 0: n = -n
            out.append((p,n))
    out.sort(key=lambda v:v[0][0])
    assert out[0][0].x < -60 and out[-1][0].x > 60
    return width,out

def f(v): return round(float(v),4)
def xyz(v): return [f(i) for i in v]
def mix(a,b,t): return a+(b-a)*t
def coords(x,y,z): return (float(x),float(y),float(z))
# (parameter, list of nine positions with nominal Z, stair tread ID).
tracks = {}
N = 9
frac = [i/(N-1) for i in range(N)]
# Resample smoothly parameterized lines at <= 10 cm intervals. Use the longest
# of the inner, centre and outer chords, accounting for varying bend radii.
def sample_curve(name,a,b,num,fun):
    rows = []
    for i in range(num):
        t = mix(a,b,i/num); u = mix(a,b,(i+1)/num)
        p = fun(t); q = fun(u)
        dist = max(math.dist(x,y) for x,y in zip(p,q))
        if dist>4 and name=='loop':
            raise ValueError('Discontinuous loop near parameter %s, jump %.3fm'%(t,dist))
        n = max(1,math.ceil(dist/.1))
        for j in range(n):
            h = mix(t,u,j/n)
            rows.append((h,p if j==0 else fun(h),None))
    rows.append((b,fun(b),None))
    tracks[name] = rows

radii = [78.4+.9*j for j in range(9)]
sample_curve('loop',0.,math.tau,720,
             lambda t:[coords(*loop(t,r),.055) for r in radii])
sample_curve('underpass',-72.9,-171.6,40,
             lambda y:[coords(-3.4+6.8*k,y,.058) for k in frac])
width,points = get_south()
half = width/2-.65
def lateral(x):
    for (p,n),(q,m) in zip(points,points[1:]):
        if p.x<=x<=q.x:
            s = (x-p.x)/(q.x-p.x)
            return [coords(*(p.lerp(q,s) + n.lerp(m,s)*(half*(2*k-1))), .038) for k in frac]
    raise ValueError(x)
sample_curve('south_lake_road',-60.,60.,120,lateral)
for side,key in ((-1,'west_steps'),(1,'east_steps')):
    lines = []
    sections = list(stairs(side))
    for seg,(a,b) in enumerate(zip(sections,sections[1:])):
        y,l,r,z,_ = a[:5]; Y,L,R,Z,n = b[:5]
        n = int(n)
        assert Y>y and r>l and R>L,(side,a,b)
        for i in range(n or 1):
            # tongxin.run draws the first riser at the start. Bias each cut
            # well inside a flat tread to avoid the granite nosing and riser.
            h = mix(z,Z,(i+1)/n) if n else Z
            div = 3 if n else max(2,math.ceil(math.hypot(Y-y,max(abs(L-l),abs(R-r)))/.1))
            for j in range(div):
                t=(i+(j+.5)/div)/(n or 1)
                yy = mix(y,Y,t)
                inner,outer = mix(l,L,t),mix(r,R,t)
                margin = min(1.,.18*(outer-inner))
                row=[coords(side*mix(inner+margin,outer-margin,k),yy,h) for k in frac]
                lines.append((yy,row,(seg,i)))
    tracks[key] = lines

scene=bpy.context.scene
dg=bpy.context.evaluated_depsgraph_get()
print('Section counts:',{k:len(v) for k,v in tracks.items()},flush=True)
# Spatial broad phase with a 1 m corridor mask. Keep the original triangles
# intersecting the mask, with conservative padding and per-face object IDs.
cloud = np.array([pt for rows in tracks.values() for _,row,_ in rows for pt in (row[0],row[-1])])
origin = np.floor(cloud[:,:2].min(0))-3
limit = np.ceil(cloud[:,:2].max(0))+3
dims = (limit-origin).astype(int)
mask = np.zeros(tuple(dims),dtype=np.int32)
for a,b in (cloud[:,:2]-origin).reshape(-1,2,2):
    i,j = np.floor(np.minimum(a,b)).astype(int)-1
    k,l = np.ceil(np.maximum(a,b)).astype(int)+2
    mask[i:k,j:l] = 1
A = np.pad(mask,((1,0),(1,0))).cumsum(0).cumsum(1)
def corridor(mn,mx):
    i,j = np.floor(mn[...,:2]-origin).astype(int).clip(0,dims).T
    k,l = (np.floor(mx[...,:2]-origin).astype(int)+1).clip(0,dims).T
    return ((A[k,l]-A[i,l]-A[k,j]+A[i,j])>0) & (mn[...,2] < 10.2) & (mx[...,2] > -.35)
def plain(s): return re.sub(r'\.\d{3,}$','',s)
V=[]; T=[]; tags=[]; tracts=[]; nv=0
for ob in scene.objects:
    if ob.hide_render or ob.type not in {'MESH','FONT','CURVE','SURFACE'}: continue
    eo = ob.evaluated_get(dg)
    M = np.array(eo.matrix_world)
    bounds = np.array([tuple(v) for v in eo.bound_box])@M[:3,:3].T+M[:3,3]
    if not corridor(bounds.min(0),bounds.max(0)):continue
    converted = eo.type!='MESH'
    me = eo.to_mesh() if converted else eo.data
    try:
        if not len(me.vertices) or not len(me.polygons): continue
        verts=np.empty((len(me.vertices),3),dtype='f')
        me.vertices.foreach_get('co',verts.ravel())
        v=verts@M[:3,:3].T+M[:3,3]
        triangles=np.empty((len(me.loop_triangles),3),dtype=np.int32)
        indices=np.empty(len(triangles),dtype=np.int32)
        me.loop_triangles.foreach_get('vertices',triangles.ravel())
        me.loop_triangles.foreach_get('material_index',indices)
        keep=[]
        for start in range(0,len(triangles),65536):
            w=v[triangles[start:start+65536]]
            keep.append(corridor(w.min(1),w.max(1)))
        if not keep: continue
        keep=np.concatenate(keep)
        if not keep.any():continue
        triangles=triangles[keep]
        indices=indices[keep]
        unique,itr=np.unique(triangles.ravel(),return_inverse=True)
        V.append(v[unique]); T.append(itr.reshape(-1,3).astype(np.int32)+nv)
        nv+=len(unique)
        lut=np.zeros(int(indices.max())+1,dtype=np.int32)
        for idx in np.unique(indices):
            mat=eo.material_slots[int(idx)].name if int(idx)<len(eo.material_slots) else ''
            lut[idx]=len(tags); tags.append((ob.name,plain(mat)))
        tracts.append(lut[indices])
    finally:
        if converted:eo.to_mesh_clear()
if not T: raise RuntimeError('No corridor faces. Check campus model and units.')
v=np.concatenate(V); tri=np.concatenate(T); labels=np.concatenate(tracts)
del V,T,tracts
def make_tree(selection):
    t=tri[selection]
    if not len(t):return None
    ids,look=np.unique(t.ravel(),return_inverse=True)
    return BVHTree.FromPolygons(v[ids].tolist(),look.reshape(-1,3).tolist(),all_triangles=True)
full=BVHTree.FromPolygons(v.tolist(),tri.tolist(),all_triangles=True)
table=np.asarray([m for _,m in tags])
road=make_tree(np.isin(table[labels],['asphalt','沥青','沥青路面']))
steps=make_tree(np.isin(table[labels],['踏步']))
if not road or not steps:
    raise RuntimeError('Expected road/tread materials. Found '+str(set(table.tolist())))
print('Corridor triangles:',len(tri),'build time:',f(time.monotonic()-started),flush=True)
UP=(0.,0.,1.); DOWN=(0.,0.,-1.)
paint={'white','yellow','朱红线','浅蓝线','浅绿线','白线','黄线','道路标线'}
def name_of(idx): return tags[int(labels[idx])] if idx is not None else ('','')
def ground_z(tree,x,y,upper,depth):
    hit=tree.ray_cast((x,y,upper),DOWN,depth)[0]
    return hit.z if hit is not None else None

def inspect(key,rows):
    pedestrian=key.endswith('_steps')
    clear_to=2.15 if pedestrian else 3.6
    lane_bvh=steps if pedestrian else road
    faults={}; flags=set(); category=Counter(); lane_counts=Counter()
    surface=[]; maxstep=(0,None); road_length=0.
    n_vertical=0; n_cross=0; n_long=0
    samples=[]
    prev=None
    def mark(kind,idx,lane,pt,delta):
        name,mat=name_of(idx)
        k=(kind,name,mat)
        if k not in faults:
            faults[k]={'kind':kind,'object':name,'material':mat,'hits':0,'lanes':set(),
                       'sections':set(),'examples':[],'last':None,'peak':None}
        d=faults[k]; d['hits']+=1; d['lanes'].add(lane);d['sections'].add(i)
        flags.add(i);category[kind]+=1
        if isinstance(lane,int):lane_counts[lane]+=1
        e={'at':f(param),'xyz':xyz(pt),'lane':lane,'delta_m':f(delta)}
        if len(d['examples'])<4 and (not d['examples'] or
                math.dist(d['examples'][-1]['xyz'],e['xyz'])>=.7):d['examples'].append(e)
        d['last']=e
        if not d['peak'] or abs(delta)>abs(d['peak']['delta_m']):d['peak']=e
    for i,(param,row,patch) in enumerate(rows):
        actual=[]
        for j,(x,y,ref) in enumerate(row):
            z=ground_z(lane_bvh,x,y,ref+.064 if pedestrian else .46,
                       .145 if pedestrian else .55)
            if z is None:
                # Retry sub-mm positions only, to forgive shared-edge precision.
                for dx,dy in [(.0006,.0003),(-.0006,-.0003)]:
                    z=ground_z(lane_bvh,x+dx,y+dy,ref+.064 if pedestrian else .46,
                               .145 if pedestrian else .55)
                    if z is not None:break
            if z is None:
                pos,_,idx,_=full.ray_cast((x,y,ref+.065 if pedestrian else .46),DOWN,1.2)
                if (pedestrian and pos is not None and abs(pos.z-ref)<=.021
                        and name_of(idx)[1] in {'tile','granite','踏步','concrete'}):
                    z=pos.z
                else:
                    mark('missing_surface',idx,j,(x,y,ref),pos.z-ref if pos is not None else -1.)
                    z=ref
            else:
                if ((pedestrian and abs(z-ref)>.033) or
                    (key=='loop' and abs(z-ref)>.04) or
                    (not pedestrian and not .0<z<.33)):
                    mark('wrong_grade',None,j,(x,y,z),z-ref)
            surface.append(z); actual.append((x,y,z))
            # Probe above the intended floor even when another solid covers it.
            # Painted lines have independent geometry 2–20 mm above asphalt.
            start=.017 if pedestrian else .0035
            for trial in range(6):
                n_vertical+=1
                hit,normal,idx,dist=full.ray_cast((x,y,z+start),UP,clear_to-start)
                if hit is None:break
                h=hit.z-z
                material=name_of(idx)[1]
                if (material in paint and h<.032) or (material=='asphalt' and h<.013):
                    start=h+.00055
                    continue
                typ='surface_cover' if h<=.045 else 'vertical_obstacle'
                mark(typ,idx,j,hit,h)
                break
            if prev is not None:
                a,b,zz=prev[j]
                # Each new step legitimately drops by one riser. Only the
                # difference from its designed height change is unexpected.
                delta=(z-zz)-(ref-rows[i-1][1][j][2])
                if abs(delta)>maxstep[0]:maxstep=(abs(delta),xyz((x,y,z)))
                if abs(delta)>.045:mark('level_jump',None,j,(x,y,z),delta)
                if patch==prev_patch:
                    d=Vector((x-a,y-b,z-zz))
                    if d.length>1.e-6:
                        for h in (.059,.37,1.14):
                            n_long+=1
                            hit,_,idx,_=full.ray_cast((a,b,zz+h),d.normalized(),d.length)
                            if hit is not None:mark('along_lane',idx,j,hit,h)
        if prev is not None:road_length+=math.dist(actual[4][:2],prev[4][:2])
        # Across each full section, test four heights in both directions.
        # When a junction changes grade locally, use each lane's own surface.
        offsets=(.052,.38,1.17,1.95)
        deviation=max(abs(p[2]-mix(actual[0][2],actual[-1][2],j/(N-1))) for j,p in enumerate(actual))
        spans=[(0,N-1)] if deviation<.02 else [(j,j+1) for j in range(N-1)]
        for j,k in spans:
            for p,q in [(j,k),(k,j)]:
                a,b,c=actual[p];x,y,z=actual[q]
                d=Vector((x-a,y-b,z-c))
                if d.length<1.e-5:continue
                for h in offsets:
                    n_cross+=1
                    hit,_,idx,dist=full.ray_cast((a,b,c+h),d.normalized(),d.length)
                    if hit is not None:
                        lane=round(mix(p,q,dist/d.length),2)
                        mark('across_lane',idx,lane,hit,h)
        if i==0 or i==len(rows)-1 or i%max(len(rows)//16,1)==0:
            samples.append({'at':f(param),'axis':xyz(actual[4]),'width':f(math.dist(actual[0][:2],actual[-1][:2]))})
        prev=actual;prev_patch=patch
    groups=[]
    for issue in faults.values():
        issue['lanes']=sorted(issue['lanes'])[:25]
        spans=[]
        for idx in sorted(issue.pop('sections')):
            if spans and spans[-1][1]+1==idx:spans[-1][1]=idx
            else:spans.append([idx,idx])
        issue['ranges']=[[f(rows[p][0]),f(rows[q][0])] for p,q in spans[:45]]
        issue['range_count']=len(spans)
        groups.append(issue)
    groups.sort(key=lambda op:-op['hits'])
    return dict(status='check' if groups else 'clear',sections=len(rows),stations=len(surface),
                lines=N,axis_m=f(road_length),probe_heights_m=offsets,headroom_check_m=clear_to,
                vertical_rays=n_vertical,transverse_rays=n_cross,longitudinal_rays=n_long,
                z_range=[f(min(surface)),f(max(surface))],largest_unexpected_step_m=f(maxstep[0]),
                largest_step_xyz=maxstep[1],flagged_sections=len(flags),hits_by_kind=dict(category),
                center_samples=samples,issues=groups)

report={'source':bpy.data.filepath,'version':arg,'unit':'m','scale':scene.unit_settings.scale_length,
        'method':'Evaluated triangle BVH. Surface, vertical clearance and transverse/longitudinal sweeps. Separate paint and stair nosings. Hits may repeat on one physical obstacle.',
        'parameters':{'loop':'counterclockwise radians, r=78.4..85.6','underpass':'world y, x=-3.4..3.4',
                      'south_lake_road':'centreline world x, side offsets +/- %.2f m'%half,
                      'east_steps':'world y, positive x','west_steps':'world y, negative x'},
        'limits':'In-scene sample audit only. Lanes 0 to 8, centre 4. The outer 1 m along the stairs is reserved for posts and rails. Level deviations >45 mm are logged. Delta -1 for a missing surface indicates no backup hit.',
        'triangles':len(tri),'paths':{}}
for key,rows in tracks.items():
    entry=inspect(key,rows);report['paths'][key]=entry
    print(key,entry['status'],'samples',entry['stations'],'flagged',entry['flagged_sections'],
          entry['hits_by_kind'],'grade',entry['z_range'],flush=True)
    for d in entry['issues'][:10]:
        print(' ',d['kind'],d['object'],d['material'],d['hits'],d['examples'][0],flush=True)
report['elapsed_s']=f(time.monotonic()-started)
report['clear']=all(d['status']=='clear' for d in report['paths'].values())
output.write_text(json.dumps(report,ensure_ascii=False,indent=1),encoding='utf-8')
print('Saved',str(output),'in',report['elapsed_s'],'seconds',flush=True)

