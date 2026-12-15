"""Extra points of view for the reconstruction log. Does not modify either saved project."""
import bpy,sys
from pathlib import Path
from mathutils import Vector
sc=bpy.context.scene;root=Path(__file__).resolve().parents[1]
pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.refresh_devices()
for d in pref.devices:d.use=d.type=='OPTIX'
sc.cycles.device='GPU';sc.cycles.samples=int(sys.argv[-1]);sc.cycles.denoiser='OPTIX';sc.render.compositor_device='GPU'
if 'CPU' in sys.argv:sc.cycles.device='CPU';sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.denoising_use_gpu=False;sc.render.compositor_device='CPU'
sc.render.resolution_percentage=int(sys.argv[-2]);sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=97
cam=bpy.data.cameras.new('复核机位');o=bpy.data.objects.new('复核机位',cam);sc.collection.objects.link(o);sc.timeline_markers.clear();sc.camera=o;cam.clip_end=4100
# Positions relative to the campus guide. Heights in metres.
sys.path.insert(0,str(root/'src'))
from layout import anchor,xy
def at(key,dx,dy,z):
 x,y=anchor(key) if isinstance(key,str) else xy(*key)
 return (x+dx,y+dy,z)

shots=[
 # The lower and western tips of the U-shaped residential wings are the gables.
 ('two',at((296,601),-32,-19,11.5),at((296,601),-.3,0,12.45),23),
 ('three',at((158,480),-34,-24,16),at((158,480),-.3,0,12.4),24),
 ('south',(0,-201.6,15.8),(0,-98,5.2),25),
 ('lawn',(-1.5,-87.1,2.24),(0,-64.7,2.01),37),
 ('east',at('blue',-72,-123,139),at('blue',0,0,0),23),
 ('eye',(-10.1,-291,15.37),(0,-268,16.76),31),
 ('overhead',(0,-217,236),(0,-141,2.2),26),
 ('side',(-76,-135,18),(0,-150,5.1),22),
 ('below',(1.65,-176,2.24),(0,-113,3.32),25),
 ('aerial',(31,-625,397),(0,11,2),19),
 ('west',at('west',-33.4,.15,10.51),at('west',0,0,10.43),25),
 ('opposite',at('west',23,.8,12.04),at('west',0,0,10.51),23),
 ('street',at('west',-41.3,21.2,17.1),at('west',0,-.4,10.32),23),
 ('north',at('north',.8,42.5,4.95),at('north',0,0,1.74),20),
 ('library',at('library',55,-34,25.3),at('library',0,0,10.4),28),
 ('parcel',at((268,649),-24.36,-12.5,2.13),at((268,649),-6.31,-8.5,3.21),24),
 ('print',at('hotel',-18.84,3.85,3.463),at('hotel',-11.39,5.09,1.99),21),
 ('shops',at((209,679),-20.39,12.68,2.38),at((209,679),4,7.39,4.09),24),
 ('valve',at('chem',-2.1,-8.5,1.76),at('chem',.22,-6.25,2.24),22),
 ('dorm',at((140,601),-9.8,-49.1,24),at((140,601),38,-6.6,12),25),
 ('construction',at('materials',138,-40,92),at('materials',0,0,9),28),
 ('study',at('F',-28.85,86,3.15),at('F',-28.85,22,12.95),21),
 ('hotel',at('hotel',60.4,-15.2,5.62),at('hotel',11.4,-.2,12.2),25),
 ('qin',at('qin',-55,-28,20.4),at('qin',0,0,10.4),28),
 ('gym',at('gym',-81,-46.6,21.4),at('gym',-9,-6.2,11.2),26),
 ('office',at('office',17,-17.3,14.58),at('office',-3,-1,9.15),25),
 ('le',at('le',-25,-24,10.51),at('le',4,0,10.51),22),
 ('yixiang',at('yixiang',-29,-57,13.8),at('yixiang',-3,-18.9,6.52),27),
 ('qinxiang',at('qinxiang',-20.21,-62.90,15.62),at('qinxiang',-7.21,-26.78,6.96),24),
 ('works',at('chem',-118,99,88),at('chem',0,-1,5),26),
 ('machines',at('machines',-97,76,56),at('machines',0,1,6),27),
 ('stad',at('red',86.6,93,78),at('red',0,-4,4.4),23),
 ('courtyard',at((140,601),6,22.8,9.35),at((140,601),47,24,10.4),20),
 ('dwing',at((597,499),13,81.1,15.6),at((597,499),-13,49,12.2),26),
 ('resview',(-243,-48,185),(-335,83,4),22),
 ('bridge',(-39,-214,65),(0,-125,5.61),25)] if sc.get('校区','护国' if sc.frame_end==1296 else '酒谷湖')=='护国' else [
 ('jblock',(37,-116,31),(110,-65,16),25),
 ('jdoor',(55,-179,9.8),(44,-67,14),32),
 ('jbrew',(-171,-78,2.3),(-80,34,9.5),21),
 ('jview',(124,-376,168),(-5,-10,6),26),
 ('jpond',(-54,35,16),(-18,81,17),27),
 ('jstudy',(45,-139,10.5),(45,0,19.92),32)]
import json
for n,c in json.loads((root/'src/interior.json').read_text('utf8')).items():
 if (n.startswith(('hg','hall'))) == (sc.get('校区')=='护国'):shots.append((n,*c))
if 'selected' in sys.argv:
 shots=[shot for shot in shots if shot[0] in sys.argv[sys.argv.index('selected')+1:-3]]
for name,eye,look,lens in shots:
 o.location=eye;cam.lens=lens;o.rotation_euler=(Vector(look)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
 sc.render.filepath=str(root/sys.argv[-3]/(name+'.jpg'))
 if Path(sc.render.filepath).is_file() and 'resume' in sys.argv:continue
 bpy.ops.render.render(write_still=True)


