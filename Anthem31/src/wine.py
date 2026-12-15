"""酒谷湖校区。基于学校官网五组实拍、实景航拍与物业面积表校正。详见 review/wine.md。
The raised teaching terrace is independent from the lower track. No Huguo assets are linked.
"""
from kit import *
from siteplan import circle,disk,strip
import random as _rng
r=_rng.Random(423)
trees=[]
BASE=6.
def height(x,y):
    if x < -60 or y>144 or y<-207 or x>233:return 0.
    return BASE

def materials():
    for name,c,t in [
        ('白砂岩','e5e1db','stone'),('红砂岩','ae5345','stone'),('酒红','9b4239','stone'),('金橙','da803d','steel'),
        ('暖铝','df9151','steel'),('香槟','ad7338','steel'),('檐下','cbc5b8','concrete'),('亚光灰','969698','stone'),
        ('校名石','e2d5c6','stone'),('深灰砖','5a5b63','stone'),('广场砖','b7b4ac','stone'),('花岗石','cfcbc3','stone'),
        ('百叶灰','b2aca7','steel'),('青灰','4e5558','steel'),('温酒器','797466','stone'),('窗蓝','416377','glass'),
        ('青玻','5c8398','glass'),('窗暗','293f4d','glass'),('栏杆','4a4542','steel'),('顶绿','647045','grass'),
        ('树池','4f672c','grass'),('跑道红','ba493a','concrete'),('草带','2c7529','plain'),('草带浅','6ca23b','plain'),
        ('绿座','1c7657','plain'),('公寓柱','a6a39d','stone'),('球绿','248366','plain'),('校旗','c6231b','fabric'),
        ('座椅','52b9de','plain'),('浅木','dcc490','wood')]:
        mat(name,c,.13 if t=='glass' else .49 if t=='steel' else .77,.61 if t=='glass' else .3 if t=='steel' else 0,texture=t)

def zbar(x,y,z,h,R,m,n=12):rod((x,y,z),(x,y,z+h),R,m,n)
def flatroof(x,y,z,w,d):
    box(x,y,z,w+.56,d+.56,.36,'白砂岩')
    box(x,y,z+.25,w-.51,d-.51,.19,'亚光灰')
    if min(w,d)>3:box(x,y,z+.36,w-2.8,d-2.8,.09,'顶绿')
    for s in (-1,1):
        box(x+s*w*.5,y,z+.45,.23,d,.77,'白砂岩')
        box(x,y+s*d*.5,z+.45,w,.23,.77,'白砂岩')
def plant(x,y,d=1.4,h=1.2):
    box(x,y,.18,d,d,.35,'花岗石')
    box(x,y,.4,d-.17,d-.17,.22,'树池')
    trees.append((x,y,h))
def blade(x,y):
    box(x,y,2.46,.28,.28,4.9,'青灰')
    box(x,y,5.24,.26,.26,1.12,'light')
    box(x,y,5.91,.32,.32,.15,'青灰')
def panel(x,y,z,w,h,c):
    box(x,y,z,w,.1,h,c)
    for s in (-1,1):
        box(x+s*(w/2-.046),y-.08,z,.075,.082,h,'青灰')
    box(x,y-.08,z+h*.21,w,.083,.075,'青灰')
def glazing(L,Z,H,n,c='窗蓝'):
    box(0,0,Z+H/2,L,.15,H,c)
    for j in range(n+1):box(L*(j/n-.5),-.096,Z+H/2,.071,.112,H,'青灰')
    for z in (Z,Z+H*.63,Z+H):box(0,-.104,z,L,.09,.073,'青灰')

def front():
    group('01 · 南门 • 白色斜切门房、校名石、折叠门')
    with local(45,-141,BASE):
        for s in (-1,1):
            x=20*s
            box(x,0,1.96,8.4,5,3.92,'窗暗')
            for j in range(7):box(x-4+j*1.34,-2.53,1.98,.07,.12,3.97,'青灰')
            box(x-s*1.6,0,3.79,12,6.4,.42,'白砂岩')
            box(x,0,4.44,9.5,6.64,1.06,'白砂岩')
            # Slanted solid pilaster at each outer corner
            v=[(s*u,y,z) for y in (-3.28,3.2) for u,z in ((21,0),(25,0),(23.37,4),(19.37,4))]
            f=[(0,1,2,3),(4,7,6,5),(0,4,5,1),(3,2,6,7),(1,5,6,2),(0,3,7,4)]
            mesh(v,f if s>0 else [p[::-1] for p in f],'白砂岩')
            for j in range(4):box(x-3+j*2,-3.336,4.44,.02,.015,1,'亚光灰')
            for j in range(4):
                X=(12.6+j*.94)*s
                box(X,0,.7,.23,1.48,1.15,'aluminium')
                box(X,0,1.41,.19,.24,.43,'dark')
            for j in range(21):
                X=(4+j*.376)*s
                box(X,-1,.87,.082,.194,1.64,'青灰')
                box(X,-1,1.72,.11,.21,.115,'红砂岩')
                if j<20:
                    for q in (-1,1):beam((X,-1,.83+q*.58),(X+.376*s,-1,.83-q*.58),.057,.064,'栏杆')
        sign('酒 谷 湖 校 区',20,-3.364,4.45,.87,'gold')
        box(0,-1.52,.93,9.61,1.22,1.78,'校名石')
        box(0,-1.52,.115,9.86,1.44,.16,'亚光灰')
        sign('四 川 化 工 职 业 技 术 学 院',0,-2.157,1.03,.69,'red')
    group('01 · 南门外广场 • 麒麟温酒器')
    with local(45,-158,BASE):
        for s in (-1,1):
            for i in range(4):plant(19*s,-12+i*7,2.3,.88)
            for j in range(6):ball(23*s,-15+j*6,.37,.34,.34,.34,'亚光灰')
        # Official photo 88781. Low reflecting pool and a square plinth.
        box(0,0,.16,10.5,13,.28,'深灰砖')
        box(0,0,.316,10.04,12.56,.047,'water')
        box(0,0,.52,3.4,3.42,.36,'花岗石')
        box(0,0,2.06,2.8,2.83,2.82,'亚光灰')
        box(0,0,3.55,2.87,2.93,.18,'花岗石')
        for j in range(3):box(0,-1.42,1.26+j*.84,2.8,.02,.014,'深灰砖')
        for s in (-1,1):
            for t in (-1,1):
                zbar(s*.34,t*.56,3.65,.76,.121,'温酒器',12)
                ball(.34*s,.56*t-.06,3.69,.18,.2,.1,'温酒器')
                ball(.34*s,.56*t,4.24,.225,.27,.33,'温酒器')
            ball(.51*s,.12,4.65,.42,.42,.47,'温酒器',18)
            zbar(.51*s,.12,4.6,.48,.399,'温酒器',24)
            zbar(.51*s,.12,5.01,.09,.427,'温酒器',24)
            zbar(.51*s,.12,5.09,.015,.355,'深灰砖',24)
        ball(0,.05,4.43,.54,.95,.48,'温酒器',20)
        ball(0,-.7,4.76,.43,.48,.48,'温酒器',18)
        ball(0,-.97,5.15,.41,.41,.41,'温酒器',18)
        ball(0,-1.27,5.1,.32,.32,.17,'温酒器')
        ball(0,-1.26,4.88,.28,.28,.088,'温酒器')
        for s in (-1,1):
            ball(.17*s,-1.32,5.24,.089,.085,.084,'深灰砖')
            ball(.13*s,-1.47,5.14,.06,.056,.046,'深灰砖')
            rod((.21*s,-.92,5.39),(.38*s,-.59,5.62),.074,'温酒器')
            for j in range(4):ball(.351*s,-.87+j*.12,5.23-j*.11,.13,.14,.17,'温酒器')
        rod((0,.72,4.39),(0,1.11,4.92),.11,'温酒器')
        ball(0,1.07,4.94,.16,.18,.21,'温酒器')
