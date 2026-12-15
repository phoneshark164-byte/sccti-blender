"""护国建筑局部构件。坐标采用校方导览图锚点，长度单位为米。"""
from kit import *
from layout import anchor
import random as _r
rng = _r.Random(184)
def hatch(x,y,z):
    box(x,y,z+1.42,5.5,4,2.84,'ivory')
    box(x,y,z+2.9,5.86,4.32,.17,'concrete')
    box(x,y-2.02,z+1.1,1.18,.09,2.2,'dark')
    for i in range(3):
        box(x+4+i*1.62,y,z+.56,1.38,1.18,1.12,'aluminium')
        rod((x+4+i*1.62,y,z+1.12),(x+4+i*1.62,y,z+1.22),.48,'dark',12)
    for i in [-1,1]:
        box(x+5.5,y+i*.71,z+.3,5.9,.13,.19,'steel')
        box(x+1.89,y+i*.71,z+.28,2.1,.14,.56,'aluminium')
        for j in range(3):
            box(x+4+j*1.62,y+i*.6,z+.55,1.18,.06,.78,'granite')
    for i in range(4):
        box(x+5.74,y-1.39+i*.16,z+.12,6.1,.112,.22,'aluminium')

def labs(kind):
    for i in range(-2,3):
        for j in [-3,0,3]:
            x=i*3.25
            box(x,j,.49,2.48,.88,.98,'mint')
            box(x,j,1.02,2.62,1,.08,'granite')
            for t in [-1,1]: box(x+t*.61,j-.45,.51,1.18,.04,.81,'ivory')
            box(x-.52,j,1.25,.6,.6,.4,'steel')
            box(x-.52,j-.33,1.25,.5,.06,.25,'black')
            if kind=='lab':
                for t in range(3):
                    rod((x+.3+t*.3,j,1.06),(x+.3+t*.3,j,1.45),.105,'blueglass',8)
                    rod((x+.3+t*.3,j,1.45),(x+.3+t*.3,j,1.56),.054,'white',8)
            else:
                box(x+.53,j,1.23,.6,.35,.34,'dark')
                box(x+.53,j,1.6,.06,.06,.4,'steel')
                box(x+.53,j,1.86,.97,.08,.52,'glass')
            box(x,j+.73,.31,.13,.13,.62,'steel')
            box(x,j+.73,.65,.45,.43,.08,'wood')

def desks(code):
    # A furnished bay rather than a room repeated through the entire wing.
    cost={'library':'wood','dining':'white','lecture':'wood','study':'wood'}
    for i in range(-3,4):
        for j in range(4):
            x,y=i*2.22,3.2-j*2.1
            rise=.115*j if code=='lecture' else 0
            if rise:box(x,y,rise*.5,2.22,2.099,rise,'wood')
            box(x,y,.775+rise,1.62,.78,.075,cost.get(code,'tile'))
            for s in [-1,1]:
                box(x+s*.7,y,.365+rise,.07,.67,.73,'dark')
                px=x+s*.39
                c=rng.choice(['apricot','mint']) if code=='dining' else ('blue' if code=='study' else 'wood')
                box(px,y-.69,.44+rise,.45,.47,.08,c)
                box(px,y-.91,.65+rise,.45,.065,.44,c)
                box(px,y-.7,.2+rise,.30,.24,.4,'steel')
            if i%2==0 and j%2: box(x+.32,y,.839+rise,.28,.23,.05,'ivory',.26)
    for i in range(-3,4): box(i*2.4,0,3.36,.125,9,.075,'light')
    if code in ('study','lecture'):
        box(0,5.3,1.7,13,.24,3.4,'blue')
        box(0,5.14,1.86,8,.14,1.63,'green')
        box(0,5.02,1.86,2.85,.15,1.6,'black')
        box(0,4.35,.58,2.18,.8,1.16,'wood')
    if code=='library':
        for x in [-6,-3,0,3,6]:
            box(x,5.48,1.22,2.9,.16,2.44,'wood')
            for k in range(5):
                box(x,5.19,.17+k*.45,2.94,.61,.06,'wood')
                for b in range(10):
                    h=rng.uniform(.24,.37)
                    box(x-1.24+b*.26,5.17,.2+k*.45+h/2,.246,.32,h,rng.choice(['ivory','red','blue','mint','wood']))
    if code=='dining':
        box(0,5.25,.51,15,1.32,1.02,'tile')
        for x in [-6,-3,0,3,6]:
            box(x,5.3,2.63,2.8,.47,.8,'wood')
            box(x,5.03,2.28,2.7,.24,.06,'amber')
            box(x,5.3,1.14,1.5,.8,.24,'steel')
        for s in [-1,1]:
            box(8.6*s,0,.39,1.3,10,.78,'wood')
            box(8.6*s,0,.8,1.35,10.1,.04,'amber')
            for j in range(12): ball(8.6*s,j*.8-4.4,.97,.5,.49,rng.uniform(.3,.6),'green',6)

