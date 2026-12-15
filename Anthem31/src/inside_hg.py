"""护国室内样板。坐标按 academic 与 verified_wings 完成楼层修正后的世界坐标。"""
from kit import *
from layout import anchor
from verified_wings import wings,canteen_dims,POOL_YAW,pool_center
import kit
R=random.Random(381)
shots=[]

def shot(name,eye,target,lens=23):
    conv=lambda p: tuple(round(q,3) for q in kit.T @ Vector(p))
    a,b=conv(eye),conv(target)
    shots.append((name,a,b,lens))
    kit.col['复拍·'+name]=f'{a} → {b} / {lens} mm'

def light(x,y,z,w,d,power,warm=False):
    data=bpy.data.lights.new('室内间接补光','AREA')
    data.shape='RECTANGLE'
    data.size=w;data.size_y=d
    data.energy=power
    data.color=(1,.82,.62) if warm else (.89,.96,1)
    o=bpy.data.objects.new('顶面漫射',data);kit.link(o)
    o.matrix_world=kit.T@Matrix.Translation((x,y,z))

def finishes():
    for name,c in [('杏色木皮','e3c698'),('教室涂料','517696'),('冰湖蓝','89ccd9'),('嫩绿','64c895'),('杏橘','f58862'),('老灰','4a5258'),('纸面','ede9d8'),('象牙清漆','e8e5d9'),('墨绿','273838'),('花瓣','f49abb'),('蕊心','ffd5cd'),('晴蓝','ade0ee'),('茎叶','498336'),('浅枫','dcaa71'),('浅瓷','e1ddd4')]:
        mat(name,c,.32 if name in ('冰湖蓝','嫩绿','杏橘','浅瓷','浅枫') else .57)
    mat('高窗漫光','d4effb',.35,emit=1.2)
    mat('教学屏','78c0eb',.22,emit=.84)
    mat('日光灯','f1faff',.42,emit=5)
    mat('纸灯罩','fff2cc',.6,emit=3.5)
    mat('帘布','aab6aa',.8,texture='fabric')
    mat('借阅玻璃','a6c0cc',.27,emit=.64)
    mat('雾白卷帘','d6d6d1',.61,texture='fabric')
    mat('借阅釉砖','c1bfba',.236)
    mat('借阅灯带','edf5ff',.34,emit=2.37)
    mat('实训地砖','b6b6ae',.34,texture='stone')
    mat('篮球馆高窗','89a5bb',.3,emit=.44)
    mat('篮球馆护垫','325873',.74)
    mat('场板接缝','71412c',.45)
    mat('球馆木漆','cd965e',.31)
    mat('球馆天蓝','3b82b8',.5)
    mat('实训柜蓝','607d8d',.4,.29)
    mat('餐椅蓝','306db1',.32)
    mat('餐台钢脚','eeefed',.29,.29)
    mat('取餐玻璃','bbdcdf',.104,texture='glass')
    kit.M['取餐玻璃'].node_tree.nodes.get('Principled BSDF').inputs['Transmission Weight'].default_value=.91

def tiles(w,d,floor='浅瓷'):
    box(0,0,-.009,w,d,.017,floor)
    for j in range(1,ceil(w/.9)):box(-w/2+j*.9,0,0,.003,d,.002,'granite')
    for j in range(1,ceil(d/.9)):box(0,-d/2+j*.9,0,w,.003,.002,'granite')

def shell(w,d,h,blinds=False,lab=False):
    tiles(w,d,'借阅釉砖' if blinds else ('实训地砖' if lab else '浅瓷'))
    box(0,0,h+.04,w,d,.08,'象牙清漆')
    for s in [-1,1]:
        box(0,d/2*s,h/2,w,.14,h,'象牙清漆')
        with local(w/2*s,0,0,pi/2*s):
            # Outside light wells and the high windows towards the corridor.
            box(0,0,h/2,d,.12,h,'象牙清漆')
            box(0,.071,.062,d,.022,.124,'granite')
            z=2.69 if s<0 else 2.11
            ht=.73 if s<0 else 2.23
            count=9 if blinds else 3
            span=d/count
            for j in range(count):
                x=(j-(count-1)/2)*span
                box(x,.081,z,span-.51 if blinds else span-.61,.032,ht+.19 if blinds else ht+.12,'black' if blinds else 'dark')
                for i in (-1,0,1):
                    pitch=(span-.7)/3
                    box(x+i*pitch,.105,z,pitch-(.104 if blinds else .052),.018,ht,('借阅玻璃' if blinds else '高窗漫光') if s>0 else 'glass')
                if s>0:
                    box(x,.123,z+.43,span-.64,.034,.055,'dark')
                    box(x,.16,z-ht*.5-.063,span-.51,.26,.062,'浅瓷')
                    if blinds:
                        for i in (-1,0,1):
                            u=x+i*pitch
                            v=(.35,.77,1.84,1.17,.51,1.68,.66,1.26,.43)[(j*3+i+1)%9]
                            rod((u-pitch/2,.208,3.289),(u+pitch/2,.208,3.289),.049,'纸面',10)
                            box(u,.232,3.283-v/2,pitch-.066,.015,v,'雾白卷帘')
                            box(u,.232,3.283-v,pitch-.057,.026,.042,'老灰')
                            box(u+pitch*.47,.228,2.396,.008,.009,1.77,'老灰')
                        continue
                    for side in (-1,1):
                        for t in range(6):
                            u=x+side*(d/6-.19-.083*t)
                            v=.212+.037*(t%2)
                            rod((u,v,.37),(u,v,h-.03),.064,'帘布',8)
    for x in (-w*.25,w*.25):
        light(x,0,h-.53,w*.41,d*.8,w*d*(2.18 if blinds else 4.15 if lab else 5.8))

def notes(x,y,z):
    with local(x,y,z,R.uniform(-.26,.26)):
        box(0,0,.009,.235,.302,.018,R.choice(['blue','杏橘','green','gold']))
        box(0,0,.019,.229,.295,.009,'纸面')
        for j in range(7):box(-.024,.116-.021*j,.024,.132+.02*sin(j),.002,.001,'老灰')
        rod((.077,-.106,.029),(.085,.047,.029),.005,'dark',6)

def board(d):
    with local(0,d/2-.079,0):
        box(0,-.01,1.95,7.1,.019,3.89,'教室涂料')
        box(0,-.082,1.91,5.36,.13,1.49,'墨绿')
        box(0,-.144,1.158,5.41,.099,.041,'aluminium')
        box(0,-.191,1.91,2.47,.09,1.48,'black')
        box(0,-.245,1.91,2.39,.022,1.36,'教学屏')
        for j in range(4):box(-.76,-.26,2.39-j*.088,.61-j*.09,.003,.03,'纸面')
        for s in [-1,1]:
            box(2.93*s,-.113,2.86,.213,.165,.313,'black')
            rod((2.93*s,-.19,2.81),(2.93*s,-.203,2.81),.068,'dark',12)
        rod((0,-.056,3.155),(0,-.137,3.155),.206,'dark',32)
        rod((0,-.138,3.155),(0,-.144,3.155),.188,'纸面',32)
        for i in range(12):
            a=pi*i/6;box(.156*sin(a),-.15,3.155+.156*cos(a),.013,.01,.019,'black')
        for a in (-1,.98):beam((0,-.16,3.155),(.119*sin(a),-.16,3.155+.119*cos(a)),.013,.013,'black')
        box(0,-1.53,.48,1.67,.61,.96,'杏色木皮')
        box(0,-1.53,.986,1.79,.727,.055,'木讲台')
        box(0,-1.842,.49,1.49,.02,.72,'象牙清漆')
        notes(.37,-1.51,1.015)
        box(3.6,-.65,1.03,.52,.43,2.06,'象牙清漆')
        box(3.6,-.87,1.5,.36,.014,.84,'dark')
        for j in range(20):box(3.6,-.896,1.105+j*.042,.36,.04,.019,'aluminium')

def molded():
    # Waterfall seat, rounded shoulders and a slot in the back.
    shape=[(.18,.423,.202),(.16,.45,.219),(-.115,.435,.195),(-.177,.46,.167),(-.207,.516,.143),(-.219,.589,.157),(-.238,.704,.203),(-.254,.794,.213),(-.267,.86,.178)]
    verts=[(s*w,y,z+h) for y,z,w in shape for s,h in ((-1,0),(1,0),(1,-.019),(-1,-.019))]
    faces=[(0,3,2,1),(32,33,34,35)]
    for j in range(len(shape)-1):
        for k in range(4):
            a=j*4+k;b=j*4+(k+1)%4;faces.append((a,b,b+4,a+4))
    mesh(verts,faces,'冰湖蓝')
    box(0,-.272,.814,.103,.016,.023,'象牙清漆')
    for s in [-1,1]:
        x=.171*s
        for y in (-.164,.142):beam((x,y,.032),(x,y*.82,.431),.026,.026,'象牙清漆')
        box(x,0,.026,.029,.424,.028,'象牙清漆')
        box(x,-.2,.021,.036,.061,.042,'black')

