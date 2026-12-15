"""Blender 5.3: blender -b Huguo.blend -t 5 --python-exit-code 1 -P review/glyph_check.py -- [output.json]
CPU only. No model edits or saves. Run on a static entrance with the cut's animated cameras.
"""
import bpy, sys, math, time, json
from mathutils import Vector
from collections import Counter
from pathlib import Path
start=time.monotonic()
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
out=Path(args[0]) if args else Path(__file__).with_suffix('.json')
ctx=bpy.context
sc=ctx.scene
W,H=3840,2160
ranges=((509,594),(3112,3151))
cams={}
for a,b in ranges:
    for f in range(a,b+1):
        sc.frame_set(f)
        deps=ctx.evaluated_depsgraph_get()
        c=sc.camera.evaluated_get(deps)
        cams[f]=(c.matrix_world.translation.copy(),c.calc_matrix_camera(deps,x=W,y=H) @ c.matrix_world.normalized().inverted(),c.name)
print('CAMERAS',Counter(v[2] for v in cams.values()),flush=True)
# Get extruded front caps at local +Z. Sample a regular 48 mm square grid inside
# each triangle plus one centroid per triangle, and all contour corners. Use
# exact corners for clipping, 0.2 mm maximum inward bias for edge ray robustness.
def sample(o):
    ob=o.evaluated_get(deps)
    me=ob.to_mesh()
    me.calc_loop_triangles()
    z=max(v.co.z for v in me.vertices)
    mat=ob.matrix_world.copy()
    step=.048
    points={}
    edge={}
    for tri in me.loop_triangles:
        if tri.normal.z<.999 or tri.area<1e-11:continue
        vs=[me.vertices[i].co.copy() for i in tri.vertices]
        if min(v.z for v in vs)<z-.00005:continue
        a,b,c=vs; cen=(a+b+c)/3
        points[('tri',tri.index)]=(cen,cen)
        for p in vs:
            key=tuple(p)
            if key not in edge or edge[key][0]<tri.area:edge[key]=(tri.area,p,cen)
        d=b-a;e=c-a;det=d.x*e.y-d.y*e.x
        ix,iy=[range(math.ceil(min(v[i] for v in vs)/step),math.floor(max(v[i] for v in vs)/step)+1) for i in (0,1)]
        for i in ix:
            for j in iy:
                x=i*step-a.x;y=j*step-a.y
                u=(x*e.y-y*e.x)/det;v=(y*d.x-x*d.y)/det
                if min(u,v,1-u-v)<1e-4:continue
                p=Vector((i*step,j*step,z));points[('grid',i,j)]=(p,p)
    assert edge,o.name
    for _,p,cen in edge.values():
        q=p.lerp(cen,min(.1,.0002/(p-cen).length))
        points[('edge',tuple(p))]=(p,q)
    ob.to_mesh_clear()
    ymin=min(p.y for _,p,_ in edge.values())
    lows=[mat@p for _,p,_ in edge.values() if p.y<ymin+.009]
    return [(mat@p,mat@q,k[0]) for k,(p,q) in points.items()],lows
glyphs={}
for ch in '博雅礼堂':
    matches=[o for o in sc.objects if o.type=='FONT' and o.data.body==ch and (o.matrix_world.translation-Vector((38.6,-53.3,15.8))).length<10]
    assert len(matches)==1,(ch,matches)
    o=matches[0];pts,lows=sample(o)
    glyphs[ch]=(o,pts,lows)
    print(ch,o.name,Counter(k for _,_,k in pts),'bottom Z',round(lows[0].z,4),flush=True)
