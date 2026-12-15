"""Lock the camera. Only time advances over the reflected bridge and the lake."""
import bpy,sys,numpy as np,json,time
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene;root=Path(__file__).resolve().parents[1]
s.frame_set(3888)
assert s.camera.name.startswith('64 ')
pivot=s.camera.matrix_world.copy()
s.timeline_markers.clear();cam=s.camera;cam.animation_data_clear()
cam.data.animation_data_clear();cam.matrix_world=pivot
o=next(o for o in s.objects if o.name.startswith('同心湖 · 行波'))
dest=root/'lake_frames';dest.mkdir(exist_ok=True)
s.render.resolution_percentage=100;s.render.resolution_x=1280;s.render.resolution_y=720
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=98
s.cycles.samples=10;s.cycles.use_adaptive_sampling=False;s.cycles.use_animated_seed=False
s.render.use_persistent_data=True;s.cycles.max_bounces=3;s.cycles.diffuse_bounces=1
prefs=bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX';prefs.refresh_devices()
for d in prefs.devices:d.use=d.type=='OPTIX'
s.cycles.device='GPU';s.cycles.denoiser='OPTIX';s.render.compositor_device='GPU'
data=np.empty(len(o.data.vertices)*3,dtype=np.float32)
measures={}
frames=range(3856,3920)
for n,f in enumerate(frames,1):
    s.frame_set(f)
    ob=o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    ob.data.vertices.foreach_get('co',data)
    z=data[2::3].copy()
    if n==1:z0=z
    assert (cam.matrix_world.translation-pivot.translation).length<1e-5
    measures[str(f)]={'camera':list(cam.location),'min':float(z.min()),'max':float(z.max()),'rmsChange_mm':float(1000*np.sqrt(np.mean((z-z0)**2)))}
    if 'metrics' not in sys.argv:
        s.render.filepath=str(dest/f'{n:03d}.jpg')
        bpy.ops.render.render(write_still=True)
assert min(t['min'] for t in measures.values())>0
assert all(t['rmsChange_mm']>1 for t in list(measures.values())[1:])
(root/'review/lake_motion.json').write_text(json.dumps(measures,indent=1),'utf8')
print('WAVE DELTA',measures['3888'],flush=True)
