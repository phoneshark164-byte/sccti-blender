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
def west_stair(code,d,h,levels):
    # Looking east at 00:12, the open bay occupies the outside half of each
    # end (A on the right, C on the left). The hidden return is inferred.
    hand=1 if code=='A' else -1
    edge=d/2-.53
    def wall(x1,x2,y,th,z,dz,m=B):
        box(hand*(x1+x2)/2,y,z,(x2-x1),th,dz,m)
    wall(-d/2,.44,0,.45,h/2,h)
    wall(edge,d/2,0,.47,h/2,h)
    wall(1.98,edge,3.89,.26,h/2,h,'shadowpane')
    wall(.30,.52,1.96,3.93,h/2,h)
    wall(edge,d/2,1.96,3.93,h/2,h)
    wall(.44,edge,0,.42,h-.46,.92)
    wall(-d/2,d/2,-.03,.54,h-.032,.09,'aluminium')
    z=0
    a=1.98;b=edge-1.47
    for k,dh in enumerate(levels):
        pane(-hand*.93,-.326,z+.48*dh,1.85,dh*.55,k+11)
        if code=='C':pane(-hand*.383*d,-.33,z+.48*dh,1.21,dh*.49,15+k)
        # Each full landing opens onto the next floor behind the rear wall.
        if not k:wall(.42,a,2.16,4.16,.045,.09,'granite')
        wall(.42,a,2.16,4.16,z+dh-.112,.224,'tile')
        wall(.52,a,3.89,.26,z+(dh+2.46)*.5,dh-2.46,'granite')
        wall(b,edge,1.93,3.71,z+dh*.5-.112,.224,'tile')
        for rear in (1,0):
            start,finish,base,y=(a,b,z,2.86) if rear else (b,a,z+dh*.5,1.02)
            num=round(dh/.325)
            step=(finish-start)/num
            for i in range(num):
                zz=base+dh*.5*(i+1)/num
                box(hand*(start+step*(i+.5)),y,zz-.104,abs(step)+.006,1.78,.208,'tile')
            for offset in (-.87,.87):
                def p(x,rise,lift=0):return (hand*x,y+offset,base+rise+lift)
                beam(p(start,0,-.141),p(finish,dh*.5,-.141),.19,.291,'granite')
                beam(p(start,0,.49),p(finish,dh*.5,.49),.19,1.064,B)
                beam(p(start,0,1.035),p(finish,dh*.5,1.035),.213,.055,'granite')
        wall(.42,a,.15,.23,z+dh+.388,1.105)
        wall(b,edge,.15,.23,z+dh*.5+.388,1.105)
        z+=dh
        wall(-d/2,.46,-.236,.039,z,.04,'ivory')
    sign(code,-hand*d*.296,-.29,h-1.72,1.59,'white')

def ribs(code,length,depth,levels,side):
    # The aerial shows repeated *vertical* fins in front of a recessed brick
    # frame. The lake side of A is particularly clear in school photo 85361.
    layout={'A':(18,), 'B':(15,), 'C':(5,3,3,3), 'G':(11,), 'H':(11,), 'E':(7,), 'F':(7,)}
    runs=layout[code]
    spacing={'A':2.63,'B':2.74,'C':2.51,'G':3.27,'H':3.27,'E':2.85,'F':2.85}[code]
    gap=2.41 if code=='C' else 0.
    cursor=(length-(sum(runs)-1)*spacing-(len(runs)-1)*gap)/2
    front=side*(depth*.5+.28)
    lo=levels[0]-.08
    hi=sum(levels)-.44
    for run in runs:
        for i in range(run):
            x=cursor+i*spacing
            box(x,front,(lo+hi)*.5,.96 if code in 'ABC' else .88,1.15,hi-lo,'white')
            box(x,front+side*.58,(lo+hi)*.5,.965 if code in 'ABC' else .885,.04,hi-lo,'ivory')
            box(x,front,hi+.66,.89,1.14,1.34,B)
            box(x,front,lo-.127,1.,1.18,.25,'clay')
        cursor+=run*spacing+gap
    box(length/2,front,hi+1.485,length-.16,1.22,.37,B)
    box(length/2,front,hi+1.68,length,1.26,.085,'aluminium')

def endwall(d,h,code,levels,top,end):
    if code in 'AC' and not end:
        west_stair(code,d,h,levels)
        return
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
    # White letter to the left of the opening on A/B/C's ring end.
    sign(code,d*(-.278 if code in 'ABC' and end else .304),-.29,h-1.73,1.71,'white')
    if code in 'ABCDGH':
        for j in (-1,1):box(j*(d*.5-.30),-.321,h*.5,.51,.32,h,B)
        box(0,-.32,h-.311,d,.32,.622,B)
    if code=='D':
        box(-.29,-.571,h*.464,.306,.327,h*.924,B)
        if not end:
            for j in (-1,1):
                z=0.
                for k,dh in enumerate(levels):
                    pane(j*3.14,-.34,z+dh*.481,1.74,dh*.566,3+k)
                    z+=dh
    if top in ('四川','化院'):
        for s in (-1,1):
            box(d*.458*s,-.331,h*.49,.173,.17,h*.98,'ivory')
            for i in range(10):
                box(d*.458*s,-.358,1.14+i*2.452,.193,.19,.074,'steel')
    if top:
        for i,ch in enumerate(top):
            x=(i-.5)*d*.51 if len(top)>1 else 0
            sign(ch,x,1,h+1.87,4.72,'朱漆')
            kit.col.objects[-1]['博学屋顶字面']='北' if end else '南'
            for s in (-1,1):
                box(x+s,1.2,h+.17,.091,.12,2.71,'steel')
                beam((x+s,1.2,h+1.36),(x+s,3,h-1.02),.08,.087,'steel')
