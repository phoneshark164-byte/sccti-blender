import sys,bpy,time,os
from pathlib import Path
sc=bpy.context.scene;root=Path(__file__).resolve().parents[1]
pref=bpy.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX';pref.refresh_devices()
for d in pref.devices:d.use=d.type=='OPTIX'
sc.cycles.device='GPU'
args=sys.argv[sys.argv.index('--')+1:];folder=args[0];directory=root/folder;directory.mkdir(exist_ok=True)
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=98
sc.render.resolution_percentage=int(args[1]);sc.cycles.samples=int(args[2]);sc.cycles.denoiser='OPTIX'
sc.cycles.use_adaptive_sampling=False;sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=1
sc.cycles.use_animated_seed=False;sc.cycles.caustics_reflective=False;sc.cycles.caustics_refractive=False
sc.render.compositor_device='GPU'
sys.path.insert(0,str(root/'src'))
import cut
offset=cut.hg if sc['校区']=='酒谷湖' else 0
if 'interiors' in args:
 frames=[int((a+v*d)*24)+1-offset for a,_,d,src in cut.ranges if src is None and offset<=a*24<offset+sc.frame_end and list(cut.seq)[next(j for j,r in enumerate(cut.ranges) if r[0]==a)][2] in [p for p,u,lens in cut.cams.values()] for v in (.01,.5,.99)]
elif 'proof' in args:
 frames=[int((a+v*d)*24)+1-offset for a,_,d,src in cut.ranges if src is None and offset<=a*24<offset+sc.frame_end for v in (.01,.5,.99)]
elif 'pickup' in args:
 frames=[i for i in range(1,sc.frame_end+1) if cut.refs[i+offset-1] is None]
else:frames=[int(i) for i in args[3:]] if len(args)>3 else range(1,sc.frame_end+1)
for f in frames:
 if (root/'pause.request').exists():break
 n=f+offset
 path=directory/('%04d.jpg'%n)
 if path.is_file() and path.stat().st_size>12000:continue
 sc.frame_set(f)
 sc.cycles.samples=(max(12,int(args[2])) if sc.render.resolution_percentage==100 and sc.camera.name.split(' ')[0] in ['09','12','14','16','18','21','22','24','27','34','35','40','41','43'] else int(args[2]))
 sc.render.filepath=str(directory/('tmp%04d.jpg'%n))
 start=time.time();bpy.ops.render.render(write_still=True)
 os.replace(sc.render.filepath,path)
 print(time.ctime(),n,sc.camera.name,round(time.time()-start,3),flush=True)


