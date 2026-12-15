"""护国博雅礼堂与化院家园酒店。见 review/boya31.md 和 review/interior_hall.md。
在 architecture.build() 后调用一次 build()。长度单位米。
"""
from kit import *
import kit
A=.26-pi/2
FRONT=18.5
SILL=1.08
W=18.94

def light(name,pt,target,w,d,power,c):
    l=bpy.data.lights.new('博雅 · '+name,'AREA')
    l.shape='RECTANGLE';l.size=w;l.size_y=d;l.energy=power*.115;l.color=c
    ob=bpy.data.objects.new(l.name,l);link(ob)
    ob.matrix_world=kit.T@Matrix.Translation(pt)@(Vector(target)-Vector(pt)).to_track_quat('-Z','Y').to_matrix().to_4x4()

def finish():
    mat('剧场枫木','bc734a',.47,.04,texture='wood')
    mat('剧场胡桃','844126',.51,texture='wood')
    mat('剧场红木','753128',.38,.07,texture='wood')
    mat('深蓝幕布','110f18',.93,texture='fabric')
    mat('座椅织物','c01c27',.73,texture='fabric')
    mat('酒红嵌线','89101b',.71,texture='fabric')
    mat('座椅侧布','9b141b',.77,texture='fabric')
    mat('首排软包','f3dfb7',.65,texture='fabric')
    mat('剧场灰毯','88847e',.79,texture='fabric')
    mat('舞台面层','a9a9b6',.63,.04,texture='fabric')
    mat('浅色面板','fff4e9',.67)
    mat('黑钢架','26242a',.45,.28)
    mat('剧场电声','121013',.43,.15)
    mat('剧场铝件','b5b2a7',.31,.53)
    mat('剧场雾灯','fff3dc',.26,.04,9.)
    mat('通道灯','f9c988',.25,.09,2.45)
    mat('台标灯','ff9d46',.35,0,2.84)
    mat('剧场屏字','fff2ee',.44,0,2.64)
    mat('剧场屏线','ffbb73',.58,0,1.51)
    mat('剧场纱网','211c1c',.84,texture='fabric')
    mat('台标深底','121216',.86)
    M['台标深底'].node_tree.nodes.get('Principled BSDF').inputs['Specular IOR Level'].default_value=.05
    mat('桌卡','8d1622',.31)
    mat('签字纸','fff9f1',.84)
    mat('墨蓝','1a3355',.45)
    mat('号码牌','dbc29b',.42,.47)
    mat('桌角','432219',.31,.18)
    for name in ('剧场枫木','剧场胡桃','剧场红木','座椅织物','座椅侧布','酒红嵌线','舞台面层','首排软包','深蓝幕布','剧场灰毯','剧场纱网'):
        m=M[name];nt=m.node_tree;n=nt.nodes;p=n.get('Principled BSDF')
        if m['type']=='wood':
            # World-metre grain. The walls rise in Z across all wood panels.
            v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.location=(-820,-340)
            v.inputs[1].default_value=(3.8,3.8,.154)
            nt.links.new(n.get('Texture Coordinate').outputs['Object'],v.inputs[0])
            nt.links.new(v.outputs[0],n.get('Noise Texture').inputs[0])
            n.get('Bump').inputs['Distance'].default_value=.00056
        else:
            p.inputs['Sheen Weight'].default_value=.044 if name not in ('深蓝幕布','剧场纱网') else .026
            n.get('Noise Texture').inputs['Scale'].default_value=175 if name!='剧场纱网' else 350
            n.get('Bump').inputs['Distance'].default_value=.00021
    mat('剧场屏','a40015',.58,0,1.09)
    nt=M['剧场屏'].node_tree;nodes=nt.nodes;p=nodes.get('Principled BSDF')
    p.inputs['Specular IOR Level'].default_value=.025
    # Interpolate a red holding slide with a slight amber falloff at the stage floor.
    coord=nodes.new('ShaderNodeNewGeometry');coord.location=(-1020,135)
    sep=nodes.new('ShaderNodeSeparateXYZ');sep.location=(-820,115)
    scale=nodes.new('ShaderNodeMath');scale.operation='MULTIPLY_ADD';scale.location=(-605,150)
    scale.inputs[1].default_value=.139;scale.inputs[2].default_value=-.303
    ramp=nodes.new('ShaderNodeValToRGB');ramp.location=(-390,85)
    r=ramp.color_ramp;r.interpolation='EASE'
    r.elements[0].color=(1,.133,.052,1);r.elements[1].color=(.384,.003,.012,1)
    r.elements.new(.27).color=(.86,.018,.057,1)
    r.elements.new(.66).color=(.654,.009,.033,1)
    link=nt.links.new
    link(coord.outputs['Position'],sep.inputs[0]);link(sep.outputs['Z'],scale.inputs[0]);link(scale.outputs[0],ramp.inputs[0])
    for s in ('Base Color','Emission Color'):link(ramp.outputs[0],p.inputs[s])

