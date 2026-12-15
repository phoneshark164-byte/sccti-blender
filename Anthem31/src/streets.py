"""Huguo gates, west service and market district. Local coordinates face south."""
from kit import *
import kit
from layout import anchor, xy
import west
import random as _rng
R=_rng.Random(391)
school='四川化工职业技术学院'

def hedge(x,y,w,d):
    box(x,y,.21,w,d,.25,'granite')
    box(x,y,.39,w-.12,d-.12,.22,'leaf')
    for i in range(int(w*d*2)):
        ball(x+R.uniform(-w*.43,w*.43),y+R.uniform(-d*.43,d*.43),.54,.28,.29,R.uniform(.11,.28),R.choice(['leaf','leaf','myrtle']),6)

def panel(x,y,w,h,z,m='glass',step=1.32):
    if m=='low iron':
        # The Fresnel / transparency mix models an entire thin pane.
        mesh([(x+u*w/2,y,z+v*h/2) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],m)
    else:
        box(x,y,z,w,.09,h,m)
    n=ceil(w/step)
    for j in range(n+1):
        box(x+w*(j/n-.5),y,z,.058,.17,h,'dark')
    for h1 in [-h*.5,h*.245,h*.5]:
        box(x,y,z+h1,w,.17,.065,'dark')

def turn(n):
    for i in range(n+1):
        x=i-n/2
        box(x,0,.62,.24,1.53,1.04,'steel')
        box(x,0,1.17,.25,1.54,.069,'black')
        box(x,-.56,1.215,.12,.16,.021,'mint')
        rod((x,-.29,1.17),(x,-.35,1.56),.031,'aluminium')
        box(x,-.35,1.55,.175,.07,.307,'dark')
        box(x,-.389,1.54,.155,.015,.205,'blueglass')
        rod((x,-.38,1.66),(x,-.4,1.66),.015,'black')
        if i<n:
            for j in [-1,1]:
                box(x+.5+.2*j,0,.745,.32,.04,.714,'opalescent')
                box(x+.5+.2*j,-.025,.72,.32,.012,.04,'mint')

def traffic(side,n=1):
    # Each lane is 4 metres wide. Lift at least one arm on each side.
    for j in range(n):
        x=side*(j-(n-1)*.5)*4
        box(x-1.89*side,0,.18,.45,4,.19,'ivory')
        box(x-1.89*side,-.1,.77,.31,.42,1.05,'yellow')
        box(x-1.89*side,-.1,1.31,.33,.43,.055,'black')
        angle=1.27 if j==0 else .01
        for i in range(12):
            def p(k): return (x+side*(-1.89+.28*k*cos(angle)),-.34,1.13+.28*k*sin(angle))
            beam(p(i),p(i+1),.071,.109,'red' if i%2 else 'white')
        box(x-1.89*side,-1.34,.93,.086,.09,1.55,'dark')
        box(x-1.89*side,-1.34,1.67,.263,.26,.18,'ivory')
        box(x-1.89*side,-1.48,1.67,.226,.039,.126,'black')
        for s in [-1,1]:
            box(x+1.92*s,-7,.156,.087,9,.018,'white')
            beam((x,-6.4,.16),(x+.49*s,-7.37,.16),.19,.02,'white')
        box(x,-7.76,.16,.16,2.54,.016,'white')
    for i in range(n*15):
        box((i+.5-n*7.5)*.26,-3.5,.166,.257,.385,.104,'yellow' if i%2 else 'black')

def station(x,y,w=2.25,d=3.2):
    box(x,y,.6,w,d,1.05,'granite')
    box(x,y,1.915,w-.12,d-.12,1.58,'blueglass')
    for i in [-1,1]:
        for j in [-1,0,1]:
            box(x+i*(w-.12)/2,y+j*(d-.12)/2,1.93,.11,.11,1.65,'steel')
        box(x,y+i*(d-.12)/2,1.93,.081,.118,1.65,'steel')
    box(x,y,2.79,w+.58,d+.57,.22,'dark')
    box(x,y,2.93,w+.46,d+.44,.07,'aluminium')
    box(x,y-d/2,2.56,w,.12,.385,'blue')
    sign('值 班 室',x,y-d/2-.071,2.56,.235,'white')

def monument(w,y):
    hedge(0,y,w+2,2.5)
    # Rough-cut granite tablet; the skyward edge slopes toward both ends.
    a=w*.5
    shape=[(-a,.5),(a,.5),(a-.095,1.19),(a-.298,1.95),(a-.458,2.231),(a-.849,2.397),(.731*a,2.423),(.498*a,2.432),(.28*a,2.427),(.016*a,2.467),(-.33*a,2.452),(-.71*a,2.442),(-a+.667,2.381),(-a+.313,2.176),(-a+.134,1.677)]
    vs=[];fs=[];n=len(shape)
    for j,(d,sh) in enumerate([(-.671,.966),(-.567,1),(.473,.998),(.603,.953)]):
        for i,(x,z) in enumerate(shape):
            vs.append((x*sh,y+d,1.52+(z-1.52)*sh))
            if j:
                k=j*n+i;l=j*n+(i+1)%n
                fs.append((k-n,k,l,l-n))
    mesh(vs,fs+[tuple(range(n)),tuple(reversed(range(3*n,4*n)))],'memorial')
    # Use the same calligraphic family as the west tablet.
    from pathlib import Path
    fp=Path('C:/Windows/Fonts/simkai.ttf')
    kaiti=kit.bpy.data.fonts.get('KaiTi') or (kit.bpy.data.fonts.load(str(fp),check_existing=True) if fp.exists() else None)
    for i,ch in enumerate(school):
        sign(ch,(i-4.5)*w*.086,y-.689,1.546,w*.0806,'vermilion')
        o=kit.col.objects[-1]
        if kaiti:o.data.font=kaiti
        o.data.bevel_depth=.012;o.data.bevel_resolution=2;o.data.offset=.007
    r=_rng.Random(156)
    for j in range(194):
        ball(r.uniform(-a-.5,a+.5),y-.968,.548,.224,.287,r.uniform(.147,.305),'leaf',6)

def flags():
    for i in range(9):
        x=20+i*3.16
        rod((x,0,8.64),(x,0,10.74),.033,'steel',8)
        with motion('门楼旗阵'+str(i)+str(R.random())[:5],mode='cloth'):
            v=[]; f=[]
            for j in range(9):
                for k in range(3):
                    v.append((x+j*.153,.142*sin(j*.96+k*.4+i),10.7-.46*k-.024*j))
                    t=3*j+k
                    if j and k: f.append((t-4,t-1,t,t-3))
            mesh(v,f,'silk')

