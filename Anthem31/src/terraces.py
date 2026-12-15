"""South campus terraces. Relative datum inferred from the flat bridges visible
in the library / Qinxue entrance photos. All contour positions are estimates."""
from kit import *
import kit
from layout import SOUTH_RISE as Z
from verified_wings import wings
from siteplan import strip
# Absolute eastings on each bank. The lower toe stays outside the lakeside loop.
rim=[(83,-250),(90,-222),(107,-199),(136,-180),(157,-201),(179,-217),
     (218,-218),(236,-222),(268,-246),(291,-278),(285,-298),(246,-313),
     (214,-325),(153,-327),(128,-317),(109,-302),(93,-281)]
toe=[(63,-247),(69,-210),(88,-174),(138,-154),(170,-176),(189,-195),
     (222,-197),(246,-209),(284,-231),(301,-272),(299,-311),(260,-333),
     (218,-341),(144,-342),(119,-336),(90,-319),(76,-296)]
def bench(s):
    # Keep the lawns on the upper platform level with the skirt of each wing.
    group('南区东台地 · 勤学楼与乐学楼' if s==1 else '南区西台地 · 图书馆与综合办公楼')
    kit.col['标高说明']='按两翼入口通行面推算。模型相对标高，非测量值。'
    pts=[];faces=[];n=len(toe)
    for j,(t,h) in enumerate(((0,-.014),(.09,.025),(.21,.149),(.53,.524),(.81,.85),(.94,.982),(1,1))):
        for k,((x,y),(a,b)) in enumerate(zip(toe,rim)):
            pts.append((s*(x+t*(a-x)),y+t*(b-y),h*Z-.011))
            if j:
                i=(j-1)*n+k;u=(j-1)*n+(k+1)%n
                faces.extend([(i,i+n,u+n),(i,u+n,u)])
    faces.append(tuple(reversed(range(6*n,7*n))))
    mesh(pts,faces if s==1 else [f[::-1] for f in faces],'grass')
    # A slender granite mowing edge, intermittent shrubs and inspection covers.
    for k in [0,1,2,3,5,6,7,8,9,10,11,12,13,14,15,16]:
        a,b=[Vector((s*x,y,Z)) for x,y in (rim[k],rim[(k+1)%n])]
        beam(a,b,.125,.114,'granite')
        if k in (3,5,6,9,11,14,15):continue
        for j in range(1,int((b-a).length/1.21)):
            q=a.lerp(b,1.21*j/(b-a).length)
            ball(q.x,q.y,Z+.17,.63,.68,.38+.09*cos(j*.37),'bushleaf',8)
    # Back court paths meet the vehicle lane through the open link. Each side
    # is computed in its own local basis so the two doorways line up in plan.
    center,t,_,_,outer=wings(-s)
    a=Vector((t.y,-t.x))*s
    joint=center+a*29
    court=[joint,Vector((s*161,-252)),Vector((s*169,-264)),Vector((s*184,-274)),Vector((s*205,-273)),Vector((s*219,-268))]
    strip(court,12.5,Z+.021,'tile')
    strip(court,8.8,Z+.065,'asphalt')
    for signum in (-1,1):
        strip(court,.085,Z+.069,'white',signum*4.16)
    # Branches to the two facades at the back of the court.
    # Access to the front lane runs under the glazed link.
    apron=[Vector((s*x,y)) for x,y in [(163,-255),(178,-263),(193,-264),(215,-257)]]
    strip(apron,11.1,Z+.016,'tile')
    strip(apron,7.75,Z+.052,'asphalt')
    turn=[Vector((s*x,y)) for x,y in [(218,-268),(231,-274),(240,-284),(237,-292),(220,-293),(196,-290),(177,-290),(166,-285),(156,-275),(153,-261),(157,-253)]]
    for i in range(3):
        turn=[turn[0]]+[a.lerp(b,k) for a,b in zip(turn,turn[1:]) for k in (.25,.75)]+[turn[-1]]
    strip(turn,10.7,Z+.017,'tile')
    strip(turn,7.12,Z+.057,'asphalt')
    for x,y in [(142,-275),(206,-280),(220,-286),(170,-245)]:
        rod((s*x,y,Z),(s*x,y,Z+4.46),.072,'steel',9)
        rod((s*x,y,Z),(s*x,y,Z+1.74),.094,'馆字铜',9)
        beam((s*x,y,Z+4.45),(s*x+.98,y,Z+4.8),.14,.115,'steel')
        box(s*x+.72,y,Z+4.619,.49,.114,.062,'light',0)
    # Follow the building at the edge of the grass on the entrance side.
    # Keep a gap for the doorway and the through drive.
    for sign in (-1,1):
        with local(*center,Z,atan2(t.y,t.x)+(pi if s>0 else 0)):
            for j in range(27):
                x=sign*(8.74+j*.77)
                if abs(x)>24.5 and sign*s<0:continue
                y=(-15 if sign*s>0 else -13.5)
                ball(x,y,.325,.5,.61,.38+.081*sin(j*1.25),'bushleaf',9)
    # A sloping drive between the back court and the lower road. Keep it in
    # the gap between the curved block and the detached teaching building.
    path=[(161,-254,Z+.068),(162,-239,Z+.062),(164,-222,Z+.062),(166,-201,Z+.064),
          (171,-192,10.48),(183,-175,6.75),(201,-163,2.75),(212,-159,.09),(217,-158,.088),(231,-155,.087)]
    if s<0:
        path=[(161,-254,Z+.068),(163,-238,Z+.062),(165,-222,Z+.062),(168,-201,Z+.064),
              (177,-193,10.04),(194,-182,5.94),(212,-175,2.12),(223,-168,.088),(228,-154,.082)]
    # Subdivide turns to give the descending drive continuous tangents.
    path=list(map(Vector,path))
    for it in range(3):
        path=[path[0]]+[a.lerp(b,k) for a,b in zip(path,path[1:]) for k in (.25,.75)]+[path[-1]]
    # Retaining walls support the descending lane.
    vp=[]
    for i,(x,y,z) in enumerate(path):
        k=path[max(i-1,0)];l=path[min(i+1,len(path)-1)]
        v=Vector((l[1]-k[1],k[0]-l[0])).normalized()
        vp.append([Vector((s*(x+v.x*d),y+v.y*d,z)) for d in (-4.48,4.48)])
    for (a,b),(c,d) in zip(vp,vp[1:]):
        mesh([a,b,d,c],[(0,1,2,3) if s==1 else (3,2,1,0)],'asphalt')
        for p,q in [(a,c),(b,d)]:
            pts=[p,q,(q.x,q.y,-.08),(p.x,p.y,-.08)]
            mesh(pts,[(0,1,2,3)],'concrete')
            if q.z>.12:beam(p,q,.22,.29,'granite')
            if q.z>1:
                v=Vector((0,0,1.08));beam(p+v,q+v,.085,.08,'steel')
                for k in range(2):
                    m=p.lerp(q,k/2)
                    rod(m,m+v,.042,'steel',7)
    # Short access spur from the base of the ramp to the ring-side service road.
    a=Vector((s*231,-155)) if s>0 else Vector((-228,-154))
    rod((*a,-.02),(*a,.082),9.1,'asphalt',48)
    strip([a,Vector((s*201,-142)),Vector((s*166,-127)),Vector((s*145,-111))],8.96,.066,'asphalt')