def floorplate(z0,z1):
    """Remake the affected bay of the original 96-sided slab with an actual auditorium void."""
    a,b=39.5,47.8
    from plaza40 import warp
    corners=[(-19.24,-13.81),(19.24,-13.81),(19.24,25.45),(-19.24,25.45)]
    # Split each existing outer edge at rays through the exact four inner corners.
    angles=[i*tau/96 for i in range(96)]+[atan2(y/.75307/b,(x-.21184*y/.75307)/1.14117/a)%tau for x,y in corners]
    rings=[]
    for t in sorted(angles):
        x,y=warp(a*cos(t),b*sin(t))
        k=t*96/tau
        f=cos(pi/96)/cos((k-floor(k)-.5)*tau/96)
        u=min(19.24/max(abs(x),1e-8),(25.45 if y>=0 else 13.81)/max(abs(y),1e-8))
        rings.append([(x*s,y*s,z) for z,s in ((z0,u),(z0,f),(z1,f),(z1,u))])
    sides=[]
    for i in range(len(rings)):
        j=(i+1)%len(rings)
        for k in range(4):
            l=(k+1)%4;sides.append((4*i+k,4*j+k,4*j+l,4*i+l))
    mesh([p for r in rings for p in r],sides,'tile')

def clear_shell():
    """Remove only architecture.hall's low generic seats, stage and two intervening slabs.
    Move the broadcasting booth, gallery and scene divider out of the new void.
    """
    import bmesh
    col=next((c for c in bpy.context.scene.collection.children if c.name.startswith('博雅礼堂 · 事务大厅')),None)
    if not col:
        return
    if col.get('礼堂挑空版本')==31:return
    inverse=kit.T.inverted();displ=kit.T.to_3x3()
    slabs=[];cleared=0
    for ob in col.objects:
        if ob.type=='FONT':
            dy={'广播站':-24.5,'校园文化展厅':-18.}.get(ob.data.body,0.)
            if dy:ob.location+=displ@Vector((14 if ob.data.body=='广播站' else 0,dy,0))
            continue
        if ob.type!='MESH':continue
        bm=bmesh.new();bm.from_mesh(ob.data)
        live=set(bm.verts);remove=[]
        while live:
            todo=[live.pop()];part=[]
            while todo:
                v=todo.pop();part.append(v)
                for edge in v.link_edges:
                    q=edge.other_vert(v)
                    if q in live:todo.append(q);live.remove(q)
            pts=np.array([inverse@v.co for v in part])
            lo=pts.min(axis=0);hi=pts.max(axis=0);x,y,z=(lo+hi)*.5
            if len(part)==192 and abs(x)<.01 and abs(y)<.01 and 45<hi[0]<47 and (abs(hi[2]-6)<.01 or abs(hi[2]-11.5)<.01):
                slabs.append((lo[2],hi[2]));remove.extend(part)
            elif abs(x)<6.6 and 11.7<y<22.6 and -.001<lo[2] and hi[2]<5.19:
                remove.extend(part);cleared+=1
            elif abs(y-25)<.01 and abs(x)<.02 and abs(hi[0]-19.9)<.01:
                for v in part:v.co+=displ@Vector((0,1.07,0))
            elif abs(x)<6.6 and abs(y)<5.52 and lo[2]>5.95 and hi[2]<10.1:
                for v in part:v.co+=displ@Vector((14,-24.5,0))
            elif abs(x)<15.7 and abs(y)<.51 and lo[2]>11.4 and hi[2]<15.32:
                for v in part:v.co+=displ@Vector((0,-18.,0))
        bmesh.ops.delete(bm,geom=remove,context='VERTS')
        bm.to_mesh(ob.data);bm.free();ob.data.update()
    assert len(slabs)==2 and cleared==298,(slabs,cleared)
    col['礼堂挑空版本']=31
    col['剧场修订说明']='舞台与观众席挑空范围为照片拟合。保留外围三层建筑，广播站及展厅移至前厅侧，分隔与位置待实测。'
    # Put the replacement plates back in the exterior collection.
    kit.col=col
    for pair in sorted(slabs):floorplate(*pair)
    flush()

