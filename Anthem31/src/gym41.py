"""North gate avenue, west of pool. Volumetric, reversible embellishments.
Sources 7528014336875334963 @ 0,4.5,6.9,8.6 and 7680008706817297706 @22,26,31.
Estimated silhouettes and colours. No models of students.
"""
from kit import *
import kit
def paint():
    for key,c in [('朱','cd4229'),('橙','ed8524'),('湖','1265a3'),('青','12aea8'),('黄','f5b623')]:
        mat('剪影'+key,c,.34,.36)
    mat('球网墨绿','15443b',.49,.34)
    mat('内场豆绿','58a894',.84,texture='concrete')
    mat('边带松绿','295b4d',.89,texture='concrete')
    mat('窄道浅灰','adaba1',.75,texture='stone')
    mat('蓝白条幅','b4ccdc',.71,0,.05,texture='fabric')
    mat('草坡春绿','729343',.88,texture='grass')
    mat('石楠篱','32571f',.94,texture='grass')
def art():
    group('体育馆前草坪｜运动剪影 · 轮廓推定')
    kit.col['核对说明']='校方视角可确定场馆，双航拍可见草坪近路一排彩色造型。五片的数量、动作、颜色次序和尺寸均为视觉近似。'
    def plate(shape,dep,metal,off=0):
        n=len(shape);faces=[tuple(range(n)),tuple(reversed(range(n,2*n)))]
        for i in range(n):
            j=(i+1)%n;faces.append((i,i+n,j+n,j))
        mesh([(x,off+y,z) for y in (-dep/2,dep/2) for x,z in shape],faces,metal)
    def ribbon(coords,m,off):
        # Smooth the bent strips, then sweep both boundaries of a tapered painted plate.
        for _ in range(2):
            coords=[coords[0]]+[tuple(a*(1-t)+b*t for a,b in zip(p,q)) for p,q in zip(coords,coords[1:]) for t in (.21,.79)]+[coords[-1]]
        left=[];right=[]
        for i,(x,z,w) in enumerate(coords):
            a,b=coords[max(0,i-1)],coords[min(i+1,len(coords)-1)]
            dx=b[0]-a[0];dz=b[1]-a[1];L=hypot(dx,dz)
            left.append((x-dz*w/L,z+dx*w/L));right.append((x+dz*w/L,z-dx*w/L))
        plate(left+right[::-1],.154,m,off)
    # local negative Y faces the main road. From north to south: warm, blue, cyan, yellow.
    with local(25.65,223,.12,-pi/2):
        box(0,0,.105,15.48,1.15,.21,'granite')
        box(0,0,.244,14.93,.79,.095,'steel')
        for i,(x,colour,tilt,scale) in enumerate([(-5.91,'橙',.48,.85),(-3.03,'朱',.34,1.05),(0,'湖',.21,1.15),(3.11,'青',.37,1.03),(6.02,'黄',.47,.87)]):
            m='剪影'+colour
            with local(x,(i%2)*.18-.09,.28):
                box(-.45,0,.04,1.27,.38,.066,'steel')
                for side in (-1,1):
                    rod((-.45+side*.5,.12,.068),(-.45+side*.5,.12,.105),.049,'dark',6)
                def arc(points,offset=0):
                    ribbon([(u*scale,v*scale,r*scale) for u,v,r in points],m,offset)
                h=tilt
                arc([(-1.46,.03+.35*(i%2),.045),(-.85,.17+.52*(i%2),.105),(-.39,.69,.15),(-.19,1.23,.238),(h,2.04,.305),(h+.08,2.23,.112)])
                arc([(-.27,1.19,.14),(.29,1.36,.201),(.92,1.25+.145*(i%3),.173),(.69+.33*(i%2),.69,.108),(.35+.94*(i%2),.08,.033)],.012)
                if i in (1,3):
                    arc([(-1.3,1.28,.026),(-.85,1.77,.09),(h,2.01,.186),(h+.67,2.46,.117),(1.36,2.91,.022)],-.012)
                elif i==2:
                    arc([(-1.37,2.48,.03),(-.73,2.14,.096),(h,1.98,.18),(1.07,2.26,.09),(1.48,2.79,.017)],-.013)
                else:
                    arc([(-1.22,1.76,.026),(-.61,2.35,.122),(h,1.91,.17),(h+.52,1.65,.108),(1.53,2.19,.022)],-.012)
                rod(((h+.16)*scale,-.087,2.52*scale),((h+.16)*scale,.087,2.52*scale),.239*scale,m,28)
                rod(((h+.09)*scale,.04,2.11*scale),((h+.16)*scale,.04,2.51*scale),.042,'steel')
                rod((-.36,.099,.069),(-.22,.099,1.21*scale),.045,'steel')
