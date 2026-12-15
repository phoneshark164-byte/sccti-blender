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
pairs=[('runners',(11.6,214.8,3.67),(25.65,221.95,1.75),26),('strip',(4,210,4.6),(44,239,3.7),26),('gym',(0,202,20),(69,268,8.5),24),('tennis',(0,221,166),(73,247,1.4),32),('roof41',(17,275,32),(85,239,3),24),('gymdoor',(12,254,5.4),(83,287,9),32)]
for name,p,q,lens in pairs:
    if 'only' in sys.argv and name not in sys.argv:continue
    cam.lens=lens
    o.location=p;o.rotation_euler=(Vector(q)-o.location).to_track_quat('-Z','Y').to_euler()
    s.render.filepath=str(root/'review/roads'/(name+v+'.jpg'));bpy.ops.render.render(write_still=True)
