"""Spherical diagnostic photographs taken directly in the 2 Blender scenes."""
import bpy,sys,math,json
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
dest=root/'review'/'sphere'
dest.mkdir(exist_ok=True)
sc=bpy.context.scene
ident='H' if sc['校区']=='护国' else 'J'
spec=[
('H01','湖面望勤学楼',(-66.323,-129.469,5.446),(0,-159.8,6.4),56,'从桥上方数勤学楼的窗带，再看桥下的草坡。'),
('H02','南门与两翼',(0,-380,93),(0,-198,11),90,'向下看左右引桥，向远处看同心广场。'),
('H03','勤学楼',(84,-299.3,14.2),(126,-272,20),83,'黑栏杆通向三层窗廊下方。两翼相差一层。'),
('H04','乐学楼',(158,-268,19),(194,-239,22),86,'转身可见勤学楼后侧。楼翼长度与窗列按照片和总图估计。'),
('H05','图书馆',(-79,-299,14.1),(-128,-272,20),82,'较高的馆区在右侧。转身可见通往南门的引桥。'),
('H06','综合办公楼',(-147,-257,21),(-196,-239,21.5),84,'观察端墙竖字、格栅和转角。'),
('H07','同心桥上',(0,-169,15.4),(0,-81,8),94,'朝北看环廊和礼堂，回望南门广场。'),
('H08','博雅礼堂',(-10,-75,6.45),(40,-40,7.48),75,'顺着黑色环路看向屏幕侧边。转身可检查分叉梯道。'),
('H09','博学楼北侧',(5,205,5),(9,144,10),84,'屋顶校名、砖红色端墙和挑空的梯廊。'),
('H10','宿舍外观',(-466,60,31),(-393,101,11),79,'从外部观察坡顶和山墙，未进入寝室。'),
('H11','酒店与溢香园',(-322,-151.8,6),(-370.7,-136.8,12),85,'酒店在西侧，旋转查看食堂与周边道路。'),
('H12','二期围网与运动场',(195,154,4.48),(187,189,1.4),100,'从二期入口看蓝跑道，向左转可见沿弯道连续布置的围网。'),
('H13','护国鸟瞰',(0,-70,290),(0,4,0),108,'可转向查看两翼、外环路和周围建筑。远景及地形按资料推定。'),
('H14','体育馆前运动剪影',(12.8,204,7.1),(45,249,5.5),82,'网球场西边有一排彩色小人。远景分辨率有限，轮廓和数量按近似处理。'),
('H15','引桥下的东侧弯道',(45.5,-264,2.3),(60,-296,3.8),86,'沿低路望向勤学楼引桥下方，回转可看见环路方向。'),
('H16','从校内回望南门',(0,-158,102),(0,-261,2),90,'看两侧车道分别下穿引桥。草坪和升旗台在上方。'),
('J01','酒谷湖鸟瞰',(0,-64,177),(0,0,5),103,'独立酒谷湖工程。转向西侧可见运动场。'),
('J02','醇和楼',(45,-54,9.8),(45,0,19.8),81,'沿南门轴线望向醇和楼。'),
('J03','醇酿楼',(28,-113,24),(110,-65,16),77,'朝川酒学院的教学实训区看。')]
small='draft' in sys.argv
width=1024 if small else 4608
cam=bpy.data.cameras.new('全景取样');cam.type='PANO';cam.panorama_type='EQUIRECTANGULAR';cam.clip_end=4250
o=bpy.data.objects.new(cam.name,cam)
sc.collection.objects.link(o);sc.timeline_markers.clear();sc.camera=o;sc.frame_set(3888 if ident=='H' else 1)
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=97
sc.render.resolution_percentage=100;sc.render.resolution_x=width;sc.render.resolution_y=width//2
sc.cycles.device='CPU';sc.cycles.denoising_use_gpu=False;sc.cycles.denoiser='OPENIMAGEDENOISE'
sc.cycles.samples=2 if small else 8;sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=1;sc.cycles.use_adaptive_sampling=False
sc.render.compositor_device='CPU';sc.render.use_persistent_data=True
(dest/'poses.json').write_text(json.dumps(spec,ensure_ascii=False,indent=1),'utf8')
for key,name,eye,target,fov,desc in spec:
 if key[0]!=ident or ('only' in sys.argv and key not in sys.argv):continue
 path=dest/(key+('_sm' if small else '')+'.jpg')
 if path.is_file() and 'redo' not in sys.argv:continue
 if (root/'pause.request').exists():break
 o.location=eye
 o.rotation_euler=Vector((target[0]-eye[0],target[1]-eye[1],0)).to_track_quat('-Z','Y').to_euler()
 sc.render.filepath=str(path)
 print('SPHERE',key,name,flush=True)
 bpy.ops.render.render(write_still=True)

