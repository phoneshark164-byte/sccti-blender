"""Paths reconstructed from the views at 00:03, 00:06 and 00:14 of 7528014336875334963.
World-space metres, relative to the centre of Tongxin Square. Not a surveyed plan.
"""
from math import sin,cos,tau,pi,hypot
from functools import lru_cache
@lru_cache(maxsize=4096)
def center(t):
    # The radius of the historic path was previously multiplied by a Gaussian,
    # which sends the asphalt through the entrance plinth. A common offset curve
    # now controls the kerbs, the turf, the white fence and the jogging stripes.
    t=(t+pi/2)%tau-pi/2
    if t>=.375:
        x=82*cos(t);y=72.16*sin(t);dx=-82*sin(t);dy=72.16*cos(t)
        if t>1.5*pi-.32:
            a=(t-1.5*pi+.32)/.32
            y-=.84*a*a*(3-2*a);dy-=.84*6*a*(1-a)/.32
    else:
        if t<-1.19:
            k=(t+pi/2)/(pi/2-1.19)
            pts=((0,-73),(17.6,-73),(20,-68),(20,-56))
        elif t<-.37:
            k=(t+1.19)/.82
            pts=((20,-56),(20,-28),(21,1),(49,10))
        else:
            k=(t+.37)/.745
            pts=((49,10),(62,14.179),(82*cos(.375)+.15*82*sin(.375),72.16*sin(.375)-.15*72.16*cos(.375)),(82*cos(.375),72.16*sin(.375)))
        def cubic(a,b,c,d):
            m=1-k
            return a*m**3+3*b*k*m*m+3*c*k*k*m+d*k**3,3*((b-a)*m*m+2*(c-b)*k*m+(d-c)*k*k)
        (x,dx),(y,dy)=[cubic(*u) for u in zip(*pts)]
    L=hypot(dx,dy)
    return x,y,dy/L,-dx/L

def loop(t,r=82):
    x,y,nx,ny=center(t)
    return x+nx*(r-82),y+ny*(r-82)

def warp(x,y):
    # Plan footprint 108 x 77 m. Use the observed entrance tangent for local +X.
    return (1.14117*x+.21184*y,.75307*y)
def stairs(side):
    return [(-119,9.6,27,6.2,0),(-114,11.6,29,6.2,0),(-110,14,31.2,4.28,12),(-106,16.7,34,4.28,0),(-101.6,19.7,36.8,2.36,12),(-98,22.2,39.3,2.36,0),(-92.4,24.4,41.4,.12,14),(-90.5,25.2,42.1,.12,0)]

def court():
    from kit import mesh,group
    group('同心广场 · 环路与草坪')
    n=552
    def path(r,z):
        return [(*loop(j*tau/n,r),z) for j in range(n)]
    def band(a,b,z,m,skip=0):
        pts=path(a,z)+path(b,z)
        faces=[]
        for i in range(n):
            if abs(i-414)<skip:continue
            k=(i+1)%n
            faces.append((i,n+i,n+k,k))
        mesh(pts,faces,m)
    # Avoid a large nonconvex asphalt n-gon and keep double lines out of the T.
    band(85.95,93,.049,'tile')
    band(86,87,.053,'granite')
    band(77.96,86,.055,'asphalt')
    band(75.8,78,.061,'tile')
    mesh(path(76,.064),[tuple(range(n))],'grass')
    for r in (77,78.74,85.35,89.93):
        band(r-.063,r+.063,.068 if r<78 else .0575,'white',0 if r<82 else 9)
    from kit import beam
    group('同心桥北岸 · 双岛与落脚广场')
    def base(poly,z,m,side,bottom):
        p=[(side*x,y) for x,y in poly]
        if sum(x*v-y*u for (x,y),(u,v) in zip(p,p[1:]+p[:1]))<0:p.reverse()
        k=len(p)
        mesh([(x,y,h) for h in (z,bottom) for x,y in p],[tuple(range(k))]+[(i,k+i,k+(i+1)%k,(i+1)%k) for i in range(k)],m)
    for side in (-1,1):
        # T junction, flat apron on land and raised waterside lip.
        apron=[(4.21,-86),(46,-86),(63,-78),(68,-61),(55,-40),(4.21,-57)]
        base(apron,.046,'tile',side,-.5)
        toe=[(4.34,-86),(6,-111),(10,-114),(26,-93),(46,-92),(56,-80.7),(63,-78),(65,-70),(39,-76),(21,-79.6),(4.34,-82)]
        base(toe,.114,'tile',side,-2.8)
        for (x,y),(u,v) in zip(toe[1:6],toe[2:7]):
            beam((side*x,y,.114),(side*u,v,.114),.23,.034,'granite')
        # Island on each side of the narrow lower road. Rounded tips, tapered south.
        island=[(5.35,-87),(6.8,-81.9),(12,-80.5),(18.5,-81.5),(22,-86),(21.5,-91),(15,-99),(10,-111),(6.1,-112),(5.2,-100)]
        for step in range(3):
            island=[(x+(u-x)*k,y+(v-y)*k) for (x,y),(u,v) in zip(island,island[1:]+island[:1]) for k in (.25,.75)]
        base(island,.202,'grass',side,.025)
        for (x,y),(u,v) in zip(island,island[1:]+island[:1]):
            beam((side*x,y,.157),(side*u,v,.157),.27,.185,'granite')
        for i in range(7):
            x=side*(24.4+3.25*i)
            beam((x,-90,.115),(x,-81,.115),.023,.006,'granite')

def promenade():
    """Continuously supported stone walk around the lakeside rear elevation."""
    from kit import group,local,mesh,anchor,beam,box,rod
    group('礼堂岸边 · 临水环廊与北侧接路')
    with local(*anchor('hall'),0,-pi/2+.26):
        def pt(i,r,z):
            t=tau*i/192
            if r>0 and 90<i<116:r*=1-.34*sin(pi*(i-90)/26)**2
            return (*warp((44.8+r)*cos(t),(54+r)*sin(t)),z)
        for j in range(192):
            for u,v,z,m in [(-.45,.78,.112,'granite'),(.78,6.37,.108,'tile'),(6.37,6.76,.121,'granite')]:
                mesh([pt(j,u,z),pt(j,v,z),pt(j+1,v,z),pt(j+1,u,z)],[(0,1,2,3)],m)
            mesh([pt(j,6.76,.121),pt(j,6.76,-3.0),pt(j+1,6.76,-3.0),pt(j+1,6.76,.121)],[(0,1,2,3)],'granite')
            if j%3==0:beam(pt(j,.81,.111),pt(j,6.35,.111),.041,.009,'granite')
            if 64<=j<161:continue
            for z in (.38,.62,1.12):
                rod(pt(j,6.57,z),pt(j+1,6.57,z),.034 if z<1 else .047,'steel',8)
            box(*pt(j,6.57,.62),.115,.115,1.08,'dark')
    # Paved link north of the water from H wing to the circular walk.
    mesh([(98,-12,.094),(128,-12,.094),(131,14,.094),(97,14,.094)],[(0,1,2,3)],'tile')