def center():
    group('05 · 醇和楼 • 五层回廊与图书馆')
    with local(45,28,BASE):
        for j,z in enumerate((.24,5.4,10.2,14.4,18.6)):
            for s in (-1,1):
                box(0,s*17.5,z,56,15,.33,'花岗石')
                if j==3 and s<0:
                    box(s*21.48,-4.99,z,13,10.02,.33,'花岗石')
                else:box(s*21.48,0,z,13,20,.33,'花岗石')
                box(0,s*10,z+2.18,30,.17,4.1,'窗蓝')
                box(s*15,0,z+2.18,.18,20,4.1,'窗暗')
            title=('学生事务大厅   报告厅','心理咨询室   广播站','图书馆   阅览区','图书馆   藏书区','行政办公区')[j]
            sign(title,0,-11.42,z+2.8,.56,'gold')
            box(0,-11.3,z+2.52,13,.18,3.77,'wood')
            if j==3:
                for x in range(-26,27,3):
                    for y in (-16,17):
                        box(x,y,z+1.6,.85,7,2.66,'wood')
                        for k in range(6):box(x,y,z+.45+k*.44,.9,7,.069,'ivory')
            if j==0:
                for i in range(8):
                    box(19,21-i*1.3,z+.9-i*.105,16,1.3,1.65-i*.21,'wood')
                    for k in range(12):box(12+k*1.22,21-i*1.3,z+2.12-i*.21,.99,.79,.86,'校旗')
            if j in (1,4):
                for x in range(-26,27,8):
                    box(x,17,z+2.22,.16,13,4,'ivory')
                    box(x+2.64,16,z+.92,2.47,1.44,.15,'wood')
        for s in (-1,1):
            flatroof(0,s*17.5,22.8,56,15)
            flatroof(s*21.5,0,22.8,13,20)
        for a,L,D in ((pi,56,50),(pi/2,50,56),(-pi/2,50,56)):
            with local(0,0,0,a):
                with local(0,-D/2):
                    if a==pi:
                        glazing(L,0,10.3,round(L/1.6))
                        glazing(L,14.3,8.5,round(L/1.6))
                    else:glazing(L,0,22.8,round(L/1.6))
                    for x in range(-int(L/2),int(L/2)+1,3):box(x,-.28,11.3,.55,.8,22.6,'白砂岩')
                    for z in (5.4,10.2,14.4,18.6):box(0,-.28,z,L,.8,.6,'白砂岩')
        with local(0,-25):
            with local(0,2.6):glazing(55.7,.3,8.34,42,'窗暗')
            for i in range(-20,21):
                if abs(i)>4:
                    box(i*1.32,1.68,2.75,.68,.76,5.2,'亚光灰')
                    box(i*1.32,1.2,5.49,1.32,.8,.36,'白砂岩')
            for x in (-27,-19,-11,11,19,27):zbar(x,.34,.19,8.64,.49,'白砂岩',24)
            box(0,1.5,8.85,58,4,.33,'白砂岩')
            box(0,1.55,3.9,13.2,2.8,.32,'白砂岩')
            for x in (-6.38,6.38):box(x,.38,2,.39,.4,4,'白砂岩')
            for x in range(-5,6):box(x,2.36,2,.91,.11,3.3,'glass')
            for i in range(4):box(0,-i*.56,.45-.085*i,38,1.5,.23,'花岗石')
            for z,h in ((9.04,3.28),(12.32,8.68),(21,1.76)):glazing(56,z,h,46,'青玻')
            for i in (-20,-17,-5,4,7,18,21):
                box(i*1.216,-.173,11.63,1.08,.077,1.11,'窗暗',.14)
            for i in range(-22,23):
                x=i*1.23; low=12.2+1.52*min(1,max(0,(11-abs(i))/6)); h=21.11-low
                box(x,-.51,(low+21.11)*.5,.096,.59,h,'金橙')
                for k in range(8):box(x+(k-3.5)*.139,-.48,low+.5*h,.104,.16,h,'暖铝')
                for k in range(1,int(h/.35)):box(x,-.58,low+k*.35,1.18,.07,.049,'金橙')
            for x in range(-27,28,3):box(x,-.12,21.84,.17,.31,1.9,'青灰')
            for j in range(-16,17):
                x=j*1.8
                box(x,0,23.04+(x/29)**2*.69,1.82,6,.54,'白砂岩')
            for i in range(-13,14):box(i,1.35,26.64,.028,.031,6.42,'aluminium')
            for i in range(18):box(0,1.35,24.13+i*.31,26,.035,.024,'steel')
            for x in (-12,-6,0,6,12):beam((x,1.35,29),(x,4.6,23.18),.055,.083,'steel')
            for i,c in enumerate('川酒学院'):sign(c,(i-1.5)*6.22,1.24,27.22,5.87,'red')
    group('南门广场 • 升旗台与列灯')
    with local(45,-6,BASE):
        for i in range(3):box(0,0,.19+i*.13,8-i*.8,3.7-i*.6,.17,'深灰砖')
        zbar(0,0,.6,11.5,.075,'steel',18)
        with motion('升旗台 · 红旗','cloth'):
            mesh([(i*.29,.185*sin(i*.9),12.-j*1.89-i*.046+.087*sin(i)) for j in range(2) for i in range(11)],
                [(i,i+11,i+12,i+1) for i in range(10)],'校旗')