def theatre(col):
    box(0,5,.23,13,2.9,.46,'wood')
    box(0,6.4,2.21,13,.18,4.42,'wood')
    box(0,6.25,2.46,8,.15,2.93,'dark')
    box(0,4.57,.84,5,.7,.76,'wood')
    for j in range(6):
        y=2.2-j*1.14
        box(0,y,.042*(j+1),13,1.15,.084*(j+1),'granite')
        for i in range(-8,9):
            if i==0: continue
            x=i*.68
            box(x,y,.084*(j+1)+.24,.56,.54,.48,col)
            box(x,y-.22,.084*(j+1)+.75,.56,.15,.59,col)
            box(x+.29,y,.084*(j+1)+.57,.055,.51,.075,'wood')

def roofplant(w,d,h,kind):
    # expansion joints, drainage runs, maintenance path, vents and insulated ducts
    with local(0,0,h):
        large=kind=='dining'
        for s in [-1,1]:
            box(0,s*(d/2-.65),.032,w-.9,.64,.064,'granite')
            box(s*(w/2-.65),0,.034,.64,d-1.95,.068,'granite')
            box(0,s*(d/2-.05),.69,w+.42,.55,.083,'aluminium')
            box(s*(w/2-.05),0,.68,.55,d-.63,.085,'aluminium')
        for j in range(-int((w-2)/11),int((w-2)/11)+1):
            box(j*5.5,0,.019,.069,d-1.9,.038,'granite')
        for j in range(-int((d-2)/11),int((d-2)/11)+1):
            box(0,j*5.5,.014,w-1.92,.068,.028,'granite')
        box(0,0,.072,w-4,1.37,.077,'tile')
        box(-w*.19,-d*.13,.073,1.37,d*.56,.073,'tile')
        for s in [-1,1]:
            x=.3*w*s
            y=-s*.31*d
            box(x,y,.17,3.98,1.88,.34,'concrete')
            box(x,y,.83,3.61,1.56,.98,'steel')
            box(x,y,1.35,3.76,1.72,.073,'aluminium')
            for dx in [-.93,.93]:rod((x+dx,y,1.39),(x+dx,y,1.53),.58,'dark',10)
            box(x*.5,y,.38,abs(x),.61,.52,'steel')
            box(0,y*.5,.41,.68,abs(y),.55,'aluminium')
        if large:
            box(0,10,.25,42,.98,.5,'steel')
            box(0,-10,.25,42,.98,.5,'steel')
            for s in [-1,1]:
                for k in [-1,1]:
                    with local(w*.263*s,d*.256*k):
                        box(0,0,.31,8.84,4.48,.62,'concrete')
                        for x in [-2.46,0,2.46]:
                            rod((x,0,.6),(x,0,2.63),.99,'aluminium',14)
                            rod((x,0,2.61),(x,0,2.74),1.03,'steel',14)
                            rod((x,0,2.74),(x,0,2.79),.79,'dark',14)
                            for y in [-.45,0,.45]:box(x,y,2.83,1.59,.077,.081,'steel')
                        box(0,-k*2.25,1.41,10,.48,.52,'aluminium')
                        for dx in [-4.22,4.22]:
                            box(dx,-k*2.25,.72,.5,.48,1.44,'aluminium')
                    for i in range(7):
                        x=s*(6+i*1.49)
                        y=k*d*.345
                        box(x,y,.36,1.41,3,.71,'blueglass')
                        box(x,y,.76,.042,3,.088,'aluminium')
                        box(x,y,.77,1.41,.073,.06,'aluminium')
            for i in [-1,1]:
                with local(i*(w*.5-7),0):
                    box(0,0,1.57,5.51,6.97,3.14,'tile')
                    box(0,0,3.19,5.99,7.43,.17,'white')
                    for j in [-1,1]:
                        box(0,j*3.54,1.75,4,.1,1.57,'dark')
                        for k in range(5): box(0,j*3.64,1.14+k*.32,4,.13,.09,'steel')

