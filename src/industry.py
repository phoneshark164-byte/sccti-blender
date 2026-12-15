"""East workshops. All dimensions are metres. Equipment is scenic geometry."""
from kit import *
from layout import anchor

def loop(x,y,z,r,t,m,n=24,vertical=False):
    def point(i):
        a=i*2*pi/n
        return x+r*cos(a),y+(0 if vertical else r*sin(a)),z+(r*sin(a) if vertical else 0)
    for i in range(n): rod(point(i),point(i+1),t,m,6)

def col(x,y,z,h,r,m,n=16):
    rod((x,y,z),(x,y,z+h),r,m,n)

def valve(x,y,z,r):
    for s in [-1,1]:
        X=x+s*.29
        rod((X-.06,y,z),(X+.06,y,z),1.52*r,'steel',16)
        for i in range(6):
            a=i*pi/3
            rod((X-.085,y+r*1.25*cos(a),z+r*1.25*sin(a)),(X+.085,y+r*1.25*cos(a),z+r*1.25*sin(a)),.024,'dark',6)
    ball(x,y,z,.24,r*1.34,r*1.34,'blue',10)
    rod((x,y,z),(x,y-.42,z),.06,'steel')
    loop(x,y-.42,z,.23,.026,'red',28,True)
    for a in (0,pi/3,2*pi/3):rod((x-.23*cos(a),y-.42,z-.23*sin(a)),(x+.23*cos(a),y-.42,z+.23*sin(a)),.014,'red',6)
    col(x+.73,y,z,.51,.025,'steel')
    rod((x+.73,y,z+.51),(x+.73,y-.1,z+.51),.138,'dark',28)
    rod((x+.73,y-.1,z+.51),(x+.73,y-.108,z+.51),.115,'white',28)
    rod((x+.73,y-.112,z+.51),(x+.73+.053*cos(z*3),y-.112,z+.582),.009,'red',6)
    for i in range(11):
        a=(-.22+i*.145)*pi
        rod((x+.73+.089*cos(a),y-.112,z+.51+.089*sin(a)),(x+.73+.106*cos(a),y-.112,z+.51+.106*sin(a)),.004,'black',4)

def gallery():
    for x in range(-33,34,6):
        for y in (-12,-9):
            box(x,y,.6,.7,.7,1,'concrete')
            box(x,y,4.4,.28,.25,7.2,'ox')
            for j in (-1,1):beam((x,y,6),(x+1.42*j,y,7.7),.14,.14,'ox')
        for z in (5.42,7.7): box(x,-10.5,z,.26,3.7,.25,'ox')
    for z in (5.46,7.74):
        for y in (-12,-9):box(0,y,z,66,.22,.27,'ox')
        for i,m in enumerate(('jacket','red','teal','jacket','yellow','jacket')):
            y=-11.7+i*.48
            r=[.18,.083,.12,.205,.075,.13][i]
            Z=z+r+.15
            X=33.65-i*.44
            rod((-X,y,Z),(X,y,Z),r,m,16)
            for x in range(-32,33,4):rod((x-.05,y,Z),(x+.05,y,Z),r+.016,'steel')
            for x in (-X,X):
                rod((x,y,Z),(x,12,Z),r,m,12)
                ball(x,y,Z,r,r,r,m,8)
    for y in (-8,-3,2,7):
        for x in (-32.5,32.5):
            box(x,y,4,.22,.22,7.7,'ox')
            for z in (5.42,7.7):box(x,y,z,3.3,.24,.22,'ox')
    for x,txt in ((-24,'化工工程实训基地'),(0,'化工单元操作'),(24,'设备实训')):
        box(x,-12.22,6.57,5.85,.13,1.08,'teal')
        sign(txt,x,-12.3,6.57,.49,'white')
        box(x,-12.23,5.95,5.86,.15,.09,'yellow')
        for s in (-1,1):
            box(x+s*2.82,-12.15,6.61,.085,.13,2.35,'steel')
    for x in range(-33,34,6):
        for k in range(4):box(x,-12.15,1.2+k*.31,.285,.053,.157,'yellow')
        box(x,-12.2,2.94,.45,.11,.62,'ivory')
        box(x,-12.267,3.18,.44,.04,.13,'red')
        for j in range(4):box(x,-12.265,3.05-j*.087,.32,.028,.019,'dark')
    for y in (-12,-9):
        for x in range(-33,34,2):col(x,y,7.8,1.18,.03,'yellow',6)
        for z in (8.43,8.94): rod((-33,y,z),(33,y,z),.037,'yellow',6)


def lamp(x,y,z,energy,size=5):
    import kit
    d=bpy.data.lights.new('工位区面光','AREA')
    d.shape='DISK';d.size=size;d.energy=energy;d.color=(.91,.951,1)
    o=bpy.data.objects.new('天棚补光',d);link(o)
    o.matrix_world=kit.T@Matrix.Translation((x,y,z))