def room():
    with local(0,0,.35):
        for s in (-1,1):
            for j in (-1,1):
                x=s*1.36;y=j*1.35
                for a in (-.5,.5):
                    for b in (-1,1):box(x+a,y+b,1.11,.055,.055,2.22,'steel')
                box(x,y,1.85,1.1,2.12,.11,'wood')
                box(x,y,2,1.08,2.08,.16,'ivory')
                box(x,y+.79,2.13,.78,.44,.11,'white')
                box(x,y-.43,2.16,1.04,1.12,.17,'blue')
                box(x,y,.76,.91,1.46,.08,'wood')
                box(x,y+.83,.83,.9,.54,1.66,'ivory')
                box(x-.67*s,y,.49,.48,.46,.11,'steel')
                for z in (.4,.78,1.16,1.54):box(x-.54*s,y+.84,z,.08,.52,.053,'steel')


def schoolface(L,side=False,plaza_south=0):
    # Upper floors recessed behind the outer 3-storey grid. Red middle and pale ends.
    n=max(6,round(L/2.85));w=L/n
    with local(0,1.08):
        glazing(L,.16,4.86,n,'窗暗')
        glazing(L,5.08,4.02,n,'窗蓝')
        glazing(L,9.21,12.58,n,'窗暗')
    for i in range(n):
        x=(i-(n-1)*.5)*w
        m='红砂岩' if side and abs(x)<L*.197 else '白砂岩'
        if i%2==0:box(x-w/2,.73,2.62,.74,1.03,5.04,'白砂岩')
        else:box(x-w/2,.94,2.62,.12,.27,4.93,'青灰')
        box(x,.52,.54,w,1.11,.93,'白砂岩')
        box(x,.52,4.81,w,1.09,.89,'白砂岩')
        # 南校门 88771、南门广场 88791。橙框在近校门一端，靠醇和楼是玻璃竖缝。
        if plaza_south and i==n//2-plaza_south*round(.197*n):
            with local(x,.28):glazing(w,9.18,12.52,2,'窗蓝')
            for j in range(3):
                # Keep the deterministic scatter sequence for all following buildings.
                r.random()
                box(x,.117,9.32+4.2*j,w,.12,.149,'青灰')
            box(x-w/2,.37,15.53,.29,1.4,12.83,'白砂岩')
            box(x,.34,21.91,w,.95,.31,'白砂岩')
            continue
        box(x,.32,9.21,w,.94,.58,m)
        for j in range(3):
            z=9.3+4.2*j
            box(x,.44,z+.39,w,1.08,.9,m)
            box(x,.28,z+1.2,w,.14,.88,'百叶灰' if m=='白砂岩' else '酒红')
            for k in range(3):box(x,.189,z+.92+k*.26,w,.06,.045,m)
            box(x,.94,z+2.51,.074,.12,3.04,'青灰')
            box(x,.94,z+3.34,w,.15,.062,'青灰')
            if r.random()<.17:box(x+.54,.762,z+2.95,1.01,.085,.87,'窗蓝',.32)
        box(x-w/2,.37,15.53,.39,1.4,12.83,m)
        box(x,.41,21.59,w,1.3,1.36,m)
    if side:
        for s in ((plaza_south,) if plaza_south else (-1,1)):
            with local(s*L*.245,-.49):
                for j in range(3):
                    z=9.66+4.17*j
                    box(0,0,z+1.98,10.1,.57,4.17,'金橙')
                    with local(0,-.37):glazing(8.3,z+.88,2.43,5,'窗暗')
    else:
        with local(0,-.56):
            box(0,0,15.69,L*.69,.77,13.07,'白砂岩')
            with local(0,-.49):glazing(L*.59,9.68,10.71,20,'窗蓝')
            for i in range(16):
                x=(i-7.5)*L*.036
                box(x,-.82,17.41,.42,.78,5.88,'暖铝')
                if i%4==1:box(x,-.75,13.67,1.45,.19,1.24,'青玻',-.18)
            box(0,-.42,20.71,L*.61,.65,.54,'白砂岩')
def classroom():
    # Furniture and lighting arrangement from 88801. Interior inset, not projected imagery.
    box(0,6.46,2.24,8.8,.23,4.44,'white')
    box(4.33,0,2.24,.23,13,4.44,'white')
    box(0,-6.39,2.24,8.8,.23,4.44,'white')
    box(0,0,4.59,9,13.1,.24,'white')
    for j in range(5):
        y=(j-2)*2.56
        box(-4.4,y,2.11,.1,.46,4.4,'white')
        box(-4.36,y,4.12,.16,2.57,.84,'white')
        box(-4.36,y,.76,.16,2.57,.89,'white')
        box(-4.27,y,3.12,.08,2.58,.054,'aluminium')
        box(-4.27,y,2.23,.08,.059,2.92,'aluminium')
        box(4.19,y,3.21,.12,2.11,.76,'窗暗')
        box(0,y,4.34,8.86,.28,.33,'white')
    box(4.11,5.11,1.54,.15,1.38,2.53,'亚光灰')
    rod((.0,6.1,3.79),(.095,6.1,3.88),.01,'dark',6)
    rod((.0,6.1,3.79),(-.084,6.1,3.85),.012,'dark',6)
    box(0,6.26,2.69,5.41,.11,1.36,'black')
    box(0,6.12,2.66,2.51,.13,1.32,'窗暗')
    rod((0,6.28,3.79),(0,6.16,3.79),.2,'dark',24)
    rod((0,6.16,3.79),(0,6.13,3.79),.172,'white',24)
    for x in (-3,3):box(x,6.24,3.56,.32,.27,.44,'dark')
    box(0,5.28,.72,1.57,.75,.95,'白砂岩')
    box(0,4.89,.82,.62,.055,.56,'浅木')
    for i in range(7):
        y=3.55-i*1.29
        for x in (-2.94,-1.16,1.16,2.94):
            box(x,y,1.03,1.36,.58,.07,'浅木')
            box(x,y+.22,.75,1.35,.047,.51,'white')
            for s in (-1,1):
                X=x+.34*s
                box(x+s*.58,y,.65,.051,.43,.69,'aluminium')
                box(X,y-.48,.71,.46,.48,.08,'座椅')
                box(X,y-.71,.94,.46,.052,.52,'座椅')
                ball(X,y-.743,1.104,.069,.012,.029,'亚光灰',10)
                for t in (-1,1):box(X+t*.19,y-.49,.52,.034,.39,.42,'aluminium')
    for x in (-2.97,0,2.97):
        for y in (-5,-2.1,.8,3.7):
            box(x,y,4,1.62,.17,.066,'light')
            zbar(x,y,4.01,.87,.012,'steel')
    for x in (-1.3,1.3):
        zbar(x,.12,3.6,1.49,.034,'white')
        for j in range(3):
            with local(x,.12,0,j*2*pi/3):box(.36,0,3.65,.77,.11,.036,'white')
