"""8 号楼。平面取校园图，标高取物业表。F/E 山墙、连廊以校方正照为准。"""
from kit import *
import kit,architecture as A
R=random.Random(893)
B='博学面砖'
def brick_shader(name):
    # bond in metres. Project each wall onto its dominant vertical plane.
    b=M[name];nt=b.node_tree;n=nt.nodes;link=nt.links.new
    def node(t,x,y):
        f=n.new('ShaderNode'+t);f.location=(x,y);return f
    geo=node('NewGeometry',-1650,-480)
    sep=node('SeparateXYZ',-1450,-460);link(geo.outputs['Position'],sep.inputs[0])
    vec=node('CombineXYZ',-1070,-480)
    add=node('Math',-1240,-460);add.operation='ADD'
    for k in (0,1):link(sep.outputs[k],add.inputs[k])
    link(add.outputs[0],vec.inputs[0]);link(sep.outputs[2],vec.inputs[1])
    f=node('TexBrick',-815,-460);link(vec.outputs[0],f.inputs[0])
    for j,v in [('Scale',1.),('Mortar Size',.0032),('Mortar Smooth',.28),('Brick Width',.244),('Row Height',.066)]:f.inputs[j].default_value=v
    for i in (1,2,3):
        f.inputs[i].default_value=[(.74 if i==1 else 1.21)*v if i<3 else v*.69+.16 for v in b.diffuse_color[:3]]+[1.]
    mix=node('MixRGB',-415,420);mix.inputs[0].default_value=.7
    link(n.get('Color Ramp').outputs[0],mix.inputs[1]);link(f.outputs[0],mix.inputs[2])
    link(mix.outputs[0],n.get('Principled BSDF').inputs['Base Color'])
    link(f.outputs['Fac'],n.get('Bump').inputs['Height']);n.get('Bump').invert=True
def pane(x,y,z,w,h,idx):
    box(x,y,z,w,.108,h,'dark')
    for i in range(4):
        u=x+(i-1.5)*w/4
        m=R.choice(['oxglass','haze','glass','blueglass','oxglass'])
        box(u,y-.075,z+h*.35,w*.25-.061,.052,h*.3-.064,m)
        if (idx*17+i*31)%23==0:
            box(u,y-.22,z-h*.15,w*.25-.079,.056,h*.7-.08,'blueglass',-.39)
        else:box(u,y-.074,z-h*.15,w*.25-.061,.056,h*.7-.077,'shadowpane' if R.random()<.3 else m)
    box(x,y-.099,z-h/2,w+.16,.39,.09,'concrete')
def endwall(d,h,code,levels,top):
    box(0,0,h/2,d,.45,h,B)
    strip=.148*d
    box(0,-.234,h*.487,strip+.17,.041,h*.968,'white')
    z=0
    for k,dh in enumerate(levels):
        if k==0:
            pane(0,-.32,z+dh*.416,strip*.65,dh*.75,10)
            box(0,-.72,dh*.86,strip+.14,1.15,.154,'white')
        else:pane(0,-.32,z+dh*.48,strip,dh*.602,k+12)
        z+=dh
        box(0,-.24,z,d,.043,.046,'ivory')
    box(0,-.085,h-.036,d+.14,.52,.085,'aluminium')
    sign(code,d*.304,-.29,h-1.73,1.71,'white')
    if top in ('四川','化院'):
        for s in (-1,1):
            box(d*.458*s,-.331,h*.49,.173,.17,h*.98,'ivory')
            for i in range(10):
                box(d*.458*s,-.358,1.14+i*2.452,.193,.19,.074,'steel')
    if top:
        for i,ch in enumerate(top):
            x=(i-.5)*d*.51 if len(top)>1 else 0
            sign(ch,x,1,h+1.87,4.72,'朱漆')
            for s in (-1,1):
                box(x+s,1.2,h+.17,.091,.12,2.71,'steel')
                beam((x+s,1.2,h+1.36),(x+s,3,h-1.02),.08,.087,'steel')