def steel_roof(w,d,h,chem):
    for signx in (-1,1):
        x=signx*w*.25
        for side in (-1,1):
            edge=x+side*w*.25
            beam((x,0,h+1.36),(edge,0,h),d+.24,.21,'深灰屋板')
            for j in range(2,int(w/4),2):
                box(x+side*j,0,h+1.47-5.44*j/w,.084,d,.08,'屋脊')
            for y in range(-int(d/2)+4,int(d/2),8):
                beam((x,y,h+1.09),(edge,y,h-.26),.32,.38,'深灰屋板')
                beam((x,y,h-.29),(edge,y,h-.29),.21,.18,'深灰屋板')
                for j in range(6):
                    beam((x+side*w/24*j,y,h-.29),(x+side*w/24*(j+1),y,h+1.05-1.31*(j+1)/6),.12,.12,'深灰屋板')
            for i in range(5):
                xx=x+side*w/20*(i+.5)
                box(xx,0,h+1.048-.268*(i+.5),.13,d,.17,'深灰屋板')
        if chem:
            box(x,0,h+1.89,5.45,d-8,1.61,'百叶')
            for i in range(12):
                for side in (-1,1):box(x+side*2.79,0,h+1.27+i*.105,.17,d-8,.047,'深灰屋板')
            for side in (-1,1):beam((x,0,h+2.97),(x+3.19*side,0,h+2.67),d-7,.16,'深灰屋板')
        else:box(x,0,h+1.41,.51,d,.19,'屋脊')
        for t in (-1,1):
            y=(d/2-.04)*t
            vs=[(x-w*.25,y,h-.12),(x+w*.25,y,h-.12),(x,y,h+1.45)]
            mesh(vs,[(0,1,2) if t<0 else (0,2,1)],'厂房红砖')
    for s in (-1,1):
        for j in range(5):box(s*w*.5,0,h-.12-j*.051,.5,d+.46,.047,'屋脊')
        for y in range(-int(d/2)+2,int(d/2),16):col(s*(w/2+.25),y,.28,h-.39,.077,'aluminium')
    for y in range(-int(d/2)+5,int(d/2),12):
        for sx in (-1,1):
            for i in range(2):
                x=sx*w*(.13+i*.236)
                z=h-.72
                col(x,y,z,.8,.018,'black',6)
                col(x,y,z-.14,.14,.25,'steel')
                col(x,y,z-.18,.05,.227,'车间灯')
    for y in (-28,-5,18,35):
        for x in (-25,0,25):lamp(x,y,h-1,1380 if chem else 1750,8)
    if chem:
        for x in (-16,-5,6,17):
            lamp(x,-7.77,6.8,620,4)
            lamp(x,-16.1,8.61,845,4)