def planter(length,flowers=True):
    box(0,0,.36,length,1.29,.47,'granite')
    box(0,0,.61,length+.12,1.42,.091,'tile')
    box(0,0,.69,length-.14,1.17,.17,'green')
    for j in range(int(length*1.5)):
        x=-length/2+.36+j*.665
        ball(x,0,.93,.54,.58,.38+.15*sin(7*j),'bushleaf' if j%2 else 'green',6)
        if flowers:
            for b in range(3):
                ball(x+.19*b-.2,-.47,.94+.18*sin(2*b+j),.14,.13,.15,'gardenrose' if (b+j)%3 else 'gardenamber',5)

def seat():
    for s in [-1,1]:
        box(s,0,.33,.22,.54,.52,'granite')
        box(s,.28,.69,.067,.07,.76,'steel')
    for k in range(4):
        box(0,k*.145-.217,.59,2.71,.127,.08,'wood')
        box(0,.26,k*.122+.71,2.71,.064,.105,'wood')

def gallery():
    group('08 L · 博学楼环廊')
    cx,cy=anchor('L')
    # Plan limits of the open horseshoe above the lake. r measures inward in metres.
    def pt(i,r,h):
        a=radians(-132-239*i/116)
        return (cx+(116.2-r)*cos(a),cy+(95.2-r)*sin(a),h)
    # A-wing lake end. The front of the broad stair is visible in school
    # photograph 85361. UAV 00:01, 00:15 and 00:19 show the divided roof void.
    # Existing gallery heights are remapped once by academic.build().
    with local(*pt(0,5.68,0),radians(-42)):
        z=4.46
        x=0.
        for i in range(32):
            if i==16:
                box(x+.87,0,z-.139,1.74,10.52,.278,'tile')
                for side in (-1,1):
                    box(x+.87,side*5.11,z+.363,1.74,.36,1.18,'clay')
                    box(x+.87,side*5.11,z+.98,1.74,.4,.072,'granite')
                x+=1.74
            zz=4.46-(4.46-.079)*(i+1)/32
            box(x+.181,0,z-.135,.363,10.52,.27,'sand')
            box(x+.334,0,z+.003,.047,9.86,.012,'granite')
            for side in (-1,1):
                yy=side*5.11
                beam((x,yy,z+.363),(x+.36,yy,zz+.363),.36,1.29,'clay')
                beam((x,yy,z+1.036),(x+.36,yy,zz+1.036),.401,.073,'granite')
                if i in (0,15,16,31):box(x+.19,yy,z+.4,.37,.413,1.29,'clay')
            x+=.36
            z=zz
        for j in (0,1):
            a=7.5*j;h=4.46-(4.46-.079)*j/2
            beam((a,0,h-.28),(a+5.76,0,h-.28-(4.46-.079)/2),10.49,.29,'concrete')
        for y in (-4.52,4.52):box(6.63,y,1.02,.63,.65,2.04,'clay')
        # Paved foot and fan joining the lakeside apron, south of the running lane.
        box(x+2.44,0,.006,4.88,11.6,.149,'tile')
        for side in (-1,1):
            box(x+4.74,side*5.42,.38,.52,.52,.65,'granite')
        box(0,0,8.51,.7,11.51,.64,'clay')
        box(0,0,9.027,.44,11.53,.42,'clay')
    # The east edge shares the new west forecourt boundary, avoiding a
    # coplanar overlap. The landing above covers the join at the stair toe.
    apron=[(-68,-61),(-73.8,-69.6),(-69.2,-81.8),(-61.4,-85.2),
           (-54.5,-85),(-63,-78)]
    mesh([(x,y,.047*4.22/4.8) for x,y in apron],
         [(0,1,5),(1,2,5),(2,3,5),(3,4,5)],'tile')
    for i in range(111):
        beam(pt(i,5.68,.026),pt(i+1,5.68,.026),11.96,.134,'tile')
        beam(pt(i,11.36,.067),pt(i+1,11.36,.067),.35,.069,'granite')
        if i%4==1 and i<105:
            x,y,_=pt(i,14.38,0)
            with local(x,y,0,atan2(y,x)+pi/2):
                if i%8==1:planter(6.3,False)
                else:
                    box(0,0,.041,5.3,4.71,.127,'tile')
                    seat()
                    box(1.87,.03,.56,.61,.57,.91,'steel')
                    box(1.87,.03,1.06,.63,.61,.13,'dark')
        for z in (4.22,8.44):
            opening=z>8 and 3<=i<6
            for inner,outer in ([(0,2.06),(9.3,11.36)] if opening else [(0,11.36)]):
                corners=[pt(i,inner,z),pt(i,outer,z),pt(i+1,outer,z),pt(i+1,inner,z)]
                mesh(corners+[(x,y,z+.24) for x,y,z in corners],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'roofmem' if z>8 else 'ivory')
            if opening:
                for rr in (2.06,9.3):
                    beam(pt(i,rr,8.87),pt(i+1,rr,8.87),.31,.91,'clay')
                    beam(pt(i,rr,9.36),pt(i+1,rr,9.36),.346,.08,'granite')
                if i==3:
                    for k in (3,6):
                        beam(pt(k,2.06,8.87),pt(k,9.30,8.87),.31,.91,'clay')
                        beam(pt(k,2.06,9.36),pt(k,9.30,9.36),.346,.08,'granite')
            for r in (.33,11.03):
                for dz,w,h,m in [(0,.56,.56,'ivory'),(.65,.27,.73,'clay'),(1.18,.114,.09,'steel')]:
                    beam(pt(i,r,z+dz),pt(i+1,r,z+dz),w,h,m)
                beam(pt(i,r,z+.96),pt(i,r,z+1.18),.09,.09,'steel')
        if not i%2:
            for r in (1.2,10.16):
                beam(pt(i,r,.09),pt(i,r,8.49),.64,.64,'ivory')
                beam(pt(i,r,.09),pt(i,r,.56),.75,.75,'granite')
                beam(pt(i,r,3.81),pt(i,r,4.18),.87,.87,'sand')
            if i in [10,22,34,50,62,78,92,104]:
                x,y,_=pt(i,10.16,0)
                with local(x,y,0,atan2(y,x)-pi/2):
                    box(0,-.43,2.45,.68,.15,1.94,'red')
                    sign('博学楼',0,-.55,2.84,.212,'white')
                    sign('ABCDEFGH'[[10,22,34,50,62,78,92,104].index(i)],0,-.56,2.13,.73,'white')
            for z in [4.08,8.3]:
                beam(pt(i,1.2,z),pt(i,10.16,z),.45,.43,'ivory')
                beam(pt(i,4.13,z-.25),pt(i,7.23,z-.25),.15,.08,'light')
        for r in [.33,11.03]:
            for z in [4.22,8.44]:
                beam(pt(i,r,z+.33),pt(i+1,r,z+.33),.31,.075,'granite')
                beam(pt(i,r,z+1.03),pt(i+1,r,z+1.03),.35,.084,'ivory')
