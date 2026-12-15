"""护国二期 400 m 田径场。接在 siteplan.sports() 后，仅护国调用。

基建办 https://jjbgs.sccc.edu.cn/info/1032/3625.htm 图 1 左下角见弧段深色
立柱及上横杆。图 2 上沿见球场侧直道伸出、南端接入路径与西北角蓝框。
https://jjbgs.sccc.edu.cn/info/1031/3685.htm 总图可校对直道所在一侧。
图面未给围网施工详图。墨绿涂层、菱孔、门数及五金、尺寸、路径均为推定。
坐标同 siteplan.field。围网轮廓可通过普通 Python 的 audit() 独立检查。
"""
from math import asin, atan2, ceil, cos, dist, hypot, pi, radians, sin, sqrt
from layout import anchor

YAW = radians(-28)
H = 42.195
R = 48.76
END = H + 23
TOP = 3.68
PITCH = 2.96
GREEN = '二期场地 · 墨绿包塑钢管（推定）'
WIRE = '二期场地 · 暗绿菱形网（推定）'
FOOT = '二期场地 · 石灰色压顶'


def _boundary():
    """Counter-clockwise ring. Each edge has one label, empty for a fixed panel."""
    nodes = [(R, -H)]
    labels = []

    def to(p, gate=''):
        a, b = nodes[-1]
        n = 1 if gate else max(1, round(dist((a, b), p) / PITCH))
        for i in range(1, n + 1):
            labels.append(gate)
            nodes.append((a + (p[0]-a)*i/n, b + (p[1]-b)*i/n))

    def bend(y, start, end):
        n = round(R*(end-start)/PITCH)
        for i in range(1, n+1):
            t = start + (end-start)*i/n
            to((R*cos(t), y + R*sin(t)))

    # The field's west straight projects beyond both tangency lines.
    theta = asin((END-H)/R)
    to((R, H))
    bend(H, 0, pi-theta)
    to((-R, END))
    to((-R, 60.10))
    to((-R, 55.90), '西北')
    to((-R, -END))
    to((-R*cos(theta), -END))
    # Open at the south approach, including the low lens path at x = -1.
    a = 1.5*pi - asin(3.55/R)
    b = 1.5*pi + asin(1.95/R)
    bend(-H, pi+theta, a)
    to((R*cos(b), -H+R*sin(b)), '南')
    bend(-H, b, 2*pi)
    assert dist(nodes[0], nodes[-1]) < 1e-7
    return nodes[:-1], labels


def _world(p):
    cx, cy = anchor('blue')
    return (cx+cos(YAW)*p[0]-sin(YAW)*p[1], cy+sin(YAW)*p[0]+cos(YAW)*p[1])


def _distance(p, a, b):
    x, y = b[0]-a[0], b[1]-a[1]
    k = min(1, max(0, ((p[0]-a[0])*x+(p[1]-a[1])*y)/(x*x+y*y)))
    return hypot(p[0]-a[0]-k*x, p[1]-a[1]-k*y)


def audit():
    """Verify the closed outline, the two deliberate gaps and existing goal-light bases."""
    ring, labels = _boundary()
    assert len(ring) == len(labels) == len(set(ring))
    assert sorted(filter(bool, labels)) == ['南', '西北']
    panels = [(ring[i-1], ring[i]) for i in range(len(ring)) if not labels[i-1]]
    assert all(1.6 < dist(a, b) < 3.65 for a, b in panels)
    masts = [(s*(48 if y else 50), y) for y in (-54, 0, 54) for s in (-1, 1)]
    clearance = min(_distance(p, a, b) for p in masts for a,b in panels) - .44 - .12
    assert clearance > .06, clearance
    assert min(_distance((-1, y), a, b) for a,b in panels for y in (-91,-90,-87,-84.5)) > 2.3
    # Each fixed panel remains outside the 47.1 m blue arc, and the straight.
    for a,b in panels:
        for j in range(9):
            x, y = (a[k]+j*(b[k]-a[k])/8 for k in range(2))
            assert hypot(x, max(abs(y)-H, 0)) > 48.60
            assert not (-47.2 < x < -36.4 and abs(y) < END-1)
    world = list(map(_world, ring))
    extents = tuple(round(f(p[j] for p in world), 3) for j in range(2) for f in (min,max))
    entrances = {label: round(dist(ring[i],ring[(i+1)%len(ring)])-.42, 3)
                 for i,label in enumerate(labels) if label}
    return dict(posts=len(ring), panels=len(panels), xy_bounds=extents,
                mast_margin=round(clearance, 3), clear_widths=entrances)


def _net(k, length, z0, z1, inset):
    """Actual open diamonds. Each uninterrupted diagonal uses one thin strip.

    The two wire directions are offset in depth. This avoids alpha textures,
    coincident faces and a separate object/solid cylinder for every wire.
    """
    w, h = length-2*inset, z1-z0
    count = ceil((w+h)/.114)
    verts, faces = [], []
    d = .0048 / sqrt(2) / 2
    for j in range(count):
        c = (w+h)*(j+.5)/count
        x0, x1 = max(0, c-h), min(w, c)
        for s in (-1, 1):
            y = s*.0025
            v = len(verts)
            for x,offset in ((x0,-d),(x1,-d),(x1,d),(x0,d)):
                z = c-x+offset
                verts.append((x+inset+offset, y, z0+z if s==1 else z1-z))
            faces.append((v,v+1,v+2,v+3))
    k.mesh(verts, faces, WIRE)