def velvet(x,y,w,z0,z1):
    n=round(w*30);v=[];f=[]
    for j in range(6):
        for i in range(n+1):
            t=i/n;a=t*round(w*2.8)*tau+.17*sin(t*18+j*.22)
            v.append((x+w*(t-.5),y+.089*cos(a)+.018*sin(a*2),z0+(z1-z0)*j/5))
            k=j*(n+1)+i
            if i and j:f.append((k-n-2,k-n-1,k,k-1))
    mesh(v,f,'深蓝幕布')

def screen(x,y,z,w,h,a=0):
    with local(x,y,z,a):
        box(0,.066,0,w+.124,.186,h+.111,'剧场电声')
        box(0,-.046,0,w,.036,h,'剧场屏')

def array(x,y,center=False):
    # Hung line arrays. Each cabinet is pitched progressively towards the front rows.
    n=3 if center else 12
    z=10.11 if center else 9.71
    w=.62 if center else .804
    for u in (-1,1):
        rod((x+u*w*.34,y+.12,z),(x+u*w*.34,y+.12,10.78),.013,'剧场电声',8)
    box(x,y,z,w+.052,.635,.063,'剧场电声')
    for i in range(n):
        k=i/(n-1);a=.069+.455*k**3
        with local(x,y,z-.149):
            old=kit.T;kit.T=old@Matrix.Rotation(a,4,'X')
            box(0,0,0,w,.564,.276,'剧场电声')
            box(0,-.278,0,w-.042,.028,.249,'剧场纱网')
            box(0,-.294,.081,.059,.007,.019,'剧场铝件')
            for u in (-1,1):
                box(u*w/2,-.05,0,.022,.045,.326,'黑钢架')
                for v in (-.089,.089):rod((u*(w/2+.011),-.051,v),(u*(w/2+.017),-.051,v),.011,'剧场铝件',7)
            kit.T=old
        z-=.305*cos(a);y+=.305*sin(a)

def lectern():
    with local(-4.96,19.75,SILL,-.07):
        box(0,0,.044,1.22,.66,.088,'剧场红木')
        box(0,.043,.573,.971,.507,1.013,'剧场红木')
        for s in (-1,1):box(s*.522,0,.587,.096,.616,1.032,'剧场红木')
        box(0,-.225,.57,.891,.042,.786,'剧场胡桃')
        box(0,-.249,.57,.849,.015,.75,'剧场红木')
        box(0,0,1.095,1.244,.713,.069,'剧场红木')
        box(0,-.349,1.147,1.199,.061,.111,'剧场红木')
        for s in (-1,1):
            rod((s*.32,-.222,1.13),(s*.32,-.222,1.17),.069,'剧场电声')
            rod((s*.32,-.222,1.16),(s*.218,-.126,1.364),.009,'剧场电声')
            rod((s*.218,-.126,1.364),(s*.112,.11,1.414),.009,'剧场电声')
            rod((s*.112,.11,1.414),(s*.082,.19,1.432),.021,'剧场电声')
        for i in range(3):box(.006*i,.124,1.132+i*.002,.297,.21,.002,'签字纸',.016*i)

