"""护国一期 • 物业明细表 §1.2.1，航拍 7528014336875334963，寝室篇 7626397742453758321。"""
from kit import *
import kit,rooms
R=random.Random(6021)
B='宿舍红砖'
def door():
    box(0,0,1.69,1.17,.15,3.38,'dark')
    box(0,-.091,1.26,1.03,.07,2.42,'暖灰门')
    box(0,-.09,2.91,1.02,.065,.65,'haze')
    box(.37,-.145,1.18,.086,.072,.27,'steel')
    box(.29,-.185,1.21,.22,.066,.038,'aluminium')

def half(x,cw,m,sample,detail=False):
    with local(x,0):
        if sample:
            rooms.suite(cw,m==1,detail)
        else:
            box(0,1.81,1.7,cw,.115,3.4,'寝室乳胶漆')
            box(.19*m,1.741,1.395,1.81,.079,2.79,'dark')
            for i in [-1,1]:
                box(.19*m+.439*i,1.682,1.39,.817,.036,2.67,R.choice(['glass','oxglass','shadowpane','shadowpane','blueglass']))
            box(.19*m,1.63,2.36,1.88,.079,.058,'dark')
            box(-m*(cw/2-.585),1.02,1.73,1.04,1.43,3.32,'寝室乳胶漆')
            if R.random()<.21:box(.536*m,1.545,1.351,.62,.05,2.569,'青帘')
        if not sample and R.random()<.51:
            box(-m*(cw/2-.49),.72,2.52,.89,.44,.67,'aluminium')
            box(-m*(cw/2-.49),.487,2.52,.78,.05,.57,'granite')
            for k in range(5):box(-m*(cw/2-.49),.445,2.33+.093*k,.82,.04,.024,'white')
        box(0,.23,1.19,cw,.074,.068,'steel')
        for j in range(19):box((j-9)*cw/19,.23,.81,.03,.039,.74,'dark')
        if not sample and R.random()<.51:
            box(.23,.94,2.94,1.97,.04,.05,'steel')
            for i in range(R.randint(1,3)):
                a=R.uniform(-.24,.24)
                c=R.choice(['mint','white','blue','apricot','curtain','dark'])
                with local(-.33+.51*i,.96,2.47,a):
                    box(0,0,0,.48,.043,.76,c)
                    for s in [-1,1]:box(.276*s,0,.21,.17,.048,.22,c,.19*s)
        elif not sample and R.random()<.13:
            box(.18*m,.18,.97,.89,.057,.55,R.choice(['ivory','mint','blue']))

