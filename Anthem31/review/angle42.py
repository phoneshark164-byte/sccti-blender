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
pairs=[('front',(0,-409,69),(0,-240,3),37),('reverse',(0,-39,134),(0,-251,8),37),('east',(124,-168,57),(58,-273,6),38),('west',(-90,-188,25),(-56,-282,7),35),('plan',(0,-254,272),(0,-253,0),34),('drive',(46,-265,2.2),(61,-297,3.65),22),('gate',(0,-348,53),(0,-252,5),31),('pocket',(0,-154,6.5),(0,-199,3.43),42),('inside',(0,-72,111),(0,-246,4),33),('edge',(101,-282,69),(69,-319,0),33),('under',(-78,-314,2.4),(-61,-296,3.97),22),('fromlake',(-17,-93,97),(0,-264,7),35)]
for name,p,q,lens in pairs:
    if 'only' in sys.argv and name not in sys.argv:continue
    cam.lens=lens
    o.location=p;o.rotation_euler=(Vector(q)-o.location).to_track_quat('-Z','Y').to_euler()
    s.render.filepath=str(root/'review/south42'/(name+v+'.jpg'));bpy.ops.render.render(write_still=True)