def stage():
    group('博雅礼堂｜主台、侧阶、讲台、帷幕')
    kit.col['参考']='2023 年 9 月 16 日川观新闻七十周年校庆报道首图、校网 2021 年 12 月 15 日朗诵比赛现场。未复刻活动口号与人物。'
    box(0,24.49,SILL*.5-.018,21.2,11.98,SILL-.036,'剧场枫木')
    box(0,24.48,SILL-.018,21.22,12,.036,'舞台面层')
    box(0,FRONT-.018,SILL-.031,21.24,.063,.061,'剧场枫木')
    for s in (-1,1):
        for j in range(6):
            top=(6-j)*.18
            x=s*(10.76+.32*j)
            box(x,19.63,top*.5,.32,2.26,top,'剧场枫木')
            box(x,19.63,top-.01,.321,2.28,.021,'舞台面层')
            box(x+.134*s,19.63,top+.001,.022,2.28,.003,'剧场铝件')
        for j in range(5):
            x=(1.731+2.06*j)*s
            box(x,18.73,SILL+.012,.83,.169,.024,'剧场纱网')
            for k in range(-6,7):box(x+.059*k,18.73,SILL+.023,.008,.161,.007,'黑钢架')
        for j in range(2):
            x=(2.906+5.78*j)*s
            box(x,FRONT-.012,.333,1.66,.048,.648,'剧场电声')
            box(x,FRONT-.04,.333,1.605,.011,.604,'剧场纱网')
            for k in range(14):box(x,FRONT-.05,.05+k*.042,1.58,.014,.01,'黑钢架')
        for j in range(4):
            x=s*(9.999-.259*j);y=22.222+j*2.1
            velvet(x,y,.491,1.081,10.48)
        box(s*10.44,25.421,5.391,.18,9.875,10.782,'深蓝幕布')
    velvet(0,30.312,20.83,1.079,10.66)
    velvet(0,24.059,20.35,8.95,10.86)
    box(0,30.494,5.711,38.41,.129,11.422,'剧场电声')
    box(0,25.796,10.892,20.87,10.917,.159,'剧场电声')
    for i in range(8):
        with local((i-3.5)*2.104,29.025,SILL):
            box(0,0,.069,.318,.414,.138,'剧场电声')
            for s in (-1,1):box(.137*s,0,.197,.042,.088,.191,'剧场电声')
            rod((0,0,.181),(0,-.081,.399),.106,'剧场电声',12)
            rod((0,-.08,.398),(0,-.086,.415),.079,'黑钢架',12)
    lectern()
    group('博雅礼堂｜一主屏、两侧立屏、双辅屏与台口横条')
    kit.col['演示内容']='屏幕显示自制校名与校训待机页。红色舞台立屏按川观首图复原，未使用原图纹理。'
    # Distinct narrow hanging valance, separate from the main LED.
    box(0,21.581,8.93,18.29,.283,1.024,'台标深底')
    sign('四 川 化 工 职 业 技 术 学 院',0,21.405,8.94,.93,'台标灯')
    for i in range(-4,5):
        rod((i*2.11,21.55,9.44),(i*2.11,21.55,10.77),.015,'剧场电声',7)
    for z in (9.589,9.72):rod((-9.254,21.55,z),(9.254,21.55,z),.021,'黑钢架')
    screen(0,29.84,5.167,15.12,7.251)
    sign('四川化工职业技术学院',0,29.733,6.173,1.026,'剧场屏字')
    sign('博  雅  礼  堂',0,29.731,4.77,.789,'剧场屏字')
    for i in range(16):
        v=[];f=[]
        for j in range(81):
            x=(j-40)*.188
            z=2.332+i*.032+.124*cos(x*.83+i*.059)+.118*sin(x*.566+i*.143)
            for dz in (0,.021 if i%6==0 else .005):v.append((x,29.764-i*.0007,z+dz))
            if j:f.append((2*j-2,2*j,2*j+1,2*j-1))
        mesh(v,f,'剧场屏线')
    for s in (-1,1):
        # Side displays turn towards the house. Inner edge is farther upstage.
        a=-s*1.159
        with local(s*8.83,24.804,4.26,a):
            screen(0,0,0,4.488,6.325)
            for col,txt in enumerate(('厚德博学','广才精业')):
                for j,ch in enumerate(txt):
                    sign(ch,.592-col*1.081,-.089,1.733-.871*j,.754,'剧场屏字')
        x=s*12.113
        screen(x,20.195,7.74,3.881,2.22,-s*.056)
        sign('四川化工职业技术学院',x,20.026,7.991,.311,'剧场屏字',-s*.056)
        sign('博  雅  礼  堂',x,20.026,7.42,.281,'剧场屏字',-s*.056)
        array(s*9.077,19.994)
        light('柔和台面光',(s*4.59,17.899,9.351),(s*3.891,22.911,1.29),6.77,2.36,4610,(.899,.916,1))
        light('幕前顶光',(s*4.607,25.182,9.114),(s*4.202,24.866,1.214),7.211,2.2,3110,(.688,.786,1))
        light('屏前漫反射',(s*8.306,24.191,3.96),(0,23.75,1.24),2.97,4.51,118,(1,.14,.16))
    array(0,19.965,True)
    light('台唇柔光',(0,13.254,6.733),(0,18.5,1.0),16.123,2.5,1572,(1,.858,.706))

