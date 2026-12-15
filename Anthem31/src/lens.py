from kit import *
sc=bpy.context.scene
shots=[
 ('01  护国大道 · 南门',5,(6,-386,21),(1,-363,17.9),(0,-313,16.2),(0,-313,16.5),27),
 ('02  同心桥 · 横台与双翼',7,(.1,-203,16.4),(0,-150,26.8),(0,-95,7),(0,-75,2.5),24),
 ('03  博学楼北 · 四川化院',4,(4,205,4.25),(8,191,3.9),(8.54,144,10),(8.54,144,11.4),22),
 ('04  四川化院 · 博雅礼堂',4,(-9,-81,4.5),(-4,-76,3.1),(47,-54,7),(57,-53,7),25),
 ('04B 西门廊桥 · 快递中心',3,(-366,-56.4,2.13),(-361,-56.4,2.41),(-346.95,-52.4,3.21),(-346.95,-52.4,3.21),24),
 ('04C 过街向东 · 西门',3,(-495,-48,11.19),(-490,-43.85,10.37),(-461.78,-43.9,11.62),(-461.78,-43.9,10.9),23),
 ('05  西门廊桥步道',3,(-446,-46.8,12.63),(-433,-46.1,11.92),(-370,-43.9,9),(-364,-43.9,8.7),26),
 ('06  化院家园',3,(-322,-151.8,5.62),(-337,-140.8,2.76),(-370.71,-136.78,12.2),(-370.71,-136.78,9.13),25),
 ('06B 宿舍楼 · 西侧红砖立面',4,(-462,-59,30),(-433,-54,25),(-410,-5,12),(-392,-5,12),26),
 ('07  近看管廊',3,(335.09,-136.70,2.25),(349.09,-136.70,2.55),(345.09,-127.70,4.4),(358.09,-127.70,4.08),23),
 ('08  实训基地',3,(353.81,-126.70,1.72),(357.89,-126.70,1.61),(356.09,-124.40,2),(356.29,-124.40,1.95),21),
 ('09  博毅运动场',3,(-257,129,85),(-221,151,70),(-148,233,5),(-116,237,4),24),
 ('09B 二期 · 蓝色跑道',3,(169,110,109),(206,123,91),(233,233,0),(244,241,0),25),
 ('10  同心 · 校园全景',6,(134,-356,239),(-23,-467,335),(7,14,0),(0,8,0),22),
 ('11  酒谷湖 · 酿造与经管',6,(52,-147,14),(45,-89,9.8),(45,0,20.6),(45,1,20),30)]
def setup(wine):
 group('镜头轨道 · 每秒24帧')
 import cut
 sc['校区']='酒谷湖' if wine else '护国'
 sc.frame_end=cut.jg if wine else cut.hg;sc.render.fps=24
 a=1
 for title,duration,p,q,u,v,lens in (cut.seq[cut.split:] if wine else cut.seq[:cut.split]):
  cam=bpy.data.cameras.new(title);cam.lens=lens;cam.clip_end=4200;cam.clip_start=.08
  o=bpy.data.objects.new(title,cam);link(o)
  if a==1:sc.camera=o
  sc.timeline_markers.new(title,frame=a).camera=o
  b=a+duration*24-1
  for f in [*range(a,b,4),b]:
   t=(f-a)/(b-a);s=t-.05*sin(t*tau);o.location=Vector(p).lerp(Vector(q),s)+Vector((0,0,.097*sin(t*pi)))
   dr=Vector(u).lerp(Vector(v),s)-o.location;o.rotation_euler=dr.to_track_quat('-Z','Y').to_euler('XYZ',o.rotation_euler)
   o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
   cam.dof.use_dof=True;cam.dof.aperture_fstop=5.6;cam.dof.focus_distance=dr.length;cam.dof.keyframe_insert('focus_distance',frame=f)
  a=b+1
 assert a==sc.frame_end+1
 sc.frame_set(1)
