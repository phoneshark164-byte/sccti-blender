import bpy,sys,time
from pathlib import Path
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root/'src'))
bpy.ops.wm.read_factory_settings(use_empty=False)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
bpy.context.preferences.filepaths.save_version=0
from kit import *
import siteplan,garden,lens
wine='wine' in sys.argv
if wine:
 import wine as other
 other.build()
 import inside_jg
 inside_jg.build();flush()
else:
 import architecture,industry,streets,track_fence,gym41
 for func in (architecture.build,industry.build,streets.build,siteplan.roads,siteplan.plaza,siteplan.sports,track_fence.build,gym41.build):
  print(time.ctime(),func,flush=True);func();flush()
flush()
if not wine:
 import inside_hg,inside_hall
 inside_hall.build()
 for i,v in enumerate(inside_hall.shots()):print('CAM',('hall'+str(i),*v),flush=True)
 for i,v in enumerate(inside_hg.build()):print('CAM',('hg'+str(i),*v[1:]),v[0],flush=True)
flush()
garden.flora(wine);garden.environs(wine);flush()
import refine
refine.enrich(wine);flush();refine.glass()
sc=bpy.context.scene;sc.name='酒谷湖 · 独立校区' if wine else '护国 · 同心湖畔'
import track31
track31.shoot(wine);lens.sky(root);lens.surface(root)
if not wine:
 import tongxin_water
 tongxin_water.build(1.13)
sc.render.filepath='//out/'+('JGH_' if wine else 'HG_')
sc.unit_settings.system='METRIC';sc['范围说明']='地标与功能分区推定，局部室内样板。非测绘资料。'
sc.frame_set(1);bpy.context.view_layer.update()
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active;sp.clip_end=4500;sp.region_3d.view_distance=420 if wine else 595;sp.region_3d.view_location=(0,0,5)
  sp.shading.color_type='MATERIAL';sp.overlay.show_overlays=False;sp.region_3d.view_perspective='CAMERA'
print(time.ctime(),len(sc.objects),sum(len(d.polygons) for d in bpy.data.meshes),flush=True)
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=str(root/('review' if 'rev35' in sys.argv else '.')/('Jiuguhu.blend' if wine else 'Huguo.blend')),compress=True)

