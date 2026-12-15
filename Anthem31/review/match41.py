"""Two matched cameras in each revision; no 2D replacement, scaling or cropping."""
import bpy,sys,math,json
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
s.frame_set(3888)
s.timeline_markers.clear()
cam=bpy.data.cameras.new('同机位复核')
o=bpy.data.objects.new('同机位复核',cam);s.collection.objects.link(o);s.camera=o;cam.clip_end=4500.
pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.refresh_devices()
for d in pref.devices:d.use=d.type=='OPTIX'
s.cycles.device='GPU';s.cycles.denoiser='OPTIX';s.render.compositor_device='GPU'
s.cycles.use_adaptive_sampling=False;s.cycles.samples=7;s.cycles.max_bounces=3;s.cycles.diffuse_bounces=1
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=98
s.render.resolution_percentage=100;s.render.resolution_x=1440;s.render.resolution_y=810
v=sys.argv[sys.argv.index('--')+1]

d=json.loads((root/'review/bridge41/view.json').read_text())
cam.sensor_fit='HORIZONTAL'
for tag,p,q,lens,sx,sy in [('aerial',d['eye'],d['aim'],d['lens'],d['shiftX'],d['shiftY']),('south',(0,-370,280),(0,-43,0),47.,0.,0.),('islands',(0,-103,144),(0,-93,0),32.,0.,0.)]:
    s.render.resolution_x=1713;s.render.resolution_y=962
    cam.shift_x=sx;cam.shift_y=sy;cam.lens=lens
    o.location=p;o.rotation_euler=(Vector(q)-o.location).to_track_quat('-Z','Y').to_euler()
    s.render.filepath=str(root/'review/bridge41'/(tag+v+'.jpg'));bpy.ops.render.render(write_still=True)
