"""Create exterior views without saving changes to the blend. --validate-only writes nothing."""
import bpy,sys,json,math
from mathutils import Vector
from pathlib import Path
src=Path(__file__).resolve().parent
sys.path.insert(0,str(src))
sys.dont_write_bytecode=True
from guide import manifest,validate_raw,annotate
sc=bpy.context.scene
dest=src.parent/'facades'
out={'酒谷湖':'J','护国':'H'}[sc['校区']]
dry='--validate-only' in sys.argv
groups=list(sc.collection.children)
specs=manifest(out)
rows=[]
bpy.context.view_layer.update()
for spec in specs:
    picks=[c for c in groups if c.name.startswith(tuple(spec['keys']+spec['extra']))]
    missing=[key for key in spec['keys'] if not any(c.name.startswith(key) for c in picks)]
    if missing:raise ValueError((spec['name'],'缺少集合，请先重建对应校区',missing))
    for c in picks:
        stated=c.get('参考层高 m','')
        if stated:
            text=stated
            stated=[]
            for part in text.split('+'):
                if '×' not in part:
                    stated.append(float(part));continue
                a,b=map(str.strip,part.split('×'))
                count,value=(a,b) if a.isdigit() else (b,a)
                stated.extend([float(value)]*int(count))
            assert stated==spec['heights'][:len(stated)],(c.name,stated,spec['heights'])
    a=math.radians(spec['angle'])
    direction=Vector((math.sin(a),-math.cos(a),0))
    right=Vector((math.cos(a),math.sin(a),0))
    corners=[ob.matrix_world @ Vector(v) for c in picks for ob in c.all_objects if ob.type in ('MESH','FONT') and not ob.hide_render for v in ob.bound_box]
    assert corners,spec['name']
    l,r=[f(p.dot(right) for p in corners) for f in (min,max)]
    z0,z1=[f(p.z for p in corners) for f in (min,max)]
    center=(z0+z1)*.5
    scale=max((r-l)*1.12,(z1-z0)*2.86)
    eye=right*((l+r)*.5)+direction*(max(p.dot(direction) for p in corners)+48)+Vector((0,0,center))
    row={k:spec[k] for k in ('name','img','base','heights','angle','labels')}
    row.update(collections=[p.name for p in picks],z0=z0,z1=z1,scale=scale,center=center,eye=list(eye))
    rows.append(row)
validate_raw(out,rows)
for i,(row,spec) in enumerate(zip(rows,specs),1):annotate(out,i,row,spec)
print('PLATES VERIFIED',out,len(rows),sum(len(x['heights']) for x in rows),flush=True)

def render_all():
    dest.mkdir(exist_ok=True)
    pref=bpy.context.preferences.addons['cycles'].preferences
    gpu=False
    if 'CPU' not in sys.argv:
        try:
            pref.compute_device_type='OPTIX';pref.refresh_devices()
            for d in pref.devices:d.use=d.type=='OPTIX'
            gpu=any(d.use for d in pref.devices)
        except (TypeError,RuntimeError):
            pass
    sc.render.engine='CYCLES';sc.cycles.samples=5
    sc.cycles.device='GPU' if gpu else 'CPU'
    sc.cycles.denoiser='OPTIX' if gpu else 'OPENIMAGEDENOISE'
    sc.cycles.denoising_use_gpu=gpu
    sc.render.resolution_x=1280;sc.render.resolution_y=544;sc.render.resolution_percentage=100
    sc.render.pixel_aspect_x=sc.render.pixel_aspect_y=1
    sc.render.use_border=False;sc.render.use_compositing=False;sc.render.use_persistent_data=True
    sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=94
    cam=bpy.data.cameras.new('立面');o=bpy.data.objects.new('立面',cam)
    sc.collection.objects.link(o);sc.timeline_markers.clear();sc.camera=o
    cam.type='ORTHO';cam.clip_end=1600;cam.sensor_fit='HORIZONTAL'
    sun=next(ob for ob in sc.objects if ob.type=='LIGHT' and ob.data.type=='SUN')
    sun.data.energy=4.5;sc.view_settings.exposure=-.1
    for row in rows:
        for col in groups:col.hide_render=col.name not in row['collections'] and sun.name not in col.objects
        a=math.radians(row['angle'])
        direction=Vector((math.sin(a),-math.cos(a),0));right=Vector((math.cos(a),math.sin(a),0))
        sun.rotation_euler=(-direction*.82+right*.57+Vector((0,0,-.65))).to_track_quat('-Z','Y').to_euler()
        o.location=row['eye'];o.rotation_euler=(-direction).to_track_quat('-Z','Y').to_euler();cam.ortho_scale=row['scale']
        sc.render.filepath=str(dest/row['img'])
        bpy.context.view_layer.update()
        print('PLATE',row['img'],row['name'],flush=True)
        result=bpy.ops.render.render(write_still=True)
        if 'FINISHED' not in result:raise RuntimeError((row['img'],result))
    (dest/(out+'.json')).write_text(json.dumps(rows,ensure_ascii=False,indent=2),'utf8')
if not dry:render_all()

