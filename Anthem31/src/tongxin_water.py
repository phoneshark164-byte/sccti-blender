"""Tongxin Lake. Animated geometric gravity waves plus two finer advected ripple bands.
The generated blend is self-contained. Only standard trigonometric drivers are used.
"""
from math import tau,pi,sin,cos,sqrt
import bpy,bmesh,numpy as np
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
from pathlib import Path
import sys
def take_face(o,idx):
    me=o.data
    bm=bmesh.new();bm.from_mesh(me)
    bm.faces.ensure_lookup_table()
    f=bm.faces[idx]
    points=[tuple(v.co) for v in f.verts]
    bmesh.ops.delete(bm,geom=[f],context='FACES')
    bm.to_mesh(me);bm.free();me.update()
    return points
def item(c,name,P,F,mat,smooth=False):
    m=bpy.data.meshes.new(name)
    m.from_pydata(P,[],F);m.materials.append(mat)
    if smooth:m.polygons.foreach_set('use_smooth',np.ones(len(F),dtype=bool))
    m.update()
    o=bpy.data.objects.new(name,m);c.objects.link(o)
    return o
def basin(col,ring):
    env=next(c for c in bpy.data.collections if c.name.startswith('浅丘 · 城市边缘'))
    o,idx=next((o,f.index) for o in env.objects if o.type=='MESH' for f in o.data.polygons if f.normal.z>.99 and f.area>2e7)
    outer=take_face(o,idx)
    edge=[(p[0],p[1],0.) for p in ring]
    rings=[[Vector(v) for v in row] for row in [outer,edge[::-1]]]
    tris=[tuple(t) for t in tessellate_polygon(rings)]
    pts=outer+edge[::-1]
    def area(f):
        (x,y,z),(a,b,_),(u,v,_)=map(pts.__getitem__,f)
        return ((a-x)*(v-y)-(b-y)*(u-x))*.5
    assert abs(sum(abs(area(f)) for f in tris)-(5500**2-abs(sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(edge,edge[1:]+edge[:1]))*.5)))<3
    item(col,'湖岸 · 下切草坡',pts,[f if area(f)>0 else f[::-1] for f in tris],bpy.data.materials['grass'])
    mat=bpy.data.materials.new('湖底 · 青褐淤泥')
    mat.use_nodes=True
    p=next(t for t in mat.node_tree.nodes if t.type=='BSDF_PRINCIPLED');p.inputs['Base Color'].default_value=(.068,.078,.045,1)
    p.inputs['Roughness'].default_value=.91
    n=len(edge)
    bottom=[(x,y,-1.046) for x,y,_ in edge]
    rim=[(x,y,.085) for x,y,z in edge]
    faces=[tuple(range(n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    item(col,'湖床 · 岸壁和暗色沉积层',bottom+rim,faces,mat)
def shader(mat,relief):
    mat.use_nodes=True;nt=mat.node_tree
    nt.animation_data_clear();nt.nodes.clear()
    def node(n,x,y,label):
        z=nt.nodes.new('ShaderNode'+n);z.location=(x,y);z.label=label;return z
    def plug(sock,v):
        if hasattr(v,'node'):nt.links.new(v,sock)
        else:sock.default_value=v
    def calc(op,a,b,x,y,name):
        t=node('Math',x,y,name);t.operation=op;plug(t.inputs[0],a);plug(t.inputs[1],b)
        return t.outputs[0]
    pos=node('NewGeometry',-1600,120,'世界坐标 · 米').outputs['Position']
    cam=node('CameraData',-1550,-450,'观察距离')
    def flow(y,name,bearing,scale,v,w):
        n=node('Mapping',-1260,y,name);plug(n.inputs['Vector'],pos)
        n.inputs['Rotation'].default_value=(0,0,bearing)
        n.inputs['Scale'].default_value=(1.,1.,1.)
        for j,vel in enumerate(v):
            n.inputs['Location'].driver_add('default_value',j).driver.expression='frame*%.8f'%(-vel/24)
        t=node('VectorMath',-1050,y,'波前间距');t.operation='MULTIPLY'
        plug(t.inputs[0],n.outputs[0]);plug(t.inputs[1],scale)
        f=node('TexNoise',-840,y,name);f.noise_dimensions='4D';plug(f.inputs['Vector'],t.outputs[0])
        f.inputs['Scale'].default_value=1;f.inputs['Detail'].default_value=1.75;f.inputs['Roughness'].default_value=.47
        f.inputs['W'].driver_add('default_value').driver.expression='frame*%.8f'%(w/24)
        f.inputs['Distortion'].default_value=.13
        return f.outputs[0]
    gust=flow(730,'风带 · 疏密变化',.21,(.046,.058,.006),(.64,.11),.046)
    r1=flow(280,'短波 · 主风向',-.54,(2.33,.67,.05),(.51,.121),.125)
    r2=flow(-165,'交叉细纹',.52,(9.51,2.96,.06),(.29,-.12),.13)
    ramp=node('ValToRGB',-500,733,'水体散射 · 青绿')
    ramp.color_ramp.elements[0].position=.18;ramp.color_ramp.elements[0].color=(.057,.109,.074,1)
    ramp.color_ramp.elements[1].position=.81;ramp.color_ramp.elements[1].color=(.093,.148,.099,1)
    plug(ramp.inputs[0],gust)
    depth=node('Attribute',-539,1025,'近岸 · 沿线浅滩');depth.attribute_name='Shoreline'
    silt=node('MixRGB',-236,883,'水色 · 透浅滩')
    plug(silt.inputs[0],depth.outputs['Fac']);plug(silt.inputs[1],ramp.outputs[0]);silt.inputs[2].default_value=(.158,.151,.062,1)
    tint=node('MixRGB',35,711,'波峰向光 · 水体散射')
    tint.blend_type='MULTIPLY';tint.inputs[0].default_value= .41
    micro=calc('MULTIPLY_ADD',r1,1.16,-195,550,'光线起伏');micro.node.inputs[2].default_value=.43
    plug(tint.inputs[1],silt.outputs[0]);plug(tint.inputs[2],micro)
    strength=calc('MULTIPLY_ADD',gust,1.2,-518,400,'迎风面强度')
    strength.node.inputs[2].default_value=.14
    d=node('MapRange',-801,-558,'远景细纹衰减')
    plug(d.inputs[0],cam.outputs['View Distance'])
    for i,v in enumerate((30,168,1,.23),1):d.inputs[i].default_value=v
    s2=calc('MULTIPLY',d.outputs[0],strength,-498,-382,'抑制远景闪烁')
    normal=None
    for i,(r,stren,height) in enumerate([(r1,strength,.036),(r2,s2,.0085)]):
        h=node('Bump',-222+i*240,126-i*213,'短波法线' if not i else '细波法线')
        plug(h.inputs['Height'],r);plug(h.inputs['Strength'],stren);plug(h.inputs['Distance'],height*relief)
        if normal is not None:plug(h.inputs['Normal'],normal)
        normal=h.outputs[0]
    surf=node('BsdfPrincipled',334,493,'清水表面 · IOR 1.333')
    for k,v in [('Base Color',tint.outputs[0]),('Normal',normal),('Metallic',0),('IOR',1.333),('Roughness',.047),('Transmission Weight',.36),('Coat Weight',0),('Coat IOR',1.333),('Coat Roughness',.05),('Coat Normal',normal)]:
        plug(surf.inputs[k],v)
    out=node('OutputMaterial',668,457,'水面');plug(out.inputs['Surface'],surf.outputs[0])
def build(relief=1.):
    mat=bpy.data.materials['同心湖水']
    col=next(c for c in bpy.data.collections if c.name.startswith('同心湖 · 沿岸'))
    parent,idx=next((o,f.index) for o in col.objects if o.type=='MESH' and mat.name in o.data.materials for f in o.data.polygons if o.data.materials[f.material_index]==mat)
    path=take_face(parent,idx)
    assert len(path)>22 and max(abs(v[2]-.079) for v in path)<.001
    basin(col,path)
    shader(mat,relief)
    # Clip a regular grid to the mapped crescent. The final subcell is hidden under the quayside.
    edge=np.asarray(path,dtype=np.float32)
    step=.24
    xs=np.arange(min(edge[:,0])-.35,max(edge[:,0])+.41,step,dtype=np.float32)
    ys=np.arange(min(edge[:,1])-.35,max(edge[:,1])+.41,step,dtype=np.float32)
    xx,yy=np.meshgrid(xs,ys);inside=np.zeros_like(xx,dtype=bool)
    for (a,b,_),(c,d,_) in zip(path,path[1:]+path[:1]):
        if abs(b-d)>1e-6:
            mask=(ys>b)!=(ys>d)
            inside[mask]^=xx[mask]<(a+(yy[mask]-b)*(c-a)/(d-b))
    keep=inside[:-1,:-1]&inside[1:,1:]&inside[:-1,1:]&inside[1:,:-1]
    n=len(xs)
    faces=np.flatnonzero(keep.ravel())
    faces=faces+faces//(n-1)
    idx,inv=np.unique((faces[:,None]+np.array([0,1,n+1,n])).ravel(),return_inverse=True)
    x=xx.ravel()[idx];y=yy.ravel()[idx]
    xyz=np.stack([x,y,np.full_like(x,.079)],axis=-1)
    o=item(col,'同心湖 · 行波与桥墩散射',xyz.tolist(),inv.reshape(-1,4).tolist(),mat,True)
    o['基准水位 m']=.079;o['网格间距 m']=step;o['风浪比例']=relief
    o['制作']='形态键相位对驱动水面高程，桥墩附近叠加衰减波。材质两组平移短波随观察距离衰减。'
    o.shape_key_add(name='静水面',from_mix=False)
    dist=np.full_like(x,200)
    for (a,b,_),(c,d,_) in zip(path,path[1:]+path[:1]):
        dx=c-a;dy=d-b
        t=np.clip(((x-a)*dx+(y-b)*dy)/max(.00001,dx*dx+dy*dy),0,1)
        dist=np.minimum(dist,np.square(x-a-dx*t)+np.square(y-b-dy*t))
    shore=o.data.attributes.new(name='Shoreline',type='FLOAT',domain='POINT')
    shore.data.foreach_set('value',(np.exp(-np.maximum(0.,np.sqrt(dist)-1.6)/4.7)*(.77+.14*np.sin(y*1.4+x*.61)+.08*np.cos(y*.46-x*.37))).astype(np.float32))
    fade=np.clip((np.sqrt(dist)-1.88)/3.3,0,1)
    fade=fade*fade*(3-2*fade)
    def harmonic(label,freq,p,q):
        for s,delta in [('cos',p),('sin',q)]:
            key=o.shape_key_add(name=label+' · '+s,from_mix=False)
            key.slider_min=-1;key.slider_max=1
            v=xyz.copy();v[:,2]+=fade*delta*relief
            key.data.foreach_set('co',v.ravel())
            key.driver_add('value').driver.expression=s+'(frame*%.10f)'%(freq/24)
    variability=.88+.075*np.sin(x*.39+y*.23)+.045*np.cos(y*.41-x*.13)
    rng=np.random.default_rng(733)
    for i,(length,amp,direction) in enumerate([(7.65,.0067,.239),(4.92,.0054,.61),(3.22,.0061,.54),(2.44,.0043,-.095),(1.8,.0037,.24),(1.43,.0021,-.42)]):
        k=tau/length
        p=np.zeros_like(x);q=np.zeros_like(x)
        for j in range(4):
            angle=direction+rng.normal()*.31
            a=k*(x*cos(angle)+y*sin(angle))+rng.uniform(-pi,pi)
            p+=np.cos(a);q+=np.sin(a)
        harmonic('风浪 %.2fm'%length,sqrt(9.81*k),p*amp*.5*variability,q*amp*.5*variability)
    p=np.zeros_like(x);q=np.zeros_like(x)
    for side in [-1,1]:
        for X,Y in [(14.9,-162),(14.9,-141),(14.9,-124),(7.8,-114),(20,-114),(20,-102),(24,-93),(31,-82)]:
            r=np.hypot(np.maximum(0,np.abs(x-X*side)-1.87),np.maximum(0,np.abs(y-Y)-2.04))
            a=4.62*r+rng.uniform(-pi,pi)
            A=.0076*np.exp(-r*.26)
            p+=np.cos(a)*A;q+=np.sin(a)*A
    harmonic('桥墩 · 局部回波',sqrt(9.81*4.62),p,q)
    bpy.context.scene.frame_set(1)
    print('LAKE',len(x),len(o.data.polygons),len(o.data.shape_keys.key_blocks),flush=True)
    return o
if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    o=build(1.13)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'review'/'Huguo.blend'),compress=True)
