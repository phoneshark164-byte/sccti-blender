import bpy,sys,os,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from conform import *
sc=bpy.context.scene
pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.refresh_devices()
for d in pref.devices:d.use=d.type=='OPTIX'
sc.cycles.device='GPU';sc.cycles.denoiser='OPTIX';sc.render.compositor_device='GPU'
args=sys.argv[sys.argv.index('--')+1:]
folder=root/args[0];folder.mkdir(exist_ok=True)
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=98
sc.render.resolution_percentage=int(args[1]);sc.cycles.use_adaptive_sampling=False;sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=1
sc.cycles.use_animated_seed=False;sc.cycles.caustics_reflective=False;sc.cycles.caustics_refractive=False
wine=sc['校区']=='酒谷湖'
for r in cameras[physicalsplit:] if wine else cameras[:physicalsplit]:
 if 'pickups' in args and r['source']:continue
 if 'only' in args and r['id'] not in args:continue
 sc.cycles.samples=int(args[2]) if sc.render.resolution_percentage<100 else (16 if r['id'] in ('hall0','hall2','hg8','hg14','rb06','rb07') else (12 if r['inside'] else int(args[2])))
 if 'scene_exposure' not in locals():scene_exposure=sc.view_settings.exposure
 sc.view_settings.exposure=scene_exposure+(.54 if r['id']=='v28' else 0)
 steps=[0,r['n']//2,r['n']-1] if 'test' in args else range(r['n'])
 for step in steps:
  if (root/'pause.request').exists():sys.exit(0)
  n=r['start']+step+1
  path=folder/('%04d.jpg'%n)
  if path.is_file() and path.stat().st_size>12000 and 'redo' not in args:continue
  sc.frame_set(r['local']+step)
  assert sc.camera.name.startswith('%02d '%r['num']),(n,r,sc.camera.name)
  sc.render.filepath=str(folder/('tmp%04d.jpg'%n))
  t=time.time();bpy.ops.render.render(write_still=True)
  os.replace(sc.render.filepath,path)
  print(time.ctime(),n,sc.camera.name,round(time.time()-t,3),flush=True)