def classroom(stepped=False):
    h,d,w=(4.76,15,14.6) if stepped else (3.94,12.2,9.4)
    shell(w,d,h);board(d)
    with local(-w/2+.098,d/2-1.026,0,-pi/2):
        box(0,0,1.144,1.206,.127,2.288,'杏色木皮')
        box(0,.078,1.099,1.055,.055,2.198,'dark')
        with local(-.51,.12,0,.49):
            box(.51,0,1.096,1.02,.054,2.19,'杏色木皮')
            box(.51,.036,1.578,.764,.022,.709,'glass')
            rod((.759,.09,.971),(.934,.09,.971),.022,'steel')
    for j in range(1,ceil(d/.8)):box(0,-d/2+j*.8,h-.003,w,.012,.006,'aluminium')
    for j in range(1,ceil(w/.8)):box(-w/2+j*.8,0,h-.003,.012,d,.006,'aluminium')
    for y in (-4,-1.3,1.4,4.1):
        for x in [-w*.223,w*.223]:
            for s in (-1,1):box(x+s*.92,y,h-.178,.013,.013,.35,'steel')
            box(x,y,h-.348,2.51,.099,.048,'aluminium')
            box(x,y,h-.382,2.46,.072,.023,'日光灯')
    for row in range(8 if stepped else 7):
        y=d/2-3.08-row*1.12;z=row*.139 if stepped else 0
        if z:box(0,y-.295,z/2,w-.21,1.12,z,'浅枫')
        for i in range(-3 if stepped else -2,4 if stepped else 3):
            x=i*(1.855 if stepped else 1.65)
            with local(x,y,z):
                box(0,0,.729,1.294,.448,.055,'象牙清漆')
                box(0,0,.76,1.267,.426,.013,'杏色木皮')
                box(0,.18,.55,1.23,.045,.301,'象牙清漆')
                box(0,0,.499,1.21,.37,.033,'象牙清漆')
                if R.random()<.23:notes(.23,0,.768)
                for s in [-1,1]:
                    box(s*.597,0,.369,.052,.057,.669,'象牙清漆')
                    box(s*.597,0,.023,.059,.421,.046,'象牙清漆')
                    with local(s*.301,-.531+R.uniform(-.07,.07),0,R.uniform(-.064,.064)):molded()
    shot('阶梯教室' if stepped else '博学楼 F204',(-.28,-d/2+.71,2.54 if stepped else 1.43),(0,d/2-.4,1.75),26)

def reading():
    shell(15.9,16,3.95)
    for x in [-5,-1,3,6]:
        box(x,0,3.927,.157,15.83,.041,'日光灯')
        for y in [-5,0,5]:
            box(x-.63,y,3.928,.334,.81,.034,'granite')
            for j in range(13):box(x-.63,y-.356+.056*j,3.9,.326,.027,.021,'aluminium')
    for n in range(4):
        y=-4.57+n*2.696
        for i in range(5):
            x=-3.58+i*2.125
            box(x,y,.736,2.12,1.115,.063,'杏色木皮')
            if R.random()<.48:notes(x,y-.287,.768)
            for s in (-1,1):
                for t in (-1,1):box(x+s*.977,y+t*.491,.351,.054,.054,.702,'dark')
                for t in (-1,0,1):
                    with local(x+t*.695,y+s*(.719+R.uniform(-.033,.062)),0,pi if s>0 else 0):
                        box(0,0,.447,.421,.429,.041,'杏色木皮')
                        box(0,-.191,.772,.394,.032,.167,'杏色木皮')
                        for u in [-1,1]:
                            box(u*.198,-.195,.449,.029,.028,.898,'dark')
                            box(u*.198,.185,.215,.029,.028,.43,'dark')
                            box(u*.198,0,.219,.027,.398,.025,'dark')
                            box(u*.199,-.213,.776,.016,.012,.015,'aluminium')
    for i in range(5):
        x=-5.5+2.61*i
        box(x,6.93,.913,2.53,.05,1.826,'杏色木皮')
        for j in (-1,0,1):box(x+j*1.237,6.72,.913,.053,.394,1.826,'杏色木皮')
        for k in range(5):
            z=.12+.416*k
            box(x,6.705,z,2.49,.42,.047,'杏色木皮')
    for y in (-1.8,3.18):
        with local(-7.17,y,0,pi/2):lounge(False)
        with local(-5.668,y):tea_table()
        with local(-5.942,y+1.325):lounge(False,True)
    with local(-5.955,-5.695,0,-.36):
        box(0,0,.82,.764,.038,1.053,'纸面')
        for s in (-1,1):
            beam((s*.388,-.07,.01),(s*.388,0,1.36),.022,.021,'dark')
            beam((s*.388,.45,.01),(s*.388,0,1.36),.022,.021,'dark')
        sign('自修专区管理规定',0,-.024,1.107,.093,'阅览橘')
        for k in range(16):box(-.035,-.023,.98-.034*k,.57-.139*(k%4==3),.005,.007,'老灰')
    shot('自修专区',(-6.61,-7.57,1.49),(1.79,.98,1.04),19)

def pendant(x,y,h):
    rod((x,y,h),(x,y,4.43),.012,'gold',6)
    rod((x,y,h-.176),(x,y,h+.024),.103,'纸灯罩',14)
    for j in range(9):
        a=tau*j/9
        seg=[(x+r*cos(a),y+r*sin(a),h+z) for r,z in [(.06,.042),(.181,-.04),(.173,-.131),(.059,-.195)]]
        for p,q in zip(seg,seg[1:]):beam(p,q,.008,.008,'gold')

def umbrella(x,y,z,r):
    rod((x,y,z),(x,y,4.43),.01,'wood',6)
    verts=[(x+r*cos(j*pi/10),y+r*sin(j*pi/10),z-.167) for j in range(20)]+[(x,y,z)]
    mesh(verts,[(j,(j+1)%20,20) for j in range(20)],R.choice(['纸面','蕊心','纸面']))
    for j,p in enumerate(verts[:-1]):
        beam(verts[-1],p,.009,.01,'wood')
        if j%3==0:ball(x+(p[0]-x)*.88,y+(p[1]-y)*.88,z-.153,.067,.059,.014,'花瓣',6)

def booth(x,y,c):
    with local(x,y):
        box(0,0,.271,.994,1.45,.289,'杏色木皮')
        for s in (-1,1):
            for u in (-1,1):box(s*.392,u*.61,.072,.056,.051,.144,'wood')
            box(s*.31,0,.465,.448,1.473,.124,c)
        if c=='杏橘':
            for j in range(8):
                u=(j-3.5)*.184
                box(0,u,.8,.213,.181,.649,c)
                for s in (-1,1):ball(s*.089,u,.79,.036,.087,.353,c,8)
        else:
            for j in range(3):
                rod((0,-.729,.594+.203*j),(0,.729,.594+.203*j),.124,c,12)
    with local(x+1.13,y):
        box(0,0,.028,.604,.873,.054,'dark')
        box(0,0,.39,.151,.151,.69,'black')
        box(0,0,.724,.806,1.345,.051,'杏色木皮')
        box(0,0,.755,.809,1.35,.015,'象牙清漆')
        if R.random()<.52:
            box(.03,.416,.865,.174,.028,.205,'纸面')
            sign('光盘行动',.03,.396,.912,.036,'green')
        elif R.random()<.57:
            box(0,-.298,.78,.413,.35,.031,'steel')
            rod((0,-.298,.792),(0,-.298,.852),.104,'纸面',12)
            rod((0,-.298,.85),(0,-.298,.856),.091,'wood',12)
            for i in [-1,1]:box(.138+.009*i,-.298,.801,.006,.255,.008,'wood',.043)

def service(menus,steel=False):
    for j,name in enumerate(menus):
        with local((j-(len(menus)-1)/2)*3.1,0):
            box(0,.49,1.83,3.1,.132,3.66,'象牙清漆')
            box(0,-.41,.475,3.097,1.37,.954,'杏色木皮')
            box(0,-.463,.98,3.099,1.448,.073,'浅瓷')
            box(0,-.58,2.49,3.098,1.62,.576,'杏色木皮')
            box(0,-1.413,2.49,3.045,.046,.513,'纸面')
            sign(name,0,-1.455,2.49,.294,'red')
            box(0,-1.256,2.18,2.76,.11,.035,'纸灯罩')
            for s in [-1,1]:box(s*1.507,-.847,1.616,.049,.049,1.2,'steel')
            box(0,-.848,1.838,3.05,.283,.039,'aluminium')
            if steel:
                for u in (-1.48,0,1.48):box(u,-1.096,1.58,.068,.082,1.134,'black')
                for z in [1.216,1.851,2.143]:box(0,-1.096,z,3.071,.079,.069,'black')
                for s in (-1,1):box(.743*s,-1.096,1.704,1.395,.018,.831,'取餐玻璃')
                box(0,-.56,1.023,3.061,1.121,.051,'steel')
                for u in [-.829,-.284,.261,.806]:
                    for v in [-.292,-.824]:
                        box(u,v,1.061,.506,.497,.084,'镜面不锈钢')
                        box(u,v,1.107,.455,.446,.018,R.choice(['茎叶','杏橘','gold','wood']))
                        for k in range(4):ball(u+R.uniform(-.149,.149),v+R.uniform(-.163,.163),1.132,.066,.071,.042,R.choice(['茎叶','杏橘','gold','wood']),6)
                        beam((u,v,1.134),(u+.025,v+.221,1.258),.022,.013,'steel')
                for x in (-1.289,1.256):
                    for k in range(11):
                        box(x,-.817,1.064+.028*k,.347,.451,.021,'餐台钢脚')
                        box(x,-.817,1.077+.028*k,.274,.379,.006,'象牙清漆')
                continue
            for i in range(5):
                x=(i-2)*.552
                box(x,-.584,1.073,.502,.606,.122,'steel')
                box(x,-.584,1.138,.457,.559,.018,R.choice(['茎叶','杏橘','gold','wood']))
                for k in range(5):ball(x+R.uniform(-.14,.14),-.58+R.uniform(-.182,.183),1.154,.058,.06,.044,R.choice(['茎叶','杏橘','gold','wood']),6)
                beam((x,-.54,1.165),(x,-.23,1.312),.019,.013,'steel')