def ring(name,x,y,W,D,area):
    group(name)
    # Two courtyards and crosshall for longer wings; calibrated to scheduled gross area.
    c=3 if D>100 else 2
    B=2*D+c*W
    t=(B-sqrt(max(0,B**2-8*c*area/5)))/(4*c)
    with local(x,y,BASE):
        for z in (.14,5.1,9.3,13.5,17.7,21.9):
            for s in (-1,1):
                box(s*(W-t)/2,0,z,t,D,.29,'白砂岩')
            for k in range(c):
                Y=(k/(c-1)-.5)*(D-t)
                box(0,Y,z,W-2*t,t,.29,'白砂岩')
        for s in (-1,1):
            flatroof(s*(W-t)/2,0,21.94,t,D)
            for i in range(c-1):
                Y=(i+.5)*(D-t)/(c-1)-(D-t)/2
                d=(D-t)/(c-1)-t
                with local(s*(W/2-t),Y,0,-s*pi/2):
                    glazing(d,.1,21.74,round(d/2.3))
                    for j in range(round(d/4)):box(j*4-d/2,0,10.91,.51,.62,21.84,'白砂岩')
                with local(0,Y+s*d/2,0,0 if s>0 else pi):
                    glazing(W-2*t,.1,21.73,round((W-2*t)/2))
                if s==1:
                    box(0,Y,.145,W-2*t-3,d-3,.26,'树池')
                    for p in (-1,1):plant(0,Y+p*d/4,2.44,1.44)
        for k in range(c):flatroof(0,(k/(c-1)-.5)*(D-t),21.94,W-2*t,t)
        for a,L,D1 in ((0,W,D),(pi,W,D),(pi/2,D,W),(-pi/2,D,W)):
            with local(0,0,0,a):
                with local(0,-D1/2):
                    inward = -1 if '醇学楼' in name and a==pi/2 else (
                               1 if '醇酿楼' in name and a==-pi/2 else 0)
                    schoolface(L,abs(a)==pi/2,inward)
                    if a==0:
                        box(0,-.64,4.47,12,4.42,.44,'白砂岩')
                        for s in (-1,1):box(s*5.23,-1.58,2.2,.32,.32,4.44,'白砂岩')
                        box(0,-2.81,4.38,10.2,.23,.75,'白砂岩')
                        sign(name.split(' •')[0],0,-2.953,4.39,.67,'深灰砖')
        if '醇学楼' in name:
            with local(-W/2+5.77,-D/2+19,0):classroom()
        if '醇酿楼' in name:
            for j in range(11):
                x=(j-5)*4.43
                zbar(x,-D/2+5,.29,3.33,1.26,'aluminium',24)
                ball(x,-D/2+5,3.63,1.26,1.26,.61,'steel',16)
                zbar(x,-D/2+5,4.2,.37,.22,'steel')
            for i in range(14):
                for j in range(3):
                    x=i*3.15-20;y=D/2-4-j*2.94
                    ball(x,y,1.35,.87,.87,1.13,'暖铝',14)
                    zbar(x,y,2.26,.33,.48,'校旗')
def residence(num,name,x,y,W):
    group(name+' • 二排相向楼翼')
    with local(x,y,BASE):
        for j,s in enumerate((-1,1)):
            with local(0,s*19,0,0 if s==-1 else pi):
                D=17.6
                for k in range(6):
                    z=k*3.6
                    box(0,0,z+.18,W,D,.29,'white')
                    for t in (-1,1):
                        box(0,t*1.56,z+1.81,W,.136,3.46,'ivory')
                        for h in range(1,round(W/4.1)):
                            xx=W*(h/round(W/4.1)-.5)
                            box(xx,t*5.12,z+1.88,.14,7.41,3.34,'ivory')
                    if num in (2,3):
                        with local(0 if round(W/4.1)%2 else W/round(W/4.1)/2,-5.14,z):room()
                for a,L,T in ((0,W,D),(pi,W,D),(pi/2,D,W),(-pi/2,D,W)):
                    with local(0,0,0,a):
                        with local(0,-T/2):
                            n=round(L/4.1);w=L/n
                            for i in range(n):
                                xx=(i+.5)*w-L/2
                                box(xx-w*.5,.07,10.95,.42,.63,21.87,'白砂岩')
                                for k in range(6):
                                    z=k*3.6
                                    box(xx,0,z+1.9,w,.2,3.55,'窗暗' if r.random()>.08 else '窗蓝')
                                    box(xx,-.13,z+.53,w,.29,.85,'公寓柱')
                                    box(xx,-.13,z+2.85,w,.125,.063,'steel')
                                    box(xx,-.18,z+1.96,.087,.13,2.3,'steel')
                                    if a in (0,pi):
                                        box(xx-w*.3,-.38,z+1.13,1.1,.55,.69,'百叶灰')
                                        box(xx-w*.3,-.68,z+1.19,.92,.044,.45,'亚光灰')
                                        box(xx+w*.19,-.54,z+1.35,w*.54,.09,.76,'百叶灰')
                                        if r.random()<.22:
                                            box(xx+.56,-.54,z+2.09,1.04,.055,1.2,r.choice(('blue','white','校旗','wood')),.09)
                            for k in range(7):box(0,-.154,k*3.6+.06,L,.52,.31,'白砂岩')
                            if L>30:
                                for xx in (-L*.38,L*.38):
                                    box(xx,-.36,10.82,2.12,.86,21.88,'白砂岩')
                                box(0,-.38,17.28,8.15,1.31,8.12,'金橙')
                                with local(0,-1.09):glazing(6.45,14.44,6.35,4,'窗暗')
                                box(0,-1.41,17.51,6.51,1.42,.32,'金橙')
                                label=str(num)+('A' if j==0 else 'B') if num else ''
                                if label:
                                    for k,ch in enumerate(label):sign(ch,-L*.38,-.84,19.68-k*2.08,1.84,'red')
                                box(0,-1.22,3.42,8,3.47,.33,'白砂岩')
                flatroof(0,0,21.62,W,D)
                box(-W/2+7,0,22.99,7,6,2.43,'白砂岩')
                box(-W/2+7,0,24.32,7.6,6.6,.36,'亚光灰')
                with local(-W/2+6.85,13.78):
                    box(0,0,10.88,13.7,9.96,21.57,'白砂岩')
                    for a in (0,pi/2,pi,-pi/2):
                        with local(0,0,0,a):
                            with local(0,-(5.07 if a==0 or a==pi else 6.91)):
                                for j1 in range(6):glazing(8,.61+j1*3.6,2.34,4)
                    flatroof(0,0,21.69,13.7,10)
        box(0,0,.07,W,20,.11,'广场砖')
        for s in (-1,1):
            box(s*9,0,.17,12,12,.2,'树池')
            for t in (-1,1):plant(s*9,t*3,1.76,1.2)