def block(code,x,y,yaw,length,depth,bend=0):
    levels=[4.8 if code=='A' else 5.8]+[4.5]*(3 if code in 'ABC' else 4)
    theory=code in 'EF'
    group('08 博学楼 '+code+(' · 理论课教室' if theory else ' · 实践实训'))
    kit.col['参考层高 m']=' + '.join(map(str,levels))
    kit.col['资料']='物业 §1.2.1，校图 85361、85401、87941 和航拍 00:03、00:07、00:12、00:19。外窗分格、梯跑、竖肋按照片估算。'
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
                stairbay=code in 'AC' and j==0
                if stairbay:
                    # The true switchback stair occupies the outer half of the first bay.
                    hand=1 if code=='A' else -1
                    width=depth/2+.42
                    box(length/count*.5,hand*(depth-width)*.5,z-.11,length/count+.008,width,.22,
                        'roofmem' if k==len(levels) else ('tile' if k else 'granite'))
                    if not k:
                        box(length/count*.5,-hand*width*.5,z-.11,length/count+.016,depth-width,.22,'granite')
                elif k<len(levels):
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
                            m='white' if code=='D' else (B if inward or k else 'concrete')
                            dist=1.65 if inward else .43
                            if not (inward and k==0 and j in (8,9,10,11)):
                                box(0,dist,.47,pitch+.09,.32,.94,m)
                                box(0,dist,dh-.45,pitch+.07,.32,.92,m)
                                pane(0,dist-.18,dh*.5,pitch-.29,dh-1.77,j+13*k)
                            if code=='D':
                                # 87941: grouped dark mullions in inset white curved spandrels.
                                box(-pitch*.5,.22,dh*.5,.32,.52,dh-.07,'dark' if j%3 else 'ivory')
                                box(0,.06,dh-.154,pitch+.047,.62,.285,B if k==len(levels)-1 else 'ivory')
                                for f in range(6):
                                    box(0,-.247,.47+.113*f,pitch+.047,.142,.069,'dark')
                                for f in (-.43,.43):box(f*pitch,-.202,.67,.059,.197,.78,'steel')
                            else:
                                box(-pitch/2,dist*.5,dh/2,.69 if inward else .39,dist+.47,dh,
                                    B if inward or k else 'granite')
                                if not inward and k:
                                    for f in range(5):box(0,-.056,.51+.089*f,pitch-.31,.083,.051,'steel')
                                    box(0,-.08,.948,pitch-.18,.173,.082,'dark')
                        box(0,-.236,dh,pitch,.05,.047,'tile')
                z+=dh
            if not stairbay:box((p[0]+q[0])/2,(p[1]+q[1])/2,h-1.38,(length+depth*abs(bend)/2)/count+.06,depth,.21,'roofmem',angle)
        if not bend:
            for side in (-1,1):
                if theory and (side==1 if code=='F' else side==-1):continue
                ribs(code,length,depth,levels,side)
        for t in (0,1):
            top=({'F':'四川','E':'化院'}.get(code,'') if t else {'D':'博','E':'学','F':'楼'}.get(code,''))
            with local(*pt(t,0),0,bend*t+(pi/2 if t else -pi/2)):endwall(depth,h,code,levels,top,t)
        with local(*pt(.47,0),0,bend*.47):
            A.desks('study') if theory else A.labs('lab')
            if not bend:A.roofplant(length*.91,depth-.48,h-1.26,'lab')
def cross():
    group('08 EF · 北侧挑空梯廊')
    kit.col['参考层高 m']='5.80 + 4 × 4.50'
    kit.col['接路依据']='校方博学楼北面照 85401 可辨入口前硬地。外沿收口、接坡与分缝为估算，北环线与斑马线沿用原位。'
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
        # 85401. Join the lowest tread to the sidewalk corresponding to the
        # crossing on the north approach. The crossing and road are in siteplan.
        # The narrow end sits on the walk, clear of the curved asphalt edge.
        def apron(t,s):
            return (s*(17.36-3.02*t),21.57+8.10*t,-.139-.047*t)
        slab=[apron(0,-1),apron(0,1),apron(1,1),apron(1,-1)]
        mesh(slab+[(a,b,c-.106) for a,b,c in slab],
             [(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],'tile')
        for side in (-1,1):
            beam(apron(0,side),apron(1,side),.158,.019,'granite')
        for i in range(1,8):
            beam(apron(i/8,-1),apron(i/8,1),.013,.005,'granite')
        for i in range(-6,7):
            beam(apron(0,i/7),apron(1,i/7),.012,.005,'granite')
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