def tennis():
    group('游泳馆西南｜双联绿色球场 · 网柱与围网')
    kit.col['依据']='航拍中两片依次相接的分网场地。球种、线宽和门扇间距待核。'
    with local(68.7,215.7,.065,radians(-28)):
        box(0,0,0,20.2,69.9,.14,'边带松绿')
        def net(a,b,h,z=0,post=True):
            start=Vector((*a,z));end=Vector((*b,z));up=Vector((0,0,1))
            span=(end-start).length;matn='球网墨绿' if post else 'dark'
            if post:
                for j in range(1+round(span/3)):
                    u=start.lerp(end,j/round(span/3));rod(u,u+up*(h+.1),.061,matn,8)
                    rod(u,u+.22*up,.102,'granite',8)
            for j in range(1+round(h/.2)):
                v=up*h*j/round(h/.2)
                beam(start+v,end+v,.018,.016,matn)
            beam(start+up*h,end+up*h,.067,.065,matn if post else 'white')
            for j in range(round(span/.2)):
                u=start.lerp(end,j/round(span/.2));beam(u,u+up*h,.015,.014,matn)
        for side in (-1,1):
            net((9.96*side,-34.73),(9.96*side,34.73),3.81)
            net((-9.96,side*34.73),(-6.23,side*34.73),3.81)
            net((-4.23,side*34.73),(9.96,side*34.73),3.81)
            with local(0,side*17.36,.077):
                box(0,0,.005,13.9,28.1,.02,'内场豆绿')
                for s in (-1,1):
                    for x in (4.115,5.485):box(x*s,0,.026,.071,23.77,.015,'white')
                    box(0,11.885*s,.026,11.04,.077,.015,'white')
                    box(0,6.4*s,.026,8.23,.073,.015,'white')
                    rod((s*6.4,0,.03),(s*6.4,0,1.095),.051,'球网墨绿')
                box(0,0,.027,.068,12.8,.016,'white')
                net((-6.4,0),(6.4,0),1.012,.045,False)
        net((-9.96,0),(9.96,0),3.81)
def courtpath():
    group('北门内道东侧｜草坪折径与跨路条幅')
    R=random.Random(45612)
    def route(pts,w):
        for p,q in zip(pts,pts[1:]):
            beam((*p,.069),(*q,.069),w,.065,'窄道浅灰')
            rod((*q,.036),(*q,.101),w*.5,'窄道浅灰',16)
    route([(18.9,257),(60,257),(98,255),(115,258)],8.3)
    route([(37,257),(53,248),(37,218),(32,221),(24,196),(19,185)],4.19)
    route([(44,249),(50,258)],4)
    route([(22,183),(45,186),(57,182)],5.65)
    verts=[(19.2,187,.033),(32,186,.033),(59,251,.033),(19.2,254,.033)]
    mesh(verts,[(0,1,2,3)],'草坡春绿')
    for x in [1.1,20.4]:
        for y,Y in [(193,253),(262,326)]:
            box(x,(y+Y)/2,.377,1.16,Y-y,.73,'石楠篱')
            for j in range((Y-y)*8):
                ball(x+R.uniform(-.46,.46),y+j*.125,.705+R.uniform(-.055,.055),.284,.295,.165,'石楠篱',6)
    for i in range(17):
        y=193+i*8.1
        if y<224 or 249<y<263:continue
        for x in (1.72,19.42):
            rod((x,y,.05),(x,y,6.39),.059,'steel')
            rod((x,y,.03),(x,y,.26),.21,'granite')
        with motion('北门 · 浅色运动条幅','cloth'):
            v=[];fs=[]
            for j in range(33):
                t=j/32;h=6.38-.48*sin(t*pi)
                for k in range(4):
                    v.append((1.72+t*17.7,y+(.082+.02*k)*sin(t*18+i*.65)*sin(t*pi),h-.276*k))
                    m=j*4+k
                    if k and j:fs.append((m-5,m-1,m,m-4))
            mesh(v,fs,'蓝白条幅')
    for x,y in ((38,244),(37,232),(29,210),(49,265),(77,263),(94,260)):
        rod((x,y,0),(x,y,4.72),.078,'wood')
        rod((x,y,4.72),(x+.78,y,5.37),.069,'steel')
        box(x+1.22,y,5.37,1.04,.22,.105,'steel')
        box(x+1.22,y,5.307,.88,.173,.023,'light')
def build():
    paint();courtpath();tennis();art()