def _post(k, x, y, jamb):
    r = .084 if jamb else .055
    size = .32 if jamb else .22
    k.box(x,y,.11,size,size,.11,FOOT)
    k.rod((x,y,.158),(x,y,.20),r+.034,GREEN,8)
    k.rod((x,y,.19),(x,y,TOP+.051),r,GREEN,8)
    k.rod((x,y,TOP+.05),(x,y,TOP+.085),r+.011,GREEN,8)
    if jamb:
        for z in (.46, 1.58, 2.60):
            k.rod((x,y,z-.068),(x,y,z+.068),r+.021,'steel',8)


def _panel(k, a, b):
    length = dist(a, b)
    with k.local(*a, 0, atan2(b[1]-a[1], b[0]-a[0])):
        k.box(length/2,0,.104,length-.158,.145,.117,FOOT)
        for z, r in ((.214,.032),(1.91,.022),(TOP,.035)):
            k.rod((.035,0,z),(length-.035,0,z),r,GREEN,6)
        _net(k,length,.216,TOP,.046)


def _entrance(k, a, b, name):
    """Both leaves parked along the outside. No bar, kerb or sill in the opening."""
    length = dist(a,b)
    with k.local(*a,0,atan2(b[1]-a[1], b[0]-a[0])):
        for u,s in ((0,-1),(length,1)):
            # Slight outward splay follows the changing angle of the south panels.
            with k.local(u,-.18,0,pi+.091 if s<0 else -.091):
                l = length*.5-.12
                for x in (0,l):
                    k.box(x,0,1.448,.068,.073,2.556,GREEN)
                for z in (.198,1.18,2.698):
                    k.box(l/2,0,z,l,.067,.058,GREEN)
                for z in (.46,1.58,2.60):
                    k.rod((0,0,z),(0,s*.126,z),.034,'steel',6)
                k.beam((.05,-.033,.23),(l-.05,-.033,2.66),.032,.032,GREEN)
                k.box(l-.09,0,1.18,.18,.088,.193,GREEN)
                k.box(l-.1,0,1.2,.105,.123,.03,'steel')
                _net(k,l,.20,2.695,.027)
        # The approaches stop on the pavement. They do not continue across lanes.
        half = length/2-.28
        v = [(length/2+t*half,y,.084) for y in (.75,-1.49) for t in (-1,1)]
        # Align the last edge with each road's two-and-a-half metre sidewalk.
        goal = (184.0,151.9) if name=='南' else (208.75,331.95)
        angle = YAW+atan2(b[1]-a[1], b[0]-a[0])
        x,y = _world(a)
        for t in (-1,1):
            dx = goal[0]-x+(1 if name=='南' else -1)*t*half
            dy = goal[1]-y
            v.append((dx*cos(angle)+dy*sin(angle),dy*cos(angle)-dx*sin(angle),.055))
        k.mesh(v,[(1,0,2,3),(3,2,4,5)],'tile')
        for a,b in ((0,1),(1,3),(3,5),(5,4),(4,2),(2,0)):
            k.mesh([v[a],v[b],(*v[b][:2],-.04),(*v[a][:2],-.04)],[(0,1,2,3)],'granite')
        for x in (-half+.13,half-.13):
            k.box(length/2+x,-.38,.087,.078,2.24,.014,'granite')


def _extensions(k):
    for sign in (-1,1):
        y = sign*(H+END)/2
        k.box(-42.40,y,.037,13.78,END-H,.080,'granite')
        k.box(-41.80,y,.085,10.6,END-H,.018,'二期蓝跑道')
        for i in range(9):
            k.box(-36.5-1.22*i,y-sign*.85,.114,.056,END-H-1.70,.006,'white')
        k.box(-41.38,sign*(END-1.70),.114,9.81,.063,.006,'white')


def build():
    import kit as k
    report = audit()
    ring, labels = _boundary()
    k.mat(GREEN,'234c43',.42,.42)
    k.mat(WIRE,'213b33',.53,.28)
    k.mat(FOOT,'94948c',.76,texture='concrete')
    k.group('二期蓝跑道 · 西侧直道续段与围网')
    k.col['依据'] = '基建办建设图集（一）图1、2及总平面，校园使用者确认有围栏'
    k.col['推定'] = '墨绿色、网孔、3.68米顶杆、约3米节距、两处入口位置与门扇形式均待现场核实'
    with k.local(*anchor('blue'),0,YAW):
        # Solid apron edge at the grass line where the lanes meet the bank.
        for s in (-1,1):
            k.box(50*s,0,.023,.115,84.39,.118,'granite')
            for j in range(80):
                a,b=pi*j/80,pi*(j+1)/80
                def rim(t,z):return (50*cos(t),s*(H+50*sin(t)),z)
                k.mesh([rim(a,-.025),rim(b,-.025),rim(b,.079),rim(a,.079)],[(0,1,2,3)],'granite')
        _extensions(k)
        for i,p in enumerate(ring):
            _post(k,*p,bool(labels[i] or labels[i-1]))
            if not labels[i-1]:
                _panel(k,ring[i-1],p)
        k.flush()
        k.group('二期蓝跑道 · 南端与西北通道（推定）')
        for i,label in enumerate(labels):
            if label:
                _entrance(k,ring[i],ring[(i+1)%len(ring)],label)
        k.flush()
    print('TRACK_FENCE',report,flush=True)
