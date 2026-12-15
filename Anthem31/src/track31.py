import bpy,sys,math
from mathutils import Vector
from conform import *
def shoot(wine):
 sc=bpy.context.scene
 sc['校区']='酒谷湖' if wine else '护国'
 sc.frame_start=1;sc.frame_end=(total-hg if wine else hg);sc.render.fps=24;sc.render.fps_base=1
 sc['音乐']='《化作光芒》 · 四川化工职业技术学院 / 2023 校歌 MV'
 sc['成片起始帧']=min(r['start']+1 for r in cameras if r['campus']==('J' if wine else 'H'))
 sc['剪辑定位']='校庆原版 05:06 / 各校区分别连续编号。第72章为酒谷湖插镜，影片对应位置见相机自定义属性。'
 coll=bpy.data.collections.new('校歌版 · 24 fps');sc.collection.children.link(coll)
 for r in cameras[physicalsplit:] if wine else cameras[:physicalsplit]:
  title='%02d '%r['num']+r['title'];a=r['local'];n=r['n']
  cam=bpy.data.cameras.new(title);cam.lens=r['lens'];cam.clip_end=4200;cam.clip_start=.08
  o=bpy.data.objects.new(title,cam);coll.objects.link(o)
  if a==1:sc.camera=o
  sc.timeline_markers.new(title,frame=a).camera=o
  o['校歌秒']=r['hit'];o['时长帧']=n;o['全片帧号']=r['start']+1
  begin=a-r['padding'];b=begin+r['full']-1
  for f in [*range(begin,b,4),b]:
   t=(f-begin)/(b-begin);k=t-.05*math.sin(t*math.tau)
   o.location=Vector(r['p']).lerp(Vector(r['q']),k)+Vector((0,0,.097*math.sin(t*math.pi)))
   dr=Vector(r['u']).lerp(Vector(r['v']),k)-o.location;o.rotation_euler=dr.to_track_quat('-Z','Y').to_euler('XYZ',o.rotation_euler)
   o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
   cam.dof.use_dof=True;cam.dof.aperture_fstop=5.6;cam.dof.focus_distance=dr.length;cam.dof.keyframe_insert('focus_distance',frame=f)
 sc.frame_set(1)