def block(code,x,y,yaw,length,depth,bend=0):
    levels=[4.8 if code=='A' else 5.8]+[4.5]*(3 if code in 'ABC' else 4)
    theory=code in 'EF'
    group('08 博学楼 '+code+(' · 理论课教室' if theory else ' · 实践实训'))
    kit.col['参考层高 m']=' + '.join(map(str,levels))
    kit.col['资料']='物业 §1.2.1，学校博学楼正照、球场 D 区侧照、航拍。外窗分格按照片估算。'
    h=sum(levels)+1.28
    count=round(length/4.19)
    def pt(t,side):
        a=t*bend
        if bend:return (length*sin(a)/bend-side*sin(a),length*(1-cos(a))/bend+side*cos(a))
        return t*length,side
    with local(x,y,.21,yaw):
        for j in range(count):
            start=j/count;finish=(j+1)/count
            p,q=pt(start,0),pt(finish,0)
            angle=atan2(q[1]-p[1],q[0]-p[0])
            z=0
            for k,dh in enumerate(levels+[1.28]):
                if k<len(levels):
                    with local((p[0]+q[0])/2,(p[1]+q[1])/2,z-.1,angle):
                        box(0,0,0,(length+depth*abs(bend)/2)/count+.04,depth,.205,'tile' if k else 'granite')
                for s in (-1,1):
                    p1,q1=pt(start,s*depth/2),pt(finish,s*depth/2)
                    pitch=hypot(q1[0]-p1[0],q1[1]-p1[1])
                    inward=theory and (s==1 if code=='F' else s==-1)
                    with local((p1[0]+q1[0])/2,(p1[1]+q1[1])/2,z,angle+(pi if s>0 else 0)):
                        if k==len(levels):
                            box(0,0,dh/2,pitch+.09,.43,dh,B)
                            box(0,0,dh-.03,pitch+.09,.56,.086,'aluminium')
                            continue
                        if j in (0,count-1) and not inward:
                            box(0,0,dh/2,pitch+.05,.46,dh,B)
                        else:
                            m=B if inward else 'white'
                            dist=1.65 if inward else .43
                            if not (inward and k==0 and j in (8,9,10,11)):
                                box(0,dist,.47,pitch+.09,.32,.94,m)
                                box(0,dist,dh-.45,pitch+.07,.32,.92,m)
                                pane(0,dist-.18,dh*.5,pitch-.29,dh-1.77,j+13*k)
                            box(-pitch/2,dist*.5,dh/2,.69 if inward or j%3==0 else .28,dist+.47,dh,B if inward or j%3==0 else 'white')
                            if not inward:
                                box(0,-.15,dh-.15,pitch,.51,.24,'white')
                                for u in (-.38,.38):
                                    box(u*pitch,-.25,.51,.062,.046,.85,'dark')
                                box(0,-.25,.89,pitch,.082,.076,'dark')
                        box(0,-.236,dh,pitch,.05,.047,'tile')
                z+=dh
            box((p[0]+q[0])/2,(p[1]+q[1])/2,h-1.38,(length+depth*abs(bend)/2)/count+.06,depth,.21,'roofmem',angle)
        for t in (0,1):
            top=({'F':'四川','E':'化院'}.get(code,'') if t else {'D':'博','E':'学','F':'楼'}.get(code,''))
            with local(*pt(t,0),0,bend*t+(pi/2 if t else -pi/2)):endwall(depth,h,code,levels,top)
        with local(*pt(.47,0),0,bend*.47):
            A.desks('study') if theory else A.labs('lab')
            if not bend:A.roofplant(length*.91,depth-.48,h-1.26,'lab')