def dining():
    # The existing glazed frontage is at y=-21. These booths sit inside the front columns.
    tiles(25,10.8)
    box(0,0,4.53,25,10.8,.184,'象牙清漆')
    box(0,-3.2,4.428,24.98,4.36,.023,'black')
    for x in [-8,0,8]:light(x,0,4.05,6.4,8.16,1030,True)
    for j in range(9):
        x=(j-4)*2.26
        for y,c in [(-3.53,'杏橘'),(-.38,'嫩绿')]:
            if j<8:booth(x,y,c)
            else:
                box(x,y,.256,.945,1.44,.491,'杏色木皮')
                box(x,y,.781,.206,1.448,.696,c)
        umbrella(x,-3.6+R.uniform(-.66,.66),R.uniform(3.68,4.04),R.uniform(.421,.694))
        pendant(x+.89,-1.66,3.21+.13*sin(j))
        for k in range(6):
            u=x+R.uniform(-.83,.83);y=-3.14+R.uniform(-1.35,1.22)
            beam((x,-3.14,4.421),(u,y,4.18),.042,.042,'wood')
            for p in range(17):
                ball(u+R.uniform(-.46,.46),y+R.uniform(-.448,.448),4.18+R.uniform(-.186,.163),.115,.104,.086,R.choice(['花瓣','蕊心']),6)
    for j in range(6):
        x=(j-2.5)*3.25
        for s in [-1,1]:rod((x+.47*s,1.02,4.391),(x+.47*s,1.02,4.449),.083,'日光灯',12)
        box(x,1.59,.659,2.66,.397,1.318,'杏色木皮')
        box(x,1.381,1.18,2.66,.029,.053,'纸灯罩')
        for k in range(15):
            u=x-1.164+.165*k
            ball(u,1.598,1.442,.16,.176,.168,R.choice(['茎叶','green']),7)
            ball(u,1.592,1.59,.044,.057,.049,'yellow',6)
    with local(0,4.55):service(['风味小吃','阳光自选','阳光自选','阳光自选','风味小吃'])
    for j in range(-7,8):
        x=j*1.321
        box(x,-5.387,2.291,1.259,.043,4.272,'高窗漫光')
        box(x,-5.361,2.877,1.272,.034,.061,'dark')
        box(x+.653,-5.384,2.291,.071,.081,4.272,'dark')
    for s in [-1,1]:
        box(12.38*s,0,2.192,.215,10.744,4.379,'象牙清漆')
        for j in range(6):
            box(12.251*s,1.388*j-3.43,1.947,.051,1.113,3.841,'glass')
            for k in range(8):box(12.198*s,1.388*j-3.89+.135*k,1.944,.054,.037,3.878,'dark')
    shot('沁香园卡座',(-8.35,-4.79,1.48),(-1.65,-1.34,1.55),21)

def yixiang():
    tiles(22.1,12)
    box(0,0,4.619,22.1,12,.158,'black')
    for i in (-1,1):
        light(i*4.61,0,3.937,8.3,9.27,1060)
        for y in [-2.39,2.21]:
            x=7.614*i
            box(x,y,2.263,.55,.55,4.526,'杏色木皮')
            box(x,y,.163,.594,.594,.326,'steel')
            for s in [-1,1]:box(x+.263*s,y-.278,2.262,.025,.028,4.52,'wood')
        box(10.986*i,0,2.253,.102,12,4.506,'象牙清漆')
        for j in range(-1,2):
            box(10.9*i,3.73*j,2.126,.047,3.337,2.6,'dark')
            for k in (-1,0,1):box(10.838*i,3.73*j+1.069*k,2.118,.039,1.016,2.432,'借阅玻璃')
    for y in [-4,-2,0,2,4]:
        box(0,y,4.32,21.787,.182,.383,'dark')
        rod((-10.868,y-.257,4.242),(10.868,y-.257,4.242),.068,'老灰',8)
    for u in (-9,-6,-3,0,3,6,9):
        box(u,0,3.977,.184,11.92,.073,'black')
        box(u,0,3.922,.128,11.91,.042,'日光灯')
        for y in [-4.71,0,4.71]:box(u,y,4.223,.021,.022,.442,'steel')
        for j in range(2):
            with local(u,-3.98+j*3):
                box(0,0,.758,1.78,.866,.061,'杏色木皮')
                for s in (-1,1):
                    box(0,.716*s,.16,1.607,.041,.052,'餐台钢脚')
                    for k in (-1,1):
                        box(.748*k,.347*s,.36,.046,.041,.72,'餐台钢脚')
                        box(.748*k,.518*s,.161,.046,.421,.048,'餐台钢脚')
                        with local(k*.443,s*.721,0,pi if s>0 else 0):
                            box(0,0,.403,.063,.046,.123,'餐台钢脚')
                            box(0,0,.261,.069,.051,.21,'餐台钢脚')
                            box(0,0,.443,.462,.407,.045,'餐椅蓝')
                            for t in [-1,1]:beam((t*.168,-.149,.402),(t*.168,-.214,.801),.028,.028,'餐台钢脚')
                            box(0,-.221,.731,.444,.049,.227,'餐椅蓝')
                            rod((-.214,-.221,.838),(.214,-.221,.838),.023,'餐椅蓝',8)
                if j==1:
                    rod((0,0,.792),(0,0,.985),.046,'aluminium')
                    rod((0,0,.985),(0,0,1.023),.048,'dark')
    with local(0,4.76):service(['面食','套餐','稻粱欢','小炒','汤粥'],True)
    shot('溢香园',(-4.53,-5.53,1.64),(.11,3.44,1.78),21)

def arc(x,y,r,a,b):
    p=[(x+(r+d)*cos(a+(b-a)*i/52),y+(r+d)*sin(a+(b-a)*i/52),.035) for i in range(53) for d in (-.027,.027)]
    mesh(p,[(i,i+1,i+3,i+2) for i in range(0,104,2)],'纸面')

