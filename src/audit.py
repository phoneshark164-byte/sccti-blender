import bpy,sys,json
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene;root=Path(__file__).resolve().parents[1];fp=Path(bpy.data.filepath).stem
images=[(i.name,bool(i.packed_file)) for i in bpy.data.images if i.source=='FILE' and i.filepath]
fonts=[(f.name,bool(f.packed_file)) for f in bpy.data.fonts if f.filepath and f.filepath!='<builtin>']
objnames=[o.name for o in s.objects];collections=[c.name for c in s.collection.children]
assert len(bpy.data.scenes)==1
assert not any(any(k in c for k in ('退台商铺','商贩推车')) for c in collections)
assert not any('挑幡' in o or '摊头灯' in o for o in objnames)
assert (s.render.resolution_x,s.render.resolution_y,s.render.fps)==(3840,2160,24)
assert all(b for a,b in images+fonts),(images,fonts)
assert ('同心桥' not in str(collections)) if fp=='Jiuguhu' else ('醇学楼' not in str(collections))
res={'工程':fp,'场景':s.name,'总帧数':s.frame_end,'集合':collections,'材质':len([i for i in bpy.data.materials if i.users]),'物件':len(s.objects),'独立网格面':sum(len(m.polygons) for m in bpy.data.meshes if m.users),'已打包图像':images,'已打包字库':fonts,'镜头':{},'动画物件':len([o for o in s.objects if o.animation_data])}
for f in range(1,s.frame_end+1,3):
 s.frame_set(f);g=bpy.context.evaluated_depsgraph_get();o=s.camera
 rec=res['镜头'].setdefault(o.name,{'进入帧':f,'焦距mm':o.data.lens,'近处遮挡m':9999})
 for a,b in [(0,0),(.74,.74),(.74,-.74),(-.74,-.74),(-.74,.74)]:
  dr=o.matrix_world.to_quaternion()@Vector((a*18/o.data.lens,b*10.125/o.data.lens,-1)).normalized()
  hit,p,n,idx,ob,mat=s.ray_cast(g,o.location,dr,distance=2000)
  if hit and (p-o.location).length<rec['近处遮挡m']:rec.update({'近处遮挡m':round((p-o.location).length,3),'抽检帧':f,'物件':ob.name})
(root/'review'/(fp+'.json')).write_text(json.dumps(res,ensure_ascii=False,indent=2),'utf8')
print('CHECKED',fp,len(images),fonts,res['镜头'])

