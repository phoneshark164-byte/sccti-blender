"""护国校区校方实拍所见立面，参考照片及推定范围见 review/architecture.md。
After architecture's palette, call build(), athletics(). All units metres.
"""
from kit import *
from layout import anchor,SOUTH_RISE
import kit
import architecture as A
import random as pr
R=pr.Random(1982)
wall='翼楼 · 暖白铝板'
frame='翼楼 · 窗框'
glazing=['氧青','反光浅蓝','反光浅蓝','银蓝窗','blueglass','氧青','glass']
def init():
    mat(wall,'edebe5',.53,.04,texture='concrete')
    mat(frame,'31363b',.32,.43)
    mat('银蓝窗','849799',.145,.37,.064,'glass')
    mat('氧青','486475',.116,.44,.032,'glass')
    mat('反光浅蓝','58778a',.14,.49,.046,'glass')
    mat('排烟井','54575a',.61,.11,texture='concrete')
    mat('翼楼字','ae2a24',.34,.28,.15)
    mat('馆字铜','9c6038',.32,.61,.061)
    mat('蓬膜','f1e4d2',.63,texture='fabric')
    mat('后场蓝','2462ad',.55)
    mat('看台浅蓝','56bbe3',.52)
    mat('看台浅绿','64af9d',.53)
    mat('看台红','ba263d',.52)
    mat('铝合金遮阳','b9c2ca',.32,.63,texture='steel')
    mat('溢香蓝幕墙','426b89',.104,.44,.029,'glass')
    mat('溢香檐板','444a50',.35,.38)
    mat('餐厅铜字','dfad5d',.34,.52,.16)
    mat('羽球木地板','d4ad7e',.36,texture='wood')
    mat('羽毛球地胶','298659',.67)
    mat('浅蓝池砖','3287c1',.22)
    mat('藏蓝泳道','133968',.29)
    mat('游池水面','79c2df',.094,texture='water')
    mat('泳池栏板','9cb8c3',.117,texture='glass')
    for m,t in [('游池水面',.73),('泳池栏板',.87)]:
        bs=M[m].node_tree.nodes.get('Principled BSDF')
        bs.inputs['Transmission Weight'].default_value=t
        bs.inputs['Metallic'].default_value=.035
def vertical(t,x,y,z,size=1.22,c='翼楼字'):
    for j,letter in enumerate(t):
        sign(letter,x,y,z-j*1.23*size,size,c)
def entrance(x,y,w=4.1,z=0,h=3.31):
    with local(x,y,z):
        for s in (-1,1):
            box(s*(w+.19)*.5,-.72,h/2,.19,1.67,h,wall)
            box(s*(w+.29)*.5,-.68,h/2,.09,1.59,h,'concrete')
            box(s*w*.25,-.152,h/2,w*.49,.112,h,'glass')
            box(s*w*.228,-.221,1.32,.057,.081,2.64,frame)
            box(s*.21,-.295,1.47,.073,.096,.76,'aluminium')
        box(0,-.72,h+.125,w+.56,1.67,.25,wall)
        box(0,-.214,2.59,w,.098,.102,frame)
        box(0,-.89,h-.03,w-.27,.093,.052,'light')
        box(0,-1.49,.03,w+1.02,3,.14,'granite')

def pane(x,y,z,w,h,n=4,openable=False):
    with local(x,y,z):
        box(0,0,0,w,.095,h,frame)
        box(0,-.063,0,w-.094,.046,h-.112,R.choice(glazing))
        for j in range(1,n):box(-w*.5+w*j/n,-.109,0,.065,.064,h,frame)
        box(0,-.11,h*.122,w,.066,.064,frame)
        if h>2.78:box(0,-.11,-h*.24,w,.064,.061,frame)
        if openable and R.random()<.31:
            dx=w/n
            box(-w*.5+.49*dx,-.122,-h*.184,dx-.075,.044,.56*h,'black')
            box(-w*.5+.51*dx,-.29*dx-.105,-h*.184,dx-.075,.073,.56*h,'氧青',-.54)

def grating(x,y,z,w,h,n=8):
    box(x,y,z,w,.061,h,frame)
    for j in range(n):
        box(x,y-.059,z+h*((j+.5)/n-.5),w,.104,h*.58/n,'steel')