def basketball():
    for j in range(-45,46):
        y=j*.197
        box(0,y,.004,33.4,.005,.001,'场板接缝')
        for k in range(-5,6):
            box(k*2.81+.57*(j%4),y+.098,.004,.005,.197,.001,'场板接缝')
    for s in (-1,1):
        for j in range(6):
            z=(.81+j*.72)*11.6/11.17
            for k in range(-24,25):
                x=.57*k
                if k%11==0:continue
                m='球馆天蓝' if (abs(k)//11+j//3)%2==0 else 'blue'
                box(x,s*(9.222+j),z+.196,.497,.099,.377,m)
                box(x,s*(9+j),z+.029,.492,.475,.048,m)
                box(x,s*(9.159+j),z+.25,.143,.016,.046,'纸面')
        with local(31.79*s,0,0,-s*pi/2):
            for i in range(-9,10):
                x=i*1.969
                box(x,0,5.134,1.804,.117,5.967,'篮球馆高窗')
                box(x+.959,-.104,5.134,.135,.16,6.163,'象牙清漆')
                for z in (2.189,4.138,6.093,8.111):box(x,-.099,z,1.97,.192,.088,'dark')
                for j in range(2):box(x-.493+j*.983,-.053,1.069,.967,.245,2.122,'篮球馆护垫')
            box(0,-.775,5.044,6.91,.161,3.296,'dark')
        for j in range(-12,13):
            x=2.422*j
            box(x,s*19.087,6.796,2.235,.102,2.281,'篮球馆高窗')
            box(x,s*18.987,6.737,.089,.151,2.379,'老灰')
            box(x,s*18.997,6.683,2.415,.153,.087,'老灰')
        with local(14*s,0,0,-s*pi/2):
            for u in (-1,1):
                box(.306*u,-.087,3.415,.037,.012,.457,'red')
                box(0,-.088,3.415+.217*u,.632,.013,.028,'red')
            box(0,.996,1.015,.503,.482,2.019,'篮球馆护垫')
            beam((0,.96,2.203),(0,.155,3.119),.068,.067,'steel')
        for j in range(3):
            with local(-7.9+7.9*j,8.01*s,0):
                box(0,0,.485,3.32,.453,.076,'球馆木漆')
                for u in (-1,1):box(u*1.288,0,.221,.086,.347,.442,'老灰')
        for j in range(5):
            with local(s*18,3+j*.48,.132):
                box(0,0,.054,.55,.55,.111,'black')
                rod((0,0,.076),(0,0,.517),.067,'杏橘')
                rod((0,0,.314),(0,0,.427),.078,'纸面')
    box(0,0,.036,.054,14.89,.004,'纸面')
    arc(0,0,1.8,0,tau)
    for s in (-1,1):
        with local(0,0,0,0 if s==1 else pi):
            box(8.2,0,.036,.053,4.9,.004,'纸面')
            for t in [-1,1]:
                box(11.08,2.45*t,.036,5.74,.053,.004,'纸面')
                box(12.4,6.6*t,.036,3.12,.053,.004,'纸面')
            arc(8.2,0,1.8,0,tau)
            arc(12.275,0,6.75,pi-asin(6.6/6.75),pi+asin(6.6/6.75))
            for i in range(12):
                a=tau*i/12
                for t in [-1,1]:
                    b=a+t*pi/6
                    rod((13.68+.218*cos(a),.218*sin(a),3.181),(13.68+.143*cos(b),.143*sin(b),2.782),.005,'纸面',5)
            for y in [-.44,.44]:beam((14.859,0,3.23),(14.115,y,3.67),.071,.079,'steel')
            with local(30.76,0,0,-pi/2):
                box(0,0,4.83,6.25,.216,2.65,'black')
                sign('主队          客队',0,-.13,5.45,.42,'纸面')
                sign('00    10:00    00',0,-.13,4.59,.88,'amber')
    for j in range(-4,5):
        x=j*6.7
        for z in [8.22,9.51]:box(x,0,z,.197,40.69,.148,'老灰')
        for i in range(20):
            beam((x,(i-10)*2,8.22+1.29*(i%2)),(x,(i-9)*2,9.51-1.29*(i%2)),.104,.102,'steel')
        for y in (-13,-6,0,6,13):
            rod((x,y,8.22),(x,y,7.94),.052,'steel')
            rod((x,y,7.94),(x,y,7.78),.249,'aluminium',12)
            rod((x,y,7.78),(x,y,7.749),.226,'日光灯',12)
    for x in [-17,0,17]:light(x,0,7.7,14,23,5450)
    shot('室内篮球场',(-16.14,-7.37,2.07),(3.19,1.61,2.76),22)

def equipment():
    shell(9.4,14.5,4.03,lab=True)
    # Wall-side teaching station and service cabinets. Keep the aisle free.
    with local(-4.111,.12,0,pi/2):
        box(0,0,.438,9.72,.79,.876,'实训柜蓝')
        box(0,-.016,.907,9.858,.908,.065,'墨绿')
        for j in range(14):
            x=(j-6.5)*.682
            box(x,-.419,.464,.659,.057,.73,'象牙清漆')
            box(x,-.459,.722,.311,.048,.027,'steel')
            if j%3==1:
                box(x,-.041,.997,.475,.398,.115,'象牙清漆')
                box(x,-.251,1.001,.249,.027,.085,'black')
                rod((x,-.015,1.054),(x,-.015,1.105),.154,'steel',14)
                rod((x,-.015,1.11),(x,-.015,1.348),.082,'glass',10)
            if j%4==2:notes(x,-.152,.941)
        for i in range(4):
            x=(i-1.5)*2.298
            box(x,.18,1.662,.093,.086,1.436,'aluminium')
            box(x,.16,2.312,2.256,.359,.078,'象牙清漆')
            for j in range(8):
                u=x-.831+j*.226
                rod((u,.089,2.354),(u,.089,2.509),.069,'wood' if j%2 else 'glass')
                rod((u,.089,2.505),(u,.089,2.582),.033,'dark')
                box(u,.018,2.439,.091,.008,.061,'纸面')
    for j in range(4):
        x=-3.841+.937*j
        box(x,6.702,1.068,.928,.746,2.136,'实训柜蓝')
        for s in (-1,1):
            u=x+s*.221
            box(u,6.31,1.113,.414,.031,1.911,'象牙清漆')
            box(u,6.285,1.481,.346,.023,.938,'glass')
            box(u-s*.131,6.246,.853,.039,.061,.201,'steel')
            for k in range(3):box(u,6.255,.266+.036*k,.221,.017,.013,'老灰')
    box(-.028,7.098,1.143,.914,.164,2.286,'杏色木皮')
    box(-.028,6.991,1.66,.632,.038,.825,'glass')
    box(-.319,6.951,.977,.209,.125,.047,'aluminium')
    box(1.51,7.081,1.96,1.438,.083,1.5,'实训柜蓝')
    sign('实训室管理制度',1.51,7.016,2.497,.142,'纸面')
    for j in range(9):box(1.476,7.016,2.281-.101*j,1.159-.129*(j%3),.01,.021,'象牙清漆')
    for x in [-2.829,-1.34]:
        rod((x,4.509,.39),(x,4.509,.46),.216,'老灰',16)
        for j in range(4):
            a=j*pi/2+.77
            rod((x+.194*cos(a),4.509+.194*sin(a),.01),(x+.156*cos(a),4.509+.156*sin(a),.392),.016,'steel',6)
    for j in [-1,0,1]:
        y=4.36*j
        box(0,y,3.84,9.23,.17,.344,'象牙清漆')
        box(2.2,y,3.405,1.4,1.35,.211,'aluminium')
        box(2.2,y,3.275,1.25,1.185,.043,'老灰')
        for s in [-1,1]:
            box(2.2+s*.493,y,3.58,.039,.043,.24,'steel')
            box(-1.047,y+1.08*s,3.76,.016,.016,.54,'steel')
        box(-1.047,y,3.444,.135,3.87,.073,'日光灯')
    rod((2.2,-7,3.595),(2.2,7,3.595),.131,'steel',12)
    for j in range(64):
        for x in [.437,3.617]:box(x,.192*(j-31.5),.002,.129,.194,.004,'yellow' if j%2 else 'black')
    for y in (-3.923,0,3.923):
        with local(2.054,y):
            for x in (-1.19,1.19):
                box(x,0,.174,.08,3.75,.133,'镜面不锈钢')
                for t in (-1,1):
                    box(x,t*1.781,1.154,.082,.079,2.03,'镜面不锈钢')
                    rod((x-.02,t*1.784,.084),(x+.02,t*1.784,.084),.081,'dark')
            for t in (-1,1):
                for z in (.175,2.151):box(0,1.782*t,z,2.36,.083,.084,'镜面不锈钢')
            for i in (-1,0,1):box(0,1.1*i,.182,2.31,.117,.119,'steel')
            box(.055,.793,1.3,1.16,1.389,1.61,'镜面不锈钢')
            box(-.541,.793,1.245,.052,1.149,1.177,'steel')
            box(-.572,.793,1.363,.033,1.052,.71,'glass')
            for s in (-1,1):
                for n in range(7):
                    rod((-.589,.793+s*.542,.76+.167*n),(-.622,.793+s*.542,.76+.167*n),.019,'aluminium',6)
                box(.072,s*.599+.793,.364,.951,.089,.24,'steel')
            rod((.42,-.886,.262),(.42,-.886,2.479),.343,'镜面不锈钢',24)
            for z in (.395,1.517,2.331):
                rod((.42,-.886,z),(.42,-.886,z+.065),.396,'镜面不锈钢',24)
                for j in range(12):
                    a=j*pi/6;x=.42+.365*cos(a);u=-.886+.365*sin(a)
                    rod((x,u,z-.014),(x,u,z+.081),.013,'steel',6)
            ball(.42,-.886,2.473,.34,.34,.156,'镜面不锈钢',16)
            rod((.18,-.886,1.917),(-.112,-.886,1.917),.148,'镜面不锈钢',16)
            rod((-.103,-.886,1.917),(-.141,-.886,1.917),.191,'aluminium',16)
            rod((-.14,-.886,1.917),(-.148,-.886,1.917),.13,'glass',16)
            points=[(.42,-.886,2.57),(.42,-.886,2.74),(.42,-.84,2.864),(.42,-.73,2.919),(.42,.71,2.919),(.42,.834,2.857),(.42,.887,2.748),(.42,.887,2.073)]
            for p,q in zip(points,points[1:]):rod(p,q,.066,'镜面不锈钢',12)
            for p in points[1:-1]:ball(*p,.067,.067,.067,'镜面不锈钢',8)
            rod((-.644,-.767,.623),(-.346,-.767,.623),.381,'风机蓝',24)
            rod((-1.052,-.767,.623),(-.648,-.767,.623),.184,'blue',14)
            for j in range(12):
                a=j*pi/6;u=-.767+.184*sin(a);z=.623+.184*cos(a)
                rod((-1.022,u,z),(-.717,u,z),.017,'steel',5)
            box(-.491,-1.057,.913,.253,.187,.57,'风机蓝')
            box(-.492,-1.063,1.214,.251,.231,.156,'杏橘')
            for u in (-.279,.964):
                rod((-.871,u,.24),(-.871,u,2.32),.042,'镜面不锈钢')
                rod((-.871,u,2.32),(.061,u,2.32),.042,'镜面不锈钢')
                rod((.061,u,2.321),(.061,u,1.979),.042,'镜面不锈钢')
                rod((-.878,u,1.715),(-1.028,u,1.715),.034,'steel')
                rod((-1.02,u,1.715),(-1.045,u,1.715),.089,'red',12)
    shot('乐学楼实训室',(-1.573,-6.666,1.61),(1.28,-.47,1.398),21)

def pool():
    for s in (-1,1):
        for i in range(6):
            y=2.5*(i-2.5)
            x=s*13.19
            box(x,y,.261,.369,.372,.512,'steel')
            box(x,y,.542,.729,.743,.064,'white')
            box(x,y,.581,.681,.692,.02,'blue')
            sign(str(i+1),x-.193*s,y,.341,.173,'black',-s*pi/2)
        for j in range(-2,3):
            for k in range(17):box(s*(.39+.715*k),2.5*j,.135,.338,.072,.022,'纸面' if k<13 else 'red')
    for s in (-1,1):
        box(15.292*s,0,7.64,.18,15.37,.094,'日光灯')
        box(15.292*s,0,7.803,.228,15.37,.228,'aluminium')
    light(0,0,7.18,24,14,650)
    shot('泳池',(-15.342,-8.592,1.61),(3.82,2.589,.968),20)

def lounge(mint=True,single=False):
    width=.88 if single else 1.78
    edge='借阅灰' if single else ('借阅青' if mint else '象牙清漆')
    pad='借阅灰' if mint or single else '阅览橘'
    back=edge if mint or single else '阅览橘'
    for s in [-1,1]:
        for j in [-1,1]:box(s*(width/2-.134),j*.28,.083,.053,.053,.166,'dark')
        box(s*(width/2-.071),.017,.415,.142,.797,.554,edge)
        rod((s*(width/2-.071),-.372,.685),(s*(width/2-.071),.398,.685),.071,edge,12)
    box(0,0,.218,width-.084,.792,.173,edge)
    box(0,.347,.582,width-.132,.149,.788,edge)
    pieces=1 if single else 2
    pitch=(width-.317)/pieces
    for i in range(pieces):
        x=(i-(pieces-1)/2)*pitch
        box(x,-.092,.372,pitch-.017,.594,.15,pad)
        rod((x-pitch*.482,-.382,.373),(x+pitch*.482,-.382,.373),.074,pad,12)
        beam((x,.153,.45),(x,.228,.936),pitch-.021,.126,back)
        rod((x-pitch*.47,.228,.936),(x+pitch*.47,.228,.936),.063,back,12)

def tea_table():
    box(0,0,.42,.766,1.046,.055,'杏色木皮')
    for s in (-1,1):
        for j in (-1,1):box(s*.32,j*.47,.198,.034,.034,.396,'dark')
        box(s*.32,0,.043,.029,.95,.036,'dark')
    notes(.012,.179,.448)

def shelf_spines(x,y,z,w):
    # Books have separate spine, page block, cover edge and unique dimensions.
    u=-w/2
    colours=['借阅灰','象牙清漆','纸面','red','教学墙蓝','老灰','阅览橘','杏色木皮','green']
    while u<w/2-.041:
        d=min(w/2-u,R.uniform(.025,.066))
        h=R.uniform(.211,.314)
        v=y+R.uniform(-.019,.024)
        a=x+u;b=x+u+d-.0016
        mesh([(a,v,z),(b,v,z),(b,v,z+h),(a,v,z+h),(a,v+.172,z+h),(b,v+.172,z+h),(b,v+.172,z),(a,v+.172,z)],
             [(0,1,2,3),(1,6,5,2),(7,0,3,4)],R.choice(colours))
        mesh([(a,v,z+h),(b,v,z+h),(b,v+.172,z+h),(a,v+.172,z+h)],[(0,1,2,3)],'纸面')
        if R.random()<.4:
            mesh([(a+.004,v-.001,z+.044),(b-.004,v-.001,z+.044),(b-.004,v-.001,z+.078),(a+.004,v-.001,z+.078)],[(0,1,2,3)],'纸面')
        u+=d

def library_stack(marker):
    box(0,0,1.076,5.788,.05,2.144,'书架胡桃木')
    for i in range(7):box((i-3)*.958,0,1.074,.035,.63,2.148,'杏色木皮' if i in (0,6) else '书架胡桃木')
    for i in range(7):
        h=.075+.343*i
        box(0,0,h,5.75,.6,.025,'书架胡桃木')
        if i<6:
            for s in (-1,1):
                with local(0,0,h+.014,0 if s<0 else pi):
                    for k in range(6):shelf_spines((k-2.5)*.958,-.251,0,.895)
    with local(2.91,0,0,pi/2):
        box(0,-.019,1.432,.431,.032,1.033,'书架胡桃木')
        box(0,-.039,1.432,.394,.012,.994,'纸面')
        box(0,-.047,1.795,.392,.006,.257,'借阅灰')
        sign('50' if marker else 'A',0,-.057,1.799,.165,'纸面')
        for j,t in enumerate('借阅区'):sign(t,0,-.054,1.545-.141*j,.119,'书架胡桃木')
        for j in range(3):box(-.021,-.055,1.002+.034*j,.278,.004,.008,'老灰')
    box(3.315,0,.392,.437,.462,.059,'杏色木皮')
    for s in (-1,1):box(3.315,s*.18,.185,.386,.055,.37,'杏色木皮')

def display_round():
    rod((0,0,.012),(0,0,1.31),.38,'书台红木',40)
    for j,r in enumerate((1.18,.937,.695)):
        z=.194+j*.379
        rod((0,0,z-.072),(0,0,z),r,'书台红木',52)
        n=round(2*pi*r/.338)
        for k in range(n):
            with local(0,0,z,tau*k/n):
                box(0,-r+.166,.086,.199,.057,.172,'书架胡桃木')
                book=R.choice(['纸面','green','教学墙蓝','white','杏色木皮','阅览橘'])
                box(0,-r+.111,.137,.197,.046,.274,book)
                box(0,-r+.086,.179,.127,.006,.022,'纸面' if book!='纸面' else '老灰')
                box(0,-r+.086,.137,.094,.006,.011,'老灰')
    rod((0,0,1.297),(0,0,1.36),.437,'书台红木',36)

def reading_group():
    box(0,0,.766,2.704,1.23,.058,'杏色木皮')
    box(0,0,.799,1.909,.144,.021,'aluminium')
    for s in (-1,1):
        box(s*.566,0,.819,.31,.112,.029,'dark')
        for j in range(3):box(s*.566+(j-1)*.071,0,.838,.043,.058,.011,'纸面')
        for j in (-1,1):box(s*1.235,j*.537,.367,.059,.059,.735,'black')
        for i in (-1,0,1):
            with local(i*.856,s*(.781+R.uniform(-.05,.05)),0,pi if s>0 else 0):
                box(0,0,.453,.457,.444,.042,'杏色木皮')
                box(0,-.215,.741,.434,.036,.177,'象牙清漆')
                for u in (-1,1):
                    box(u*.218,-.207,.443,.028,.031,.886,'black')
                    box(u*.218,.202,.216,.028,.031,.432,'black')
                    box(u*.218,.014,.173,.027,.426,.026,'black')
    if R.random()<.51:notes(.764,.286,.798)

def loan_zone():
    shell(16.73,39.43,4.39,True)
    for i in range(12):
        x=(i-5.5)*1.249
        box(x,19.59,2.159,1.249,.117,2.609,'black')
        box(x,19.513,1.943,1.145,.032,2.013,'借阅玻璃')
        box(x,19.506,3.217,1.15,.041,.359,'借阅玻璃')
        box(x,19.464,3.018,1.251,.071,.067,'black')
        if i%3==1:box(x,19.397,2.862,1.148,.03,1.049,'雾白卷帘')
    box(0,19.389,.854,15.09,.43,.083,'浅瓷')
    for x in (-6,-1.53,2.81,6.29):
        box(x,0,4.343,.115,39.19,.069,'借阅灯带')
        for j in range(8):
            y=(j-3.5)*4.838
            box(x-.506,y,4.327,.293,.741,.071,'aluminium')
            for k in range(12):box(x-.506,y-.304+.055*k,4.287,.251,.019,.012,'老灰')
    for i in range(10):
        y=-6.49+2.594*i
        with local(-3.045,y):library_stack(i==0)
        with local(4.193,y):reading_group()
    for i in (-1,1):
        with local(i*3.49,-12.712,0,-i*pi/2):
            lounge()
            with local(0,-1.348,0,pi/2):tea_table()
        with local(i*3.49,-10.416,0,-i*pi/2):lounge()
    with local(0,-11.791):display_round()
    with local(-5.477,-12.231,0,pi/2):
        box(0,0,.641,.624,.382,1.282,'杏色木皮')
        box(0,0,1.584,.764,.172,.57,'dark')
        box(0,-.091,1.584,.729,.026,.531,'教学屏')
        sign('三楼 A 区',0,-.116,1.735,.097,'black')
        sign('第三借阅区',0,-.116,1.604,.122,'black')
        sign('50 架',0,-.116,1.436,.111,'black')
    shot('第三借阅区书台',(-2.18,-16.54,1.473),(.18,-10.833,1.19),22)
    shot('借阅区临窗长桌',(1.422,-7.964,1.512),(2.752,4.181,1.235),21)

def qin_finishes():
    # The two rooms share a veneer direction, parallel to the long desk edges.
    if '阶梯扶手' in M:return
    mat('阶梯扶手','eeede7',.39,.26)
    mat('阶梯白墙','ecedea',.72)
    mat('阶梯银灰','d5d9d9',.35,.39)
    mat('阶梯幕布','676977',.75,texture='fabric')
    mat('阶梯地砖','d8d9d8',.26)
    mat('阶梯分缝','a8a7a4',.59)
    mat('阶梯天光','f1f8ff',.15,emit=4.8)
    mat('阶梯顶灯','f8fbff',.41,emit=4.62)
    mat('阶梯投屏','394353',.296,.14,emit=.24)
    mat('阶梯讲台','f8b637',.3,.15)
    mat('阶梯胶边','d6af77',.42)
    mat('阶梯面板','dfc599',.35)
    mat('阶梯座板','d7ab75',.398)
    # Fine directional grain, with a separate colour for vertical plywood.
    for key in ('阶梯面板','阶梯座板'):
        material=M[key]
        nodes=material.node_tree.nodes;link=material.node_tree.links.new
        surface=nodes.get('Principled BSDF')
        uv=nodes.new('ShaderNodeTexCoord');uv.location=(-1090,180)
        rot=nodes.new('ShaderNodeVectorRotate'); rot.rotation_type='Z_AXIS';rot.location=(-899,170)
        rot.inputs['Angle'].default_value=-atan2(.779,-.627)
        link(uv.outputs['Object'],rot.inputs['Vector'])
        scale=nodes.new('ShaderNodeVectorMath');scale.operation='MULTIPLY';scale.location=(-675,122)
        scale.inputs[1].default_value=(.87,17,22)
        link(rot.outputs[0],scale.inputs[0])
        grain=nodes.new('ShaderNodeTexNoise');grain.location=(-461,170)
        grain.inputs['Scale'].default_value=3.08
        grain.inputs['Detail'].default_value=4.9
        grain.inputs['Roughness'].default_value=.57
        link(scale.outputs[0],grain.inputs[0])
        ramp=nodes.new('ShaderNodeValToRGB');ramp.location=(-238,321)
        c=material.diffuse_color[:3]
        for i,f in enumerate((.78,1.18)):
            e=ramp.color_ramp.elements[i];e.position=(.308,.702)[i]
            e.color=[min(1,x*f) for x in c]+[1.]
        link(grain.outputs[0],ramp.inputs[0]);link(ramp.outputs[0],surface.inputs['Base Color'])

def qin_shade(x1,x2,bottom,top,opened):
    # The cloth hangs in gathered pleats and leaves a central strip of glass.
    for s in (-1,1):
        count=16
        xs=(x1 if s<0 else x2)
        v=[];f=[]
        for j in range(count*6+1):
            t=j/(count*6)
            for k in range(6):
                g=k/5
                x=xs-s*((x2-x1-opened)*.5+.046*g+.044*sin(9*t+g)*g)*t
                y=.212+(.063+g*.016)*sin(tau*t*count+.47*g)+.009*sin(t*25+g)
                z=top*(1-g)+(bottom+.015*sin(t*47))*g
                v.append((x,y,z))
                if j and k:
                    i=6*j+k;f.append((i-7,i-1,i,i-6))
        mesh(v,f,'阶梯幕布')

def qin_shell(w,d,h,window):
    wall='阶梯白墙'
    tiles(w,d,'阶梯地砖')
    for s in (-1,1):
        box(0,d/2*s,h/2,w,.096,h,wall)
        box(0,(d/2-.052)*s,.047,w,.018,.094,'阶梯分缝')
        with local(w/2*s,0,0,pi*.5*s):
            box(0,0,h/2,d,.108,h,wall)
            box(0,.062,.042,d,.022,.083,'阶梯分缝')
            if s==window:
                for j in range(3):
                    x=(j-1)*4.74
                    zbase=.73+max(0,1-s*(j-1))*.32
                    top=4.084
                    z=(zbase+top)*.5
                    box(x,.081,z,4.094,.061,top-zbase,'black')
                    for col in (-1.5,-.5,.5,1.5):
                        box(x+col,.12,z,.964,.022,top-zbase-.066,'阶梯天光')
                    box(x,.147,3.19,4.066,.042,.043,'dark')
                    box(x,.148,zbase-.034,4.167,.21,.062,'阶梯地砖')
                    qin_shade(x-2.093,x+2.093,zbase-.28,4.158,(1.05,.49,1.183)[j])
                continue
            # Recessed doorways at the ends of the aisle. Second door on the landing.
            for front in (-1,1):
                z0=0 if front>0 else 1.4
                with local(s*front*(d*.5-1.29),.076,z0):
                    box(0,0,1.172,1.742,.08,2.344,'阶梯胶边')
                    box(0,.044,1.132,1.59,.036,2.264,'dark')
                    for k in (-1,1):
                        with local(.78*k,.075,0,-k*(.359 if (k==1 and front==1) else .017)):
                            box(-.385*k,0,1.114,.77,.055,2.228,'阶梯面板')
                            box(-.408*k,.032,1.59,.29,.023,.74,'dark')
                            box(-.408*k,.048,1.59,.244,.016,.701,'glass')
                            rod((-.681*k,.083,.856),(-.681*k,.083,1.143),.021,'steel',7)
                            for z in (.858,1.14):rod((-.681*k,.025,z),(-.681*k,.092,z),.018,'steel',7)
    # Recessed grid ceiling with rows of flush lighting and perimeter air return.
    box(0,0,h+.039,w,d,.078,wall)
    for i in range(-13,14):box(.6*i,0,h-.004,.011,d,.009,'阶梯分缝')
    for i in range(-11,12):box(0,.6*i,h-.004,w,.011,.009,'阶梯分缝')
    for i in range(-5,6):
        for j in (-5,-3,-1,1,3,5):
            box(.6*i*2,j*.9,h-.018,1.179,.286,.027,'阶梯顶灯')
    for i in range(4):
        width,depth=(w,d) if i%2==0 else (d,w)
        with local(0,0,0,i*pi/2):
            box(0,depth/2-.46,h-.23,width-(1.834 if i%2 else 0),.91,.452,wall)
            for j in (-1,0,1):
                x=j*width*.288
                box(x,depth/2-.923,h-.253,1.574,.037,.185,'dark')
                for k in range(5):
                    box(x,depth/2-.944,h-.311+.032*k,1.54,.018,.009,'阶梯银灰')
                for k in range(-8,9):
                    box(x+k*.089,depth/2-.951,h-.25,.012,.012,.158,'阶梯银灰')
                box(x,depth/2-.466,h-.46,1.511,.32,.024,'阶梯银灰')
                for k in range(-5,6):box(x,depth/2-.466+.023*k,h-.481,1.46,.009,.017,wall)
            for j in (-3,-1,1,3):
                x=j*width*.113
                rod((x,depth/2-.44,h-.455),(x,depth/2-.44,h-.482),.082,'阶梯顶灯',14)
    for s in (-1,1):
        box(s*(w/2-.21),-.99,h/2,.335,.655,h,wall)
        box(s*(w/2-.255),-d/2+.288,h/2,.44,.471,h,wall)
        box(s*(w/2-.334),-d/2+.61,h-.788,.168,.184,.245,'black')
        light(s*w*.227,0,h-.41,w*.43,d*.84,w*d*3.48)
    light(0,5.72,h-.564,7.45,2.1,199)
    # Soft light from the high windows through the curtain openings.
    data=bpy.data.lights.new('勤学高窗 · 侧天光','AREA')
    data.shape='RECTANGLE';data.size=2.88;data.size_y=d*.82
    data.energy=725;data.color=(.842,.915,1)
    obj=bpy.data.objects.new('勤学高窗 · 侧天光',data);kit.link(obj)
    obj.matrix_world=kit.T@Matrix.Translation(((w/2-.48)*window,0,2.821))@Matrix.Rotation(window*pi/2,4,'Y')

def qin_back():
    # Rounded upper corners and swept backrest. Laminate has a slight bow at the centre.
    points=[]
    for i in range(11):
        q=i*.1
        x=(q-.5)*.501
        edge=abs(q-.5)*2
        y=-.68+.041*edge**2
        z=.852-.047*edge**5
        points.extend(((x,y,z),(x,y-.024,z),(x,y+.016,.478+.03*edge**6),(x,y+.041,.478+.03*edge**6)))
    faces=[(3,2,1,0),(40,41,42,43)]
    for j in range(10):
        for k in range(4):
            a=j*4+k;b=j*4+(k+1)%4
            faces.append((a,b,b+4,a+4))
    mesh(points,faces,'阶梯座板')
    for s in (-1,1):
        for z in (.571,.73):
            rod((s*.213,-.661,z),(s*.213,-.65,z),.009,'steel',6)

def qin_row(x,y,z,n,front):
    spacing=.587
    with local(x,y,z):
        # Jointed long worktop and modesty panel along the front row.
        for j in range(n):
            xx=(j-(n-1)/2)*spacing
            with local(xx,0):
                box(0,0,.738,spacing-.002,.328,.035,'阶梯胶边')
                box(0,0,.757,spacing-.002,.331,.007,'阶梯面板')
                if front:
                    box(0,.145,.523,spacing-.002,.026,.404,'阶梯面板')
                    for side in (-1,1):
                        for h in (.379,.661):
                            rod((.257*side,.157,h),(.257*side,.164,h),.008,'steel',6)
                else:
                    box(0,.008,.577,spacing-.032,.274,.023,'阶梯银灰')
                qin_back()
                # Offset from the modesty panel and fastened between two metal shoes.
                box(0,-.461,.434,.474,.351,.035,'阶梯胶边')
                box(0,-.465,.455,.466,.364,.012,'阶梯座板')
                box(0,-.623,.567,.35,.018,.026,'阶梯银灰')
                for s in (-1,1):
                    box(s*.192,-.611,.485,.033,.024,.173,'阶梯银灰')
        for j in range(n+1):
            xx=(j-n/2)*spacing
            with local(xx,0):
                # Silver pedestal, baseplate with anchor bolts and dark hinge.
                box(0,-.039,.013,.082,.451,.026,'阶梯银灰')
                for yy in (-.226,.148):
                    rod((0,yy,.027),(0,yy,.04),.022,'阶梯银灰',6)
                box(0,-.042,.38,.041,.076,.709,'阶梯扶手')
                box(0,-.02,.704,.043,.288,.038,'阶梯扶手')
                beam((0,-.039,.342),(0,-.48,.354),.039,.112,'阶梯扶手')
                beam((0,-.139,.335),(0,-.095,.096),.029,.037,'阶梯银灰')
                rod((-.021,-.48,.355),(.021,-.48,.355),.056,'阶梯扶手',12)
                if j in (0,n):
                    rod((-.024,-.48,.355),(.024,-.48,.355),.023,'dark',12)
                    rod((-.026,-.48,.355),(.026,-.48,.355),.011,'steel',8)
                box(0,-.455,.399,.047,.093,.068,'阶梯银灰')
                if j<n:rod((0,-.471,.406),(.587,-.471,.406),.032,'阶梯银灰',8)

def qin_platform(w,d):
    # Measured from photos in relative units. 11 rows / 220 seats are inferred.
    pitch=.931
    start=3.94
    for j in range(11):
        z=.14*j;y=start-j*pitch
        edge=y+.201
        end=edge-pitch if j<10 else -d/2+.039
        if j:
            depth=edge-end
            box(0,(edge+end)/2,z/2,w-.107,depth,z,'阶梯地砖')
            box(0,edge+.004,z-.011,w-.109,.014,.023,'阶梯分缝')
            for k in range(-9,10):
                box(k*.892,(edge+end)/2,z+.0007,.0033,depth,.0018,'阶梯分缝')
                box(k*.892,edge+.001,z-.071,.0033,.003,.138,'阶梯分缝')
        for x,n in ((-5.754,5),(0,10),(5.754,5)):
            qin_row(x,y,z,n,j==0)
    # The short barrier across the landing is visible in the A107 report.
    for x in (-6,0,6):
        for j in range(-3,4):
            xx=x+j*.527
            rod((xx,-6.805,1.395),(xx,-6.805,2.348),.025,'阶梯扶手',8)
        for z in (1.765,2.349):
            rod((x-1.617,-6.805,z),(x+1.617,-6.805,z),.03,'阶梯扶手',9)

def qin_lectern(w,d,h,is105):
    y=d*.5-.08
    with local(0,y):
        # Both lecture rooms show a single, narrow equipment lectern and a LED wall.
        box(0,-.094,2.625,5.498,.135,2.768,'black')
        box(0,-.167,2.625,5.411,.021,2.65,'阶梯投屏')
        for s in (-1,1):
            box(s*3.011,-.188,3.772,.241,.271,.431,'black')
            rod((s*3.011,-.323,3.691),(s*3.011,-.344,3.691),.081,'dark',16)
            box(s*3.011,-.343,3.923,.139,.009,.039,'dark')
            box(s*3.334,-.048,1.98,.624,.026,.919,'black')
            box(s*3.334,-.069,1.98,.603,.016,.895,'纸面')
            box(s*3.334,-.082,2.372,.589,.016,.072,'red' if s>0 else 'blue')
            for i in range(12):
                box(s*3.334,-.084,2.211-.049*i,.467*(.89 if i%3==2 else 1),.012,.013,'老灰' if s<0 else 'red')
        box(4.278,-.076,1.89,.501,.074,.603,'阶梯银灰')
        rod((-4.61,-.033,3.),(-4.61,-.13,3.),.19,'dark',24)
        rod((-4.61,-.13,3.),(-4.61,-.132,3.),.167,'纸面',24)
        for i in range(12):
            a=i*tau/12
            box(-4.61+.147*cos(a),-.138,3+.147*sin(a),.012,.012,.02,'black')
        for a in (-.75,1.18):
            beam((-4.61,-.149,3),(-4.61+.117*sin(a),-.149,3+.117*cos(a)),.013,.013,'dark')
        # One lectern on a narrow grey riser, with low vent panels, console and gooseneck mic.
        with local(0,-1.485):
            box(0,.152,.064,6.63,2.332,.124,'老灰')
            box(0,0,.157,1.292,.68,.067,'dark')
            box(0,0,.624,.7,.54,.904,'老灰')
            box(0,0,.956,1.291,.572,.394,'阶梯扶手')
            box(0,-.303,.943,.614,.047,.421,'老灰')
            box(0,-.334,1.096,.617,.051,.136,'阶梯讲台')
            for s in (-1,1):
                for j in range(9):
                    box(.481*s,-.292,.884+j*.021,.135-.0042*(4-j)**2,.008,.008,'老灰')
            box(0,.026,1.176,1.278,.641,.047,'阶梯讲台')
            box(.238,.048,1.219,.623,.425,.052,'dark')
            rod((-.211,.15,1.19),(-.205,.237,1.539),.008,'black',8)
            ball(-.205,.236,1.534,.017,.026,.024,'dark',8)
        with local(5.622,-.757,0,-.116):
            box(0,0,1.263,1.47,.069,.955,'阶梯银灰')
            box(0,-.038,1.263,1.387,.01,.875,'纸面')
            for side in (-1,1):
                box(.643*side,0,.453,.033,.048,.833,'steel')
                box(.643*side,0,.072,.049,.571,.032,'steel')
                for i in (-1,1):
                    rod((.643*side-.037,i*.236,.038),(.643*side+.037,i*.236,.038),.037,'dark',8)
        if is105:
            box(-w*.5+1.18,-.55,1.047,.573,.415,2.094,'阶梯扶手')
            box(-w*.5+1.18,-.775,1.618,.488,.031,.713,'dark')
            for j in range(14):
                box(-w*.5+1.18,-.816,1.313+j*.046,.483,.046,.014,'阶梯银灰')

def qin_class(is105):
    qin_finishes()
    w,d,h=17.32,14.54,4.723
    qin_shell(w,d,h,1 if is105 else -1)
    qin_platform(w,d)
    qin_lectern(w,d,h,is105)
    # Keep the class notebooks independent of the other rooms' random sequence.
    state=R.getstate()
    R.seed(110105 if is105 else 110107)
    for j,k in ((1,-6),(3,2),(6,-7),(9,5),(9,-2)):
        notes(k*.615,3.94-.931*j,.765+.14*j)
    R.setstate(state)
    if is105:
        shot('勤学楼 A105',(-4.486,-6.312,3.181),(.328,5.28,1.918),23)
    else:
        shot('勤学楼 A107',(3.874,5.976,1.433),(-1.19,-1.958,1.407),19)

from layout import SOUTH_RISE

def qin_room(is105):
    name='A105' if is105 else 'A107'
    group('内景 · 勤学楼 '+name+' · 阶梯教室')
    kit.col['取证网址']='https://jxgcx.sccc.edu.cn/info/1067/20271.htm' if is105 else 'https://www.sccc.edu.cn/info/1051/153331.htm'
    kit.col['位置说明']='校方报道指明教室。实际轴线、座席数及尺寸待核。'
    p,q=wings(-1)[2][-2:]
    u=q-p
    with local(*((p+q)*.5),SOUTH_RISE+.319,atan2(u.y,u.x)):
        with local(-7.536 if is105 else 7.536,-1.312,0,-pi/2 if is105 else pi/2):
            qin_class(is105)


def meeting():
    # A211 is confirmed by the school. Joinery and table plan are conjectural.
    shell(9.5,14.2,4.29)
    box(0,6.928,2.19,6.3,.172,4.266,'杏色木皮')
    box(0,6.789,2.319,4.12,.145,2.408,'black')
    box(0,6.708,2.319,3.97,.029,2.26,'教学屏')
    for i in range(-4,5):
        box(i*.461,0,.747,.457,8.87,.084,'木讲台')
    box(0,0,.795,1.785,8.36,.029,'杏色木皮')
    for s in (-1,1):
        box(.759*s,0,.357,.079,8.461,.714,'浅枫')
        for i in range(-4,5):
            with local(1.493*s,.911*i,0,pi/2*s):
                box(0,.79,.819,.197,.166,.059,'dark')
                rod((0,.79,.849),(0,.673,1.011),.009,'black',6)
                beam((0,.673,1.011),(0,.478,1.085),.027,.028,'dark')
                if i%3!=1:notes(.189,.496,.792)
                if i%3==1:rod((.243,.66,.794),(.243,.66,.945),.044,'纸面',12)
                box(0,-.839,.438,.588,.56,.124,'老灰')
                box(0,-1.113,.803,.585,.15,.71,'老灰')
                rod((0,-.856,.058),(0,-.856,.42),.068,'steel',8)
                for a in range(5):
                    beam((0,-.856,.086),(.325*cos(tau*a/5),-.856+.325*sin(tau*a/5),.044),.056,.047,'steel')
                for u in (-1,1):
                    box(.344*u,-.819,.525,.046,.051,.267,'浅枫')
                    box(.344*u,-.819,.68,.067,.507,.056,'浅枫')
    for y in [-4.51,0,4.51]:
        rod((0,y,4.214),(0,y,4.27),.797,'aluminium',32)
        rod((0,y,4.173),(0,y,4.209),.711,'日光灯',32)
        for s in (-1,1):
            box(s*2.81,y,4.24,.73,.71,.073,'aluminium')
            for j in range(11):box(s*2.81,y-.291+.0582*j,4.194,.509,.028,.029,'老灰')
    shot('博雅礼堂 A211',(-.76,-6.616,1.58),(0,5.941,1.637),21)

def kitchen_corner():
    # Smart canteen acceptance report confirms equipment categories only.
    box(0,0,1.479,7.924,.176,2.958,'象牙清漆')
    box(1.014,-.464,.478,4.434,.787,.958,'镜面不锈钢')
    box(1.014,-.473,.97,4.591,.87,.041,'aluminium')
    for i in range(4):
        x=-.689+i*1.094
        box(x,-.88,.519,1.051,.042,.739,'steel')
        box(x,-.917,.789,.397,.037,.042,'dark')
    for j in range(2):
        x=-2.955+j*1.069
        box(x,-.502,.966,.97,.818,1.914,'steel')
        box(x,-.944,1.091,.839,.052,1.392,'glass')
        for i in range(4):box(x,-.978,.433+.321*i,.8,.032,.02,'aluminium')
        box(x+.355,-.995,1.044,.042,.067,.583,'aluminium')
        sign('留样柜',x,-.923,1.857,.084,'纸面')
    box(-.444,-.602,1.023,.693,.443,.074,'dark')
    box(-.444,-.599,1.074,.661,.412,.028,'aluminium')
    box(-.444,-.34,1.278,.074,.072,.451,'steel')
    box(-.444,-.387,1.507,.509,.082,.231,'dark')
    box(-.444,-.438,1.507,.461,.014,.201,'教学屏')
    for j in range(5):
        x=.525+j*.482
        rod((x,-.45,.993),(x,-.45,1.169),.164,'steel',12)
        rod((x,-.45,1.169),(x,-.45,1.193),.177,'aluminium',12)

def build():
    shots.clear();R.seed(381)
    finishes()
    mat('借阅青','84cabc',.71,texture='fabric')
    mat('借阅灰','49515a',.69,texture='fabric')
    mat('阅览橘','e35d35',.62)
    mat('书台红木','813d32',.37,texture='wood')
    mat('书架胡桃木','614539',.38,texture='wood')
    mat('教学墙蓝','426a86',.5)
    mat('木讲台','be8642',.45,texture='wood')
    mat('镜面不锈钢','d8dce2',.163,.889)
    mat('风机蓝','1655ae',.29,.22)
    group('内景 · 博学楼 F 区二层 · 参考 F204')
    with local(*anchor('F'),6.031):
        with local(5.56,-1.6):classroom()
    for side in (1,-1):
        _,t,_,south,_=wings(side)
        p=(south[0]+south[1])*.5
        group('内景 · 图书馆 A 区二层 · 自修专区示意' if side==1 else '内景 · 勤学楼 B 区二层 · 阶梯教室示意')
        with local(*p,SOUTH_RISE+5.718,atan2(-t.y,-t.x)):
            if side==1:reading()
            else:classroom(True)
    group('内景 · 乐学楼二层 · 镜面设备实训间示意')
    outer=wings(-1)[4]
    with local(*((outer[0]+outer[1])*.5),SOUTH_RISE+4.816,pi/2):equipment()
    group('内景 · 沁香园一层 · 临窗用餐区')
    with local(*anchor('qinxiang'),.201):
        with local(0,-canteen_dims(True)[1]/2+6.28):dining()
    group('内景 · 溢香园一层 · 稻粱欢示意')
    with local(*anchor('yixiang'),.198):
        with local(0,-canteen_dims(False)[1]/2+6.87):yixiang()
    group('内景 · 体育馆一层 · 羽球场照明')
    with local(*anchor('gym'),.295):
        for x in [-17,0,17]:light(x,0,8.88,12.71,24.1,3550)
    group('内景 · 体育馆二层 · 球场示意')
    with local(*anchor('gym'),11.895):basketball()
    group('内景 · 游泳馆 · 起跳台及分道示意')
    with local(*pool_center(),.57,POOL_YAW):pool()
    qin_room(False)
    group('内景 · 博雅礼堂二层 A211 会议室 · 陈设示意')
    with local(*anchor('hall'),6.701,-pi/2+.26):
        with local(0,-21.2):meeting()
    group('内景 · 溢香园 · 称重与留样设备示意')
    with local(*anchor('yixiang'),.198):
        for floor in (0,5.359):
            with local(-21,8,floor):kitchen_corner()
    group('内景 · 图书馆 A 区三层 · 第三借阅区')
    p,q=wings(1)[3][-2:]
    with local(*((p+q)*.5),SOUTH_RISE+11.118,atan2((q-p).y,(q-p).x)-pi/2):loan_zone()
    measured_rooms()
    qin_room(True)
    flush()
    return shots








def measured_rooms():
    # One confirmed room and one typology from a multi-room report.
    for c,f,title in [('C',2,'8C206 实训机房'),('H',3,'G、H 区答辩桌 · 房号待核')]:
        group('内景 · '+title)
        computer=c=='C'
        kit.col['取证网址']='https://zdhx.sccc.edu.cn/info/1047/9185.htm' if computer else 'https://www.sccc.edu.cn/info/1001/51261.htm'
        kit.col['位置说明']='同层轴线未实测' if computer else '报道列四间，照片没有标出是哪一间，暂置 H 区三楼'
        x,y=xy(505,549) if computer else xy(851,568)
        with local(x,y,.244+5.8+(f-2)*4.5,pi/2):
            shell(9.6,13,3.95,lab=True)
            if computer:
                board(13)
                box(4.702,4.84,1.16,.082,1.85,2.32,'dark')
                for i in [-1,1]:
                    box(4.644,4.84+i*.424,1.13,.067,.81,2.23,'木讲台')
                    box(4.599,4.84+i*.424,1.53,.021,.58,.91,'高窗漫光')
            else:
                box(-1.74,6.346,1.87,4.69,.085,1.728,'aluminium')
                box(-1.74,6.29,1.87,4.62,.028,1.658,'纸面')
                box(2.545,6.32,2.38,2.97,.021,1.69,'高窗漫光')
                for j in range(6):box(2.1+.052*j,6.297,2.83-.145*j,1.43+.24*cos(j),.011,.039,'实训柜蓝')
                for i in range(8):
                    with local(4.07,.45+i*.688,0,-pi/2):
                        box(0,0,.472,.68,.81,.928,'实训柜蓝')
                        box(0,0,.937,.69,.79,.06,'餐椅蓝')
                        box(0,0,1.189,.464,.506,.456,'dark')
                        for k in range(7):box(0,-.271,1.046+.025*k,.281,.026,.011,'steel')
                        for k in [-1,1]:rod((.132*k,-.26,1.324),(.132*k,-.29,1.324),.025,'red',8)
                        beam((-.139,0,1.49),(.139,0,1.49),.056,.058,'black')
            for i in range(5):
                y=3.08-1.626*i
                for j in (-3,-2,-1,1,2,3):
                    x=1.107*j
                    with local(x,y):
                        desk='杏色木皮' if computer else '餐椅蓝'
                        box(0,0,.762,1.092,.731,.05,desk)
                        for s in (-1,1):
                            for t in (-1,1):
                                box(.481*s,.298*t,.374,.041,.039,.75,'aluminium')
                                box(.18*s,-.655+.155*t,.233,.027,.027,.466,'steel')
                        box(0,-.645,.472,.418,.399,.042,'浅枫' if computer else '餐椅蓝')
                        box(0,-.819,.673,.426,.033,.396,'浅枫' if computer else '餐椅蓝')
                        if computer or (i==1 and j in (1,-2)):
                            box(0,.167,.807,.233,.173,.034,'black')
                            box(0,.177,.889,.059,.066,.166,'dark')
                            box(0,.146,1.107,.593,.045,.352,'black')
                            box(0,.12,1.107,.557,.009,.314,'教学屏' if (i*13+j)%9==2 else 'dark')
                            box(0,-.127,.803,.443,.133,.031,'black')
                            for u in range(5):
                                for b in range(13):box(.03*(b-6),-.175+u*.024,.826,.027,.021,.017,'老灰')
                            ball(.331,-.134,.809,.036,.058,.019,'dark',7)
                        elif (j+i)%3==0:notes(.2,-.051,.787)
                for t in (-1,1):
                    box(t*2,y,3.482,2.38,.162,.064,'aluminium')
                    box(t*2,y,3.443,2.31,.144,.024,'日光灯')
                    for k in (-1,1):rod((t*2+k,y,3.5),(t*2+k,y,3.94),.007,'steel')
            shot(title,(.17,-5.614,1.63),(-.163,4.7,1.38),27)