def panelwall(x,y,w,z,high,a,mat_name,lamps=None):
    with local(x,y,0,a):
        n=max(1,round(w/.86))
        box(0,.131,z,w,.212,high,'剧场胡桃')
        for j in range(n):
            box((j-(n-1)/2)*w/n,0,z,w/n-.009,.063,high,mat_name)
        if lamps:
            for u,z0,z1 in lamps:
                box(u,-.037,(z0+z1)*.5,.223,.026,z1-z0+.042,'剧场铝件')
                box(u,-.051,(z0+z1)*.5,.153,.021,z1-z0,'剧场雾灯')

def arch():
    group('博雅礼堂｜木饰墙、台口与弧形白色天花')
    kit.col['参考']='川观新闻七十周年校庆报道可辨白色跌级天花、筒灯、木饰墙、竖向灯带、墙面音箱。后墙及顶棚分段推定。'
    box(0,11.128,.032,38.422,39.4,.064,'剧场灰毯')
    box(0,20.58,11.515,37.911,.984,2.64,'浅色面板')
    for s in (-1,1):
        panelwall(s*12.212,20.346,5.39,5.11,10.22,0,'剧场枫木',[(s,1.119,6.485),(-s,.826,6.485)])
        box(s*9.649,20.788,5.101,.238,.879,10.202,'剧场枫木')
        panelwall(s*15.558,19.43,2.384,6.882,6.626,-s*.941,'剧场枫木',[(-.511,4.141,10.16),(.521,4.141,10.16)])
        panelwall(s*15.558,19.43,2.386,1.791,3.582,-s*.941,'剧场胡桃')
        box(s*15.558,19.43,11.511,2.399,.518,2.671,'浅色面板',-s*.941)
        panelwall(s*17.47,14.952,7.551,7.271,7.782,-s*1.187,'剧场枫木')
        panelwall(s*17.47,14.952,7.551,1.71,3.42,-s*1.187,'剧场胡桃')
        box(s*17.47,14.952,12.783,7.551,.519,3.24,'浅色面板',-s*1.187)
        with local(s*16.595,17.081,0,-s*1.187):
            for v in [-1,1]:
                box(v*.521,-.14,1.322,1.027,.112,2.586,'剧场红木')
                box(v*.108,-.21,1.104,.035,.069,.357,'剧场铝件')
            box(0,-.142,2.962,.548,.084,.223,'剧场电声')
            box(0,-.187,2.953,.478,.018,.144,'通道灯')
            box(-s*1.291,-.246,3.021,.412,.236,.54,'剧场电声')
            box(-s*1.291,-.371,3.021,.393,.028,.517,'剧场纱网')
            rod((-s*1.291,-.076,3.53),(-s*1.291,-.485,3.53),.051,'浅色面板')
            rod((-s*1.291,-.455,3.283),(-s*1.291,-.455,3.53),.115,'浅色面板')
            ball(-s*1.291,-.456,3.303,.109,.113,.103,'剧场电声',10)
        for j in range(6):
            y=9.702-3.29*j
            panelwall(s*W,y,3.288,7.564,15.128,-s*pi/2,'剧场枫木' if j%2 else '剧场胡桃',[(0.,5.062,10.664)] if j%2 else [])
            box(s*(W-.026),y,3.3,3.271,.113,6.6,'剧场胡桃',-s*pi/2)
        box(s*W,7.693,7.664,.201,31.971,15.208,'剧场胡桃')
        light('灯带漫反射',(s*12.276,19.074,7.0),(s*12.26,20.34,5.93),4.574,5.712,635,(1,.73,.54))
        light('侧墙洗墙',(s*16.026,12.19,9.742),(s*17.48,15.09,6.01),5.702,1.42,1305,(1,.733,.501))
        light('亮顶漫反射',(s*8.172,15.356,8.672),(s*7.93,17.7,11.013),11.787,3.823,2310,(1,.943,.896))
    for j in range(9):
        y=18.63-3.147*j
        z=12.329+.319*j
        # Segmented, shallow convex fronts, with four-light clusters and return-air discs.
        vs=[];fs=[]
        for i in range(61):
            x=(i-30)*.638;dy=.00326*x*x
            zh=z-.00087*x*x
            for u,v in [(-1.596,0),(1.596,0),(1.596,.341),(-1.596,.341)]:
                vs.append((x,y+u-dy,zh+v))
            if i:
                for k in range(4):
                    a,b=(i-1)*4,i*4;t=(k+1)%4
                    fs.append((a+k,a+t,b+t,b+k))
        fs.extend([(3,2,1,0),(240,241,242,243)])
        mesh(vs,fs,'浅色面板')
        for i in range(-4,5):
            x=i*4.145;yy=y-.341-.00326*x*x;zz=z-.00087*x*x
            for u,v in ((-.238,-.25),(-.238,.25),(.238,-.25),(.238,.25)):
                rod((x+u,yy+v,zz-.033),(x+u,yy+v,zz+.02),.089,'剧场铝件',10)
                rod((x+u,yy+v,zz-.043),(x+u,yy+v,zz-.034),.057,'剧场雾灯',10)
            rx=x+1.32;rz=z-.00087*rx*rx
            for k in range(4):
                rod((rx,yy,rz-.014-k*.011),(rx,yy,rz-.002-k*.011),.197-.039*k,'剧场铝件' if k%2==0 else '浅色面板',14)
        if j%2==0:
            light('厅顶面光',(0,y,10.938+.351*j),(0,y-.5,0),27.231,4.824,7558,(1,.871,.762))
            if j>=2:light('反射亮顶',(0,y,9.81+.31*j),(0,y+.3,12.44+.337*j),27.083,4.601,3101,(1,.852,.791))
    box(0,7.65,15.471,38.278,32.176,.176,'浅色面板')
    for j in range(-15,16):box(1.223*j,-8.364,7.641,1.218,.236,15.126,'剧场胡桃' if j%2 else '剧场枫木')
    box(0,-8.202,8.376,11.964,.181,2.484,'剧场电声')
    for j in range(-3,4):
        box(j*1.7,-8.102,8.395,1.634,.037,2.341,'glass')
    for s in (-1,1):
        box(12.705*s,-8.232,6.868,2.686,.28,2.864,'剧场胡桃')
        for u in (-1,1):
            box(12.705*s+u*.604,-8.067,6.739,1.189,.125,2.571,'剧场红木')
            box(12.705*s+u*.11,-7.988,6.483,.038,.049,.424,'剧场铝件')