def sport():
    group('西侧田径场 • 红色跑道 纵向草带')
    with local(-123,-3):
        # Use annuli, never overlapping coplanar discs, so the distant lanes remain readable.
        for outer,inner,c in ((50.1,47.4,'球绿'),(47.4,36.5,'跑道红')):
            a=circle(outer,42.195);b=circle(inner,42.195);n=len(a)
            mesh([(*v,.056) for v in a+b],[(j,j+1,n+j+1,n+j) for j in range(n-1)],c)
        disk(circle(36.5,42.195),.047,'草带')
        for i in range(9):strip(circle(36.5+i*1.22,42.195),.095,.114,'white')
        for i in range(14):box(-34+(i+.5)*68/14,0,.086,68/14,105,.012,'草带' if i%2 else '草带浅')
        for s in (-1,1):
            box(s*34,0,.125,.14,105,.01,'white')
            box(0,s*52.5,.125,68,.14,.01,'white')
            for w,d in ((40.32,16.5),(18.32,5.5)):
                box(0,s*(52.5-d),.125,w,.14,.01,'white')
                for p in (-1,1):box(p*w/2,s*(52.5-d/2),.125,.14,d,.01,'white')
            for p in (-1,1):
                box(p*3.66,s*52.5,1.31,.1,.1,2.44,'white')
                box(p*3.66,s*54,1.01,.066,.067,1.89,'white')
                beam((p*3.66,s*52.5,2.53),(p*3.66,s*54,1.94),.061,.063,'white')
            box(0,s*52.5,2.53,7.43,.1,.1,'white')
            for i in range(-18,19):rod((i*.2,s*54,.12),(i*.2,s*52.5,2.53),.012,'white',4)
            for i in range(9):box(s*41.44,36-i*1.24,.125,9.76,.087,.015,'white')
        box(0,0,.125,68,.14,.01,'white')
        strip(circle(9.15),.14,.129,'white')
        for x in (-48,48):
            for y in range(-40,41,20):
                if x==48 and y==0:continue
                zbar(x,y,0,9,.07,'white')
                for s in (-1,1):
                    beam((x,y,8.94),(x,y+s*.81,9.55),.077,.083,'steel')
                    box(x,y+s*.81,9.55,.55,.43,.11,'dark')
    group('东侧阶梯看台 • 绿色台阶与白色张弦雨棚')
    with local(-73,-3):
        for j in range(13):
            h=(j+1)*.39
            for i in range(-3,3):
                y=12.9*(2*i+1)
                box(j*.88+.55,y,h/2,.88,25.8,h,'concrete')
                box(j*.88+.48,y,h-.12,.84,23,.42,'绿座')
                if abs(y)<40:
                    for k in (-1,1):box(j*.88+.47,y+k*6,h+.06,.73,2.57,.05,'红砂岩')
                box(j*.88+.28,y+12.25,h-.07,.47,1.31,.14,'花岗石')
        box(6,0,2.77,12.6,26,5.5,'白砂岩')
        for j in range(-4,5):box(-.36,j*2.62,2.43,.19,1.94,1.55,'窗暗')
        box(5,0,5.62,13.9,26.5,.26,'花岗石')
        for j in range(-3,4):
            y=j*4.24
            for x in (2.6,10.8):
                zbar(x,y,5.5,4.5,.095,'white')
                beam((x,y,7.44),(x-2.84,y,10.77),.1,.1,'white')
            for i in range(14):
                def crest(k):return 9.9+1.46*sin(pi*k/14)
                rod((i-2,y,crest(i)),(i-1,y,crest(i+1)),.064,'white',7)
                if j<3:
                    beam((i-2,y+2.12,crest(i)),(i-1,y+2.12,crest(i+1)),4.24,.058,'ivory')
                    beam((i-2,y,crest(i)-.6),(i-1,y,crest(i+1)),.046,.046,'white')
        for j in range(-5,6):box(-1.92,j*2.4,6.26,.08,.08,1.18,'white')
        for j in range(3):box(-1.92,0,6.26+j*.31,.07,24,.064,'white')
    group('西南篮球场 • 乒乓球区')
    with local(-174,-118):
        box(0,0,.069,52,47,.115,'跑道红')
        for i in (-1,0,1):
            with local(i*16.8,-5):
                box(0,0,.131,15,28,.016,'球绿')
                box(0,0,.148,15,.094,.01,'white')
                strip(circle(1.8),.074,.155,'white')
                for s in (-1,1):
                    box(7.5*s,0,.148,.088,28,.01,'white')
                    box(0,s*14,.148,15,.088,.01,'white')
                    box(0,s*11,.148,4.9,5.8,.01,'跑道红')
                    box(0,s*15,1.6,.15,.15,3.2,'white')
                    box(0,s*13.75,3.15,.15,2.5,.15,'white')
                    box(0,s*12.9,3.69,1.89,.1,1.1,'white')
                    with local(0,s*12.47):strip(circle(.24),.046,3.05,'red')
        for i in range(10):
            x=(i-4.5)*4.7
            box(x,16,.88,1.53,2.75,.083,'blue')
            box(x,16,.47,.75,1.6,.79,'steel')
            box(x,16,1.01,1.61,.044,.15,'white')
