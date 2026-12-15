"""Huguo low roads. Reading: 2020 flight, 7528014336875334963 (1, 10, 14 s).
Control positions/widths are model estimates, not survey data. No connections
are inferred between the two T-heads or from them to Huguo Avenue."""
from kit import *
import kit,json

def retaining(H):
    # Inside the Y-offset local frame used by tongxin.terrace. The top edge
    # is slim at the bridge crossings. Widen only AFTER passing the two roads.
    edges=[(-284.511,45.12),(-292,49.0),(-302,53.8),(-309,55.1),(-328,59.1),(-345.511,62)]
    for (a,w),(b,W) in zip(edges,edges[1:]):
        a-=33.489;b-=33.489
        for top,h,m in ((H,H+.05,'concrete'),(H+.031,.072,'tile')):
            v=[(x,y,z) for z in (top-h,top) for x,y in ((-W,b),(W,b),(w,a),(-w,a))]
            mesh(v,[(4,5,6,7),(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
        for s in (-1,1):
            def pt(u,z,d=0):return Vector((s*(w+(W-w)*u+d),a+u*(b-a),z))
            for z,h,d,ma in ((.27,.56,.15,'granite'),(H-1.22,.22,.09,'梁灰'),(H-.45,.82,.17,'concrete')):
                beam(pt(0,z),pt(1,z),d,h,ma)
            for i in range(round((a-b)/3.5)):
                u=i/round((a-b)/3.5)
                beam(pt(u,.35),pt(u,H-.91),.062,.048,'梁灰')
            if a+33.489>-302:continue
            for z,r,ma in ((.16,.37,'granite'),(.45,.065,'steel'),(1.16,.087,'steel')):
                beam(pt(0,H+z,-.23),pt(1,H+z,-.23),r,r,ma)
            n=round((a-b)/.205)
            for i in range(n):
                u=i/n;rod(pt(u,H+.30,-.23),pt(u,H+1.17,-.23),.025 if i%9 else .054,'dark',6)
    # Sloping ground behind the boundary. Stop at the base of the pavement.
    for s in (-1,1):
        for a,b in ((62,94),(94,139),(139,183)):
            def z(x):return H*(183-x)/121
            v=[(s*a,-376,z(a)),(s*b,-376,z(b)),(s*b,-372.45,0),(s*a,-372.45,0)]
            mesh(v,[(0,1,2,3) if s==1 else (3,2,1,0)],'梁灰')
            for j in range(a,b,4):
                beam((s*j,-372.39,.12),(s*j,-375.93,z(j)),.18,.26,'concrete')
            beam(v[0],v[1],.45,.39,'granite')
            mesh([v[0],v[1],(s*b,-376,0),(s*a,-376,0)],[(0,1,2,3)],'concrete')
            # Fill all the way below the road, not a floating street.
            mesh([(s*a,-405,z(a)),(s*b,-405,z(b)),(s*b,-405,0),(s*a,-405,0)],[(0,1,2,3)],'concrete')

shrubs=[]
def build():
    from siteplan import strip
    group('南门下层 · 环路 / 双弯道 / 横桥下穿 / 校界内侧')
    kit.col['判读']='湖侧环路分出，穿东、西引桥后各接校界内丁字口。高台、勤学楼、图书馆均无直接上坡连接。遮挡段不主张贯通。'
    paths={}
    mat('侧石浅灰','c1bfb8',.81,texture='stone')
    mat('岸坡栽植','667334',.9,texture='grass')
    mat('灌丛深绿','345128',.9,texture='grass')
    mat('坡土','896548',.95,texture='grass')
    z=.046
    def record(name,p,h,Z=z):
        paths[name]=[[round(a.x,5),round(a.y,5),Z,h] for a in p]
    def bez(pts,N=24):
        out=[]
        for k in range(0,len(pts)-1,3):
            a,b,c,d=pts[k:k+4]
            for j in range(N):
                t=j/N;u=1-t
                out.append(a*u**3+b*(3*u*u*t)+c*(3*u*t*t)+d*t**3)
        return out+[pts[-1]]
    def edge(p,w):
        for f in (-1,1):
            strip(p,.38,.056,'侧石浅灰',f*(w+.19))
            strip(p,.096,.052,'white',f*(w-.19))
            v=[]
            for i,a in enumerate(p):
                t=(p[min(i+1,len(p)-1)]-p[max(i-1,0)]).normalized()
                b=a+Vector((-t.y,t.x))*f*(w+.27)
                v.append(Vector((*b,.081)))
            for a,b in zip(v,v[1:]):beam(a,b,.15,.124,'侧石浅灰')
    def rounded(q,dir1,dir2,r=4.6):
        # Round the inside corner at each T. q is the intersection of the
        # two pavement edges. Stop each curb before it reaches the crossing.
        p=bez([q+r*dir1,q+.44*r*dir1,q+.44*r*dir2,q+r*dir2],15)
        v=[(*q,z+.001)]+[(*a,z+.001) for a in p]
        mesh(v,[tuple(range(len(v)))],'asphalt')
        strip(p,.18,z+.013,'侧石浅灰')
    for s,side in ((-1,'西'),(1,'东')):
        def pts(rows):return [Vector((s*x,y)) for x,y in rows]
        # Centre bends inward beside the grass and then sweeps back out.
        control=pts([(65,-161.15),(68,-173),(76,-183.5),(66,-198),
            (56,-212.5),(39.6,-224.1),(40,-242.8),
            (40.4,-261.5),(49,-276.2),(60,-297),
            (66.45,-309.2),(85,-311.8),(85,-320),
            (85,-323),(85,-326.5),(85,-330)])
        p=bez(control,38)
        strip(p[5:],9.55,.016,'tile')
        strip(p,7.16,z,'asphalt')
        edge(p[10:-32],3.58)
        record(side+'弯道',p,3.42)
        # End inside the boundary. Extend only across the visible T.
        t=pts([(62,-330),(85,-330),(101.8,-330)])
        strip(t,9.62,.018,'tile');strip(t,7.55,z+.003,'asphalt')
        record(side+'横路',t,3.60,z+.003)
        strip(t,.25,.105,'侧石浅灰',-3.88*s)
        for f in (-1,1):
            a=Vector((f*s,0));b=Vector((0,1))
            rounded(t[1]+3.65*a+3.775*b,a,b,4.33)
            r=[t[1]+a*8.0,t[0 if f<0 else 2]]
            strip(r,.22,.079,'侧石浅灰',f*s*3.852)
            v=r[-1]+a*.19
            beam((v.x,v.y-3.94,.111),(v.x,v.y+3.94,.111),.23,.195,'侧石浅灰')
        # A short approach beside the centre piers goes into shadow. The
        # inner garages are intentionally not linked across the opaque core.
        q=bez(pts([(26,-171),(26,-193),(27.1,-208),(24,-219),
                   (22.45,-224.5),(18.65,-225.5),(18.65,-237.1)]))
        strip(q,4.64,.044,'asphalt');edge(q[7:-10],2.32)
        # keep the shallow undercroft threshold flush with the lane
        strip(q[-6:],4.64,.143,'concrete')
        for u in (-1,1):
            a=Vector((q[-10].x+u*2.32,q[-10].y,.044))
            b=Vector((q[-6].x+u*2.32,q[-6].y,.143))
            if u<0:c,d=a,b
            else:mesh([c,d,b,a],[(0,1,2,3)],'concrete')
        # South fence stands on the campus side of the avenue.
        for h,w,d,m in ((.22,.5,.49,'granite'),(.63,.075,.13,'dark'),(1.91,.08,.115,'dark')):
            beam((s*61,-337.8,h),(s*123,-337.8,h),w,d,m)
        for i in range(311):
            x=s*(61+i*.2);pier=i%20==0
            box(x,-337.8,1.05,.382 if pier else .038,.36 if pier else .042,2.12 if pier else 1.65,'concrete' if pier else 'dark')
        # Small planted mounds seen within the two bends.
        rng=random.Random(112+s)
        for x,y,rx,ry in [(44,-190,13.6,12.6),(35,-207,6.5,7.6),(53,-251,6.0,16.5),(61,-315,2.9,5.6)]:
            v=[];faces=[];N=36
            for k in range(7):
                t=k/6;h=.022+(1-t*t)*.94
                for j in range(N):
                    a=tau*j/N;r=(1+.07*sin(3*a)+.05*sin(8*a))*t
                    v.append((s*x+rx*r*cos(a),y+ry*r*sin(a),h))
                    if k:
                        m=k*N+j;n=k*N+(j+1)%N;faces.append((m,n,n-N,m-N))
            mesh(v,faces,'坡土' if y==-190 else '岸坡栽植')
            for i in range(94):
                a=rng.random()*tau;t=sqrt(rng.random())*.91
                X=s*x+rx*t*cos(a);Y=y+ry*t*sin(a);h=.06+(1-t*t)*.94
                r=rng.uniform(.35,1.29)
                shrubs.append((X,Y,h-.15,r))
        for j in range(58):
            shrubs.append((s*(61.8+j*1.05),-336.4+rng.uniform(-.29,.35),.01,rng.uniform(.84,1.54)))
        for j in range(27):
            shrubs.append((s*(58.6+j*.11),-313-j*.415,.01,rng.uniform(.63,1.23)))
    kit.col['low_paths']=json.dumps(paths,ensure_ascii=False)
    # At 00:01.73, between the two flights of stairs, tarmac and light
    # parked vehicles are visible behind the ring. Keep this a shallow bay.
    group('同心桥 · 南桥头下层口袋场地')
    import streets
    strip([Vector((0,-171.65)),Vector((0,-219))],21.95,.043,'asphalt')
    for s in (-1,1):
        p=[Vector((s*10,-193)),Vector((s*26.28,-193))]
        strip(p,7.44,.0448,'asphalt')
        for y1,y2 in ((-178,-189.19),(-196.82,-218.95)):
            beam((s*10.98,y1,.092),(s*10.98,y2,.092),.22,.13,'侧石浅灰')
        for y in (-199.23,-202.29,-205.35):
            box(s*4.92,y,.047,5.46,.104,.006,'white')
        box(s*7.61,-202.29,.047,.11,6.2,.006,'white')
        with local(0,0,-.101):
            streets.sedan(s*4.92,-200.76,pi/2*s,'white' if s<0 else 'silver','桥下'+('东' if s>0 else '西'))
    box(0,-201,.23,2,3.54,.39,'granite')
    box(0,-201,5.39,1.46,2.81,10.46,'梁灰')
    box(0,-201,10.24,4.88,3.22,.62,'梁灰')
    for z in (.63,1.12):box(0,-201,z,1.49,2.84,.147,'侧石浅灰')
    flush()