def cushion(w,h,depth,y,z,mat,tilt=.113,flat=False):
    """Soft welted cushions use a convex rounded-rectangle profile."""
    n=32;v=[];f=[]
    for m,(dy,fac) in enumerate(((-.5,.72),(-.434,.939),(-.253,1.),(.23,1.),(.43,.947),(.5,.711))):
        for i in range(n):
            a=tau*i/n
            u=fac*copysign(abs(cos(a))**.274,cos(a))*w*.5
            t=fac*copysign(abs(sin(a))**.274,sin(a))*h*.5
            o=depth*dy
            if flat:v.append((u,y-t,z+o))
            else:v.append((u,y+o-t*tilt+u*u*.325,z+t))
            if m:
                j=(i+1)%n
                f.append(((m-1)*n+i,m*n+i,m*n+j,(m-1)*n+j))
    f.extend([tuple(range(n)),tuple(reversed(range(5*n,6*n)))])
    mesh(v,f,mat)

def chair_mesh(vip):
    flush()
    old=kit.T;kit.T=Matrix.Identity(4)
    w=.789 if vip else .544
    fabric='首排软包' if vip else '座椅织物'
    body='首排软包' if vip else '座椅侧布'
    arm='首排软包' if vip else '剧场电声'
    box(0,.02,.044,w*.88,.426,.084,'剧场电声')
    box(0,.026,.226,.121,.334,.414,'黑钢架')
    cushion(w-.016,.466,.139,.069,.431,body,flat=True)
    cushion(w-.035,.524,.129,.059,.506,fabric,flat=True)
    cushion(w,.778,.131,-.193,.804,body)
    cushion(w-.009,.66,.123,-.106,.817,fabric)
    # Upholstered head caps, piping and a small flush row marker.
    cushion(w+.011,.209,.221,-.179,1.074,fabric)
    if not vip:
        for u in [-1,1]:
            beam((u*w*.407,-.199,.985),(u*w*.407,-.133,.523),.007,.007,'酒红嵌线')
        box(0,-.262,.846,.068,.012,.029,'号码牌')
    for s in (-1,1):
        x=(w*.5+.023)*s
        box(x,-.061,.351,.047,.204,.642,'黑钢架')
        box(x,.023,.65,.067,.516,.066,arm)
        box(x,.021,.687,.054,.479,.013,'剧场红木' if not vip else '首排软包')
        rod((x-.036,-.02,.393),(x+.036,-.02,.393),.042,'剧场铝件',9)
        if vip:cushion(.109,.597,.189,.081,.672,fabric,flat=True)
    flush()
    obj=kit.col.objects[-1];data=obj.data
    data.name='博雅软座 · '+('首排' if vip else '观众')
    for face in data.polygons:
        if data.materials[face.material_index].name in {fabric,body} and face.index<900:face.use_smooth=True
    bpy.data.objects.remove(obj,do_unlink=True)
    kit.T=old
    return data