def canteen():
    group('醇味苑 • 西北食堂')
    # 88761 运动场，长立面东端以退入的玻璃带隔出白色短翼，短翼见三竖窗。
    # Westward shift keeps the end fins and apron clear of the road centred on x=-66.
    with local(-105,110):
        box(0,0,.08,69.6,39,.14,'广场砖')
        for h in (.16,4.9,10.7):box(0,0,h,64,34,.35,'白砂岩')
        for a,L,D in ((pi,64,34),(pi/2,34,64),(-pi/2,34,64)):
            with local(0,0,0,a):
                with local(0,-D/2):
                    glazing(L,.2,4.77,round(L/2),'窗暗')
                    glazing(L,5,5.68,round(L/2.23),'窗蓝')
                    n=round(L/2.39)
                    for i in range(n+1):
                        x=L*(i/n-.5)
                        box(x,-.59,7.71,1.16,1.7,5.63,'白砂岩',-.14)
                        if i%5==0:box(x,-.18,2.49,1.05,.88,5.01,'白砂岩')
                    box(0,-.68,10.87,L+2,2.32,1.98,'白砂岩')
                    box(0,-.45,4.95,L+2,2.71,.49,'白砂岩')
        with local(0,-17):
            with local(-4.75,.39):
                glazing(54.5,.24,4.59,28,'窗暗')
                glazing(54.5,5,5.7,23,'窗蓝')
            for j in range(6):
                box(-31.64+10.75*j,-.27,2.48,.96,1.43,4.86,'白砂岩')
            for j in range(24):
                box(-31.83+54.14*j/23,-.55,7.72,1.134,2.05,5.7,'白砂岩',-.096)
            box(-4.75,-.65,10.995,55.84,2.49,1.75,'白砂岩')
            box(-4.75,-.43,4.978,55.84,2.76,.5,'白砂岩')
            # Recessed entrance in the middle bay, including double doors and handles.
            for j in range(5):
                box(-4.75+(j-2)*1.3,.075,1.695,.062,.13,2.86,'青灰')
            box(-4.75,.076,3.14,5.27,.13,.075,'青灰')
            for j in (-1,1):
                zbar(-4.75+j*.145,-.055,1.25,.8,.029,'aluminium')
            with local(23.32,1.04):glazing(1.98,.23,10.39,2,'窗暗')
            for x in (22.55,24.19):
                box(x,.45,5.43,.125,1.46,10.61,'青灰')
            with local(28.12,.16):glazing(7.89,.24,10.48,6,'窗蓝')
            for j in range(4):
                box(24.49+j*2.42,-.77,7.6,1.26,1.97,5.4,'白砂岩')
                box(24.49+j*2.42,-.15,2.54,.24,.74,4.79,'白砂岩')
            box(28.12,-.86,10.87,8.51,2.39,1.99,'白砂岩')
            box(28.12,-.69,4.95,8.51,2.43,.54,'白砂岩')
            sign('醇 味 苑',28.12,-2.074,10.85,.86,'深灰砖')
        flatroof(0,0,10.98,64,34)
        for z in (.16,4.92):
            for i in range(14):
                for j in range(6):
                    x=(i-6.5)*4.11;y=(j-3.2)*3.88
                    box(x,y,z+.88,2.42,1.06,.09,'浅木')
                    for t in (-1,1):
                        box(x,y+t,z+.53,2.38,.47,.11,'白砂岩')
                        box(x+t*.8,y,z+.35,.127,2.19,.52,'steel')
            for x in range(-25,26,5):
                box(x,12,z+.85,4.6,2,1.33,'aluminium')
                box(x,12,z+3,4.67,1,.93,'amber')
def creative():
    group('醇创园 • 1F室内体育馆 2–4F社团活动室与创业工作室')
    with local(-111,-118):
        W=51;D=5948/4/W
        for z in (.16,7.2,11.4,15.6,19.8):box(0,0,z,W,D,.28,'白砂岩')
        for a,L,T in ((0,W,D),(pi,W,D),(pi/2,D,W),(-pi/2,D,W)):
            with local(0,0,0,a):
                with local(0,-T*.5):
                    glazing(L,.21,19.61,round(L/2.1),'窗蓝')
                    for z in (1,7.2,11.4,15.6,19.8):
                        box(0,-.19,z,L,.76,1.36,'白砂岩')
                    n=round(L/2.36)
                    for j in range(n+1):box((j/n-.5)*L,-.38,10,.64,1.15,19.99,'白砂岩')
        flatroof(0,0,19.91,W,D)
        box(0,-D/2-.78,5.09,12,3,.48,'白砂岩')
        sign('醇 创 园',0,-D/2-1.12,7.14,1.13,'深灰砖')
        box(0,0,.35,31,18,.1,'浅木')
        for s in (-1,1):
            box(14*s,0,.411,.13,15,.014,'white')
            box(0,s*7.5,.411,28,.13,.014,'white')
            box(13*s,0,3.83,.09,1.83,1.11,'white')
            box(15*s,0,2.1,.18,.18,3.88,'steel')
            box(14*s,0,3.76,2.13,.14,.12,'steel')
        for z in (7.2,11.4,15.6):
            for x in range(-20,21,8):
                box(x,0,z+2.1,.15,27,4.16,'白砂岩')
                for y in (-7,7):box(x+3,y,z+.89,2.5,1.7,.15,'wood')