def south():
    group('01 南门 | 护国大道 · 镜池与校名石')
    with local(*anchor('south'),11.52):
        box(0,-3,.064,103,35,.12,'tile')
        box(0,16,.038,70,34,.096,'tile')
        for k in range(39):
            box(k*1.32-25,0,.126,.015,39,.004,'concrete')
        for k in range(28):
            box(0,k*1.36-18,.128,62,.016,.004,'concrete')
        for z,w,d,mat_name in [(.224,17.72,6.288,'dark'),(.246,17.516,6.163,'water')]:
            shape=[(-w+2.77,-d),(w-2.77,-d),(w,-d+2.73),(w,d-2.25),(w-2.46,d),(-w+2.46,d),(-w,d-2.25),(-w,-d+2.73)]
            mesh([(x,y-5,z) for x,y in shape],[tuple(range(8))],mat_name)
            if mat_name=='dark':
                for j,(x,y) in enumerate(shape):
                    X,Y=shape[(j+1)%8]
                    beam((x,y-5,.207),(X,Y-5,.207),.168,.171,'dark')
        monument(14,-14)
        for i in [-1,1]:
            box(21*i,-6,.124,12.5,27,.05,'tile')
            beam((20*i,4,.099),(27*i,9,.099),8.05,.073,'concrete')
            box(21*i,-18,.104,12.5,8,.039,'tile')
            for j in range(4):
                box(i*(26.61+j*.64),-10,.257,.12,10,.226,'steel')
                box(i*(26.61+j*.64),-15.012,.253,.088,.052,.125,'light')
            hedge(39*i,-3,20,1.2)
            hedge(39*i,-4.5,19,1.48)
            hedge(11*i,-15,2.3,1.14)
            for j in range(8):
                box(i*(17+j*1.1),-18.6,.164,.49,3.7,.032,'white')
            # monumental blade piers with dressed stone cornices
            for x,w,h,d in [(15,3.88,10.1,6.6),(31.4,7.8,8.43,4.7),(38,3,8.64,5.37),(42,3,8.64,5.37),(46,3,8.64,5.37)]:
                with local(i*x,0):
                    box(0,0,h*.5,w,d,h,'limestone')
                    for z,extra,t in [(.54,.24,.94),(1.1,.37,.144),(h-.81,.12,.19),(h-.44,.38,.14),(h-.18,.69,.24),(h,.89,.11)]:
                        box(0,0,z,w+extra,d+extra,t,'ivory')
                    for j in range(2,int(h)):
                        box(0,0,j,w+.011,d+.011,.021,'granite')
                    for k in [-1,1]:
                        box(k*(w/2-.17),0,h*.5,.345,d+.223,h-1.1,'ivory')
                    if x>25:
                        for j in (-1,0,1) if x==31.4 else (0,):
                            box(j*1.06,0,2.68,.43,d+.043,4.34,'glass')
            box(i*37.6,.5,4,17.5,2.5,8,'limestone')
            box(i*31.6,0,6.9,31.8,4.19,2.61,'limestone')
            for z,t,d in [(5.48,.32,4.4),(7.94,.15,4.34),(8.27,.42,4.53),(8.61,.16,4.9)]:
                box(i*31.6,0,z,31.8,d,t,'ivory')
            for j in range(49):
                box(i*(17.13+j*.61),0,6.7,.101,4.35,1.91,'ivory')
            with local(0,0,a=0 if i>0 else pi): flags()
            with local(19.31*i,0): traffic(i)
            with local(23.05*i,0): turn(3)
            station(26*i,-2.12)
    for x,y,a,title in [(*xy(319,1029),0,'四川化院南校门站'),(*xy(950,120),pi,'四川化院北校门站')]:
            group('01 南门 | 护国大道 · 西侧公交站' if a==0 else '02 北门 | 二环路 · 公交站')
            with local(x,y,a=a):
                box(0,-.3,.059,10.523,3.417,.081,'tile')
                for j in [-2,2]:
                    box(j,0,1.72,.135,.14,3.35,'steel')
                box(0,.12,1.76,3.98,.17,2.13,'blueglass')
                box(0,-.01,2.51,4.18,.15,.69,'blue')
                sign(title,0,-.12,2.52,.39,'white')
                for j in range(3):
                    box(-1.23+j*1.23,-.01,1.51,1.08,.061,1.12,'ivory')
                    for k in range(6):
                        box(-1.23+j*1.23,-.048,1.93-k*.15,.94,.021,.031,'blue')
                box(0,-.89,.58,3.61,.54,.13,'wood')
                for j in [-1.4,1.4]: box(j,-.89,.32,.16,.46,.49,'steel')
                box(0,-.75,3.41,5,2.67,.19,'steel')
                rod((3.46,-1.21,.095),(3.46,-1.21,2.81),.058,'steel')
                rod((3.46,-1.258,2.723),(3.46,-1.377,2.723),.382,'blue',16)
                box(3.46,-1.409,2.737,.417,.066,.265,'white')
                box(3.46,-1.458,2.757,.347,.036,.111,'blue')
                for j in (-1,1):box(3.46+.118*j,-1.41,2.58,.044,.053,.042,'white')