# Conservative broad-phase: retain every mesh/curve whose world bounds touch the
# box swept by all sight lines. Reuse linked objects unchanged in a temporary
# unsaved scene. The entrance, terrain, bridge and other occluders remain intact.
allp=[v[0] for v in cams.values()]+[p for _,pts,_ in glyphs.values() for p,q,k in pts]
lo=[min(p[i] for p in allp)-.25 for i in range(3)]
hi=[max(p[i] for p in allp)+.25 for i in range(3)]
tmp=bpy.data.scenes.new('Glyph visibility')
for o in sc.objects:
    if o.hide_render or o.type not in {'MESH','FONT','CURVE','SURFACE','META'}:continue
    eo=o.evaluated_get(deps);bb=[eo.matrix_world@Vector(v) for v in eo.bound_box]
    if any(max(v[i] for v in bb)<lo[i] or min(v[i] for v in bb)>hi[i] for i in range(3)):continue
    tmp.collection.objects.link(o)
ctx.window.scene=tmp
dg=ctx.evaluated_depsgraph_get()
print('Broad phase',len(tmp.objects),time.monotonic()-start,flush=True)
def project(M,p):
    a=M@p.to_4d()
    if a.w<=0 or abs(a.z)>a.w:return (-1,-1)
    return ((1+a.x/a.w)*.5*W,(1+a.y/a.w)*.5*H)
def trace(org,q):
    d=q-org
    return tmp.ray_cast(dg,org,d.normalized(),distance=d.length+.5)
def material(ob,idx):
    if not ob or idx<0:return 'none'
    eo=ob.evaluated_get(dg)
    if ob.type!='MESH' or idx>=len(eo.data.polygons):return ob.name
    i=eo.data.polygons[idx].material_index
    return eo.material_slots[i].name if i<len(eo.material_slots) else ob.name
rows=[]
for f,(org,M,cname) in cams.items():
    for ch,(o,pts,lows) in glyphs.items():
        counts=Counter();blocks=Counter();margin=1e9;examples=[];below=Counter()
        for p,q,k in pts:
            x,y=project(M,p);s=min(x,W-x,y,H-y);margin=min(margin,s)
            if s<0:counts['clip']+=1
            ok,hit,n,idx,ob,m=trace(org,q)
            if ok and ob==o:counts['clear']+=1
            elif ok and (hit-org).length<(q-org).length-.00012:
                counts['blocked']+=1;blocks[ob.name+' / '+material(ob,idx)]+=1
                if len(examples)<3:examples.append([k,round(x,2),round(y,2),round(hit.z,4),round(q.z,4)])
            else:counts['miss']+=1
        for p in lows:
            for mm in [10,30,60,100,160]:
                q=p-Vector((0,0,mm*.001))
                ok,hit,n,idx,ob,m=trace(org,q)
                if ok:below[str(mm)+'mm/'+material(ob,idx)]+=1
        rows.append(dict(frame=f,char=ch,n=len(pts),clear=counts['clear'],blocked=counts['blocked'],clip=counts['clip'],miss=counts['miss'],edge_px=round(margin,2),occluder=dict(blocks),under=dict(below),examples=examples))
    if f in (509,552,594,3112,3132,3151):
        print(f,[(r['char'],r['blocked'],r['clip'],r['miss'],r['under']) for r in rows[-4:]],round(time.monotonic()-start,2),flush=True)
ctx.window.scene=sc
bpy.data.scenes.remove(tmp)
summary=[]
for a,b in ranges:
    for ch in glyphs:
        rs=[r for r in rows if a<=r['frame']<=b and r['char']==ch]
        d={k:sum(r[k] for r in rs) for k in ('n','blocked','clip','miss')}
        d.update(range=[a,b],char=ch,frames_with_block=sum(r['blocked']>0 for r in rs),min_px=min(r['edge_px'] for r in rs),worst=max(rs,key=lambda r:r['blocked'])['frame'])
        summary.append(d)
        print('SUMMARY',d)
out.write_text(json.dumps(dict(model=bpy.data.filepath,seconds=round(time.monotonic()-start,2),summary=summary,frames=rows),ensure_ascii=False,indent=1),encoding='utf-8')
print('Saved',out)