def viaduct(s):
    # The eastern connector in the school's construction aerial (2020-09-19)
    # crosses the lower road behind the gate. Location and curvature of the
    # finished decks are estimates, not surveyed centreline coordinates.
    import json
    center,t,_,_,_=wings(-s)
    group('南门东引桥 · 勤学楼首层' if s==1 else '南门西引桥 · 图书馆首层')
    # The straight section under the windows is part of the existing wing.
    # Start the curved extension exactly on its cross-section. All new
    # walkable vertices are on the campus side of the gate and its piers.
    forward=Vector((t.y,-t.x))*s
    first=-41 if s>0 else -43
    a=center+forward*first
    b=a-forward*10
    c=Vector((s*70,-296.45 if s>0 else -295.55))
    d=Vector((s*58,-297.1 if s>0 else -296.5))
    e=Vector((s*27,-298.4))
    # Each section stores centre, left normal, relative surface and half width.
    span=[]
    def station(p,dr,h=.107,w=5.75):
        v=dr.normalized()
        span.append((p,Vector((-v.y,v.x)),h,w))
    for v in (-9,-11,-21,-30,-35):station(center+forward*v,-forward)
    seam=len(span)
    for i in range(33):
        u=i/32;v=1-u
        p=a*v**3+b*(3*u*v**2)+c*(3*u*u*v)+d*u**3
        dr=(b-a)*v**2+(c-b)*(2*u*v)+(d-c)*u*u
        station(p,dr)
    landing=len(span)-1
    # Short campus apron, blending into the two existing post-gate driveways.
    # Nominal 11.637 m bridge level retained. The approach crests 42 mm
    # above it where the entrance paving and the southern access road meet.
    for i in range(1,13):
        u=i/12
        station(d.lerp(e,u),e-d,.107+.042*min(1,i/4),5.75-1.56*u)
    def at(i,x=0,h=0):
        p,n,z,w=span[i]
        return Vector((*(p+n*x),Z+z+h))
    def band(i,l,r,L,R,z,h,m):
        # End cuts match on both sides of every curve segment.
        q=[at(i,l,z),at(i+1,L,z),at(i+1,R,z),at(i,r,z)]
        mesh(q+[p-Vector((0,0,h)) for p in q],
            [(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m)
    for i in range(len(span)-1):
        w=span[i][3];W=span[i+1][3]
        if i>=seam:
            band(i,-w,w,-W,W,0,.073 if i<landing else .172,'concrete')
        if landing<=i<landing+6:
            band(i,-w,w,-W,W,-.172,.67,'梁灰')
            for f in (-.8,-.4,0,.4,.8):
                band(i,w*f-.21,w*f+.21,W*f-.21,W*f+.21,-.83,.51,'concrete')
        if i<landing:
            band(i,-5.755,5.755,-5.755,5.755,-.071,.779,'梁灰')
            if i:
                for x in (-4.7,-2.35,0,2.35,4.7):
                    band(i,x-.215,x+.215,x-.215,x+.215,-.753,.53,'concrete')
        if i>=4 and i<landing+3:
            for hand in (-1,1):
                x=hand*(min(w,W)-.25)
                band(i,x-.175,x+.175,x-.175,x+.175,.344,.38,'granite')
                for z in (.463,1.333):
                    band(i,x-.04,x+.04,x-.04,x+.04,z+.034,.068,'翼楼 · 窗框')
                p=at(i,x);q=at(i+1,x)
                count=max(1,round((q-p).length/.295))
                for j in range(count):
                    u=p.lerp(q,j/count)
                    thick=j==0 and (i-seam)%5==0
                    box(u.x,u.y,u.z+.803,.094 if thick else .055,.094 if thick else .058,
                        1.08 if thick else 1.06,'dark' if thick else '翼楼 · 窗框',atan2(q.y-p.y,q.x-p.x))
        if i>=seam:
            # Two unobstructed edge paths marked in flush stone.
            for sign in (-1,1):
                x=sign*(w-1.49);X=sign*(W-1.49)
                band(i,x-.039,x+.039,X-.039,X+.039,.005,.009,'granite')
    for hand in (-1,1):
        p=at(landing,hand*5.49)
        box(p.x,p.y,p.z+.827,.122,.122,1.095,'dark')
    for i in (3,seam+9,seam+21):
        for x in (-3.37,3.37):
            p=at(i,x)
            rod((p.x,p.y,-.03),(p.x,p.y,p.z-1.53),.548,'concrete',20)
        beam(at(i,-5.18,-1.43),at(i,5.18,-1.43),1.49,.68,'梁灰')
    for i in (2,seam+2,seam+16,seam+30):
        beam(at(i,-5.285,.005),at(i,5.285,.005),.036,.008,'granite')
    # The pedestrian branch heads to the inner apron behind the turnstiles.
    # Its last piece lives on the existing gate tile, beyond the vehicle mouth.
    p,n,z,w=span[landing+5]
    gate_x,gate_y=anchor('south')
    walk=[p+n*(s*(w-.78)),Vector((s*37,-301.9)),Vector((s*30,-302.12)),
          Vector((gate_x+s*23.05,gate_y+5.13))]
    # A solid curb slopes down to the turnstile paving. The narrow inlay
    # follows its surface. Keep the last few metres clear of the vehicle lane.
    for width,rise,depth,mat_name in [(1.74,0,.122,'tile'),(.24,.004,.009,'granite')]:
        edges=[]
        for i,p in enumerate(walk):
            v=(walk[min(i+1,len(walk)-1)]-walk[max(i-1,0)]).normalized()
            edges.append([Vector((*(p+Vector((-v.y,v.x))*u),Z+(.164,.161,.16,.144)[i]+rise))
                          for u in (-width/2,width/2)])
        for (a,b),(c,d) in zip(edges,edges[1:]):
            q=[a,c,d,b]
            mesh(q+[p-Vector((0,0,depth)) for p in q],
                [(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],mat_name)
    # Recorded geometry allows the standalone audit to resample without
    # importing the generator or assuming that each bridge is still straight.
    kit.col['40_approach']=json.dumps([[round(v,6) for v in (*p,*n,Z+z,w)] for p,n,z,w in span])
    kit.col['40_walk']=json.dumps([list(v) for v in walk])
    kit.col['40_gate_y']=float(gate_y)
    kit.col['地形依据']='校方南门俯瞰和基建办 2020 年 9 月 19 日航拍。校内弯道为衔接估算。'
def build():
    for s in (-1,1):
        bench(s);viaduct(s)
    flush()