def corners(p,q,d,e,z,h,m):
    v=[(*w,z+dz) for dz in (0,h) for w in (p,q,d,e)]
    mesh(v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
# Distances from the centre of each elevated passage, expressed in metres.
# The approach directions come from the two sloping faces on the venue plan.
# The short wings turn to the avenue and have three levels in the front photos.
def wings(side):
    library=side>0
    center=Vector(anchor('library' if library else 'qin'))
    shoulder=Vector(anchor('office' if library else 'le'))
    t=Vector((.476,.879) if library else (-.539,.842)).normalized()
    u=Vector((-.733,.681) if library else (.779,.627)).normalized()
    east=Vector((side,0))
    h=7.8
    def turn(origin,bearing,lead,r,out,tail):
        start=origin+lead*bearing
        bend=start+r*bearing
        end=bend+r*out
        return origin,start,bend,end,end+tail*out
    north=turn(center+h*t,t,21.7 if library else 22.5,17.1,u,29.7 if library else 30.5)
    south=turn(center-h*t,-t,19.5 if library else 20.3,14.5,-east,43 if library else 41)
    # The outer blocks bend away from the shared forecourts.
    exit=Vector((-.694,-.720) if library else (.701,-.714)).normalized()
    outer=turn(shoulder,-east,34.8 if library else 31.7,17.8,exit,48.7 if library else 51.1)
    return center,t,north,south,outer

def axis(points):
    a,b,c,d,e=points
    return [a,b]+[b*(1-j/14)**2+c*(2*j/14*(1-j/14))+d*(j/14)**2 for j in range(1,15)]+[e]

def length(points):
    a=axis(points)
    return sum((p-q).length for p,q in zip(a,a[1:]))

def ribbon(points,width,n,tag,mode):
    # The same tangents place both interior samples and facade segments.
    path=axis(points)
    tangents=[(path[min(j+1,len(path)-1)]-path[max(j-1,0)]).normalized() for j in range(len(path))]
    tangents[1]=tangents[0];tangents[-2]=tangents[-1]
    kit.col['估算进深 m']=round(width,2)
    kit.col['估算轴长 m']=round(length(points),2)
    norms=[Vector((-v.y,v.x)) for v in tangents]
    st=4.28
    def at(j,y=0):return path[j]+norms[j]*y
    for j in range(len(path)-1):
        def course(offset,w,z,h,m):
            corners(at(j,offset-w/2),at(j+1,offset-w/2),at(j+1,offset+w/2),at(j,offset+w/2),z,h,m)
        course(0,width+4,.015,.093,'tile')
        course(0,width+.24,.108,.19,'granite')
        for k in range(1,n+1):
            course(0,width-.2,k*st+.046,.246,'tile' if k<n else 'roofmem')
        course(0,width+1.57,st*n-.19,.42,wall)
        for s in [-1,1]:
            offset=s*(width*.5-.16)
            course(offset,.36,.208,n*st-.29,wall)
            course(offset+s*.72,.31,n*st,.81,wall)
            course(offset+s*.72,.382,n*st+.803,.08,'aluminium')
            for f in range(n):
                course(offset+.188*s,.033,st*f+.99,.023,'concrete')
                course(offset+.188*s,.033,st*f+3.71,.024,'concrete')
            v,u=at(j,offset+.218*s),at(j+1,offset+.218*s)
            center=(v+u)/2
            theta=atan2((u-v).y,(u-v).x)+(pi if s>0 else 0)
            ln=(u-v).length
            if j not in [0,15]:
                if j in (3,4,8,9,12):continue
                for k in range(n):
                    h=2.27 if k else 2.98
                    height=st*k+(2.31 if k else 2.14)
                    end=min(15,j+2) if j in (2,7,11) else j+1
                    if j in (2,7):end=j+3
                    q=at(end,offset+.222*s)
                    if (q-v).length<.36:continue
                    with local(*((q+v)*.5),0,atan2((q-v).y,(q-v).x)+(pi if s>0 else 0)):
                        pane(0,-.22,height,(q-v).length*.79,h,max(1,round((q-v).length*.7)),True)
                continue
            with local(*center,0,theta):
                signside=bool(tag and j==0 and ((mode=='north' and s==-1 and tag=='图书馆') or (mode=='north' and s==1 and tag=='勤学楼')))
                bays=max(2,int(ln/5.4))
                for k in range(n):
                    z=st*k+(2.3 if k else 2.14)
                    h=2.43 if k else 3.12
                    if j==0 and mode=='south' and tag=='勤学楼' and s==-1:
                        # 85391. The low wing has a recessed entry and a
                        # largely solid middle band between two window groups.
                        if k==0:
                            entrance(-7.4,-.052,3.58,.215,3.0)
                            pane(-2.73,0,z,4.08,h,4,True)
                            pane(5.78,0,z,6.45,h,6,True)
                        elif k==1:
                            pane(-5.83,0,z,3.41,h,3,True)
                            pane(6.25,0,z,2.46,h,2,True)
                            grating(8.55,-.04,z,.42,h+.32,14)
                        else:
                            pane(-6.72,0,z,4.91,1.89,5,True)
                            pane(1.92,0,z,7.53,1.89,7,True)
                            pane(8.81,0,z,2.26,1.89,2,True)
                        continue
                    if signside:
                        mirror=1 if tag=='图书馆' else -1
                        pane(-ln*.29*mirror,0,z,ln*.325,h,5,True)
                        pane(.2*ln*mirror,0,z if k else z+.39,.126*ln,h if k else 1.69,2,True)
                        if k:grating(mirror*.421*ln,-.03,z,.48,h+.51,13)
                        if k==0:
                            vertical(tag,.03*ln*mirror,-.15,14.76,1.51)
                            entrance(.397*ln*mirror,-.044,2.77,.27,2.58)
                    else:
                        for i in range(bays):
                            pitch=ln/bays
                            x=(i-(bays-1)*.5)*pitch
                            if i==bays//2 and j==15 and not k:
                                entrance(x,-.04,pitch*.72,.27,3.12)
                                continue
                            if mode=='outer' and j==0 and k==0 and i in (2,3):
                                if i==2:
                                    entrance(x+pitch*.5,-.21,1.64*pitch,.24,3.72)
                                    box(x+pitch*.5,-3,.014,11.72,8,.25,'tile')
                                continue
                            pane(x,0,z,pitch*(.8 if (i+k//3)%3 else .57),h,4,True)
                            if mode=='outer' and i%2==0:
                                grating(x+.45*pitch,-.01,z-.14,.46,h+.36,11)
                if j==15 and ln>22:
                    for x in [-ln*.29,ln*.25]:
                        box(x,-.28,.134,6.7,1.1,.32,'granite')
                        box(x,-.29,.44,6.37,.91,.56,'green')
    for idx in [0,-1]:
        p=path[idx];t=tangents[idx]
        with local(*p,0,atan2(t.y,t.x)+(-pi/2 if idx==0 else pi/2)):
            box(0,0,st*n*.5+.13,width,.32,st*n-.26,wall)
            box(0,0,st*n+.37,width+1.66,.47,.86,wall)
            box(0,0,st*n+.837,width+1.72,.51,.078,'aluminium')
            for k in range(n):
                pane(0,-.21,st*k+2.24,5.6,2.49,5,True)
                box(0,-.163,st*k+3.71,width,.034,.032,'concrete')
                if mode=='outer':box(0,-.326,st*k+2.27,1.06,.12,2.55,'排烟井')
            if idx==0 and mode=='outer':
                vertical(tag,(-1 if tag=='综合办公楼' else 1)*width*.30,-.24,15.74,1.35)
    def bay(i,j,z=0):
        t=tangents[i]
        return local(*((path[i]+path[j])*.5),z,atan2(t.y,t.x))
    with bay(-2,-1,n*st+.235): A.hatch(-3,0,0)
    with bay(0,1,.293):
        if mode=='north':
            if tag=='图书馆':
                box(0,6,.92,12,.39,1.84,'tile')
                box(0,5.73,1.32,4,.26,2.64,'dark')
                sign('校史馆',0,5.56,1.97,.73,'gold')
                with local(0,0,st*3):A.theatre('velvet')
            else:A.desks('study')
        elif mode=='outer' and tag=='乐学楼':
            A.labs('lab')
        elif mode=='outer':
            A.desks('study')
    with bay(-2,-1,.293):
        if mode=='south':
            if tag=='图书馆': A.desks('library')
            else: A.desks('lecture')
        if mode=='north' and tag=='图书馆':
            with local(0,0,st*3): A.theatre('red')
        if mode=='outer' and tag=='乐学楼':A.labs('lab')

def paired(side):
    library=side==1
    title='图书馆' if library else '勤学楼'
    back='综合办公楼' if library else '乐学楼'
    center,t,north,south,outer=wings(side)
    # Property gross areas divided across the storeys and the single connector.
    # This approximates wall depth. It is not a survey of usable space.
    area=12469 if library else 13299
    depth=(area-15.6*13.5)/(4*length(north)*1.11+3*length(south))
    group('图书馆 B · 校史馆／两报告厅' if library else '11 勤学楼 A · 智慧教室')
    ribbon(north,depth*1.11,4,title,'north')
    group('图书馆 A · 藏书／自习／阅览' if library else '11 勤学楼 B · 阶梯教室')
    ribbon(south,depth,3,title,'south')
    group(title+' · 三层窗廊与通道')
    with local(*center,0,atan2(t.y,t.x)):
        box(0,0,8.73,15.6,13.52,.64,wall)
        box(0,0,12.72,15.6,13.85,.63,wall)
        for s in [-1,1]:
            with local(0,s*6.5,0,pi if s>0 else 0):
                box(0,0,10.84,15.49,.34,3.87,wall)
                box(0,-.33,13.28,15.6,.57,.69,wall)
                for j in [-1,1]:pane(j*3.88,-.201,11.15,6.91,1.57,7,True)
                box(0,-.25,13.99,15.41,.051,.064,'steel')
                for j in range(36):box(-7.53+j*.43,-.25,13.76,.026,.026,.46,'steel')
        for j in range(9):box(0,-6+j*1.5,8.38,15.59,.15,.21,'white')
        # Drive directly under the elevated connector.
        with local(0,0,0,0 if side==1 else pi):
            start,finish=(-43,36) if library else (-41,39)
            box(0,(start+finish)/2,.071,11.5,finish-start,.072,'concrete')
            for s in [-1,1]:
                box(5.49*s,-23,.261,.35,24,.38,'granite')
                for z in [.57,1.44]: box(5.49*s,-23,z,.079,24,.068,'翼楼 · 窗框')
                for j in range(82):box(s*5.49,-34.95+j*.295,.91,.055,.058,1.06,frame)
                with local(6.74*s,-12,.12):
                    box(0,0,2.58,.13,.16,5.16,'steel')
                    box(0,0,1.28,.14,.17,2.56,'gold')
                    beam((0,0,5.14),(-s*.87,0,5.41),.171,.11,'steel')
                with local(7.36*s,-13,.1):
                    box(0,0,.21,3.1,.93,.41,'tile')
                    box(0,0,.61,2.95,.84,.52,'green')
    group(back+' · 端墙竖字与内弧窗带')
    ribbon(outer,(9922 if library else 9812)/(4*length(outer)),4,back,'outer')
    if library:
        x,y=outer[0]+Vector((-8.4,-17.3))
        with local(x,y,0,.56):
            ball(0,0,1.01,1.86,.85,1.58,'granite',12)
            for j in range(4):box(-.3,-.825,1.69-j*.14,1.09-.15*j,.042,.024,'翼楼字')
            box(0,0,.078,8,4,.093,'grass')
            for j in range(10):
                ball(3.5-j*.75,.75,.46,.66,.49,.59+.07*sin(j),'green',7)

def canteen_dims(qin):
    # Estimate two storeys with one diagonal cutaway. The diagonal is on the
    # plaza side in both cases (SE for Qinxiang and NE for Yixiang).
    w,cx,cy,gross=(94,31,25,9307) if qin else (74,24,21,5101)
    return w,(gross+cx*cy)/(2*w),cx,cy

def restaurant_slab(w,d,cx,cy,qin,z,h,m,over=0,r=0):
    x=w/2+over;y=d/2+over
    dx=cx+.5858*over;dy=cy+.5858*over
    profile=[(-x,-y),(x-dx,-y),(x,-y+dy),(x,y),(-x,y)]
    if not qin:profile=[(a,-b) for a,b in reversed(profile)]
    pts=[]
    for i,corner in enumerate(profile):
        a=Vector(corner)
        if r:
            b=a+(Vector(profile[i-1])-a).normalized()*r
            c=a+(Vector(profile[(i+1)%5])-a).normalized()*r
            for j in range(9):
                t=j/8
                pts.append(b*(1-t)**2+a*(2*t*(1-t))+c*t*t)
        else:pts.append(a)
    n=len(pts)
    mesh([(*v,k) for k in (z,z+h) for v in pts],[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)

def canteen(qin=False):
    t='沁香园' if qin else '溢香园'
    group(t+' · '+('风味餐厅' if qin else '稻粱欢／教职工食堂'))
    with local(*anchor('qinxiang' if qin else 'yixiang'),.135):
        w,d,cx,cy=canteen_dims(qin)
        st=5.19
        kit.col['估算平面 m']=f'{w:.2f} × {d:.2f}，东侧斜切 {cx} × {cy}'
        restaurant_slab(w,d,cx,cy,qin,-.16,.2,'tile',4.2)
        restaurant_slab(w,d,cx,cy,qin,st-.32,.32,wall)
        restaurant_slab(w,d,cx,cy,qin,2*st,.25,wall if qin else '溢香檐板',3.67 if qin else 4.69,3.06)
        restaurant_slab(w,d,cx,cy,qin,2*st+.25,.088,'aluminium' if qin else '溢香檐板',3.73 if qin else 4.77,3.12)
        with local(-cx*.46,0):
            A.roofplant(w-cx-1,d-1,st*2+.342,'dining' if qin else 'office')
        A.hatch(-.184*w,.145*d,st*2+.342)
        with local((w-cx)*.5,(-1 if qin else 1)*(d-cy)*.5,0,atan2(cy,cx) if qin else pi-atan2(cy,cx)):
            pitch=hypot(cx,cy)/8
            box(0,0,st,pitch*8,.27,2*st,wall)
            for j in range(8):
                x=(j-3.5)*pitch
                for k in range(2):pane(x,-.183,2.4+st*k,pitch-.41,3.75,4,True)
                box(x-pitch*.5,-.36,st,.19,.566,2*st,wall)
        # The broad curtain wall starts at the SW corner and stops at the diagonal.
        full=w
        w=full-(cx if qin else 0)
        with local((w-full)*.5,-d/2):
            box(w/2-2.83,0,st,5.66,.42,st*2,wall)
            vertical(t,w/2-1.97,-.29,9.3,1.05 if qin else 1.26,'馆字铜' if qin else '餐厅铜字')
            for z in [2.63,6.88]: pane(w/2-4.42,-.26,z,1.56,2.5,1)
            cw=w-5.66
            for k in range(2):
                z=k*st
                with local(-2.83,0,z):
                    box(0,0,st-.21,cw,.38,.42,wall if not k else frame)
                    n=round(cw/1.32)
                    for j in range(n):
                        x=-cw/2+cw*(j+.5)/n
                        pane_mat=R.choice(['反光浅蓝','氧青','反光浅蓝','银蓝窗'])
                        box(x,0,2.42,cw/n,.107,4.84,pane_mat if qin else '溢香蓝幕墙')
                        box(x-cw/n*.5,-.077,2.46,.061,.107,4.92,frame)
                        if k and not qin and j in (n//4,n//2,3*n//4):
                            dx=cw/n*.5-.049
                            # Top-hung sashes, lower edges project beyond the curtain wall.
                            for u in (-dx,dx):
                                beam((x+u,-.127,3.925),(x+u,-.704,1.836),.068,.062,'black')
                                rod((x+u,-.118,2.169),(x+u,-.591,2.28),.017,'steel')
                            box(x,-.704,1.836,2*dx,.065,.074,'black')
                            box(x,-.127,3.925,2*dx,.065,.074,'black')
                            mesh([(x+u,v,z) for u,v,z in [(-dx,-.704,1.836),(dx,-.704,1.836),(dx,-.127,3.925),(-dx,-.127,3.925)]],[(0,1,2,3)],'反光浅蓝')
                        if qin and j%7==2 and k:
                            box(x,-.125,1.62,cw/n-.064,.061,1.64,frame)
                            box(x,-.171,1.62,cw/n-.18,.061,1.49,'blueglass')
                    for h in ([2.76,4.52] if not k else [1.72,3.94]):
                        box(0,-.084,h,cw,.079,.068,frame)
                    for j in range(1,int(cw/5.5)):
                        box(j*5.5-cw*.5,.26,2.47,.41,.4,4.93,wall)
            for s in [-1,1]:
                entrance(s*cw*.24-2.76,-.19,5.6,.02,4.42)
                if not qin and s<0:
                    box(s*cw*.24-2.76,-1.739,4.243,5.93,.114,.826,'溢香檐板')
                    sign('稻 粱 欢 食 堂',s*cw*.24-2.76,-1.838,4.243,.76,'餐厅铜字')
            if not qin:
                for x,span in [(-28,8.9),(-9.26,9.47),(5.184,9.43),(24.74,9.1)]:
                    box(x,-.923,.263,span+.29,.935,.451,'granite')
                    box(x,-.922,.664,span,.891,.486,'green')
                    for i in range(35):ball(x+span*(i/34-.5),-.914,.862+.046*sin(i),.205,.394,.176,'bushleaf',7)
            for x in [-2.76,w*.42,-w*.455]:
                with local(x,-1.12): A.planter(4.18)
            for i in range(3):
                box(-w/2-1+i*.73,-1.58,.53,.58,.46,1.06,['blue','red','green'][i])
                box(-w/2-1+i*.73,-1.58,1.09,.63,.51,.071,'dark')
        w=full
        depth=d
        # The side stair rises to the first elevated floor.
        for s in [-1,1]:
            d=depth-(cy if s>0 else 0)
            with local(s*w/2,(depth-d)*(.5 if qin else -.5),0,pi/2*s):
                box(0,0,st,d,.31,2*st,wall)
                for k in range(2):
                    for j in range(7):
                        pane((j-3)*d/7,-.196,2.45+k*st,d*.112,3.78,5,True)
                stair_side=(s>0 and not qin) or (s<0 and qin)
                for j in range(7):
                    if stair_side and (j if s>0 else 6-j)*(d-1)/6<9.85:continue
                    box((j-3)*(d-1)/6,-2.67,st,.34,.34,st*2,wall)
                cut=9.44 if stair_side else 0
                with local(s*cut/2,0,st):
                    box(0,-1.35,-.15,d-cut,2.89,.3,wall)
                    box(0,-2.78,1.13,d-cut,.064,.08,frame)
                    for i in range(int((d-cut)/1.13)):
                        box(i*1.13-(d-cut)/2,-2.78,.57,.046,.06,1.14,frame)
        d=depth
        with local((-1 if qin else 1)*(w*.5+1.46),-d*.5-1.3):
            for j in range(32):
                box(0,.343*j,st*(j+1)/64,2.75,.355,st*(j+1)/32,'tile')
            for u in [-1.31,0,1.31]:
                beam((u,0,1.09),(u,.343*31,st+1),.055,.065,'steel')
                for j in range(0,32,3):box(u,.343*j,st*(j+1)/32+.49,.054,.054,.98,'steel')
            if not qin:
                for u in (-1.36,1.36):
                    beam((u,0,.325),(u,.343*31,st+.19),.136,.614,wall)
                with local(-1.677,14.21,st,pi/2):entrance(0,0,2.38,.021,2.84)
        # Service facade. A broad side entrance and grouped vent stacks face the red track.
        w=full-(0 if qin else cx)
        with local((w-full)*.5,d/2,0,pi):
            box(0,0,st,w,.34,2*st,wall)
            bays=7 if qin else 4
            for i in range(bays):
                count=3 if not qin or i>=4 else 2
                pitch=(w-19)/17*(count+.0) if qin else (w-19)/bays
                x=w/2-2-((2*min(i,4)+3*max(i-4,0))*(w-19)/17 if qin else i*pitch)-.5*pitch
                box(x,-.25,4.68,pitch-.67,.25,8.86,'排烟井')
                box(x,-.51,9.16,pitch-.41,.36,.26,'concrete')
                for s in [-1,1]:box(x+s*(pitch-.64)/2,-.51,4.68,.22,.36,8.9,'concrete')
                for j in ([-1,0,1] if count==3 else [-.72,.72]):
                    for k in range(2):pane(x+j*pitch*.27,-.442,2.61+4.43*k,pitch*(.172 if count==3 else .24),3.34 if not k else 2.57,1,True)
                pane(x,-.211,9.77,pitch-.46,.85,5)
                if i%2==1:
                    for k in [-1,1]:
                        u=x+k*pitch*.5
                        box(u,-.84,5.42,.52,.59,10.87,'铝合金遮阳')
                        for j in range(8):box(u,-1.17,1.65+j*1.09,.54,.09,.069,'steel')
                        box(u,-1.14,.52,1.5,1.29,1.04,'steel')
                        grating(u,-1.85,.52,1.36,.88)
            pane(-w/2+12,-.22,7.13,6.2,5.37,6)
            entrance(-w/2+12,-.22,6.37,.03,4.11)
            box(-w/2+12,-1.85,3.76,6.36,.18,.87,'green')
            for k in range(2):pane(-w/2+5,-.23,2.6+4.13*k,3.36,2.39,3,True)
        A.desks('dining')
        if not qin:
            with local(0,0,st):A.desks('dining')
        else:
            for j in [-1,1]:
                with local(j*23,0):A.desks('dining')

POOL_YAW=radians(-24)
def pool_center():
    # Keep the teaching pool clear of the main gym's SE corner and connect at the west landing.
    return Vector(anchor('pool'))+Vector((8.,-7.6))
def gym():
    group('体育馆 · 遮阳竖肋与横向百叶')
    with local(*anchor('gym'),.14):
        box(0,0,.015,77,54,.13,'tile')
        box(0,0,.1,65,42,.11,'羽球木地板')
        box(0,0,8.56,68.5,45,.58,'concrete')
        box(0,0,8.91,65,42,.12,'wood')
        box(0,0,19.34,71.3,49.5,1.61,wall)
        for j in range(-35,36):
            box(j,0,20.19,.055,49,.16,'aluminium')
        for s in [-1,1]:
            # Dense upper louvers on short faces, dark plinth and heavy lower ribs.
            with local(32.3*s,0,0,pi/2*s):
                box(0,0,4.33,42,.4,8.66,'排烟井')
                for i in range(18):
                    box((i-8.5)*1.65,-.91,4.36,.31,1.51,8.72,wall)
                pane(0,-.28,13.55,43.5,10.2,21)
                for j in range(112):
                    box((j-55.5)*.411,-2.22,13.89,.119,.86,9.97,wall)
                for t in [-1,1]:
                    box(24.03*t,-1.4,13.76,1.45,3.9,10.83,wall)
                box(0,-1.1,8.77,49.55,4.44,1.04,wall)
                box(0,-2.84,19.41,49.55,1.24,1.65,wall)
                sign('体 育 馆',0,-3.53,19.55,1.37,'翼楼字')
            # Long faces are recessed behind horizontal blades and an ochre reveal.
            with local(0,s*20.44,0,0 if s<0 else pi):
                for j in range(8):
                    x=(j-3.5)*8.078
                    pane(x,0,4.23,8.04,8.46,6)
                    for f in range(7):box(x-4.02+f*1.34,.104,3.969,.085,.126,7.83,'dark')
                    for z in [2.84,5.44,7.116]:box(x,.11,z,8.05,.131,.093,'dark')
                for j in range(-15,16):
                    box(j*2,-.92,4.36,.4,1.51,8.72,wall)
                entrance(-16,-1.04,7.2,.12,6.37)
                box(-25,-1.4,7.13,6,3.2,14.26,wall)
                for j in range(4):pane(-25,-3.1,1.9+3.36*j,4.26,2.68,4)
                pane(0,-.41,13.6,65.83,10.08,42)
                box(0,-.46,8.92,67.02,3.02,.85,wall)
                for j in range(7):
                    box(0,-1.43,9.52+j*1.38,67.3,1.01,.21,'铝合金遮阳')
                    if j%2==0:box(9,-.89,9.48+j*1.38,29,.51,.79,wall)
                for h in [9.22,18.54]:
                    box(0,-3.79,h,70.45,.73,.24,'馆字铜')
                box(0,-3.63,8.72,71.14,1.46,.94,wall)
                for j in [-1,1]:box(j*34.52,-3.79,13.87,.16,.58,9.48,'馆字铜')
        for j in range(-4,5):
            x=j*7.62
            for u in [-18.84,18.84]:
                box(x,u,4.108,.624,.624,7.918,'white')
            box(x,0,7.877,.581,39.5,.772,'concrete')
            for k in range(-2,3):
                y=k*7.673
                rod((x,y,7.495),(x,y,7.171),.035,'steel')
                rod((x,y,7.172),(x,y,7.033),.302,'aluminium',16)
                rod((x,y,7.031),(x,y,7.003),.261,'light',16)
        for y in [-10.18,0,10.18]:box(0,y,7.9,64.1,.366,.685,'concrete')
        for i in [-1,0,1]:
            with local(i*17,0,.18):
                if i:
                    box(0,0,-.014,7.22,14.58,.019,'羽毛球地胶')
                    for s in [-1,1]:
                        box(s*2.59,0,0,.048,13.4,.011,'white')
                        for v in [1.98,5.94]:box(0,s*v,0,6.1,.047,.011,'white')
                        box(0,s*4.34,0,.042,4.72,.011,'white')
                for s in [-1,1]:
                    x=4.5 if not i else 3.05;y=9 if not i else 6.7
                    box(s*x,0,0,.074,y*2,.018,'white')
                    box(0,s*y,0,x*2,.074,.018,'white')
                    box(s*x,0,.583 if i else .921,.092,.092,1.166 if i else 1.842,'steel')
                net=1.159 if i else 1.828
                box(0,0,net,x*2,.035,.043,'white')
                for k in range(10):box(0,0,net-.05*k,x*2,.009,.009,'dark')
                for k in range(95):box(-x+2*x*k/94,0,net-.225,.009,.008,.45,'dark')
                for s in [-1,1]:
                    box(0,14*s,.4,.72,1.11,.8,'steel')
                    box(0,14*s,.82,2.74,1.525,.056,'后场蓝')
                    box(0,14*s,.91,2.74,.026,.145,'white')
        for s in [-1,1]:
            box(14*s,0,8.99,.081,15,.023,'white')
            box(0,s*7.5,8.99,28,.081,.023,'white')
            box(15*s,0,10.9,.21,.21,3.86,'dark')
            box(14*s,0,12.45,.15,1.88,1.05,'white')
            rod((13.68*s,0,12.04),(13.68*s,0,12.09),.23,'red')
            for j in range(6):
                box(0,s*(9+j),9.28+j*.36,29,.84,.6+j*.72,'concrete')
                box(0,s*(9+j),9.68+j*.72,29,.66,.2,'blue')
    group('游泳馆 · 门廊及临场通廊')
    g=Vector(anchor('gym'));p=pool_center()
    a=g+Vector((27.7,-21))
    b=p+Vector((-18.9*cos(POOL_YAW)+3.3*sin(POOL_YAW),-18.9*sin(POOL_YAW)-3.3*cos(POOL_YAW)))
    for z in [.28,5.94]:
        beam((*a,z),(*b,z),4.63,.29,wall)
    for pt in (a.lerp(b,.32),a.lerp(b,.69)):
        box(*pt,3.04,.43,.44,5.68,wall)
    with local(*p,.1,POOL_YAW):
        # Water and the tiled basin are separate geometry under an open roof frame.
        for s in (-1,1):
            box(15.5*s,0,.235,6,21,.47,'tile')
            box(0,9*s,.235,25,3,.47,'tile')
            box(s*12.508,0,.244,.043,15,.499,'浅蓝池砖')
            box(0,s*7.508,.244,25,.043,.499,'浅蓝池砖')
            box(0,s*7.57,.484,25,.152,.043,'浅蓝池砖')
        box(0,0,.091,25,15,.051,'浅蓝池砖')
        for i in range(6):
            y=(i-2.5)*2.5
            box(0,y,.123,23.15,.208,.012,'藏蓝泳道')
            for s in [-1,1]:
                box(s*11.57,y,.123,.209,1.09,.012,'藏蓝泳道')
                box(s*12.482,y,.278,.014,.178,.316,'藏蓝泳道')
        box(0,0,.469,24.959,14.963,.046,'游池水面')
        for j in range(-2,3):box(0,j*2.5,.554,25,.067,.076,'藏蓝泳道')
        for s in [-1,1]:
            box(18.3*s,0,.732,.42,21,1.464,wall)
            for j in range(-2,3):box(18.3*s,j*5.037,4.33,.54,.54,8.66,'concrete')
            if s<0:
                with local(-18.62,-3.3,0,-pi/2):entrance(0,0,3.16,.34,3.16)
            with local(18.52*s,0,0,s*pi/2):
                for j in [-1,0,1]:
                    box(j*5.65,0,2.06,5.59,.046,1.18,'泳池栏板')
                    for k in range(3):box(j*5.65,-.27,5.5+k*.75,5.18,.52,.135,'铝合金遮阳')
                for j in range(89):box((j-44)*.226,0,4.019,.014,.015,2.684,'black')
                for j in range(15):box(0,0,2.677+.192*j,20.06,.013,.014,'black')
                for z in (2.66,5.376):box(0,0,z,20.14,.078,.085,'dark')
            box(0,s*10.4,.685,37,.42,1.37,'concrete')
            for j in range(-8,8):
                x=(j+.5)*2.214
                box(x,s*10.295,1.917,2.18,.057,1.117,'泳池栏板')
                box(x+1.097,s*10.295,1.917,.052,.067,1.19,'steel')
            box(0,s*10.295,2.508,35.48,.091,.069,'steel')
            for j in range(163):box((j-81)*.219,s*10.306,4.32,.014,.017,3.54,'black')
            for j in range(17):box(0,s*10.306,2.551+j*.219,35.55,.018,.014,'black')
            box(0,s*10.312,6.09,36.05,.11,.082,'dark')
            for j in range(-4,5):box(j*4.49,s*10.15,4.36,.62,.63,8.72,'排烟井')
            box(0,s*9.495,8.82,38.7,3.11,.81,wall)
            box(s*15.969,0,8.82,6.762,15.88,.81,wall)
            box(0,s*8.12,8.235,36.66,.492,.481,'concrete')
            box(s*12.868,0,8.235,.521,15.81,.481,'concrete')
        entrance(0,-11.44,12.56,.25,4.24)
        for j in range(4):box(0,-12.5,4.52+j*.43,13,.76,.134,'aluminium')
        vertical('游泳馆',16.83,-10.78,7.61,.95)
        box(16.83,-10.51,4.46,3.72,.34,8.68,wall)

TRACK_YAW=radians(-28)
def athletics():
    init()
    group('博毅运动场 · 红色主看台与东侧分区座席')
    with local(*anchor('red'),0,TRACK_YAW):
        for s in [-1,1]:
            for j in range(12):
                x=(48.7+j*.77)*s;h=.55+j*.405
                box(x,0,h/2,.79,96,h,'white')
                for i in range(8):
                    y=(i-3.5)*12
                    if s<0 and i in (3,4):continue
                    m='看台红' if s<0 else ['看台浅蓝','看台浅绿','看台浅绿','看台浅蓝','看台浅蓝','看台浅绿','看台浅绿','看台浅蓝'][i]
                    box(x,y,h+.093,.54,10.93,.17,m)
                    box(x+s*.226,y,h+.272,.095,10.93,.24,m)
                    for q in range(21):
                        box(x+s*.24,y+(q-10)*.51,h+.289,.095,.014,.26,'white')
            for u in [-1,1]:
                beam((s*48.3,u*48,.63),(s*57.62,u*48,5.45),.27,.56,wall)
                beam((s*48.3,u*48,1.41),(s*57.62,u*48,6.18),.05,.052,'steel')
            for z in (5.51,6.24): box(s*57.38,0,z,.09,96,.078,frame)
            for j in range(65):box(s*57.38,1.5*(j-32),5.75,.064,.068,1.16,frame)
        # Lowered central rostrum under a curved tension canopy.
        box(-52.74,0,4.92,9.14,23.78,.39,wall)
        for k in range(4):
            box(-54.7+k*1.16,0,5.47,1.12,19,.84,'concrete')
            box(-54.7+k*1.16,0,5.96,1.14,19,.13,'wood')
        def crown(t,y):
            return (-58.1+14.3*t,y,12.32+1.52*sin(t*pi)+.21*cos(y*.43))
        for j in range(7):
            y=(j-3)*4.28
            rod((-56.3,y,4.78),crown(.125,y),.151,wall,10)
            for k in range(14):
                t=k/14;tt=(k+1)/14
                if j<6:mesh([crown(t,y),crown(tt,y),crown(tt,y+4.28),crown(t,y+4.28)],[(0,1,2,3)],'蓬膜')
                a=crown(t,y);b=crown(tt,y)
                rod((a[0],a[1],a[2]-.08),(b[0],b[1],b[2]-.08),.077,'steel',7)
            beam((-56.3,y,9.3),crown(.47,y),.146,.156,wall)
        for j in range(3):
            x=47.91
            rod((x,-2+j*2,0),(x,-2+j*2,11.6 if j!=1 else 12.4),.074,'aluminium')
    group('博毅 · 乒乓台、场边长凳、器材间')
    with local(*anchor('northstand'),0,TRACK_YAW):
        box(0,0,.051,33,24,.092,'后场蓝')
        for i in range(7):
            for j in range(4):
                with local((i-3)*4.05,(j-1.5)*5.11,.105):
                    box(0,0,.747,1.525,2.74,.046,'后场蓝')
                    box(0,0,.771,.013,2.74,.006,'white')
                    for s in [-1,1]:
                        box(.751*s,0,.771,.016,2.74,.008,'white')
                        box(0,s*1.36,.771,1.51,.015,.008,'white')
                        for t in [-1,1]:
                            def leg(k):
                                return (s*.62,2.2*k-1.10,.378+t*(.31-.666*(2*k-1)**2))
                            for n in range(6):rod(leg(n/6),leg((n+1)/6),.028,'red',5)
                        rod((s*.62,-1.11,.71),(s*.62,1.11,.71),.035,'red',6)
                    box(0,0,.853,1.69,.027,.155,'red')
                    box(0,0,.939,1.69,.034,.016,'white')
        for j in range(-2,3):
            with local(-15,j*4.62,.03,pi/2):A.seat()
        with local(0,-15,.02,pi):
            box(0,0,1.92,19,5,3.84,wall)
            for x in [-5,-1.63,1.63,5]:pane(x,-2.55,1.96,1.13,1.22,2)
            for x in [-8,8]:entrance(x,-2.58,1.28,.08,2.24)
    # Perimeter and gates are built together in track_fence.build().
def surveyed_storeys(previous):
    """Map only this module's original design levels to the property schedule.
    Keep ground plinths and rooftop equipment unscaled, use the low wing's three
    visible storeys for paired blocks. This is sectional calibration, not surveying.
    """
    import bpy
    import numpy as np
    flush()
    for col in bpy.data.collections:
        if col.as_pointer() in previous:continue
        title=col.name
        if title.startswith(('11 勤学楼','勤学楼','图书馆')):
            levels=[5.4]*(3 if any(s in title for s in ('图书馆 A','勤学楼 B','三层窗廊')) else 4)
            rough=[4.28]*len(levels)
            z0=.293
        elif title.startswith(('综合办公楼','乐学楼')):
            levels=[5.1 if title.startswith('综合') else 4.5,4.5,4.5,4.5]
            rough=[4.28]*4
            z0=.293
        elif title.startswith(('沁香园','溢香园')):
            levels=[6.,6.] if title.startswith('沁') else [5.4,6.4]
            rough=[5.19,5.19]
            z0=.135
        elif title.startswith('体育馆'):
            levels=[11.6,11.6]
            rough=[8.815,11.17]
            z0=.295
        else:continue
        src=np.cumsum([z0]+rough+[30.])
        dst=np.cumsum([z0]+levels+[30.])
        def adjust(z):
            return np.where(z<z0,z,np.interp(z,src,dst))
        col['参考层高 m']=' + '.join(map(str,levels))
        up=SOUTH_RISE if title.startswith(('11 勤学楼','勤学楼','图书馆','综合办公楼','乐学楼')) else 0.
        if up:col['台地增量 m']=up
        for obj in col.objects:
            if obj.type=='FONT':
                obj.location.z=float(adjust(obj.location.z))+up
            elif obj.type=='MESH':
                vertices=obj.data.vertices
                co=np.empty(len(vertices)*3,dtype='f')
                vertices.foreach_get('co',co)
                co[2::3]=adjust(co[2::3])+up
                vertices.foreach_set('co',co)
                obj.data.update()

def build():
    import bpy
    flush()
    previous={c.as_pointer() for c in bpy.data.collections}
    init()
    R.seed(1982)
    paired(1)
    paired(-1)
    canteen(True)
    canteen(False)
    gym()
    surveyed_storeys(previous)



