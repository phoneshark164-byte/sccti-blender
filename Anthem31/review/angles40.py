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
pairs=[('square',(-43,-170,165),(31,-39,0),40),('entry',(0,-451,194),(0,-259,5),31),('track',(194,155,1.76),(182,176,1.31),29),('roof',(14,-439,408),(0,-264,4),58),('arc',(-17,-82,6),(32,-41,6.8),25),('bank',(-8,-214,4.8),(0,-161,1.2),27),('apron',(197,-99,99),(82,-45,1),31),('gate2',(29,-321,24),(70,-299,10.65),33),('blue',(312,375,205),(228,248,1.1),31),('cross',(0,-165,4.6),(0,-68,1.1),59)]
for name,p,q,lens in pairs:
    if 'only' in sys.argv and name not in sys.argv:continue
    cam.lens=lens
    o.location=p;o.rotation_euler=(Vector(q)-o.location).to_track_quat('-Z','Y').to_euler()
    s.render.filepath=str(root/'review/roads'/(name+v+'.jpg'));bpy.ops.render.render(write_still=True)