def _north_entry():
    """4 号门。车道进入上层台地的下方，止于横向车道。标高与构造均为推定。"""
    # Local y=-12 meets the exterior road at global y=162. The campus slab
    # has a matching recess at y=122..144. The adjoining road is on its roof.
    profile=[(-12,.89),(-10.5,.87),(-7,.715),(.5,.265),(3.5,.17),(6,.16)]
    for (a,h),(b,k) in zip(profile,profile[1:]):
        beam((0,a,h-.054),(0,b,k-.054),14.22,.108,'asphalt')
        for s in (-1,1):
            beam((6.43*s,a,h+.012),(6.43*s,b,k+.012),.105,.012,'white')
            beam((.105*s,a,h+.012),(.105*s,b,k+.012),.072,.012,'yellow')
            beam((6.86*s,a,h+.097),(6.86*s,b,k+.097),.23,.198,'花岗石')
        # Shallow transverse grooves on the exposed slope only.
        if a<0:
            for j in range(max(1,int((b-a)/.37))):
                t=(j+.5)/max(1,int((b-a)/.37))
                for s in (-1,1):
                    box(3.328*s,a+(b-a)*t,h+(k-h)*t+.006,5.98,.044,.009,'深灰砖')
    box(0,0,5.54,18,12,.67,'白砂岩')
    for s in (-1,1):
        box(s*7.92,0,2.63,1.91,11.96,5.28,'亚光灰')
        box(s*7.62,-9,.532,1.24,6,1.064,'亚光灰')
        box(s*7.62,-9,1.107,1.38,6,.108,'白砂岩')
        box(s*6.934,7,1.016,.12,18,.224,'暖铝')
        for j in range(5):
            box(3.39*s,-4+j*6.8,5.144,1.66,.355,.089,'light')
    box(0,-6.06,5.66,11,.15,.92,'blue')
    mat('车库指引白字','f1f6fa',.38,.08,.76)
    sign('P   地下车库   4号门',0,-6.17,5.69,.61,'车库指引白字')
    group('酒谷湖地库 · 坡道后横向车道及灯带')
    # A real continuation into the podium replaces the opaque black plane.
    box(0,17,.08,34,22,.16,'asphalt')
    for s in (-1,1):
        box(7.57*s,10.5,2.65,1.22,9,5.30,'亚光灰')
        for j in (7.25,11.75,16.25,24.55):
            box(7.32*s,j,2.64,.79,.79,5.28,'白砂岩')
            box(7.32*s,j,1.046,.825,.825,.32,'暖铝')
        box(3.43*s,10.35,.177,.13,7.86,.014,'white')
        box(12.56*s,14.64,2.64,8.89,.68,5.28,'亚光灰')
        box(12.56*s,14.64,1.03,8.92,.72,.25,'暖铝')
    for y in (7.,12.4,18.6,24.2):
        box(0,y,5.138,13.95,.29,.294,'花岗石')
    for x in (-12,12):
        box(x,19,5.143,.334,10,.124,'light')
        box(x,21,.172,8.5,.12,.012,'yellow')
    box(0,27.735,2.63,34,.52,5.26,'亚光灰')
    box(0,27.436,1.138,33.9,.082,.278,'暖铝')


def sidegate(n,x,y,z,a):
    group({2:'02 · 东门',3:'03 · 西门',4:'04 · 北门 地下车库'}[n])
    with local(x,y,z,a):
        if n==4:
            _north_entry()
        else:
            box(0,0,.09,18,13,.155,'asphalt')
            box(6,0,1.88,4.4,4.61,3.51,'窗暗')
            box(6,0,.71,4.58,4.72,1.33,'白砂岩')
            box(5.55,0,3.89,6.21,5.36,.7,'白砂岩')
            sign('东门  2号门' if n==2 else '西门  3号门',5.55,-2.71,3.89,.54,'深灰砖')
            for i in range(2):
                box(-6+i*1.18,0,.71,.31,2,1.24,'steel')
                box(-6+i*1.18,0,1.41,.22,.23,.45,'dark')
            box(3,0,1,.47,.47,1.7,'dark')
            box(0,0,1.63,6,.21,.14,'white')
            for j in range(7):box((j-3)*.86,-.115,1.63,.38,.02,.14,'red')