def curve(x):return x*x*.00637

def riser(y0,y1,height):
    verts=[];faces=[]
    for n in range(65):
        x=(n-32)*.588
        for y,z in ((y0,0),(y1,0),(y1,height),(y0,height)):verts.append((x,y+curve(x),z))
        if n:
            a=(n-1)*4;b=n*4
            for j in range(4):
                k=(j+1)%4
                faces.append((a+j,a+k,b+k,b+j))
    faces.extend([(3,2,1,0),(256,257,258,259)])
    mesh(verts,faces,'剧场灰毯')

def seating():
    group('博雅礼堂｜弧形阶台、座椅及首排席桌')
    kit.col['参考']='川观全景可见首排米色嘉宾席、扇形红色观众席。侧后区长度、排距及座位数量均推定，不代表实际核定容量。'
    vip=chair_mesh(True);red=chair_mesh(False)
    def place(data,x,y,z,fid):
        o=bpy.data.objects.new(fid,data);link(o)
        o.matrix_world=kit.T@Matrix.Translation((x,y+curve(x),z))@Matrix.Rotation(atan(.01274*x),4,'Z')
    for i in range(-12,13):
        x=i*.927
        place(vip,x,14.202,.067,'博雅 · 首排')
        with local(x,14.202+curve(x),.066,atan(.01274*x)):
            box(0,.685,.728,.919,.563,.073,'剧场枫木')
            for s in (-1,1):box(s*.408,.681,.344,.049,.515,.693,'剧场胡桃')
            box(0,.937,.383,.832,.052,.607,'剧场胡桃')
            box(-.238,.851,.847,.243,.033,.167,'桌卡')
            box(.024,.631,.766,.209,.297,.005,'签字纸',.076*sin(i))
            rod((.158,.539,.773),(.162,.689,.773),.006,'剧场电声',7)
            rod((.296,.805,.764),(.296,.805,.918),.043,'white',12)
            rod((.296,.805,.918),(.296,.805,.929),.05,'white',12)
    y=12.636;z=.184
    for j in range(19):
        depth=1.013 if j!=10 else 2.071
        z+=.213 if j<6 else .279 if j<12 else .329
        riser(y-depth+.532,y+.532,z)
        # Curved cross aisle after row 11. The centre seating block is continuous.
        for i in range(-11,12):place(red,.632*i,y,z,'博雅 · 第%02d排'%(j+2))
        for side in (-1,1):
            for i in range(14):place(red,side*(8.976+i*.632),y,z,'博雅 · 第%02d排'%(j+2))
            for x in (8.001*side,18.207*side):
                a=atan(.01274*x)
                with local(x,y+curve(x),z,a):
                    box(0,.533,-.078,1.204,.042,.023,'剧场铝件')
                    box(.473*side,.569,-.087,.119,.032,.041,'通道灯')
                    box(0,.652,-.148,1.204,.246,.057,'剧场灰毯')
        y-=depth
    # Flat return behind last row, following the full curved edge.
    v=[];f=[]
    for i in range(65):
        x=(i-32)*.588
        v.extend([(x,-8.338,z),(x,y+.532+curve(x),z)])
        if i:f.append((2*i-2,2*i,2*i+1,2*i-1))
    mesh(v,f,'剧场灰毯')

def theatre():
    flush();finish()
    with local(*anchor('hall'),.68,A):
        clear_shell()
        with local(0,-5.2):
            stage()
            arch()
            seating()
    flush()