def wing(w,d,count,num,stair,show_num):
    h=21.6
    box(0,0,-.09,w,d,.22,'granite')
    for k in range(6):
        z=3.6*k
        box(0,0,z+3.5,w,d,.2,'tile')
        box(0,0,z+.032,w,2.21,.048,'寝室地砖')
        box(0,0,z+3.217,w,2.21,.044,'寝室乳胶漆')
        for j in (-1,1):
            box(0,j*.994,z+.068,w,.196,.029,'granite')
            box(0,j*1.164,z+.158,w,.126,.257,'granite')
        for j in range(8):
            x=(j-3.5)*w/8
            box(x,0,z+3.176,.593,.59,.067,'白灯管')
            if k==2 and num==1 and stair:rooms.lamp(x,0,z+3.124,48,1.41,(.979,.99,1))
        for s in (-1,1):
            with local(0,s*d/2,z,pi if s==1 else 0):
                gap=3.28 if stair else 0
                cw=(w-gap)/count
                box(0,.07,.278,w,.27,.59,B)
                box(0,.07,3.285,w,.28,.636,B)
                for i in range(count):
                    x=(i+.5)*cw-w/2+(gap if i>=round(count/3) else 0)
                    with local(x,0):
                        for side in (-1,1):
                            box(side*(cw/2-.55),.091,1.78,1.1,.31,2.66,B)
                            dx=side*(cw/2-.61)
                            box(dx,-.092,1.751,.53,.083,1.566,'dark')
                            for t in (-1,1):box(dx,-.146,1.751+t*.382,.444,.038,.681,'haze')
                            detail=num==1 and stair and s==-1 and k==2 and i==count//2
                            half(side*cw/4,cw/2,side,i==count//2 and s==-1 and stair,detail)
                            if detail:print("室内复拍",side,kit.T@Vector((side*cw/4,0,0)),flush=True)
                        box(0,.66,1.8,.24,1.45,2.8,'寝室乳胶漆');box(0,.031,1.811,.238,.254,2.76,B)
                        box(-cw/2+.048,-.14,1.8,.096,.114,3.6,'ivory')
                        for h0 in [.35,2.51]:box(-cw/2+.048,-.14,h0,.14,.14,.045,'steel')
                        if i!=count//2 or s==1 or not stair:
                            with local(0,d/2-1.1,0,pi):
                                box(0,.116,1.711,cw,.084,3.36,'寝室乳胶漆')
                                for t in [-1,1]: 
                                    with local(t*cw*.25,0):door()
                if stair:
                    u=round(count/3)*cw-w/2+gap/2
                    box(u,-.08,1.8,gap+.12,.22,3.6,'blueglass')
                    for j in range(5):box(u+(j-2)*gap/4,-.23,1.8,.06,.081,3.6,'dark')
                    for j in [0,1.8,2.71]:box(u,-.23,j,gap,.094,.078,'steel')
        if k==0:continue
        for s in [-1,1]:box(0,s*(d/2-.026),z,w,.26,.038,'clay')
    for s in (-1,1):
        with local(s*w/2,0,0,s*pi/2):
            box(0,0,h/2,d,.28,h,B)
            if s<0:
                # West gate end of No.1 is mostly blank. Do not duplicate that gable on other wings.
                gate=num==1 and show_num
                for k in range(6):
                    z=k*3.6
                    box(0,-.149,z+.086,d,.031,.044,'ivory')
                    if gate and k!=5:continue
                    if k==0:
                        box(0,-.166,1.322,1.815,.193,2.65,'dark')
                        box(0,-.52,2.797,2.19,1.046,.138,'concrete')
                        continue
                    z+=1.806
                    gw=.834 if gate else 1.61
                    box(0,-.16,z,gw,.078,1.77,'dark')
                    for t in [-1,1]:box(t*gw*.232,-.211,z,gw*.402,.06,1.54,'oxglass')
                    box(0,-.237,z+.91,gw+.14,.183,.087,'granite')
                    if num in [2,3,4] and show_num:
                        xu=2.195*(1 if num==2 else -1)
                        box(xu,-.181,z,.737,.121,.816,'dark')
                        box(xu,-.264,z,.585,.052,.665,'blueglass')
                        if num==2:box(6.631,-.185,z,.844,.106,1.514,'blueglass')
                if show_num:sign(str(num),d*(.287 if num!=2 else -.276),-.35,19.47,1.816,'white')
            mesh([(-d/2,-.145,h),(d/2,-.145,h),(0,-.145,h+2.36)],[(0,1,2)],B)
            for a in (-1,1):beam((0,-.18,h+2.36),(a*(d/2+.29),-.18,h-.08),.46,.23,B)
    for s in (-1,1):
        e=s*(d*.5+.24)
        mesh([(-w/2,0,h+2.36),(w/2,0,h+2.36),(w/2,e,h),(-w/2,e,h)],[(0,1,2,3)],'宿舍瓦')
        box(0,e,h,w,.22,.19,'granite')
        for i in range(1,31):box(0,e*i/31,h+2.36*(1-i/31),w,.078,.051,'宿舍瓦')
    box(0,0,h+2.4,w,.23,.21,'宿舍瓦')
def linkblock(w,d):
    with local(0,0,0,pi/2):
        for k in range(6):
            z=3.6*k
            # Shared hot-water bay. Unit form is visible in the tour at 00:43.
            with local(1.64,1.18,z):
                box(0,.51,1.47,3.17,.087,2.94,'ivory')
                box(0,0,.041,3.17,2.42,.08,'tile')
                for side in (-1,1):
                    with local(side*.839,0):
                        box(0,.159,.942,.831,.548,1.714,'steel')
                        box(0,-.123,1.56,.562,.042,.151,'black')
                        box(0,-.137,.612,.747,.078,.496,'aluminium')
                        box(0,-.271,.372,.787,.346,.076,'steel')
                        box(0,-.321,.416,.714,.172,.025,'dark')
                        for u in (-.197,.197):
                            box(u,-.139,1.228,.183,.028,.231,'blueglass')
                            box(u,-.159,1.228,.117,.01,.123,'ivory')
                            rod((u,-.108,1.021),(u,-.334,1.021),.027,'steel')
                            rod((u,-.334,1.021),(u,-.334,.93),.027,'steel')
                            box(u,-.296,1.059,.069,.094,.05,'red')
                for i in range(4):box(0,.462,.731*i,3.17,.01,.01,'granite')
            box(0,0,z+3.47,w,d,.26,'concrete')
            for s in (-1,1):
                with local(0,s*d*.5,z,pi if s==1 else 0):
                    box(0,.087,3.265,w,.445,.68,'white')
                    box(0,.053,.496,w,.41,1.012,'white')
                    box(0,1.561,1.821,w,.18,3.285,'concrete')
                    for i in range(15):
                        x=(i-7)*w/15
                        box(x,1.42,1.8,1.926,.156,2.079,'dark')
                        box(x,1.268,1.65,1.61,.184,1.63,'oxglass')
                        box(x,1.237,2.627,1.61,.174,.251,'haze')
                        box(x+w/30,0,1.85,.216,.42,2.658,'white')
                        if i%2==0:box(x-w*.0235,-.073,1.85,.916,.29,2.482,'white')
                    xa=w*.319
                    box(xa,-.685,1.8,6.19,1.529,3.6,'granite')
                    box(xa,-1.497,1.81,5.557,.141,3.558,'blueglass')
                    for j in range(9):box(xa+(j-4)*.683,-1.614,1.81,.077,.115,3.631,'dark')
                    box(xa,-1.639,1.831,5.58,.154,.072,'steel')
                    if k==5:box(xa,.87,4.435,6.48,5.167,1.736,'concrete')
                    if k==0:
                        box(0,-.29,1.51,5.51,.25,3.02,'dark')
                        for j in [-2,-1,0,1,2]:box(j*1.07,-.44,1.45,1,.08,2.81,'glass')
                        box(0,-1.36,3.18,7.68,3.64,.26,'aluminium')
        for s in (-1,1):
            box(s*w*.5,0,10.8,.3,d,21.6,'white')
            for j in range(6):box(s*(w*.5+.12),0,1.89+3.6*j,.11,d*.73,1.63,'concrete')
            box(0,s*d*.5,21.91,w,.24,.62,'ivory')
        box(0,0,21.66,w,d,.12,'roofmem')
def build():
    rooms.palette()
    b=mat(B,'905148',.73,texture='brick')
    tree=M[B].node_tree;n=tree.nodes;l=tree.links
    def node(key):return n.new('ShaderNode'+key)
    def mathnode(op,x,y):
        q=node('Math');q.operation=op;l.new(x,q.inputs[0]);l.new(y,q.inputs[1]);return q.outputs[0]
    xyz=node('SeparateXYZ');l.new(node('TexCoord').outputs['Object'],xyz.inputs[0])
    vec=node('CombineXYZ');l.new(mathnode('ADD',xyz.outputs[0],xyz.outputs[1]),vec.inputs[0]);l.new(xyz.outputs[2],vec.inputs[1])
    br=node('TexBrick');l.new(vec.outputs[0],br.inputs['Vector'])
    for k,v in {'Color1':(.32,.108,.091,1),'Color2':(.205,.05,.04,1),'Mortar':(.38,.27,.234,1),'Scale':1,'Mortar Size':.006,'Mortar Smooth':.009,'Brick Width':.243,'Row Height':.089}.items():br.inputs[k].default_value=v
    blend=node('MixRGB');blend.inputs[0].default_value=.786
    inp=n.get('Principled BSDF').inputs['Base Color']
    l.new(inp.links[0].from_socket,blend.inputs[1]);l.new(br.outputs[0],blend.inputs[2]);l.new(blend.outputs[0],inp)
    bump=n.get('Bump');l.new(br.outputs[1],bump.inputs['Height']);bump.invert=True;bump.inputs['Distance'].default_value=.004
    mat('广场坪','929084',texture='concrete')
    mat('暖灰门','ab9a8c',texture='steel')
    mat('宿舍瓦','465260',.73,texture='stone')
    for i,(x,y,area,count) in enumerate([(*xy(140,601),17500,7),(*xy(296,601),15362,6),(*xy(158,480),17499,7),(*xy(392,480),14623,6),(*xy(345,353),11418,8)],1):
        group(str(i)+'# 学生宿舍 · '+('男生' if i%2 else '女生'))
        kit.col['参考层高 m']='3.60 × 6'
        kit.col['建筑面积参考 m²']=area
        kit.col['证据']='物业表 1.2.1、航拍、1号楼西侧视频、内院照片。开间和局部样板为估算'
        kit.col['复核']='赛事校园示意图及实拍重新定位，4人和7人房为样板，不表示实际房型分配。'
        d=16.8
        span=46.4 if i<5 else 36.8
        l=(area/6-14.4*(span+d))/d/(2 if i<5 else 1)
        with local(x,y,.21,pi if i>=4 else 0):
            for k in range(2 if i<5 else 1):
                off=span*k*(-1 if i>=4 else 1)
                with local(l/2,off):wing(l,d,count,i,k==0,k==0)
            with local(l+7.2,span/2*(-1 if i>=4 else 1)):linkblock(span+d,14.4)
            s=-1 if i>=4 else 1
            with local(l/2,span/2*s):
                box(0,0,-.128,l,span-d,.094,'广场坪')
                for j in [-1,1]:
                    box(0,(span/2-9.69)*j,-.079,l,3.39,.02,'tile')
                    for k in range(6):
                        u=(k-2.5)*l/6;v=(span/2-11.74)*j
                        box(u,v,-.012,2.3,2,.2,'granite')
                        box(u,v,.09,2,1.8,.04,'grass')
                        ball(u,v,.55,.97,.88,.71,'bushleaf',10)
                for t in (-1,1):
                    with local(t*.32*l,0):
                        for k in [-1,1]:
                            box(4*k,0,1.18,.051,.067,2.49,'steel')
                            box(4*k,0,2.36,.052,2.82,.053,'steel')
                            box(0,k*1.27,2.36,8,.039,.055,'steel')
                            for j in range(3):
                                if R.random()<.53:
                                    with motion('晾晒 · 寝室内院','cloth'):
                                        box((j-1)*2.5,k*1.27,1.71,1.65,.037,1.31,R.choice(['mint','ivory','white','apricot']))
                box(l*.5+16,0,-.098,4,4,.12,'tile')