def campus():
    group('台地与道路 • 西低东高')
    # Open a 34 x 22 m pocket in the north edge of the 6 m teaching terrace.
    box(85,-39,2.995,290,322,6.01,'grass')
    for x0,x1 in ((-60,28),(62,230)):
        box((x0+x1)*.5,133,2.995,x1-x0,22,6.01,'grass')
    box(45,133,5.64,34,22,.72,'亚光灰')
    for x in (28,62):box(x,133,2.64,.164,22,5.28,'亚光灰')
    for x in (32.02,57.98):box(x,143.83,2.64,8.04,.66,5.28,'亚光灰')
    box(-59.8,-28,2.96,.68,344,5.95,'亚光灰')
    for x0,x1 in ((-59.5,28),(62,227.5)):
        box((x0+x1)*.5,143.83,2.96,x1-x0,.66,5.97,'亚光灰')
    box(-130,-160,.079,140,12,.124,'asphalt')
    box(-190,-10,.078,10,300,.136,'asphalt')
    for y in range(-153,140,8):box(-190,y,.16,.11,3,.022,'white')
    for s in (-1,1):
        for y in range(-145,140,9):
            if abs(y-67)>9:trees.append((-190+s*8,y,r.uniform(.82,1.08)))
    for i in range(28):
        x=-183+4.5*i
        trees.append((x,-171,r.uniform(.84,1.47)))
    box(-137,-170,.073,9,48,.13,'asphalt')
    box(-226,-191,.073,184,9,.132,'asphalt')
    box(-190,-175,.078,10,30,.136,'asphalt')
    for i in range(22):box(-138-i*8,-191,.15,3,.124,.02,'white')
    for x in (230,):
        for i in range(100):
            z=6-i*.06
            beam((x-.5+i,-191,z-.01),(x+.5+i,-191,z-.07),8,.16,'asphalt')
            box(x+i,-191,z*.5-.09,1,7.95,z,'亚光灰')
            if i%8==0:beam((x+i,-191,z+.075),(x+3+i,-191,z-.105),.12,.02,'white')
    box(-130,140,.086,146,9,.14,'asphalt')
    box(-66,108,.067,8,53,.11,'asphalt')
    box(-69,-121,.068,11,58,.115,'asphalt')
    for y in (-80,-62,-42,23,42,63):
        for j in range(36):box(-71.9+j*.34,y,.06+j*.084,.42,3.4,.162+j*.168,'白砂岩')
    for y in (-147,136,-191):
        for i in range(75):
            z=i/75*BASE
            beam((-134.5+i,y,z-.04),(-133.5+i,y,z+.04),9,.16,'asphalt')
            box(-134+i,y,z/2-.07,1.01,8.97,z+.035,'亚光灰')
            for s in (-1,1):box(-134+i,y+s*4.5,z+.48,1.06,.2,.86,'白砂岩')
    for y in range(-85,88,6):
        if abs(y-67)>9:trees.append((-180,y,r.uniform(.94,1.34)))
    for y in range(-82,86,3):
        if abs(y-67)>9:
            box(-198,y,1.56,.081,.081,3.11,'深灰砖')
            box(-198,y,1.83,.077,3.11,.075,'深灰砖')
    for j in range(9):
        x=-150+j*10
        trees.append((x,131,r.uniform(.86,1.29)))
    with local(0,0,BASE):
        for x,y,L in ((85,-191,290),(85,-146,288),(85,58,288),(85,131,289),(181,-15,86)):
            box(x,y,.046,L,8,.076,'asphalt')
            for j in range(2,int(L*.5),4):box(x-L*.5+2*j,y,.097,3,.119,.011,'white')
        for x in (-56,149,224):
            box(x,-6,.085,7,279,.048,'asphalt')
            for j in range(37):box(x,128-7*j,.115,.11,2.4,.012,'white')
        box(45,95,.061,9,77,.099,'asphalt')
        box(45,-72,.111,85,152,.149,'广场砖')
        for k in range(37):
            box(45,-143+k*4,.197,85,.019,.014,'亚光灰')
        for k in range(27):
            xx=45+(k-13)*3
            box(xx,-72,.195,.018,150,.012,'亚光灰')
            if k in (5,12,13,14,21):box(xx,-72,.192,1.43,150,.012,'花岗石')
        box(45,-162,.081,88,39,.121,'花岗石')
        for j in range(11):
            box(45,-179+j*2.89,.154,88,.72,.016,'深灰砖')
        for x in (-25,114,186):
            box(x,-141,.132,12,10,.068,'广场砖')
        for s in (-1,1):
            for j in range(12):
                blade(45+s*30,-137+j*11.4)
                if j<11:
                    with local(45+27.7*s,-133.4+j*11.4):
                        box(0,0,.32,.72,.62,.25,'青灰')
                        zbar(0,0,.31,3.25,.033,'aluminium',8)
                        box(.39*s,0,2.31,.76,.027,2.39,'校旗',-.13*s)
                        box(.39*s,0,1.29,.77,.068,.12,'white',-.13*s)
                        for k in range(5):box(.39*s,-.087,2.91-k*.24,.14,.021,.066,'ivory')
            for i in range(9):
                y=-132+i*14
                box(45+s*37,y,.29,3.2,11,.32,'花岗石')
                box(45+s*37,y,.53,2.83,10.63,.38,'树池')
                trees.append((45+s*37,y,r.uniform(.71,1.11)))
            # S-shaped walkways flank the administration block
            for i in range(2):
                path=[Vector((45+s*(35+2.03*j),11+24*i+9*sin(.24*j+i*pi))) for j in range(31)]
                strip(path,2.55,.146,'花岗石')
            for j in range(3):
                for k in range(6):
                    xx=45+s*(36+k*10.2)
                    yy=(j*22.4)+2.5
                    if min(abs(yy-11-24*i-9*sin(.24*(xx-45)*s/2.03+i*pi-4.14)) for i in (0,1))>3:
                        trees.append((xx,yy,r.uniform(.8,1.4)))
            for i in range(13):
                x=45+s*(27+i*9.5)
                if -56<x<224:trees.append((x,-168,r.uniform(.95,1.48)))
        for j in range(28):
            x=-50+j*9.74
            if abs(x-45)>10:
                trees.append((x,51,r.uniform(.74,1.16)))
                trees.append((x,136,r.uniform(.9,1.43)))
        for i in range(4):
            box(45,62.37+i*.42,.143+i*.1,258,.49,.26+i*.17,'花岗石')
        for x in (-14,79,150):
            box(x,64.8,.38,61,3.98,.62,'亚光灰')
            box(x,64.8,.71,60,3.25,.17,'树池')
            for i in range(7):trees.append((x-25+i*8.3,64.8,r.uniform(.85,1.29)))
        for x in (-17,111,185):box(x,94,.043,70,54,.054,'广场砖')
        for i in range(10):
            for j in range(2):
                if i not in (1,8):trees.append((153+6.5*i,j*32-63,r.uniform(.9,1.43)))
        for i in range(9):trees.append((188+13*cos(i*.697),-43+13*sin(i*.697),r.uniform(.88,1.46)))
        box(45,141,.01,17,9,.17,'asphalt')
        for x in range(-55,225,4):
            if abs(x-45)>12:box(x,143.76,.63,.084,.084,1.27,'青灰')
        for x in (-6,130):box(x,143.76,1.15,105 if x<0 else 146,.09,.084,'青灰')
def build():
    trees.clear();r.seed(423)
    materials();campus();sport();canteen();creative()
    front();center()
    ring('醇学楼 • 川酒学院与经管学院教学楼',-25.5,-70,54,128,18860)
    ring('醇酿楼 • 川酒学院酿酒实训',115,-70,54,128,15345)
    ring('醇雅楼 • 经管学院实训',186,-101,64,67,16524)
    residence(3,'08 • 学生公寓3栋 A/B区 标准四人间',-14,95,60)
    residence(2,'07 • 学生公寓2栋 A/B区 标准四人间',79,95,60)
    residence(0,'东区公寓体量 • 编号待核',149,95,56)
    group('校门引道 · 台地边坡与路缘')
    # Estimated tie-ins to local terrain beyond the guide's depicted edge
    for gate,axis,width,offset in [(2,-16,12,231.5),(3,67,12,-203.5),(4,45,17,162)]:
        if gate==2:
            box(230.9,axis,3.025,2.0,18,6.05,'亚光灰')
            for j in range(88):
                xx=offset+j+.5
                z=6.15-6.0*(j+.5)/88
                box(xx,axis,(z-.11)/2,1.0,width+.28,z-.11,'亚光灰')
                beam((xx-.51,axis,z-.028+.0341),(xx+.51,axis,z-.028-.0341),width,.081,'asphalt')
                for s in (-1,1):
                    box(xx,axis+s*(width/2-.1),z+.06,1,.25,.23,'花岗石')
                    box(xx,axis+s*(width/2-.55),z+.023,1,.09,.03,'white')
                if j%6<3:box(xx,axis,z+.03,1,.102,.028,'white')
        elif gate==3:
            box(offset-30,axis,.062,60,width,.14,'asphalt')
            for s in (-1,1):box(offset-30,axis+s*5.69,.14,60,.106,.02,'white')
        else:
            for a,b,h,k in ((0,2,.89,.87),(2,20,.87,.132),(20,52,.132,.132)):
                beam((axis,offset+a,h-.06),(axis,offset+b,k-.06),width,.12,'asphalt')
                for s in (-1,1):
                    beam((axis+s*7.94,offset+a,h+.008),(axis+s*7.94,offset+b,k+.008),.112,.016,'white')
                    beam((axis+s*8.43,offset+a,h-.5),(axis+s*8.43,offset+b,k-.5),.19,1.,'亚光灰')
    sidegate(2,225,-16,BASE,pi/2)
    sidegate(3,-197,67,0,-pi/2)
    sidegate(4,45,150,0,pi)
