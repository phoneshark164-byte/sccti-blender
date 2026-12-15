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
s.cycles.use_adaptive_sampling=False;s.cycles.samples=12;s.cycles.max_bounces=3;s.cycles.diffuse_bounces=1
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=98
s.render.resolution_percentage=100;s.render.resolution_x=1600;s.render.resolution_y=900
k=32/63-.05*math.sin((32/63)*math.tau)
pos=Vector((-75,-131,4.18)).lerp(Vector((-58,-128,6.47)),k)+Vector((0,0,.097*math.sin(32*math.pi/63)))
aim=Vector((0,-167,5.68)).lerp(Vector((0,-153,5.42)),k)
v='38' if 'pre39' in bpy.data.filepath else '39'
for name,p,q,lens in [('bridge',pos,aim,38),('wings',[0,-488,66],[0,-202,6.2],31),('south',[16,-415,152],[4,-202,8],25)]:
    cam.lens=lens
    o.location=p;o.rotation_euler=(Vector(q)-o.location).to_track_quat('-Z','Y').to_euler()
    s.render.filepath=str(root/'review'/('datum-'+name+v+'.jpg'));bpy.ops.render.render(write_still=True)