def sky(root):
 sc.render.engine='CYCLES';sc.cycles.device='GPU';sc.cycles.samples=48;sc.cycles.use_denoising=True
 sc.cycles.max_bounces=5;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=2;sc.cycles.transmission_bounces=3;sc.cycles.sample_clamp_indirect=3.5
 sc.render.resolution_x=3840;sc.render.resolution_y=2160;sc.render.resolution_percentage=100;sc.render.use_persistent_data=True
 sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=-.48
 w=sc.world;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes.get('Background');env=nt.nodes.new('ShaderNodeTexEnvironment')
 env.image=bpy.data.images.load(str(root/'assets/sky.hdr'));env.location=(-540,190);nt.links.new(env.outputs[0],bg.inputs[0]);ray=nt.nodes.new('ShaderNodeLightPath');ray.location=(-895,-245)
 scale=nt.nodes.new('ShaderNodeMath');scale.operation='MULTIPLY_ADD';scale.location=(-376,-244);scale.inputs[1].default_value=.73;scale.inputs[2].default_value=.63
 nt.links.new(ray.outputs['Is Camera Ray'],scale.inputs[0]);nt.links.new(scale.outputs[0],bg.inputs[1])
 sun=bpy.data.lights.new('穿云的午后斜阳','SUN');sun.energy=6.25;sun.angle=.024;sun.color=(1,.864,.703)
 o=bpy.data.objects.new(sun.name,sun);sc.collection.objects.link(o)
 o.rotation_euler=Vector((.82,.69,-.72)).to_track_quat('-Z','Y').to_euler()
 if sc['校区']=='护国':
  skyfill=bpy.data.lights.new('北侧天空漫射','AREA');skyfill.energy=49600;skyfill.shape='DISK';skyfill.size=58
  fill=bpy.data.objects.new(skyfill.name,skyfill);sc.collection.objects.link(fill);fill.location=(7,187,33)
  fill.rotation_euler=Vector((7,-44,-18)).to_track_quat('-Z','Y').to_euler()
 w.mist_settings.start=8;w.mist_settings.depth=1020;w.mist_settings.falloff='LINEAR';sc.view_layers[0].use_pass_mist=True
 nt=bpy.data.node_groups.new('江城 · 淡蓝水汽','CompositorNodeTree');sc.compositing_node_group=nt
 nt.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
 def node(ty,x,y):
  n=nt.nodes.new(ty);n.location=(x,y);return n
 out=node('NodeGroupOutput',520,0);lay=node('CompositorNodeRLayers',-490,0);l=nt.links.new
 mul=node('ShaderNodeMath',-196,-157);mul.operation='MULTIPLY';mul.inputs[1].default_value=.228 if sc["校区"]=="酒谷湖" else .141;l(lay.outputs['Mist'],mul.inputs[0])
 mix=node('ShaderNodeMix',150,0);mix.data_type='RGBA';l(mul.outputs[0],mix.inputs[0]);l(lay.outputs['Image'],mix.inputs[6]);mix.inputs[7].default_value=(.51,.665,.84,1);l(mix.outputs[2],out.inputs[0])
def surface(root):
 for name,b in M.items():
  nt=b.node_tree;n=nt.nodes;l=nt.links.new;p=n.get('Principled BSDF');typ=b['type']
  if typ=='water':
   f=n.get('Noise Texture');f.noise_dimensions='4D';f.inputs['W'].driver_add('default_value').driver.expression='frame*.004'
   v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=(.72,2.41,1);v.location=(-920,-350)
   l(n.get('Texture Coordinate').outputs['Object'],v.inputs[0]);l(v.outputs[0],f.inputs[0])
  spec={'grass':('aerial_grass_rock',.076,.28),'树皮':('bark_willow',.37,.79),'asphalt':('asphalt_02',.19,.73),'tile':('pavement_03',.277,.54),'concrete':('concrete_wall_004',.23,.45),'granite':('concrete_wall_004',.48,.64),'林海':('grass_path_2',.009,.09)}.get(name)
  if not spec:continue
  fn,scale,factor=spec
  im=n.new('ShaderNodeTexImage');im.image=bpy.data.images.load(str(root/'assets'/(fn+'.jpg')),check_existing=True);im.projection='BOX';im.projection_blend=.15;im.location=(-650,-640)
  v=n.new('ShaderNodeVectorMath');v.operation='SCALE';v.inputs['Scale'].default_value=scale;v.location=(-940,-620)
  l(n.get('Texture Coordinate').outputs['Object'],v.inputs[0]);l(v.outputs[0],im.inputs[0])
  mix=n.new('ShaderNodeMixRGB');mix.location=(-245,615);mix.inputs[0].default_value=factor
  l(p.inputs['Base Color'].links[0].from_socket,mix.inputs[1]);l(im.outputs[0],mix.inputs[2]);l(mix.outputs[0],p.inputs['Base Color'])
  l(im.outputs[0],n.get('Bump').inputs['Height'])