def cross():
    group('08 EF · 北侧挑空梯廊')
    kit.col['参考层高 m']='5.80 + 4 × 4.50'
    x,y=anchor('E');q,t=anchor('F')
    gap=q-x-23
    with local((x+q)/2,y+12,.21):
        for k,z in enumerate([5.8,10.3,14.8,19.3,23.8]):
            for side in [-1,1]:
                box(side*(12+gap/2)*.5,0,z-.24,gap/2-11.95,10,.48,'white')
                for j in [-1,1]:
                    box(side*(12+gap/2)*.5,j*4.80,z+.52,gap/2-11.95,.18,1.04,'white')
        for x in [-12,-6,0,6,12]:
            for y in [-5,5]:
                box(x,y,12.14,.44,.57,24.28,'white')
                box(x,y,24.45,.53,.68,.34,'white')
        for y in [-5,5]:
            for z in [23.3,24.46]:box(0,y,z,24.51,.62,.44,'white')
        box(7.32,4.62,11.5,2.76,.32,23,'white')
        for k,z in enumerate([5.8,10.3,14.8,19.3,23.8]):
            for s in [-1,1]:
                box(0,s*3.9,z-.24,26.4,2.31,.48,'white')
                box(9.65,0,z-.24,7.67,6,.48,'white') if s==1 else box(-10.6,0,z-.24,4.6,6,.48,'white')
                if k==4:continue
                box(0,s*4.81,z+.21,25,.22,.78,'dark')
                box(0,s*4.81,z+1,25,.071,.08,'steel')
                for j in range(-65,66):box(j*.18,s*4.81,z+.79,.039,.047,.42,'steel')
            if k==4:
                box(0,0,z-.26,25.42,5.7,.53,'white')
                continue
            rise=4.5 if k else 5.8
            for s in [-1,1]:
                for j in range(16):
                    x=(j+.5)*.36-5.76;zz=z-rise*.5+s*(j+1)*rise/32
                    box(x,s*1.44,zz-.114,.374,2.87,.227,'white')
                    box(x,s*2.82,zz+.45,.053,.05,1.07,'steel')
                for dz,w,c in [(-.34,.33,'white'),(.96,.078,'steel')]:
                    beam((-5.76,s*2.82,z-rise*.5+dz),(0,s*2.82,z-rise*.5+s*rise/2+dz),.127,w,c)
            box(-6.88,0,z-rise*.5-.13,2.48,5.48,.26,'white')
            box(.9,0,z-.13,1.8,5.6,.26,'white')
        box(0,0,.028,24,40,.16,'tile')
        for j in range(9):box(0,21.45-j*.58,-.156+.085*j,34.74-j*.59,.61,.183,'granite')
        box(0,12.37,.242,25.7,9.5,.748,'tile')
        for s in (-1,1):
            for j in range(6):
                if j in (0,3,5):
                    u=s*(13.25+.57*j);v=10.92+j*.82
                    for q in range(270):
                        a=q*2.399;h=R.uniform(-1,1);r=(1-h*h)**.5*(.71+.051*j)
                        ball(u+cos(a)*r,v+sin(a)*r,1.41+h*1.37,.178,.173,.175,R.choice(['green','bushleaf','bushleaf']),6)
                box(s*(13.3+j*.32),16.48+j*.53,-.07,.51,.47,.39,'tile')
def remap(old,new,base):
    flush()
    col=kit.col;col['参考层高 m']=' + '.join(map(str,new))
    def scale(v):
        return np.interp(v,np.cumsum([-100,100+base]+old+[100]),np.cumsum([-100,100+base]+new+[100]))
    for o in col.objects:
        if o.type=='FONT':o.location.z=float(scale(o.location.z))
        elif o.type=='MESH':
            v=o.data.vertices
            a=np.empty(3*len(v),dtype='f');v.foreach_get('co',a)
            a[2::3]=scale(a[2::3]);v.foreach_set('co',a);o.data.update()
def build():
    mat(B,'96625b',.72,texture='brick');brick_shader(B)
    mat('朱漆','bc2111',.63,.014,.14)
    for a in [('A',*xy(478,663),0,69.9,18.87),('B',*xy(466,604),0,69.1,17.9),('C',*xy(472,549),0,70.7,21.3),
              ('D',*xy(597,499),1.46,62,20.97,1.03),
              ('G',*xy(794,512),0,60.16,18.675),('H',*xy(816,568),0,61.79,18.42)]:block(*a)
    for code in 'EF':
        x,y=anchor(code)
        block(code,x,y-29.62,pi/2,59.24,23)
    A.gallery();remap([4.22]*2,[4.8,4.5],0)
    cross()
    A.hall();remap([5.2]*3,[6,5.5,4.6],.68)