def hall():
    from plaza40 import warp
    group('博雅礼堂 · 事务大厅／剧场／孵化园／广播站／校园文化展厅')
    with local(*anchor('hall'),0,-pi/2+.26):
        def ring(x,y,z,h,m):
            v=[(*warp(x*cos(i*tau/96),y*sin(i*tau/96)),q) for q in [z,z+h] for i in range(96)]
            mesh(v,[tuple(reversed(range(96))),tuple(range(96,192))]+[(i,(i+1)%96,(i+1)%96+96,i+96) for i in range(96)],m)
        for i in range(4):ring(44.8-i*.51,54-i*.51,.08+i*.15,.15,'granite')
        # Fan-shaped inset paving keeps the plaza entrance clear of the lake.
        for i in range(58,87):
            if 72<=i<=79:continue
            a,b=i*tau/96,(i+1)*tau/96
            c,d=(44.25*cos(a),53.8*sin(a)),(44.25*cos(b),53.8*sin(b))
            e,f=(53.1*cos(b),62.65*sin(b)),(53.1*cos(a),62.65*sin(a))
            c,d,e,f=(warp(*p) for p in (c,d,e,f))
            mesh([(*c,.127),(*d,.127),(*e,.127),(*f,.127)],[(3,2,1,0)],'tile')
            beam((*c,.133),(*f,.133),.088,.028,'granite')
            beam((*e,.137),(*f,.137),.32,.052,'granite')
        for t in [-1,1]:
            for i in range(3):
                a=t*(.31+.25*i)
                with local(*warp(46.4*sin(a),-55.8*cos(a)),.125,atan2(*warp(46.4*cos(a),55.8*sin(a))[::-1])):
                    planter(7.23)
                    with local(0,-1.25):seat()
            with local(t*11-10.08,-43.41,.126):
                box(0,0,.21,1.1,.99,.42,'granite')
                box(0,0,1.64,.68,.49,2.58,'dark')
                box(0,-.254,1.82,.56,.066,1.63,'wood')
                box(0,-.3,2.42,.59,.057,.086,'amber')
                sign('博雅',0,-.316,2.19,.231,'white')
                sign('礼堂',0,-.316,1.91,.231,'white')
            for i in range(3):
                x=t*(9.1-i*.46)-10.08
                box(x,-44.41,.61,.18,.18,1.01,'steel')
                box(x,-44.41,1.09,.184,.184,.084,'yellow')
        for k in range(3):
            z=.68+k*5.2
            ring(39.5,47.8,z+4.85,.35,'tile')
            for i in range(96):
                a,b=i*tau/96,(i+1)*tau/96
                p=warp(38.7*cos(a),47*sin(a));q=warp(38.7*cos(b),47*sin(b))
                if k or abs(i-72)>2:
                    mesh([(*p,z),(*q,z),(*q,z+4.9),(*p,z+4.9)],[(0,1,2,3)],rng.choice(['glass','blueglass','shadowpane','oxglass','haze','glass']))
                    beam((*p,z+3.81),(*q,z+3.81),.17,.081,'steel')
                    beam((*p,z+.36),(*q,z+.36),.16,.16,'granite')
                    x,y=(p[0]+q[0])/2,(p[1]+q[1])/2
                    box(x,y,z+2.5,.071,.084,5,'aluminium')
                    if (i+2*k)%9==1:
                        beam((p[0]*1.005,p[1]*1.005,z+4.24),(x*1.005,y*1.005,z+4.24),.11,.73,'haze')
                box(*p,z+2.5,.16,.17,5,'aluminium')
            for i in range(12):
                a=i*pi/6
                box(30*cos(a),27*sin(a),z+2.47,.8,.8,4.94,'white')
            for i in (-1,1):
                box(i*20,0,z+2.43,.23,52.4,4.86,'ivory')
            box(0,25,z+2.43,39.8,.23,4.86,'wood')
            if k==0:
                with local(0,16,z): theatre('red')
                box(0,-25,z+.57,18,1.42,1.14,'wood')
                box(0,-21,z+2.4,19,.28,4.8,'tile')
                sign('学生事务大厅',0,-21.2,z+2.69,1,'gold')
                for j,c in enumerate(['易班发展中心','形体房']):
                    x=(-1)**j*29
                    box(x,-.78,z+2.5,13.7,.24,5,'ivory')
                    sign(c,x,-1,z+3.85,.91,'gold')
                for i in range(-2,3):
                    x=3.1*i
                    box(x,-25,z+1.41,.61,.18,.41,'dark')
                    box(x,-25.6,z+1.17,.48,.27,.055,'ivory')
                    box(x,-21.22,z+1.96,2.62,.09,.46,'blue')
                    box(-29+2.62*i,-.99,z+1.66,2.55,.1,3,'glass')
                    box(-29+2.62*i,-1.23,z+.56,.064,.49,1.08,'steel')
                    box(-29+2.62*i,-4.4,z+.03,.77,1.91,.06,'mint')
                box(-29,-1.49,z+1.09,13,.083,.083,'wood')
                with local(29,-7,z):labs('studio')
            elif k==1:
                desks_here=['创新创业孵化园','广播站','学生活动室']
                for j,c in enumerate(desks_here):
                    with local(28*(j-1),0,z):
                        if j==1:
                            box(0,5.3,1.7,13,.24,3.4,'wood')
                            box(0,0,.45,4,1.84,.9,'wood')
                            box(0,0,.97,1.79,1.5,.15,'dark')
                            for u in range(-6,7):
                                box(u*.12,.13,1.065,.033,1.03,.04,'steel')
                                box(u*.12,.27*sin(u),1.09,.077,.14,.05,'red')
                            for s in [-1,1]:
                                rod((1.61*s,.3,.91),(1.61*s,.3,1.43),.032,'steel')
                                rod((1.61*s,.3,1.43),(1.33*s,-.2,1.51),.051,'black')
                                ball(1.33*s,-.2,1.51,.095,.13,.095,'dark')
                                box(s*2.3,5.1,1.71,3,.23,2.4,'granite')
                        else: desks('study')
                        sign(c,0,4.95,2.9,.5,'white')
            else:
                for j in range(-4,5):
                    box(3.8*j,0,z+1.85,2.6,.42,3.7,'wood')
                    box(3.8*j,-.3,z+2,2.36,.16,2.89,'ivory')
                sign('校园文化展厅',0,-.43,z+2.2,.39,'gold')
                with local(28,0,z):
                    desks('study')
                    sign('社团活动室',0,4.95,3,.83,'gold')
        # School photograph 85361: uninterrupted glass around the media wall.
        # Thin transoms and projected awning windows in front of the curtain wall.
        for i in range(48,96):
            a=i*tau/96;b=(i+1)*tau/96
            def pt(t,z,r=.0):return (*warp((38.92+r)*cos(t),(47.34+r)*sin(t)),z)
            for z in (2.42,4.67,6.16,7.73,9.32,10.88,12.46,14.06,15.78):
                beam(pt(a,z),pt(b,z),.125,.077,'steel')
            beam(pt(a,.57),pt(a,16.16),.104,.132,'steel')
            beam(pt(a,4.69,.12),pt(b,4.69,.12),.42,.29,'white')
            for z in [6.98,13.27]:
                if (i*7+int(z))%11>4 or 68<=i<=75:continue
                r=(a+b)*.5
                with local(*pt(r,z,.22),a=r+pi/2):
                    # Tilt around the head rail. Window normal faces the plaza.
                    for x in [-.66,.66]:
                        beam((x,-.245,-.685),(x,.205,.686),.055,.057,'steel')
                    for z1,y1 in [(-.685,-.245),(.686,.205)]:box(0,y1,z1,1.35,.054,.054,'steel')
                    beam((0,-.245,-.685),(0,.205,.686),1.278,.039,'haze')
        for i in range(96):
            a,b=i*tau/96,(i+1)*tau/96
            for z,w,col in [(16.26,.1,'granite'),(17.15,.12,'aluminium'),(18.36,.13,'steel')]:
                dx,dy=(44,53.6) if z<18 else (42.9,52.3)
                beam((*warp(dx*cos(a),dy*sin(a)),z),(*warp(dx*cos(b),dy*sin(b)),z),.25,w,col)
        ring(44,53.6,16.25,1.03,'white')
        ring(44.2,53.8,17.28,.17,'aluminium')
        ring(42.9,52.3,17.45,1.02,'ivory')
        ring(40.6,50.1,18.47,.39,'roofmem')
        for j in range(-16,17):
            span=47*sqrt(1-(j/17)**2)
            beam((*warp(j*2.25,-span),18.92),(*warp(j*2.25,span),18.92),.14,.16,'aluminium')
        with local(-10.08,11.59):
            for i in range(-3,4):
                x=i*1.58
                a=.68 if i==0 else 0
                box(x,-47.11-(.47 if i==0 else 0),2.42,1.54,.12,3.48,'warmglass' if i in [-3,3] else 'glass',a)
                box(x+.77,-47.19,2.43,.09,.16,3.5,'steel')
                box(x+.53,-47.24-(.17 if i==0 else 0),2.11,.065,.084,1.16,'aluminium')
            for i in range(5):box(-2.4,-53.00+i*.44,.14+i*.12,26,4,.12,'granite')
            # From left to right: open frame, inset glazing, LED plane.
            # The upper 2.45 m below the curved eave remain clear for the individual glyphs.
            for x in (-15.12,-8.69,8.82):
                box(x,-48.23,2.43,.83,5.65,3.91,'ivory')
                box(x,-51.1,2.43,.58,.22,3.94,'white')
            for xp in (-14.02,-12.48,-10.92):
                box(xp,-44.92,2.46,1.48,.1,3.58,'glass')
                box(xp+.74,-44.98,2.46,.075,.1,3.63,'steel')
            box(-3.15,-48.12,4.48,24.9,6.12,.53,'ivory')
            box(-3.15,-51.25,4.55,24.91,.18,.46,'white')
            for x in (-15.22,-8.72,8.71):
                box(x,-47.76,9.16,.76,6.91,9.35,'white')
                box(x,-51.3,9.15,.62,.17,9.21,'ivory')
            box(0,-48.94,9.09,17.39,4.27,8.99,'concrete')
            box(0,-51.143,9.09,16.64,.146,8.8,'steel')
            box(0,-51.241,9.09,16.42,.114,8.62,'black')
            # White lintel supports independent brass letters. Position measured from screen centre.
            box(-3.14,-47.9,13.75,25.69,7.02,.74,'white')
            box(-3.14,-51.53,13.84,25.95,.27,.46,'ivory')
            box(-3.14,-51.58,14.078,25.95,.29,.068,'aluminium')
            for ch,x in zip('博雅礼堂',(-6.32,-2.12,2.12,6.32)):
                for dx in [-.42,.42]:box(x+dx,-51.48,14.435,.039,.081,.672,'dark')
                box(x,-51.46,14.132,1.38,.218,.044,'steel')
                sign(ch,x,-51.776,15.194,1.817,'hallbrass')
            for i in range(3):
                x=-14.09+2.17*i
                box(x,-48.91,9.08,2.11,.104,8.67,'oxglass')
                box(x+.96,-49.11,9.08,.078,.102,8.67,'steel')
                for zz in (6.19,7.74,9.29,10.84,12.39):box(x,-49.1,zz,2.157,.11,.076,'steel')
                if i!=1:beam((x,-49.63,6.22),(x,-49.01,7.7),1.31,.107,'haze')
        box(0,0,20.4,43,40,3.13,'concrete')
        for x in [-15,0,15]: hatch(x,11,21.96)
def build():
    rng.seed(184)
    for m,col,t in [('campusbrick','9c665a','brick'),('clay','b47a65','brick'),('roofmem','999891','concrete'),('sand','d4b695','stone'),('mint','7ba59e','fabric'),('apricot','d68048','fabric'),('velvet','734b80','fabric')]:mat(m,col,texture=t)
    mat('shadowpane','23303a',.22,.45,texture='glass')
    mat('haze','809397',.21,.34,.056,'glass')
    mat('oxglass','577580',.11,.43,.03,'glass')
    mat('curtain','81988b',.68,.04,.025,'fabric')
    mat('gardenrose','b74039',.76)
    mat('gardenamber','f7a242',.64)
    mat('bushleaf','566d32',.75,texture='grass')
    mat('hallbrass','ecb557',.258,.47,.40,'steel')
    import academic, verified_wings, residences
    academic.build()
    verified_wings.build()
    residences.build()
    academic.brick_shader('宿舍红砖')
    # Phase II is built in the industrial site module.