def rebuild_boya():
    """For editing only the unmodified v30 .blend. Use build() when generating from scratch."""
    groups=[c for c in list(bpy.context.scene.collection.children) if c.name.startswith(('博雅礼堂｜台口木饰面','博雅礼堂｜红色观众席'))]
    assert len(groups)==2,'Expected the two old v30 interior collections only.'
    for c in groups:
        for o in list(c.objects):bpy.data.objects.remove(o,do_unlink=True)
        bpy.data.collections.remove(c)
    theatre()

def signup():
    group('06 化院家园酒店｜一层大堂 · 临时报到用品（推定）')
    kit.col['布置说明']='赛事报到地点有公开通知。报到牌、资料袋、签字笔、台面布置及颜色为场景推定。'
    # Work relative to the already modelled countertop. Avoid both monitor bases.
    with local(0,-3.412,1.4855):
        box(0,-.117,.012,.728,.156,.024,'号码牌')
        box(0,-.117,.147,.684,.025,.246,'桌卡')
        box(0,-.132,.239,.629,.003,.003,'号码牌')
        box(0,-.132,.054,.629,.003,.003,'号码牌')
        sign('报 到 处',0,-.136,.146,.14,'签字纸')
        for s in (-1,1):
            # Blank ruled forms. No identities, phone numbers, logos or event-specific data.
            with local(.888*s,-.052,0,-s*.117):
                box(0,0,.009,.398,.474,.018,'墨蓝')
                box(0,0,.021,.296,.389,.006,'签字纸')
                box(0,.192,.029,.117,.035,.01,'steel')
                for i in range(10):
                    box(0,-.152+.031*i,.0244,.251,.0009,.0008,'dark')
                for i in (-.125,-.091,-.021,.045,.125):
                    box(i,-.012,.0244,.0009,.28,.0008,'dark')
                rod((.17,-.105,.026),(.168,.053,.026),.007,'桌角')
                rod((.168,.025,.026),(.168,.031,.026),.008,'号码牌')
            # Stacks of kraft document envelopes and badge inserts.
            for j in range(6):
                with local(s*2.39,.209,j*.016,-s*(.10+.023*cos(j*2))):
                    box(0,0,.008,.352,.249,.016,'号码牌')
                    box(0,0,.0165,.302,.214,.001,'签字纸')
                    box(-.136,0,.0175,.015,.209,.001,'墨蓝')
            with local(s*.589,.394):
                rod((0,0,0),(0,0,.116),.044,'桌角',14)
                for i in range(5):
                    a=i*2.5
                    rod((.025*cos(a),.025*sin(a),.116),(.039*cos(a),.039*sin(a),.162+.009*sin(a)),.005,'墨蓝',7)
            x=1.63*s
            # Monitor foot surrounding the existing pedestal, and a slotted rear cover.
            for d in (-1,1):
                box(x+.121*d,.344,.014,.12,.225,.028,'黑钢架')
                box(x,.344+.085*d,.014,.122,.055,.028,'黑钢架')
            box(x,.265,.455,.475,.042,.27,'黑钢架')
            for j in range(27):
                box(x+(j-13)*.014,.239,.541,.006,.008,.037,'dark')
            box(x,.239,.43,.082,.007,.018,'steel')
            for a,b in [((x,.279,.33),(x+s*.092,.219,.112)),((x+s*.092,.219,.112),(x+s*.12,.28,.038)),((x+s*.12,.28,.038),(x+s*.15,.527,.008))]:
                rod(a,b,.005,'black',6)

def build():
    theatre()
    with local(*anchor('hotel'),a=pi/2):
        with local(0,-1.12):
            signup()
    flush()

def shots():
    """Camera and look-at in metres, followed by horizontal 36 mm gate focal length."""
    def point(p):
        x,y,z=p;y-=5.2
        return (round(anchor('hall')[0]+x*cos(A)-y*sin(A),4),round(anchor('hall')[1]+x*sin(A)+y*cos(A),4),round(.68+z,4))
    for a,b,f in [((0,-.2,6.78),(0,20,4.61),17.75),((-8,3,5.4),(1,21,4.1),20),((7,19.7,2.4),(-1.8,2,4),22),((2.3,9.6,3.15),(0,21,4.1),18)]:
        yield point(a),point(b),f
    x,y=anchor('hotel')
    yield (x+9.08,y+.43,1.82),(x+2.25,y-.11,1.74),26
    yield (x+6.2,y-1.49,2.11),(x+4.52,y+.05,1.57),40
    yield (x-18.84,y+3.85,3.463),(x-11.39,y+5.09,1.99),21