def north():
    group('02 北门 | 双向四车道 · 二环路方向')
    kit.col['依据']='校网 1391/88361 北校门。门外朝南，东西两侧各有门框，中央不封顶。'
    mat('石板边','96948d',.55,.05,texture='stone')
    mat('门框浅灰','c8c7c1',.56,.02,texture='stone')
    mat('蓝色隔离锥','155492',.37,.03)
    with local(*anchor('north'),a=pi):
        box(0,-.5,.09,72,26,.101,'asphalt')
        box(0,16,.029,40,19,.095,'asphalt')
        box(0,-21.09,.049,40,18.3,.074,'asphalt')
        monument(12,0)
        hedge(0,2.6,13.79,3.115)
        for i in [-1,1]:
            beam((11.77*i,7.95,.083),(2.96*i,30,.083),6.93,.036,'asphalt')
            panel(43*i,0,17,4.2,2.3,'glass')
            for j in range(6):
                box(i*(36.25+j*3.16),0,2.32,.44,1.51,4.56,'limestone')
            box(i*43,0,4.67,18.5,1.95,.4,'ivory')
            hedge(i*43,-1.84,17.9,1.72)
            with local(11.8*i,0): traffic(i,2)
            with local(19*i,0): turn(4)
            # Three blade piers and narrow shadow reveals at either outer end.
            for x,w,h in [(16.45,.87,6.7),(21.8,.98,6.7),(25.2,2.53,6.75),(28,2.35,8.58),(31,2.35,8.58),(34,2.35,8.58)]:
                d=5 if h<8 else (6.07 if x!=31 else 6.42)
                box(x*i,0,h*.5,w,d,h,'门框浅灰')
                box(x*i,0,.36,w+.178,d+.123,.50,'granite')
                for z in range(1,int(h)+1):
                    box(x*i,0,z,w+.021,d+.017,.016,'石板边')
                if h>8:
                    box(x*i,0,h*.5,.021,d+.024,h,'石板边')
                    box((x-.65)*i,0,h-.05,.039,d+.009,.1,'steel')
                    if x!=34:box((x+1.5)*i,0,h*.493,.65,d-1.352,h*.986,'granite')
                else:
                    box(x*i,0,5.898,w+.082,d+.31,.087,'石板边')
            for z,h,d in [(6.24,.62,5),(6.64,.15,5.6),(6.93,.24,5.9)]:
                box(i*21.58,0,z,11.85,d,h,'limestone')
            with local(i*23.18,0):
                for side in (-1,1):
                    panel(0,2.261*side,1.981,5.761,3.141,'blueglass',1.253)
                    for j in range(3):box(0,2.346*side,1.711+j*1.39,1.989,.143,.085,'aluminium')
            for j in range(6):
                x=i*(16.8+j*1.92)
                box(x,-8.07,.185,.476,.476,.085,'蓝色隔离锥')
                for z,r in ((.245,.206),(.322,.177),(.402,.146),(.482,.124),(.562,.106),(.642,.091),(.722,.073)):
                    rod((x,-8.07,z-.041),(x,-8.07,z+.041),r,'蓝色隔离锥' if abs(z-.482)>.01 else 'white',10)
                if 2<=j<5:beam((x,-8.07,.635),(x+1.918*i,-8.07,.635),.036,.034,'蓝色隔离锥')
            if i>0:
                # Small, dark hipped shelter on the viewer's right.
                with local(i*26.3,-4.83):
                    for a in (-1,1):
                        for b in (-1,1):box(1.404*a,1.242*b,1.488,.116,.126,2.746,'dark')
                    for h,w,d in [(2.896,1.993,1.85),(3.061,1.628,1.477),(3.388,.53,.29)]:
                        box(0,0,h,w*2,d*2,.111,'dark')
                    mesh([(-2,-1.867,2.921),(2,-1.867,2.921),(2,1.867,2.921),(-2,1.867,2.921),(-.409,0,3.542),(.409,0,3.542)],
                         [(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],'dark')
                    box(0,-.99,.685,2.53,.502,1.112,'门框浅灰')
                    box(0,-.99,1.294,2.754,.65,.108,'石板边')
            for j in range(6):
                box(i*(16.93+j*.8),-10.62,.165,.39,3.22,.035,'white')
        for i in [-1,1]:
            for k in range(-12,13):
                x=1.74*k
                a=max(-4.86,-16.01-x);b=min(4.86,16.01-x)
                if a<b:beam((x+a,-7+a*i,.163),(x+b,-7+b*i,.163),.091,.012,'yellow')
            box(0,-7+4.876*i,.164,32.1,.202,.013,'yellow')
            box(i*16.05,-7,.164,.118,9.85,.014,'yellow')
    import garden
    seed=garden.R.getstate()
    trees=[garden.sapling(k) for k in (1,2)]
    garden.R.setstate(seed)
    group('02 北门 | 题石后乔木')
    a,b=anchor('north')
    for i in (-1,1):
        o=bpy.data.objects.new('北门乔木',trees[int(i>0)]);link(o)
        o.location=(a+i*4.03,b-2.81,.39)
        o.scale=(.86,.84,1.294+.069*i)

def westgate():
    mat('哑光瓷板','d3d3c9',.46,0,0,'stone')
    mat('蓝标','153e74',.28,.21)
    mat('女贞叶','3f642c',.78)
    mat('黄绿枝梢','749231',.74)
    mat('棕木铝格','4c322b',.36,.42,0,'steel')
    mat('砖红铝板','884135',.43,.42,0,'steel')
    mat('灰框','696e73',.32,.49,0,'steel')
    mat('遮阳红','bc221a',.71,0,0,'fabric')
    mat('遮阳黄','f3ba23',.78,0,0,'fabric')
    mat('花青','368ec9',.54)
    mat('圆点橘','ef6332',.62)
    mat('环氧','c8c7b8',.61,0,0,'concrete')
    west.gate(turn,panel)

def parasol(x,y,r,h,m,idx):
    with local(x,y,.135):
        rod((0,0,0),(0,0,h+.05),.038,'aluminium',8)
        rod((0,0,0),(0,0,.084),.323,'dark',12)
        for i in range(12):
            def p(j,R,z): return (R*cos(j*pi/6),R*sin(j*pi/6),z)
            v=[(0,0,h),p(i,r*.69,h-.28),p(i+1,r*.69,h-.28),p(i,r,h-.56),p(i+1,r,h-.56),p(i,r,h-.67),p(i+1,r,h-.67),p(i+.5,r*.966,h-.764)]
            mesh(v,[(0,1,2),(1,3,4,2),(3,5,7,6,4)],m)
            rod((0,0,h-.119),v[3],.01,'steel',5)
        ball(0,0,h+.037,.087,.087,.057,m,6)
        if m=='遮阳黄':
            rod((0,0,0),(0,0,.801),.107,'steel',8)
            rod((0,0,.782),(0,0,.869),.692,'white',16)
            for u in range(4):
                with local(0,0,a=pi*.5*u+.253*sin(idx)):
                    with local(.94,0,a=.21*sin(u+idx)):
                        box(0,0,.483,.468,.462,.066,'遮阳黄')
                        box(.201,0,.71,.068,.444,.457,'遮阳黄')
                        for s in [-1,1]:
                            for t in [-1,1]:box(s*.175,t*.181,.24,.028,.028,.46,'dark')

def parcel(x,y,z,w,d,h):
    box(x,y,z+h/2,w,d,h,R.choice(('kraft','carton','card','white')))
    box(x,y,z+h/2,.055,d+.004,h+.004,'tape')
    box(x+w*.221,y-d*.5-.004,z+h*.57,w*.28,.011,h*.45,'white')
    for i in range(4):
        box(x+w*(.13+i*.05),y-d*.5-.011,z+h*.51,.008,.006,h*.23,'dark')

def logistics():
    group('04 西门廊桥 | 四川化院 · 智慧物流服务中心')
    with local(*west.PARCEL):
      with local(0,0,a=-pi*.5):
        box(0,-6.71,.055,41,11,.101,'tile')
        for i in range(2):
            x=(1 if i else -1)*12.1
            box(x,0,.152,14.79,10.47,.163,'tile')
            box(x,4.853,2.21,14.79,.337,4.177,'concrete')
        box(0,0,4.668,39.85,11.71,.922,'concrete')
        box(0,0,5.186,40,11.89,.141,'tile')
        for i in range(9):
            if i==4:continue
            x=-19.2+i*4.8
            for y in (-4.42,4.42):
                box(x,y,2.132,.614,.771,4.211,'concrete')
                box(x,y,4.014,1.157,1.326,.423,'concrete')
                for j in (-1,1):
                    beam((x,y,3.161),(x+.886*j,y,4.118),.59,.349,'concrete')
        for i in range(8):
            if i in (3,4):continue
            x=-16.8+i*4.8
            box(x,-2.64,4.147,3.87,.239,.068,'light')
            if i==2:
                box(x,-2.72,.75,4.09,1.13,1.04,'ivory')
                box(x,-2.72,1.31,4.28,1.21,.09,'wood')
                for j in range(5):parcel(x-1.57+j*.74,-3,1.36,R.uniform(.26,.62),.45,R.uniform(.16,.48))
                box(x+1.6,-2.51,1.58,.087,.083,.53,'dark')
                box(x+1.6,-2.51,1.88,.67,.1,.34,'black')
                continue
            for row in (-2.87,1.06):
                for j in (-1,0,1):
                    for k in [-.37,.37]:
                        box(x+j*1.976,row+k,1.58,.065,.064,2.7,'blue')
                for level in range(5):
                    z=.35+.56*level
                    box(x,row,z,4,.83,.054,'yellow')
                    if row<0 or level>1:
                        for j in range(7):
                            if R.random()>.18:
                                parcel(x-1.6+j*.53,row+R.uniform(-.114,.04),z+.031,R.uniform(.3,.5),R.uniform(.39,.61),R.uniform(.15,.45))
            if i in (0,6):
                for k in range(3):
                    for j in range(k+1):parcel(x+k-.72,-4.35,.236+.42*j,.66,.57,.42)
        for i in range(8):
            if i in (3,4):continue
            box(i*4.8-16.8,-4.91,3.39,4.67,.18,.63,'blue')
            sign('A0'+str(i+1),i*4.8-16.8,-5.027,3.38,.42,'white')
        box(0,-6.084,4.562,37.7,.35,1.393,'蓝标')
        box(0,-6.283,3.974,37.7,.05,.124,'red')
        sign('四川化院',8,-6.304,4.922,.614,'white')
        sign('智慧物流服务中心',8,-6.304,4.358,.602,'white')
        sign('快递驿站',2.1,-6.304,4.635,.65,'white')
        for s in (-1,1):
            # Clear both east-west approaches to the bridge and the north stair.
            for u in (-1,1):
                for z in (5.386,6.39):box(u*14.25,s*5.77,z,10.94,.081,.081,'steel')
                for j in range(38):box(u*(8.8+j*.295),s*5.77,5.821,.034,.042,1.133,'steel')
        for s in (-1,1):
            spans=[(-5.77,-1.61),(1.61,5.77)] if s<0 else [(-5.77,5.77)]
            for a,b in spans:
                for z in (5.386,6.39):box(19.69*s,(a+b)*.5,z,.081,b-a,.081,'steel')
                for j in range(ceil((b-a)/.29)):box(19.69*s,a+j*.29,5.821,.042,.034,1.133,'steel')
            for j in range(30):
                if s>0:continue
                x=s*(20.14+.31*j); h=5.12-j*.171
                box(x,0,.09+h/2,.31,3.19,h,'concrete')
                box(x,0,.107+h,.31,3.19,.036,'tile')
                if j%3==0:
                    for y in (-1.53,1.53): box(x,y,.67+h,.05,.05,1.09,'steel')
            for y in ([-1.53,1.53] if s<0 else []):beam((20.14*s,y,6.32),(29.13*s,y,1.341),.068,.068,'steel')
            for i in range(4):
                with local(s*(6.21+i*1.81),-7.51,.112,a=.086*sin(i)):
                    box(0,0,.235,1.47,1.06,.116,'blue')
                    for u in (-1,1):
                        for v in (-1,1):
                            rod((u*.603,v*.46,.106),(u*.671,v*.46,.106),.103,'dark',8)
                            box(.708*u,.492*v,.924,.055,.055,1.354,'blue')
                        for j in range(11):box(u*.712,.091*j-.461,.924,.022,.018,1.354,'blue')
                        for j in range(15):box(.099*j-.695,u*.49,.746,.022,.018,.94,'blue')
                        for j in range(6):
                            box(u*.71,0,.314+j*.252,.033,1,.034,'blue')
                            if j<5:box(0,.49*u,.314+j*.226,1.46,.037,.039,'blue')
                    for j in range(4):
                        for k in range(R.randint(1,3)):parcel((j%2-.5)*.64,(j//2-.5)*.458,.298+.31*k,.58,.426,.308)

def bicycle(x,y,a):
    with local(x,y,.16,a):
        for s in (-1,1):
            for j in range(12):
                def rim(t): return (s*.57+.32*cos(t*pi/6),0,.33+.32*sin(t*pi/6))
                rod(rim(j),rim(j+1),.029,'black',6)
                if j%2==0: rod((s*.57,0,.33),rim(j),.007,'steel',4)
        for p,q in [((-.57,.33),(-.14,.78)),((-.57,.33),(-.06,.33)),((-.19,.87),(-.06,.33)),((-.06,.33),(.4,.69)),((-.14,.74),(.39,.74)),((.57,.33),(.32,.95))]:
            rod((p[0],0,p[1]),(q[0],0,q[1]),.033,'yellow',6)
        rod((.32,-.25,.95),(.32,.25,.95),.024,'dark',6)
        box(-.18,0,.89,.27,.168,.075,'black')
        box(.57,0,.79,.28,.32,.18,'dark')

def shoprow():
    group('05 分子市 | 琥珀格栅 · 遮阳伞')
    with local(west.X,west.LANE):
        box(68,1.5,.055,94,29.1,.095,'tile')
        box(70.01,0,.094,92,7.32,.058,'asphalt')
        for s in (-1,1):
            box(68.42,s*3.47,.128,88,.112,.009,'white')
            for j in range(41):
                x=25.21+j*2.08
                y=s*(2.773+.193*sin(j*.651))
                rod((x,y,.123),(x,y,.129),.177+.067*cos(j*.4),('遮阳黄','花青','圆点橘','white')[j%4],12)
        for j in range(6):
            x=33+j*14
            parasol(x,6.311,2.023,3.176,'遮阳黄',j)
            hedge(x+3.931,6.572,2.597,3.403)
        for j in range(6):
            box(24.46+j*.648,0,.136,.387,6.87,.017,'white')
    with local(*xy(209,679),a=pi):
        box(0,0,.131,82,17,.142,'tile')
        box(0,1.7,2.477,80.1,12,4.687,'brick')
        box(0,0,4.819,80.29,15.72,.179,'concrete')
        box(0,0,4.977,80.58,16,.16,'bronze')
        box(0,-6.723,4.076,80.27,.687,1.588,'棕木铝格')
        for k in range(476):
            box(k*.168-39.9,-7.153,4.116,.064,.211,1.586,'wood' if k%11==0 else '棕木铝格')
        # Generic category labels only. No claim about tenancy or brands.
        for i,(text,m) in enumerate([('超市','post'),('饮品','leaf'),('药店','green'),('理发','bronze'),('分子市','blue'),('快递驿站','wood'),('','red'),('','post'),('','marigold'),('','wood')]):
            x=-36+i*8
            if i==4:
                sign(text,x,-7.379,4.084,1.249,'light')
                for u in (-1,1):
                    c=(x+2.641*u,-7.443,4.248)
                    ball(*c,.342,.34,.341,'red',10)
                    for a in (-1,1):
                        b=(c[0]+.618*a,-7.493,3.871+.221*a)
                        rod(c,b,.084,'white',8)
                        ball(*b,.193,.199,.191,'white',8)
            else:
                if text:sign(text,x,-7.354,4.119,.694,'white')
                else:
                    for j in range(3):
                        a=(x+j*.589-.589,-7.396,4.131+.149*sin(j*1.811))
                        if j:rod(b,a,.045,'ivory',6)
                        ball(*a,.179,.089,.179,'red' if j==1 else 'white',7)
                        b=a
                box(x,-6.24,2.833,7.6,.183,.516,m)
            for s in (-1,1):
                panel(x+2.42*s,-5.9,2.748,2.978,1.719,'glass' if i%3 else 'blueglass')
                box(x+3.884*s,-5.1,1.894,.18,2.44,3.34,'ivory')
                with local(x+1.02*s,-5.91,a=.5 if s==1 and i%3==0 else 0):
                    panel(-.5*s,0,1,2.969,1.704,'blueglass')
                    box(-.89*s,-.123,1.44,.05,.076,.61,'gold')
            box(x,-6.36,3.26,7.987,1.52,.12,'steel')
            box(x,-6.93,3.186,7.50,.14,.05,'light')
            box(x+3.07,-6.57,.84,.72,.59,1.26,'wood')
            box(x+3.07,-6.9,.84,.63,.08,1.18,'dark')
            for j in range(7):box(x+3.07,-6.96,1.26-j*.12,.42-j*.019,.016,.02,'white')
        for i in range(7): bicycle(-34+1.25*i,-8.42,R.uniform(.92,1.37))
        for x in (-18,8,27):
            hedge(x,-8.69,3,.89)
            for y in [-8.4,-8.57,-8.74]: box(x-3,y,.64,2.31,.15,.086,'wood')
            for j in [-1,1]: box(x-3+j*.97,-8.57,.4,.11,.51,.45,'dark')

def clinic():
    # Only the site and name are established. A low envelope leaves the paths open.
    group('05 卫生所 | 西环路南侧 · 层数与立面推定')
    kit.col['依据']='校园示意图上的卫生所。外轮廓据图，暂按一层处理，未核定内部平面和门窗。'
    mat('门厅饰面','e0ddd6',.57,.02,texture='stone')
    mat('门厅绿','277478',.41,.16)
    with local(*xy(357,679),a=pi):
        box(0,0,.093,89.13,15.36,.103,'tile')
        box(0,0,2.256,85.411,12.462,4.231,'门厅饰面')
        box(0,0,.42,85.48,12.64,.531,'granite')
        box(0,0,4.375,86.411,13.47,.236,'concrete')
        box(0,0,4.544,86.49,13.551,.131,'ivory')
        for side in (-1,1):
            with local(0,0,a=pi if side==1 else 0):
                for i in range(-11,12):
                    x=i*3.699
                    if abs(i)<2 and side<0:continue
                    panel(x,-6.297,2.537,2.106,2.203,'blueglass',1.045)
                    box(x,-6.398,1.113,2.737,.367,.085,'ivory')
                    box(x,-6.412,3.326,2.805,.391,.101,'ivory')
            box(side*42.95,0,4.81,.178,13.42,.476,'门厅饰面')
            box(0,side*6.602,4.81,85.89,.178,.476,'门厅饰面')
            box(side*3.967,-7.298,1.658,.169,.176,3.04,'steel')
            hedge(side*12.49,-8.622,12.381,1.31)
            hedge(side*31.29,-8.622,20.811,1.31)
        panel(0,-6.321,7.067,2.829,1.585,'glass',1.259)
        box(0,-7.353,3.188,10.24,2.392,.196,'门厅绿')
        box(0,-8.586,3.658,9.7,.153,.911,'门厅绿')
        sign('卫 生 所',0,-8.693,3.684,.716,'white')
        for k in (-1,1):
            rod((k*.138,-6.463,1.137),(k*.138,-6.463,1.781),.023,'aluminium')
        box(0,-9.86,.087,10.81,4.49,.113,'tile')

def sedan(x,y,a,m,no):
    with local(x,y,.136,a):
        # Cross-sections form fenders, sloping rear deck, hood, windshield and roof.
        def loft(sections,material):
            verts=[]; faces=[]
            for j,(z,h,w1,w2,o,c) in enumerate(sections):
                verts.extend([(dx,dy+o,z) for dx,dy in [(-w1+c,-h),(w1-c,-h),(w1,-h+c),(w2,h-c),(w2-c,h),(-w2+c,h),(-w2,h-c),(-w1,-h+c)]])
                if j:
                    for k in range(8):
                        p=(j-1)*8+k; q=(j-1)*8+(k+1)%8
                        faces.append((p,q,q+8,p+8))
            faces.extend([tuple(reversed(range(8))),tuple(range(j*8,j*8+8))])
            mesh(verts,faces,material)
        for s in (-1,1):
            for t in (-1,1):
                u=1.405*t
                rod((s*.68,u,.331),(s*.94,u,.331),.321,'black',20)
                rod((s*.937,u,.331),(s*.947,u,.331),.216,'dark',18)
                for j in range(5):
                    r=1.257*j
                    beam((s*.956,u,.331),(s*.956,u+.205*cos(r),.331+.205*sin(r)),.048,.045,'aluminium')
                rod((s*.944,u,.331),(s*.97,u,.331),.069,'steel',12)
        with motion('停放轿车 '+str(no),mode='car'):
            loft([(.205,2.088,.812,.8,0,.19),(.31,2.234,.873,.86,0,.188),(.515,2.266,.89,.89,0,.144),(.696,2.241,.874,.86,.023,.13),(.817,2.066,.813,.82,.087,.16),(.909,1.517,.79,.79,.17,.178)],m)
            loft([(.841,1.737,.808,.812,.181,.115),(1.385,1.032,.682,.677,.317,.21)],'glass')
            loft([(1.364,1.068,.699,.686,.329,.21),(1.441,.927,.625,.614,.367,.147)],m)
            for s in [-1,1]:
                beam((s*.804,-1.442,.843),(s*.692,-.544,1.394),.076,.054,m)
                beam((s*.794,.169,.871),(s*.674,.287,1.38),.079,.051,'dark')
                beam((s*.811,1.717,.852),(s*.673,1.088,1.386),.14,.081,m)
                beam((s*.83,-1.416,.83),(s*.831,1.686,.83),.031,.027,'aluminium')
                box(s*.18,-2.268,.49,.299,.032,.226,'dark')
                for k in range(3):
                    box(s*.196,-2.29,.437+k*.049,.29,.016,.021,'steel')
                box(s*.57,-2.209,.639,.44,.15,.115,'opalescent',s*.18)
                box(s*.56,-2.277,.693,.44,.047,.023,'light',s*.18)
                box(s*.56,2.25,.683,.489,.09,.158,'red')
                box(s*.56,2.298,.669,.386,.017,.035,'amber')
                box(0,s*2.279,.415,.384,.043,.126,'blue')
                ball(s*.934,-.783,.955,.164,.098,.067,m,8)
                for j in (0,1):
                    box(s*.86,-.148+j*.905,.741,.056,.17,.046,'aluminium')
            box(0,-2.298,.346,1.29,.023,.072,'black')

def printer(x,y):
    with local(x,y,.21):
        for i in [-.26,.26]:
            for j in [-.23,.23]:
                rod((i-.03,j,.071),(i+.03,j,.071),.065,'black',8)
        box(0,0,.55,.76,.63,.89,'white')
        for j in range(3):
            box(0,-.333,.23+j*.17,.72,.032,.161,'concrete')
            box(0,-.359,.27+j*.17,.245,.022,.048,'dark')
        box(-.12,-.337,.79,.47,.172,.134,'black')
        box(-.12,-.398,.751,.32,.236,.021,'white')
        box(0,0,1.055,.811,.694,.132,'dark')
        box(0,0,1.172,.766,.623,.113,'ivory')
        box(.27,-.377,1.056,.239,.051,.147,'blueglass')

def pot(x,y,z=.193,scale=1):
    with local(x,y,z):
        h=.74*scale
        rod((0,0,0),(0,0,h),.319*scale,'porcelain',16)
        rod((0,0,h-.103),(0,0,h-.047),.334*scale,'bronze',16)
        rod((0,0,h),(0,0,h+.013),.284*scale,'dark',16)
        for i in range(35):
            a=i*2.399
            r=scale*R.uniform(.29,.63)
            b=R.uniform(.41,1.38)*scale
            u,v=cos(a),sin(a)
            p=(.12*u,.12*v,h)
            q=(.47*r*u,.47*r*v,h+b*.79)
            rod(p,q,.014,'leaf',4)
            w=.105*scale
            t=(r*u,r*v,h+b*.93)
            mesh([q,(r*u*.78-v*w,r*v*.78+u*w,h+b),t,(r*u*.78+v*w,r*v*.78-u*w,h+b),(.731*r*u,.731*r*v,h+b+.064)],[(0,1,4),(4,1,2),(4,2,3),(4,3,0)],R.choice(('leaf','fern','green')))

def lounge():
    # Front lobby spans the eastern half of the building.
    mat('porcelain','ad927c',.27)
    mat('fern','809745',.48)
    mat('lobby limestone','ceb599',.36,.09,.04,'stone')
    mat('ceiling cove','ffd688',.35,0,4)
    mat('ochre velvet','b17643',.73,0,.07,'fabric')
    mat('low iron','c2d4d8',.071,.86)
    # Thin sheet approximation, with reflection and true sight lines through panes.
    nt=M['low iron'].node_tree
    p=nt.nodes.get('Principled BSDF')
    tr=nt.nodes.new('ShaderNodeBsdfTransparent')
    tr.location=(-110,550)
    tr.inputs[0].default_value=(.876,.937,.934,1)
    mix=nt.nodes.new('ShaderNodeMixShader')
    mix.location=(270,441)
    fr=nt.nodes.new('ShaderNodeFresnel')
    fr.location=(-230,821)
    fr.inputs[0].default_value=2.48
    nt.links.new(fr.outputs[0],mix.inputs[0])
    nt.links.new(tr.outputs[0],mix.inputs[1])
    nt.links.new(p.outputs[0],mix.inputs[2])
    out=nt.nodes.get('Material Output')
    out.location=(510,396)
    nt.links.new(mix.outputs[0],out.inputs[0])
    # Real return walls, soffit and stone floor.
    box(0,4.58,2.23,51.8,8.76,4.3,'memorial')
    box(0,-4.43,4.283,51.88,9.77,.18,'ivory')
    box(0,-5.06,.183,51.89,10.56,.107,'lobby limestone')
    for s in (-1,1):
        box(s*25.49,-4.55,2.16,.821,9.13,4.04,'memorial')
        for j in range(1,6):
            x=s*4.12*j
            box(x,-8.287,2.17,.32,1.24,3.98,'wood')
            box(x,-7.646,2.17,.16,.046,3.11,'ceiling cove')
        box(s*15.14,-.128,2.12,19.7,.31,3.86,'wood')
        for k in range(24):
            box(s*(5.8+k*.8),-.321,2.17,.097,.106,3.93,'bronze')
        for j in (7.61,13.79,21.21):
            x=s*j
            box(x,-5.29,.307,5.006,3.93,.041,'bronze')
            for y in (-4,-6.94):
                box(x,y,.467,3.511,1.06,.249,'wood')
                box(x,y,.677,3.43,1.047,.23,'ochre velvet')
                box(x,y+(.405 if y>-5 else -.405),.998,3.5,.235,.714,'ochre velvet')
                for t in (-1,1):
                    box(x+t*1.64,y,.876,.271,1.145,.557,'ochre velvet')
                    box(x+t*1.205,y,.953,.373,.364,.496,'ivory',t*.211)
            for t in (-1,1):
                rod((x+t*.407,-5.41,.313),(x+t*.407,-5.41,.743),.227,'bronze',10)
                rod((x+t*.407,-5.41,.72),(x+t*.407,-5.41,.816),.492,'lobby limestone',14)
                for g in range(2):
                    box(x+t*.407,-5.41,.835+g*.034,.221,.31,.031,'wood' if g==0 else 'ivory',g*.35)
            rod((x,-5.14,2.791),(x,-5.14,4.24),.022,'bronze',7)
            rod((x,-5.14,2.46),(x,-5.14,2.931),.428,'ceiling cove',14)
            rod((x,-5.14,2.431),(x,-5.14,2.478),.454,'gold',14)
            pot(x+1.91*s,-7.15,.229,.82)
        for j in (3.78,7.082,10.21,18.14,23.22):
            pot(s*j,-10.841,.19,.936 if j>4.05 else 1.12)
        for y in (-8.32,-3.51):
            box(s*12.34,y,4.117,24.57,.089,.051,'ceiling cove')
        for j in range(10):
            x=1.24*s+2.47*s*j
            rod((x,-7.77,4.06),(x,-7.77,4.17),.174,'bronze',10)
            rod((x,-7.77,4.031),(x,-7.77,4.071),.141,'light',10)
    # Reception island, brass nameplate and two computer stations.
    box(0,-.21,2.17,10.2,.48,4.09,'lobby limestone')
    for j in range(-2,3):
        box(j*1.89,-.481,2.171,.043,.051,3.934,'gold')
    sign('化 院 家 园',0,-.568,2.67,.783,'bronze')
    box(0,-3.14,.786,5.63,1.103,1.147,'wood')
    for j in range(69):
        box((j-34)*.081,-3.713,.786,.038,.066,1.033,'bronze')
    box(0,-3.14,1.418,5.97,1.345,.135,'lobby limestone')
    box(0,-3.766,1.309,5.85,.034,.053,'ceiling cove')
    for s in (-1,1):
        box(1.63*s,-3.068,1.77,.119,.112,.55,'dark')
        box(1.63*s,-3.068,1.948,.64,.116,.396,'dark')
        pot(3.58*s,-3.19,.239,1.31)
    for i in range(-3,4):
        a=kit.bpy.data.lights.new('酒店 · 天花暖光','AREA')
        a.energy=438 if i==0 else 286
        a.color=(1,.578,.284)
        a.shape='RECTANGLE';a.size=4.74;a.size_y=2.86
        o=kit.bpy.data.objects.new(a.name,a)
        kit.link(o)
        o.matrix_world=kit.T@kit.Matrix.Translation((i*7,-5,3.916))

def clay_shader():
    # Running-bond thin brick facing, projected along both perpendicular facades.
    m=mat('14号楼 · 红陶面砖','9c6557',.71)
    t=M[m].node_tree;n=t.nodes;ln=t.links.new
    p=n.get('Principled BSDF')
    def node(ty,x,y):
        o=n.new('ShaderNode'+ty);o.location=(x,y);return o
    tex=node('TexCoord',-1200,70)
    axis=node('VectorMath',-978,144);axis.operation='DOT_PRODUCT';axis.inputs[1].default_value=(1,1,0)
    ln(tex.outputs['Object'],axis.inputs[0])
    sep=node('SeparateXYZ',-970,-132);ln(tex.outputs['Object'],sep.inputs[0])
    uv=node('CombineXYZ',-721,119)
    ln(axis.outputs['Value'],uv.inputs[0]);ln(sep.outputs[2],uv.inputs[1])
    b=node('TexBrick',-488,181);ln(uv.outputs[0],b.inputs[0])
    b.inputs[1].default_value=(.335,.127,.096,1)
    b.inputs[2].default_value=(.22,.091,.062,1)
    b.inputs[3].default_value=(.375,.243,.201,1)
    b.inputs['Scale'].default_value=1
    b.inputs['Mortar Size'].default_value=.0048
    b.inputs['Mortar Smooth'].default_value=.02
    b.inputs['Brick Width'].default_value=.253
    b.inputs['Row Height'].default_value=.092
    ln(b.outputs[0],p.inputs['Base Color'])
    bump=node('Bump',-238,-201);bump.inputs['Strength'].default_value=.23;bump.inputs['Distance'].default_value=.003
    bump.invert=True;ln(b.outputs[1],bump.inputs['Height']);ln(bump.outputs[0],p.inputs['Normal'])
    mat('客房窗','577786',.11,.43,0,'glass')
    mat('百叶灰','b3b4b2',.37,.49)
    mat('楣板','603d37',.48,.23,0,'wood')
    mat('黑钢','252e34',.32,.56)
    return m

def hotel():
    # 14号楼物业表，层高与酒店+后勤用房总面积有据，分翼尺寸按校图推定。
    group('06 化院家园酒店 | 14号楼 · 门廊与暖光大堂')
    clay=clay_shader()
    levels=[.0,4.5,8.7,12.9,16.5,20.1,23.7]
    gx,gy=anchor('hotel')
    with local(gx,gy,a=pi/2):
        box(0,16.56,.031,81,105.32,.139,'asphalt')
        box(-35.66,-37.83,.066,5.74,10.19,.073,'asphalt')
        box(28.44,-37.64,.066,6.01,10.48,.073,'asphalt')
        box(0,0,.122,69,29,.123,'tile')
        box(0,-18.2,.12,13.31,10,.116,'tile')
        with local(0,-1.12):lounge()
        # The central glazing is recessed behind brick columns and a shallow canopy.
        box(0,8.824,2.265,64.8,2.81,4.47,clay)
        for s in (-1,1):
            box(28.998*s,0,2.301,6.81,20.24,4.45,clay)
            panel(14.267*s,-10.24,22.41,4.021,2.31,'low iron',1.61)
            box(18.446*s,-10.35,1.027,14.56,.295,1.587,clay)
            box(18.446*s,-10.509,1.871,14.69,.413,.113,'granite')
            box(18.446*s,-10.31,3.184,14.597,.064,1.983,'客房窗')
            for j in range(9):
                box((11.94+1.58*j)*s,-10.479,3.14,.083,.141,2.278,'黑钢')
            box(18.446*s,-10.475,3.342,14.482,.153,.074,'黑钢')
            for j in range(6):
                x=(4.1+4.022*j)*s
                box(x,-10.369,2.292,.348,.518,4.36,clay)
                box(x,-10.632,2.626,.131,.109,.695,'黑钢')
                box(x,-10.688,2.612,.089,.066,.438,'amber')
            panel(28.16*s,-10.22,3.32,2.788,2.489,'glass',1.28)
            panel(s*2.937,-10.362,2.114,3.928,2.2,'low iron',1.1)
            with local(s*1.922,-10.36,a=.674*s):
                panel(-s*.944,0,1.891,3.913,2.198,'low iron',.953)
                box(-s*1.787,-.139,1.52,.056,.047,.82,'aluminium')
            for j in range(5):
                box(s*(.68+1.2*j),-11.987,4.096,.313,.313,.059,'light')
                beam((s*(.68+1.2*j),-13.8,4.174),(s*(.68+1.2*j),-10.46,4.231),.082,.124,'黑钢')
            rod((s*5.65,-13.33,4.37),(s*5.65,-10.564,5.327),.041,'steel')
            for k in range(3):
                box((6.51+k*6.45)*s,10.249,2.48,5.563,.097,2.579,'glass')
                with local((6.51+k*6.45)*s,10.321,a=pi):
                    panel(0,0,5.044,2.34,2.493,'blueglass')
            box(12.6*s,-10.282,.515,17.18,.151,.481,clay)
        box(0,-12.161,4.283,12.349,3.441,.118,'灰框')
        box(0,-13.814,4.328,12.482,.242,.298,'黑钢')
        box(0,-10.466,4.806,11.832,.18,.89,'黑钢')
        # Hotel upper levels. Photo 88341 shows tall vertical fins and a perforated roof crown.
        group('06 化院家园酒店 | 六层客房 · 白肋及镂空檐廊')
        box(0,0,14.107,64.8,19.607,19.224,clay)
        for s in (-1,1):
            with local(0,s*9.861,a=pi if s>0 else 0):
                for j in range(-15,16):
                    x=2*j
                    for k in range(1,6):
                        z0=levels[k];h=levels[k+1]-z0
                        if s<0 and k<3 and -10<=j<=4:continue
                        z=z0+h*.562
                        w=1.46 if abs(j)<14 else 1.296
                        win='客房窗' if R.random()>.048 else 'warmglass'
                        panel(x,-.028,w,1.743,z,win,.765)
                        box(x,-.213,z-.954,w+.117,.539,.121,'concrete')
                        if abs(j) not in (12,15):
                            box(x,-.074,z0+.398,w,.15,.731,'黑钢')
                            for n in range(8):
                                box(x,-.196,z0+.086+.089*n,w,.131,.049,'百叶灰')
                        if R.random()<.082:
                            with local(x,-.173,z,a=.39):panel(.347,0,.696,1.623,0,'glass')
                for j in range(-16,16):
                    x=j*2+1
                    if s<0 and -11<=j<=3:
                        z=12.9
                    else:
                        z=4.48
                    mat0='white' if abs(x)<22 and not (s>0 and abs(j)>9) else clay
                    box(x,-.38,(z+23.717)/2,.588,.883,23.717-z,mat0)
                    box(x,-.38,25.343,.588,.887,3.271,clay)
                for u in (-1,1):
                    box(31.782*u,-.299,15.791,1.23,1.061,22.472,clay)
                # A lintel, separated piers and an open gap facing the sky.
                box(0,-.349,27.182,64.712,.988,.458,clay)
                box(0,-.269,27.433,64.778,1.114,.085,'granite')
                box(0,-.147,24.11,64.707,.475,.866,clay)
                for k in range(1,6):
                    box(0,-.02,levels[k],64.421,.104,.071,'granite')
            with local(32.295*s,0,a=pi*.5*s):
                box(0,-.064,14.11,20.689,.137,19.175,clay)
                for k in range(6):
                    h=levels[k+1]-levels[k]
                    for j in (-2,-1,0,1,2):
                        panel(j*3.46,-.191,2.51,h*.549,levels[k]+h*.56,'glass')
                        box(j*3.46,-.271,levels[k]+.262,2.58,.366,.157,'granite')
                box(0,-.031,27.18,21,.41,.46,clay)
                for j in range(-5,6): box(j*1.971,0,25.325,.452,.491,3.288,clay)
        box(-1,-10.364,8.672,19.586,.32,8.199,clay)
        box(-16.058,-10.382,8.679,10.46,.371,8.332,clay)
        for j in range(3):
            x=-19.5+3.49*j
            panel(x,-10.627,2.991,2.393,10.494,'客房窗',1.063)
            box(x,-10.743,10.237,2.963,.097,.096,'黑钢')
            panel(x,-10.593,2.419,1.736,6.645,'客房窗',1.237)
            box(x,-10.754,5.632,2.638,.443,.12,'concrete')
            for k in range(9):
                box(x,-10.737,12.066+k*.087,2.544,.145,.051,'百叶灰')
        for j in range(-2,3):
            x=-1+3.812*j
            for k in range(2):
                panel(x,-10.61,3.412,2.548,6.629+3.976*k,'客房窗',1.179)
                box(x,-10.768,6.63+3.976*k,3.49,.109,.078,'黑钢')
        box(-1,-10.856,8.659,19.74,.713,1.557,'楣板')
        for j,ch in enumerate('化院家园酒店'):
            sign(ch,-7.131+j*2.541,-11.261,8.703,1.218,'white')
        box(0,0,23.827,64.822,19.874,.226,'granite')
        box(-16,0,25.311,6.134,5.813,2.842,clay)
        box(-16,0,26.797,6.456,6.175,.16,'concrete')
        for j in range(6):
            x=-6+j*4.619
            box(x,1.541,24.684,2.61,3.11,1.39,'steel')
            for y in (-.74,.74):rod((x,1.541+y,25.369),(x,1.541+y,25.471),.651,'黑钢',14)
            for k in range(8):box(x,-.049,24.177+k*.146,2.49,.08,.041,'aluminium')
        group('06 化院家园酒店 | 背面一楼 · 人工文印中心')
        with local(5.12,10.62,a=pi):
            box(0,0,3.599,12,.52,.822,'post')
            sign('人工文印中心',0,-.296,3.612,.682,'white')
            box(0,-.872,3.096,12.277,2.149,.122,'灰框')
            box(0,-.41,.176,13.26,4.682,.079,'tile')
            panel(0,.26,11.496,2.678,1.635,'blueglass')
            with local(.05,.196,a=.733):panel(-.62,0,1.24,2.661,1.636,'glass')
            for j in (-3.71,-2.53,-1.441):printer(j,-1.247)
            for x in (2.41,4.74):
                for s in (-1,1):box(x+s*.948,-1,1.331,.073,.66,2.28,'steel')
                for k in range(6):
                    box(x,-1,.31+k*.421,1.96,.72,.046,'wood')
                    for j in range(4):
                        for t in range(R.randint(1,4)):
                            box(x-.648+j*.424,-1,.39+k*.421+.079*t,.377,.45,.074,'white' if t%2==0 else 'card')
            for j in range(2):parcel(-.23,-2,.21+j*.39,.467,.55,.39)
        group('06 后勤用房 | 14号楼 · 西南折翼')
        for x,y,w,d in [(-24,39.2,16.8,57.6),(-3.4,57.6,24.4,20.8)]:
            with local(x,y):
                box(0,0,6.421,w,d,12.84,clay)
                box(0,0,12.916,w+.451,d+.469,.216,'concrete')
                box(0,0,13.087,w-.5,d-.5,.198,'granite')
                for i in range(4):
                    a=pi*.5*i
                    width,depth=(w,d) if i%2==0 else (d,w)
                    with local(0,0,a=a):
                        for j in range(round(width/3.4)):
                            xx=(j+.5)*width/round(width/3.4)-width/2
                            for k in range(3):
                                z=levels[k]+2.283
                                panel(xx,-depth*.5-.068,2.312,2.212,z,'blueglass')
                                box(xx,-depth*.5-.182,z-1.197,2.547,.53,.12,'ivory')
                            box(xx-1.424,-depth/2-.134,6.496,.25,.491,12.69,'white')
                        for z in (4.5,8.7,12.9):
                            box(0,-depth/2,z,width,.425,.185,'limestone')
                        box(0,-depth/2,13.358,width,.303,.788,clay)
        # Courtyard apron and parking kept out of the west-facing print entrance.
        group('06 化院家园酒店 | 划线泊位 · 花坛')
        box(9,32,.102,28,19,.101,'grass')
        box(9,32,.159,3.08,19,.021,'tile')
        hedge(17.13,33,9.73,2.15)
        for s in (-1,1):
            for j in range(7):
                x=s*(11.91+j*2.968)
                box(x,-26.441,.127,.104,5.61,.032,'white')
                if j<6:
                    box(x+s*1.484,-29.26,.128,2.96,.093,.032,'white')
                    box(x+s*1.484,-28.54,.187,1.658,.154,.14,'yellow')
            box(17.438*s,-16.47,.134,19.89,7.512,.096,'grass')
            hedge(24.79*s,-16.23,3.626,2.736)
            hedge(13.25*s,-14.182,8.36,1.751)
            for j in range(11):
                def curb(k):
                    a=k*pi/20
                    return (s*(6.692+2.313*(1-cos(a))),-17.717-2.473*sin(a),.278)
                if j:beam(curb(j-1),curb(j),.182,.344,'limestone')
                if j%2==0 and (s<0 or j<7):
                    x,y,_=curb(j)
                    ball(x+s*.83,y+.724,.481,.679,.611,.437,'女贞叶',8)
            box(17.958*s,-20.19,.264,18.027,.174,.316,'limestone')
            box(6.691*s,-16.169,.264,.173,3.097,.316,'limestone')
            for k in range(7):
                if k==0 or (s<0 and k<=2):continue
                ball(s*(12.922+k*1.197),-19.244,.667,.783,.643,.523+.143*cos(k),('女贞叶','黄绿枝梢','女贞叶')[k%3],8)
            for j in range(9):box(34*s,-26+j*4.81,.124,.154,2.44,.032,'white')
        for j in range(12):
            box(0,-13.687-.708*j,.185,13.16,.015,.016,'granite')
        for j in range(15):
            box(-6.278+j*.892,-18.395,.187,.014,8.861,.014,'granite')
        for j,(x,y,m) in enumerate([(16.36,-26.42,'white'),(19.34,-26.42,'graphite'),(-22.29,-26.42,'silver'),(-25.26,-26.42,'ocean')]):
            sedan(x,y,pi+R.uniform(-.03,.03),m,j)
        # Stone seen on the right in the school photo, put beside the planting bed.
        with local(-11.91,-18.79,.174):
            # The dedication stele is present at frame left. Its text is illegible.
            box(0,0,.114,5.41,1.576,.201,'granite')
            mesh([(x,y,z) for z,w,d in ((.203,2.52,.714),(1.994,2.044,.337)) for x,y in [(-w,-d),(w,-d),(w,d),(-w,d)]],
                 [(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],'limestone')
            for k in range(11):
                z=1.71-.103*k
                box(0,-.728+.377*(z-.203)/1.791,z,3.31 if k else 2.79,.029,.017 if k else .061,'石板边' if k else 'vermilion')
        with local(10.846,-18.87,.167):
            v=[];f=[]
            for j,(z,r) in enumerate(((.146,1),(.658,1.02),(1.322,.88),(1.966,.51),(2.25,.167))):
                for i in range(15):
                    a=tau*i/15
                    v.append((r*2.09*cos(a)+R.uniform(-.084,.1),r*.783*sin(a),z+R.uniform(-.083,.061)))
                    if j:
                        k=j*15+i;b=j*15+(i+1)%15
                        f.append((k-15,b-15,b,k))
            mesh(v,f+[tuple(range(60,75))],'limestone')
            sign('泸天化林',0,-.851,.961,.722,'vermilion')
    import garden
    flush()
    seed=garden.R.getstate()
    trees=[garden.sapling(i) for i in (1,2)]
    garden.R.setstate(seed)
    group('06 化院家园酒店 | 泸天化林')
    for u,v,s in ((-24,-17,.98),(-21,-15,1.114),(-15.8,-16.65,1.12),(14.76,-15.6,.912),(21,-16,1.17),(24,-14,1.124),(14,32,1.226),(3,29,1.198),(-1,35,1.13)):
        o=kit.bpy.data.objects.new('酒店前庭乔木',R.choice(trees));link(o)
        o.location=(gx-v,gy+u,.149);o.rotation_euler.z=R.uniform(0,tau);o.scale=(s,s,s*1.29)

def boulevard():
    mat('亭廊玻璃','55777d',.16,.61,0,'glass')
    mat('酒店窗','cf8952',.16,.44,.281,'glass')
    mat('白檐','d1c8b1',.62)
    group('07 西门外 | 林荫大道 · 人行广场')
    with local(*anchor('west'),west.H):
        box(-47,-8,.018,93,338,.123,'concrete')
        box(-72.44,-8,.093,42.05,336,.086,'grass')
        box(-51.58,-8,.156,.31,336,.189,'tile')
        box(-23.97,-8,.071,24.14,332,.082,'asphalt')
        box(-6.19,-8,.065,11.51,332,.087,'tile')
        box(-43.73,-8,.098,15.366,332,.108,'granite')
        for j in range(11):
            box(-23.97,-4.15+j*.83,.123,24.07,.458,.018,'white')
        for s in (-1,1):
            for k in [-1,1]:
                box(-23.97+11.421*s,84*k,.119,.182,157,.011,'white')
                box(-23.97+.624*s,84*k,.119,.153,157,.011,'yellow')
                for j in range(24):
                    y=k*(6.53+6.45*j)
                    for i in (4.221,7.862):
                        box(-23.97+i*s,y,.121,.136,3.727,.013,'white')
                for j in range(4):
                    x=-23.97+s*(1.963+3.54*(j%3))
                    if j<3:box(x,6*k,.124,3.413,.462,.021,'white')
            for j in range(54):
                y=s*(6.922+2.876*j)
                for h in (.311,.947):box(-23.97,y,h,.082,2.851,.084,'white')
                for q in range(11):box(-23.97,y-1.34+q*.26,.632,.04,.045,.587,'white')
                box(-23.97,y+1.43,.589,.134,.133,.938,'white')
                box(-23.97,y+1.43,.223,.497,.384,.218,'蓝标')
            for j in range(3):
                box(-23.97,5.281*s+j*.167*s,.571,.112,.073,.863,'yellow' if j%2 else 'black')
            for j in range(16):
                y=s*(24.11+j*9.37)
                for x in (-9.9,-37.91):
                    box(x,y,.186,2.088,3.202,.216,'granite')
                    box(x,y,.314,1.997,3.091,.084,'女贞叶')
                    if j%3==0:
                        xx=x+1.54
                        rod((xx,y,0),(xx,y,8.439),.093,'steel',8)
                        over=1 if x<-20 else -1
                        beam((xx,y,8.31),(xx+2.4*over,y,8.78),.093,.106,'steel')
                        box(xx+2.4*over,y,8.782,1.111,.489,.116,'steel')
                        box(xx+2.4*over,y,8.701,.914,.361,.044,'light')
            for j in range(12):
                x=(-33.553,-14.357,-17.967,-29.987)[j%4]
                y=s*(22.77+j*11.127+R.uniform(-3.5,3.5))
                sedan(x,y,pi if x>-24 else 0,('graphite','silver','white','ocean')[R.randrange(4)],10+j+s*42)
        group('07 西门外 | 树池与盲道')
        mat('盲道 · 陶黄','c5a564',.84,0,0,'stone')
        for j in [-1,1]:
            box(-39.378,42.1*j,.162,.493,73.15,.022,'盲道 · 陶黄')
            for u in range(6):
                box(-39.583+.082*u,42.1*j,.181,.028,73.15,.027,'盲道 · 陶黄')
            for k in range(71):
                box(-39.378,(6.263+1.036*k)*j,.192,.493,.009,.009,'granite')
            box(-37.834,5.41*j,.176,3.763,.434,.019,'盲道 · 陶黄')
            for k in range(6):
                for t in range(6):
                    rod((-39.604+.079*k,(5.524+.081*t)*j,.178),(-39.604+.079*k,(5.524+.081*t)*j,.212),.027,'盲道 · 陶黄',6)
        box(-48.74,-8,.161,5.39,331,.073,'grass')
        box(-45.977,-8,.212,.153,331,.181,'granite')
    # Reuse the campus botanical generator without perturbing its own random seed.
    import garden
    flush()
    state=garden.R.getstate()
    trees=[garden.sapling(i) for i in (1,3,2)]
    garden.R.setstate(state)
    group('07 西门外 | 道路行道树')
    gx,gy=anchor('west')
    def plant(x,y,s):
        o=kit.bpy.data.objects.new('街区行道树',R.choice(trees))
        link(o);o.location=(gx+x,gy+y,.136+(west.H if x<0 else 0));o.rotation_euler.z=R.uniform(0,tau);o.scale=(s,s,1.24*s)
    # The public pavement ends at the treeline.
    for i in range(10):plant(28.91+i*7.52,-10.65,R.uniform(.62,.84))
    for s in (-1,1):
        for i in range(8):plant(-45.12+i*1.71,74.21*s,R.uniform(1.25,2.15))
        for i in range(16):
            y=s*(24.11+i*9.37)
            for x in (-9.9,-37.91):plant(x,y,R.uniform(.77,1.15))
    for i in range(6):plant(29.1+i*14,11.8,R.uniform(.42,.74))

    for j in range(3):
        for k in range(33):
            plant(-57-11*j+R.uniform(-2,2),-160+9.6*k+R.uniform(-2,2),R.uniform(1.17,2.26))

def build():
    R.seed(391)
    for name,hexcolor,tx in [('limestone','dad8d0','stone'),('memorial','b8afa6','stone'),('silk','c32019','fabric'),('vermilion','ac2118','plain'),('leaf','3e6329','grass'),('myrtle','763934','grass'),('silk','c32019','fabric'),('post','066672','plain'),('kraft','b78e56','plain'),('card','ddb379','plain'),('carton','9c6a47','plain'),('tape','cda265','plain'),('linen','f6dec0','fabric'),('marigold','cc701d','fabric')]:
        mat(name,hexcolor,texture=tx)
    for name,hx in [('bronze','59473a'),('graphite','343743'),('ocean','1e4153'),('silver','aaaaac')]: mat(name,hx,.242,.71,0,'steel')
    mat('mint','45feb7',.31,.28,1.16)
    mat('opalescent','9fc8ca',.18,.37,0,'glass')
    mat('grease','655b52',.19,.28)
    mat('spillage','75665b',.38,.22)
    south()
    north()
    westgate()
    logistics()
    shoprow()
    clinic()
    hotel()
    boulevard()
    west.connect()