def shedwall(L,H,chem,long,side):
    n=round(L/(3.08 if chem else 5.88));step=L/n;R=H/10
    def wall(x,z,W,H):
        if W<=.001:return
        box(x,0,z*R,W,.28,H*R,'厂房红砖' if chem else '机训红砖')
        box(x,.162,z*R,W,.065,H*R,'white')
    doors=[n//2] if long else [int(n*.2),int(n*.8)]
    skip=set()
    for idx in doors:
        b=3 if chem else 2
        xx=(idx-n*.5)*step
        A=b*step-.69
        start=idx-b//2
        xx=(start+b/2-n*.5)*step
        skip.update(range(start,start+b))
        wall(xx,8.72,A+.69,2.56)
        box(xx,.06,6.42*R,A,.08,1.93*R,'窗冷')
        box(xx,-.19,5.51*R,A+.18,.3,.31,'百叶')
        for s in (-1,1):
            wall(xx+s*(A/2+.18),3.72,.36,7.44)
            box(xx+s*A*.24,-.204,2.83*R,A*.5,.12,5.56*R,'aluminium') if side<0 and idx==doors[0] and not long else box(xx+s*A*.39,-.204,2.83*R,A*.22,.12,5.56*R,'aluminium')
            box(xx+s*A*.5,-.22,5.41*R,.15,.13,.27,'钢蓝')
            for j in range(3):box(xx+s*j*A*.16,-.042,6.44*R,.051,.07,1.87*R,'black')
        if not chem:
            box(xx,-.29,5.12*R,A+1,.58,.51,'钢蓝')
    for i in range(n):
        if i in skip:continue
        x=(i+.5-n*.5)*step
        opening=step*(.57 if chem else .51)
        wall(x,.47,step,.94);wall(x,9.21,step,1.58)
        for s in (-1,1):
            wall(x+s*(step+opening)*.25,4.68,(step-opening)/2,7.48)
            box(x+s*opening/2,-.061,4.68*R,.067,.139,7.48*R,'black')
        wall(x,5.94,opening,.22)
        for j in range(6):
            z=1.38+j*.897
            box(x,-.064,z*R,opening,.017,.864*R,'透光窗')
            box(x,-.12,(z-.43)*R,opening,.088,.069,'青框')
        box(x,-.122,3.55*R,.058,.1,5.11*R,'青框')
        if (i%5!=0):
            box(x,-.067,7.317*R,opening,.06,2.23*R,'青框')
            for j in range(10):box(x,-.126,(6.33+j*.206)*R,opening,.088,.078,'百叶')
        else:
            box(x,-.108,7.27*R,opening,.064,2.22*R,'窗冷',.164)
        if i%9==1:
            box(x,-.46,1.96,opening*.51,.097,1.91,'窗冷',.92)
    if not chem:
        box(0,-.07,H+.52,L+.62,.95,2.05,'灰檐')
        for k in range(round(L/2)):box(k*2-L/2,-.565,H+.52,.022,.047,2.05,'百叶')
        if not long and side>0:sign('工程实训中心',-L*.34,-.61,H+.52,1.45,'red')
def shell(w,d,h,chem):
    box(0,0,.057,w+7,d+6,.112,'concrete')
    box(0,0,.152,w,d,.096,'地坪' if chem else '机加绿')
    for a,L,D in ((0,w,d),(pi,w,d),(pi/2,d,w),(-pi/2,d,w)):
        with local(0,0,0,a):
            with local(0,-D/2):shedwall(L,h,chem,D==w,1 if a==pi else -1)
    steel_roof(w,d,h,chem)
    for s in (-1,1):
        for j in range(-4,5):
            x=s*(w/2-.51)
            box(x,j*10,h*.5,.59,.59,h,'white')
            box(x,j*10,1.45,.64,.65,.85,'red')
        for y in (-4,13,31,-31):
            for x in ((s*37.2,) if chem else (s*14,)):
                box(x,y,h*.5,.68,.68,h,'white')
                box(x,y,.36,.75,.75,.38,'机加绿')
            box(0,y,h-.2,w-.3,.37,.37,'深灰屋板')
        box(s*(w/2-.82),0,5.86,.22,d,.24,'steel')
        box(s*(w/2-.84),0,6.23,.146,d,.128,'red')

def unit(i):
    # Steel skid, two vessel arrangements, metering cabinet and control enclosure
    n=88 if i==3 else 36
    for s in (-1,1):
        for t in (-1,1):
            box(s*2.79,t*1.95,2.36,.175,.175,4.16,'货架蓝')
            beam((s*2.79,t*1.95,3.76),(s*2.19,t*1.95,4.34),.105,.107,'货架蓝')
        for z in (.36,4.44):
            box(0,1.95*s,z,5.8,.193,.21,'货架蓝')
            box(s*2.79,0,z,.185,4.06,.21,'货架蓝')
    box(0,0,.36,5.49,3.74,.143,'钢蓝')
    for j in (-1,1):
        x=j*1.31
        if i%2==0 or j<0:
            R=.79 if j<0 else .52
            z=3.46 if j<0 else 2.47
            col(x,.22,1.07,z-1.07,R,'jacket',n)
            for z1 in (1.07,z):
                ball(x,.22,z1,R,R,.43,'jacket',48 if i==3 else 22)
                col(x,.22,z1,.085,R+.059,'steel',n)
            for e in (-1,1):
                box(x+.47*e,.22,.71,.095,.43,.61,'steel')
                col(x+e*.48,.22,z+.14,.55,.056,'steel')
            col(x,.22,z+.27,.105,.37,'steel',24)
            col(x,.22,z+.36,.36,.196,'货架蓝',18)
            col(x,.22,z+.69,.097,.237,'钢蓝',18)
            col(x-R-.17,.22,.99,z-.82,.097,'teal',12)
            rod((x-R-.17,.22,z+.17),(x,.22,z+.17),.097,'teal')
        else:
            rod((x-1,.22,1.47),(x+1,.22,1.47),.696,'jacket',n)
            for s in (-1,1):
                ball(x+s,.22,1.47,.31,.696,.696,'jacket',44 if i==3 else 18)
                box(x+s*.65,.22,.77,.135,1.35,.61,'steel')
            col(x,.22,2.12,.83,.128,'steel')
            col(x,.22,2.8,.13,.209,'ox')
        box(x,-1.08,.59,1.2,.48,.29,'ox')
        rod((x-.55,-1.08,.85),(x+.55,-1.08,.85),.216,'teal',16)
        for k in range(6):box(x-.46+.071*k,-1.08,.86,.03,.44,.44,'steel')
    for j in range(2):
        z=1.39+j*.85
        m='jacket' if j==0 else 'teal'
        rod((-2.38,-1.83,z),(2.38,-1.83,z),.123,m,58 if i==3 else 20)
        for sx in (-1,1):
            rod((sx*1.67,-1.83,z),(sx*1.67+.052,-1.83,z),.129,'steel',36)
        for s in (-1,1):
            rod((2.38*s,-1.83,z),(2.38*s,.25,z),.123,m,14)
            rod((2.38*s,.25,z),(.92*s,.25,z),.123,m,14)
            ball(2.38*s,-1.83,z,.126,.126,.126,m,10)
        valve(-.63+j*.85,-1.83,z,.123)
    box(1.86,-1.89,3.54,1.02,.39,1.16,'ivory')
    box(1.86,-2.106,3.75,.71,.056,.39,'dark')
    box(1.85,-2.148,3.75,.629,.029,.306,'仪表')
    if i<7:
        for j in range(4):
            for k in range(5):
                box(1.613+j*.151,-2.166,3.653+k*.048,.12,.005,.026,'青框' if k<4 else 'white')
        for j in (-1,1):
            for k in (-1,1):rod((1.86+.46*j,-2.071,3.54+k*.52),(1.86+.46*j,-2.118,3.54+k*.52),.022,'steel',6)
        sign('运行监测',1.86,-2.12,3.405,.079,'青框')
    for k in range(5):rod((1.51+k*.16,-2.09,3.22),(1.51+k*.16,-2.15,3.22),.048,['green','green','black','yellow','red'][k],10)
    box(-1.46,-2.103,4.37,1.91,.06,.271,'white')
    sign('实训装置  '+str(i+1).zfill(2),-1.46,-2.147,4.37,.192,'钢蓝')
def tanks():
    for i in range(6):
        x=(i-2.5)*10.8
        with local(x,-30):
            R=2.34;H=6.26 if i%2 else 5.12
            col(0,0,.25,.44,R+.39,'concrete',32)
            col(0,0,.64,H-.64,R,'jacket' if i%2 else 'ivory',32)
            ball(0,0,H,R,R,.55,'jacket',24)
            for j in range(1,int(H)):col(0,0,j,.035,R+.037,'steel',32)
            col(0,0,H-1.55,.32,R+.06,'teal',32)
            loop(0,0,H+1,2.26,.033,'yellow',20)
            for j in range(10):col(2.26*cos(j*pi/5),2.26*sin(j*pi/5),H,1,.035,'yellow',6)
            col(0,0,H,.83,.15,'steel')
            rod((0,0,H+.83),(2.86,0,H+.83),.15,'jacket')
            col(2.86,0,1.35,H-.52,.15,'jacket')
            rod((2.86,0,1.35),(2.86,7.5,1.35),.15,'jacket')
            for t in (-1,1):col(t*.26,2.57,.36,H+.6,.041,'steel',6)
            for j in range(3*int(H)):rod((-.26,2.57,.4+j/3),(.26,2.57,.4+j/3),.024,'steel',6)
    rod((-33,-22.5,1.35),(33,-22.5,1.35),.15,'teal',16)
    for x in range(-30,31,5):
        box(x,-22.5,.79,.24,.32,1.24,'ox')
        valve(x+.71,-22.5,1.35,.15)

def chemhall():
    group('12# 化工工程实训基地 · 2024.10 • 单层 84.50 × 97.00 m')
    shell(84.5,97,10,True)
    for y in (-22,-14,-8.8,-6.77,8,20,33):
        box(0,y,.213,78,.11,.016,'yellow')
    for x in (-34,34):box(x,0,.216,.13,92,.017,'yellow')
    group('12# • 室内不锈钢实训装置与蓝色框架')
    for y in (-4,12,28):
        for i in range(7):
            with local((i-3)*9,y):unit(i+((y+4)//16)*7)
    group('12# • 室内双层管廊与保温管')
    gallery()
    group('12# • 室内储罐与阀组')
    tanks()
    group('12# • 检修车与工具')
    for x in (-28,-16,-5,7,22):
        with local(x,-10.62,0,(x%4)*.11):
            for s in (-1,1):
                for t in (-1,1):
                    rod((s*.56,t*.34,.3),(s*.56,t*.34+.085,.3),.105,'black')
            box(0,0,.74,1.39,.79,.77,'teal')
            for j in range(4):
                box(0,-.4,.48+j*.174,1.32,.045,.153,'ox')
                box(0,-.456,.48+j*.174,.58,.052,.048,'steel')
            box(0,0,1.16,1.49,.91,.08,'wood')
            for j in range(3):
                a=.12*(j-1)
                box(-.24,a,1.225,.45,.044,.037,'steel',a)
                loop(-.469,a*1.23,1.224,.047,.018,'steel',10)
            for i in range(3):col(.27+i*.111,-.27,1.22,.12,.046,'ox',8)
            box(.34,.18,1.22,.29,.35,.03,'ivory',.16)

def machines():
    group('工程实训中心 • 16# 单层机训厂房')
    w=66;d=6004.92/w
    shell(w,d,12,False)
    with local(-28,50,0,pi):
        box(0,0,3,1.29,.63,6,'钢蓝')
        box(-.47,-.34,2.95,.098,.11,5.77,'yellow')
        box(.06,-.34,3.18,.91,.095,4.93,'青框')
        for j,c in enumerate('工程实训中心'):sign(c,.089,-.404,5.12-j*.72,.575,'white')
    for y in (-34,-5,5,31):box(0,y,.214,61,.143,.018,'yellow')
    for x in (-26,-3,3,26):box(x,0,.214,.141,83,.018,'yellow')
    for x in range(-30,31,6):
        rod((x,44,4.4),(x,43.27,4.4),.065,'dark')
        loop(x,43.21,4.4,.43,.025,'dark',16,True)
        for j in range(6):
            a=j*pi/3
            rod((x,43.22,4.4),(x+.42*cos(a),43.22,4.4+.42*sin(a)),.014,'steel',5)
    group('工程实训中心 • 数控与普通机床工位')
    for i in range(8):
        for j in range(7):
            x=(i//4)*33+(i%4)*5.51-24.72
            y=-29+j*4.43
            with local(x,y):
                box(0,-1.11,.26,3.8,.85,.116,'wood')
                box(0,0,.63,3.43,1.35,.84,'青框')
                if i<4:
                    box(0,0,1.49,3.61,1.56,1.35,'white')
                    box(.25,-.807,1.64,2.26,.093,.76,'窗冷')
                    box(-1.38,-.815,1.57,.53,.11,.89,'dark')
                    box(-1.38,-.882,1.74,.36,.05,.34,'仪表')
                    for e in range(4):box(-1.56+e*.12,-.891,1.35,.07,.05,.081,'yellow' if e==0 else 'white')
                    box(.36,-.89,1.59,.14,.06,.89,'aluminium')
                else:
                    box(-1.35,0,1.42,.86,1.22,.96,'旧铁')
                    box(1.51,0,1.25,.35,.67,.51,'旧铁')
                    rod((-.95,0,1.54),(1.52,0,1.54),.13,'steel',12)
                    rod((-.95,0,1.54),(-.69,0,1.54),.31,'青框',16)
                    for z in (1.03,1.16):rod((-.91,-.54,z),(1.5,-.54,z),.056,'steel')
                    box(.11,-.36,1.29,.73,.63,.55,'旧铁')
                    loop(.08,-.79,1.14,.184,.036,'steel',12,True)
    group('工程实训中心 • 台面虎钳与焊接工位')
    for i in range(10):
        x=(i-4.5)*5.89
        for j in range(4):
            if i in (4,5) and j==3:continue
            with local(x,8+j*5.36):
                box(0,0,.66,3.6,1.45,.89,'ivory')
                box(0,0,1.15,3.7,1.51,.14,'steel')
                box(0,0,1.68,3.6,.069,1,'百叶')
                for side in (-1,1):
                    box(side,-.58,1.38,.37,.51,.28,'钢蓝')
                    rod((side,-.84,1.33),(side,-1.07,1.33),.045,'steel')
                    col(side,.12,1.22,.91,.024,'dark')
                    rod((side,.12,2.13),(side,-.41,2.46),.027,'dark')
                    ball(side,-.41,2.46,.16,.15,.12,'dark')
        box(x,36,1.72,4.73,.14,3,'white')
        box(x+2.4,34,1.79,.13,4.07,3.15,'white')
        box(x,34,.68,1.53,.93,.97,'货架蓝')
        rod((x,35,4.92),(x,34,2.66),.26,'钢蓝',12)
    rod((-30,35,4.92),(30,35,4.92),.42,'steel',20)

def stripwall(length,lo,hi,m='产融红砖'):
    n=round(length/2.81);u=length/n
    levels=(.17,5.17,10.3,14.8,19.3,23.8)
    for j in range(lo,hi):
        z=levels[j];h=levels[j+1]-z
        box(0,0,z+h/2,length,.15,h,'窗冷')
        box(0,-.1,z+.27,length,.31,.62,'百叶' if j!=2 else 'white')
        box(0,-.13,z+h*.71,length,.13,.059,'aluminium')
        if j==0 or j==2:box(0,-.26,z+.33,length,.6,.6,m)
    H=levels[hi]-levels[lo];base=levels[lo]
    for j in range(n+1):
        x=(j/n-.5)*length
        box(x,-.27,base+H/2,u*.393 if j not in (0,n) else .47,.62,H,m)
        if j<n:box(x+u*.5,-.43,base+H/2,.062,.093,H,'青框')
    box(0,-.21,base+H-.15,length,.64,.71,m)
    if hi==5:
        for j in range(n+1):
            box((j/n-.5)*length,-.21,24.42,u*.4,.59,1.47,m)
        box(0,-.21,25.23,length,.66,.57,m)

def span(start,end,width,lo=0,hi=5,lower='产融红砖',upper='产融红砖',caps=True):
    x,y=start;X,Y=end;L=hypot(X-x,Y-y)
    base=(.17,5.17,10.3,14.8,19.3,23.8)
    with local((x+X)/2,(y+Y)/2,0,atan2(Y-y,X-x)):
        for j in range(lo,hi+1):
            box(0,0,base[j],L,width,.29,'concrete')
        for a,A,B in ((0,L,width),(pi,L,width),(pi/2,width,L),(-pi/2,width,L)):
            if not caps and a in (pi/2,-pi/2):continue
            with local(0,0,0,a):
                with local(0,-B/2):
                    if lo<2:stripwall(A,lo,min(hi,2),lower)
                    if lo<=2 and hi>=3:
                        box(0,.17,12.55,A,.18,4.5,'窗冷')
                        for j in range(round(A/3.47)+1):box(A*(j/round(A/3.47)-.5),.08,12.55,.44,.62,4.52,'white')
                    if hi>3:stripwall(A,max(3,lo),hi,upper)
        if hi==5 and L>39:
            for s in (-1,1):
                box(s*(L/2-6.5),1,25.03,6,5.72,2.48,'产融红砖')
                box(s*(L/2-6.5),1,26.37,6.54,6.02,.27,'concrete')
                box(s*(L/2-6.5),-1.98,24.94,1.6,.13,2.04,'dark')
def crane(x,y,a):
    with local(x,y,0,a):
        for s in (-1,1):
            for t in (-1,1):box(s,t,18,.21,.21,36,'yellow')
            for i in range(18):
                for ang in (0,pi/2):
                    with local(0,0,2*i,ang):beam((-1,s,0),(1,s,2),.13,.13,'yellow')
        for i in range(-7,20):
            beam((2*i,0,37),(2*i+2,0,35),.13,.13,'yellow')
            beam((2*i,0,35),(2*i+2,0,37),.13,.13,'yellow')
        for z in (35,37):box(13,0,z,54,1,.28,'yellow')
        box(-12,0,35,4,1.6,3,'concrete')
        box(0,0,38,1,1,8,'yellow')
        for X in (-14,39):rod((X,0,37),(0,0,42),.08,'steel')
        box(1.5,1.42,34.8,2,1.3,2,'青框')
        rod((24,0,35),(24,0,27),.031,'dark')
        box(24,0,26.87,.44,.33,.6,'yellow')
def project():
    group('11# 化工新材料产教融合实训基地 · 在建/规划 · 5F · 30220.08 ㎡')
    with local(*anchor('materials')):
        box(0,0,.071,94,149,.124,'施工地')
        for s in (-1,1):
            box(s*46,0,1.19,.22,146,2.4,'钢蓝')
            box(0,s*73,1.19,92,.24,2.4,'钢蓝')
        sign('11#   化工新材料产教融合实训基地    在建 / 规划',0,-73.19,1.37,1.26,'white')
        # Dimensions interpreted from the orientation-adjusted general plan. The
        # western facade bends around the track. The east service passage stays open.
        group('11# 在建 · 南翼和西南折翼')
        span((-42,-57),(16,-57),19.8,lower='旧铁')
        span((-32,-47.2),(-32,-20),19.9,lower='white')
        span((25,-55),(42,-55),12,0,2)
        span((32,-50),(32,-37),19.9,0,2)
        span((15.8,-53),(25,-53),8,0,2)
        group('11# 在建 · 北翼与西侧折线窗墙')
        span((-31.5,58),(42,58),19.6,lower='产融红砖')
        span((-32,-2.3),(-32,13.6),19.9)
        span((-32,10.9),(-10.9,53),19.85,caps=False)
        span((-32,-20),(-32,-2.3),19.9,0,2,caps=False)
        group('11# 在建 · 东侧教学翼 与四层连桥')
        span((32,-37),(32,20),19.9)
        for x,y,Y in [(-32,-20,-2.3),(36,20,48.2)]:
            for z in (10.3,14.8,19.3):
                box(x,(y+Y)/2,z,6.6,Y-y+.3,.41,'concrete')
                if z<19.3:
                    for s in (-1,1):
                        box(x+s*3.18,(y+Y)/2,z+.78,.13,Y-y,1.06,'百叶')
                        box(x+s*3.18,(y+Y)/2,z+1.47,.07,Y-y,.067,'steel')
        # Partially finished, pale concrete secondary roofs, tile stacks and timber.
        group('11# 在建 · 施工现场')
        for i in range(8):
            x=(i-3.5)*3.74
            for j in range(4):
                box(x,-41+j*1.62,.53,2.01,1.16,.72,'concrete' if i%2 else 'wood')
        for i in range(10):
            box(-3+i*.44,28,.38,.35,14,.52,'ox')
        for i in range(3):
            for j in range(5):box(17+i*1.81,-6+j*2.11,.76,1.38,1.67,1.3,'产融红砖')
        crane(-17,17,1.62);crane(17,-26,-1.53)

def dorm_elevation(length,brick=False,end=False,portal=False,screen=False):
    """Inner face is +y. Recessed glass, 6 strips of parapet / window lintels."""
    face='产融红砖' if brick else '外墙浅灰'
    box(0,.105,10.85,length,.24,21.5,face)
    n=max(2,round(length/3.85));pitch=length/n
    if end and brick:
        for z in range(6):
            box(0,-.026,z*3.6+1.91,1.8,.11,1.99,'窗冷')
            for i in (-1,0,1):box(.87*i,-.113,z*3.6+1.91,.066,.09,2.04,'青框')
            box(0,-.12,z*3.6+3.42,length-.62,.21,.166,face)
        for s in (-1,1):
            for e in (0,1):
                x=s*(length*.5-.379-e*1.292)
                box(x,-.333,10.8,.56,.91,21.6,face)
                beam((x,-.333,21.55),(0,-.333,24.73-e*1.072),.89,.52,face)
        mesh([(-length/2,0,21.5),(length/2,0,21.5),(0,0,24.77)],[(0,1,2)],face)
        box(0,-.138,1.32,1.814,.11,2.51,'青框')
        for j in range(2):box(0,-.503+j*.34,.125+j*.13,3.76,1.22,.163,'concrete')
        return
    for j in range(6):
        z=.126+j*3.6
        box(0,-.069,z+.441,length,.115,.917,face)
        box(0,-.074,z+3.32,length,.124,.548,face)
        for i in range(n):
            x=(i+.5-n/2)*pitch
            if j==0 and portal and i==n//2:
                box(x,-.181,1.563,pitch-.27,.126,2.994,'窗冷')
                for s in (-1,1):box(x+s*.13,-.291,1.36,.041,.075,.736,'aluminium')
                box(x,-.979,3.192,pitch+.86,2.315,.236,'灰檐')
                box(x,-1.129,.179,pitch+.697,2.44,.189,'concrete')
                continue
            m='窗冷' if (i+j)%7 else '青框'
            box(x,-.043,z+1.956,pitch-.25,.08,2.106,'浅嵌板' if end and (i in (0,n-1)) else m)
            box(x-pitch*.5+.056,-.146,z+1.905,.138,.16,2.302,face)
            if end and (i in (0,n-1)):continue
            box(x,-.117,z+2.589,pitch-.17,.059,.079,'灰檐')
            for s in (-1,1):box(x+.156*pitch*s,-.113,z+1.945,.053,.058,2.184,'青框')
            if not end and i%3==1:
                for t in (-1,0,1):
                    box(x+t*.89,-.246,z+1.918,.119,.389,2.201,face if brick else '青框')
            if not end and i%3==2:
                box(x,-.34,z+1.035,pitch-.32,.56,.117,'灰檐')
                for h in (1.135,1.489):box(x,-.56,z+h,pitch-.37,.065,.053,'青框')
    if screen:
        box(0,-.186,11.342,5.595,.52,22.52,'青框')
        box(0,-.49,11.342,4.613,.11,21.59,'透光窗')
        for i in range(9):box((i-4)*.574,-.674,11.342,.114,.24,21.59,'青框')
        for j in range(6):box(0,-.666,.9+j*3.6,4.72,.24,.085,'青框')
    box(0,-.077,21.718,length,.54,.51,face)

def residence_phase(key,w,d,north,south,west):
    # All dimensions follow the dimension strings in the construction office sheet.
    # An open U / L perimeter avoids any slabs across the landscaped void.
    num=key[1]
    group(f'二期 {num}# 学生宿舍 · 6F · 在建/规划')
    t=16.30
    end_n=(-w/2+north if north else -w/2+t)
    end_s=(-w/2+south if south else -w/2+t)
    m=1 if west else -1
    y1=d/2-(t if north else 0); y0=-d/2+(t if south else 0)
    wings=[(m*(-w/2+t/2),(y0+y1)/2,t,y1-y0)]
    if north:wings.append((m*(north-w)*.5,(d-t)*.5,north,t))
    if south:wings.append((m*(south-w)*.5,-(d-t)*.5,south,t))
    for x,y,W,D in wings:
        box(x,y,.087,W+2,D+2,.121,'concrete')
        for j in range(7):box(x,y,.194+3.574*j,W,D,.233,'concrete')
        box(x,y,21.781,W-.54,D-.54,.076,'灰檐')
    # Segments run counter-clockwise, so their outward faces are on the right.
    pts=[(-w/2,-d/2),(end_s,-d/2)]
    if south:pts.extend(((end_s,y0),(-w/2+t,y0)))
    pts.append((-w/2+t,y1))
    if north:pts.extend(((end_n,y1),(end_n,d/2)))
    pts.append((-w/2,d/2))
    pts=[(x*m,y) for x,y in pts]
    if not west:pts.reverse()
    for (x,y),(X,Y) in zip(pts,pts[1:]+pts[:1]):
        L=hypot(X-x,Y-y)
        if L<.5:continue
        end=L<t+1.1
        east=(x+X)>w-.1
        brick=key=='d9' and (east or (not end and y<0 and abs(y-Y)<.1))
        port=(not end and abs(y-Y)<.1 and ((y>0 and north) or (y<0 and south)))
        with local((x+X)*.5,(y+Y)*.5,0,atan2(Y-y,X-x)):
            dorm_elevation(L,brick,end,port,(east and key=='d8') or (end and not brick))
    # Roof stair enclosure and central courtyard.
    box(m*(-w/2+t*.5),0,22.641,6.3,6.266,1.927,'浅嵌板')
    box(m*(-w/2+t*.5),0,23.676,6.728,6.72,.164,'灰檐')
    box(m*(-w/2+t*.5),-3.166,22.562,1.61,.13,1.783,'青框')
    if key=='d9':
        for s in (-1,1):
            beam((w*.5-11.75,-d/2+t/2,24.64),(w*.5-11.75,-d/2+t/2+s*t/2,21.861),23.46,.19,'深灰屋板')
    cy=(y1+y0)/2
    W=w-t-4;D=y1-y0-5
    with local(m*t/2,cy):
        box(0,0,.093,W,D,.116,'东区铺装')
        box(0,0,.181,W*.67,D*.69,.158,'concrete')
        box(0,0,.266,W*.66,D*.679,.104,'grass')
    # Planning legends are on a freestanding hoarding, not raised facade lettering.
    with local(m*(-w/2+10),-d/2-2.5):
        box(0,0,1.174,8.9,.219,2.096,'钢蓝')
        sign(f'{num}# 学生宿舍    在建 / 规划',0,-.132,1.192,.582,'white')

def canteen_phase():
    group('二期 10# 食堂与室内场馆、停车场 · 在建/规划')
    w,d=58.19,67.8
    # The printed height is obscured. Use the two above-grade levels on the sheet.
    h=12.5
    box(0,0,.082,w+3,d+3,.139,'东区铺装')
    for z in (.24,5.66,h):box(0,0,z,w,d,.286,'concrete')
    for a,L,D in ((0,w,d),(pi,w,d),(-pi/2,d,w),(pi/2,d,w)):
        with local(0,0,0,a):
            with local(0,-D/2):
                box(0,0,h*.5,L,.18,h,'窗冷')
                box(0,-.306,5.688,L,.816,.569,'产融红砖')
                box(0,-.253,h-.217,L,.866,1.094,'产融红砖')
                n=round(L/5.1);pitch=L/n
                for i in range(n):
                    x=(i+.5-n*.5)*pitch
                    box(x,-.172,3.09,.859,.887,5.735,'产融红砖')
                    for t in (-1,0,1):box(x+t*pitch/3,-.429,8.815,.187,.419,6.381,'外墙浅灰')
                    box(x,-.282,8.983,pitch,.287,.191,'外墙浅灰')
                if a==pi/2:
                    for j,x in enumerate((-19.,18.)):
                        box(x,-.728,2.231,7.777,.337,4.401,'青框')
                        box(x,-1.056,4.495,8.35,1.626,.275,'灰檐')
                        sign('卸货区' if j==0 else '停车场',x,-1.886,4.511,.448,'white')
                else:
                    x=0 if a==pi else (14 if a==0 else -12)
                    box(x,-1.602,4.217,9.41,3.736,.367,'灰檐')
                    box(x,-.647,1.939,7.553,.175,3.641,'窗冷')
                    for j in range(-3,4):box(x+j*1.186,-.793,1.975,.075,.095,3.635,'aluminium')
                    for i in range(3):box(x,-2.662+i*.537,.119+.111*i,9.11,1.457,.142,'concrete')
    # Light centre indicated on plan treated as a raised roof panel.
    box(0,0,h+.281,32.66,39.76,.35,'灰檐')
    box(0,0,h+.487,31.95,39.12,.187,'窗冷')
    for i in range(-7,8):box(i*2.13,0,h+.597,.079,39.201,.096,'aluminium')
    for i in range(-9,10):box(0,i*2.06,h+.599,31.954,.079,.096,'aluminium')
    box(-8,-d/2-2,1.17,13.9,.232,2.14,'钢蓝')
    sign('10# 食堂与室内场馆   在建 / 规划',-8,-d/2-2.146,1.17,.655,'white')

def phase_two():
    for spec in [('d6',74.8,71.60,55.32,74.8,True),
                 ('d7',67.,79.41,67.,67.,True),
                 ('d8',78.7,69.95,78.7,0,False),
                 ('d9',74.8,59.18,0,74.8,True)]:
        with local(*anchor(spec[0])):residence_phase(*spec)
    with local(*anchor('canteen10')):canteen_phase()

def service_drives():
    """Re-read all service axes relative to the building footprints, in metres."""
    group('东部实训区 · 环形车道与分隔绿带')
    cx,cy=anchor('chem')
    mx,my=anchor('machines')
    left=min(cx-42.25,mx-33)-10.25
    right=max(cx+42.25,mx+33)+9.66
    top=cy+48.5+9.15
    bottom=my-45.5-8.64
    between=((cy-48.5)+(my+45.5))*.5
    for y,w in ((top,5.8),(between,6.55),(bottom,5.78)):
        box((left+right)*.5,y,.071,right-left,w,.084,'asphalt')
    for x in (left,right):box(x,(bottom+top)*.5,.073,5.9,top-bottom+5.74,.086,'asphalt')
    for i in range(1,int((right-left)/7)):
        box(left+i*7,between,.118,2.04,.117,.009,'white')
    for s in (-1,1):
        x=(left+4.75 if s<0 else right-4.75)
        for j in range(6):
            y=my-39+14.8*j
            box(x,y,.174,2.61,10.64,.214,'concrete')
            box(x,y,.296,2.364,10.363,.155,'grass')
    # The narrow blue channel shown west of 16# in both school plans.
    for i in range(26):
        def bank(j):return (mx-40.4+2.687*cos(j*pi/13),my-47.01+j*3.766,.144)
        beam(bank(i),bank(i+1),1.712,.071,'concrete')
        a,b=bank(i),bank(i+1)
        beam((a[0],a[1],.184),(b[0],b[1],.184),1.199,.043,'water')

def chemistry_annex():
    # 17# on both plans. No externally verified details above the footprint.
    mx,my=anchor('machines')
    group('17# 化学实验室 · 500 ㎡ 示意体量 · 立面层数待核')
    with local(mx-93.7,my+38.72):
        w=28.75;d=500/w
        box(0,0,.089,w+2.86,d+2.86,.157,'东区铺装')
        box(0,0,2.619,w,d,4.91,'外墙浅灰')
        box(0,0,5.13,w+.44,d+.44,.22,'灰檐')
        box(0,0,5.274,w-.614,d-.614,.065,'concrete')
        box(0,-d*.5-.063,3.028,9.26,.114,.949,'浅嵌板')
        sign('17# 化学实验室    体量待核',0,-d*.5-.147,3.028,.504,'white')

def build():
    import academic
    mat('ox','485566',.46,.66,texture='rust')
    mat('jacket','cbccc8',.244,.81,texture='steel')
    mat('teal','277C7B',.47,.29,texture='rust')
    for m,c in [('厂房红砖','a65440'),('机训红砖','a65d51'),('产融红砖','a15c51')]:
        mat(m,c,.78,texture='brick');academic.brick_shader(m)
    for m,c in [('屋脊','5c6368'),('深灰屋板','42484e'),('灰檐','cbc9c4'),('货架蓝','1b5ba6'),('钢蓝','193d61'),('青框','303338'),('百叶','596169'),('旧铁','8a7460')]:
        mat(m,c,.47,.36,texture='steel')
    mat('仪表','36a7b9',.49,.19,.23)
    mat('车间灯','fff5de',.26,0,8)
    mat('地坪','949693',.28,.09,texture='concrete')
    mat('机加绿','327369',.35,.07,texture='concrete')
    mat('施工地','836953',.91,.02,texture='stone')
    mat('窗冷','3d525c',.14,.53,texture='glass')
    mat('透光窗','c1d4db',.096,.1,texture='glass')
    p=M['透光窗'].node_tree.nodes.get('Principled BSDF')
    p.inputs['Transmission Weight'].default_value=.74
    mat('外墙浅灰','dfdbd5',.72,.04,texture='concrete')
    mat('东区铺装','bbb9ab',.67,.08,texture='stone')
    mat('浅嵌板','958d86',.605,.107,texture='concrete')
    with local(*anchor('chem')):chemhall()
    with local(*anchor('machines')):machines()
    service_drives()
    chemistry_annex()
    project()
    phase_two()
