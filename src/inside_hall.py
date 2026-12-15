"""Optional local additions to the existing BoYa theatre and hotel reception.
Call after academic.build() and streets.build() for Huguo ONLY. See review/interior_hall.md.
"""
from kit import *
import kit

A=-pi/2+.26
S=6/5.2
STEP=.084*S

def light(name,pt,target,w,d,power,c):
    l=bpy.data.lights.new('博雅 · '+name,'AREA')
    l.shape='RECTANGLE';l.size=w;l.size_y=d;l.energy=power;l.color=c
    ob=bpy.data.objects.new(l.name,l);link(ob)
    ob.matrix_world=kit.T@Matrix.Translation(pt)@(Vector(target)-Vector(pt)).to_track_quat('-Z','Y').to_matrix().to_4x4()

def finishes():
    mat('剧场枫木','b48156',.28,.05,texture='wood')
    mat('深蓝幕布','171931',.89,texture='fabric')
    mat('座椅织物','b52226',.74,texture='fabric')
    mat('椅壳','613123',.34,.06,texture='wood')
    mat('台口格栅','171516',.72,.05)
    mat('吸声板','72503c',.53,texture='wood')
    mat('地毯','563736',.8,texture='fabric')
    mat('灯槽','ffddae',.26,.04,5.8)
    mat('视屏底','920e24',.29,0,.82)
    mat('视屏纹','d03727',.31,0,1.12)
    mat('视屏线','ff9d4b',.31,0,1.3)
    for name in ('视屏底','视屏纹','视屏线'):
        p=M[name].node_tree.nodes.get('Principled BSDF')
        p.inputs['Specular IOR Level'].default_value=.08
    p=M['座椅织物'].node_tree.nodes.get('Principled BSDF')
    p.inputs['Sheen Weight'].default_value=.192
    for n in M['座椅织物'].node_tree.nodes:
        if n.type=='TEX_NOISE':n.inputs['Scale'].default_value=245
        if n.type=='BUMP':n.inputs['Distance'].default_value=.00036
    mat('视屏字','ffe6bd',.45,0,2.1)
    mat('签字纸','fff9f1',.84)
    mat('桌卡','8d1622',.31)
    mat('墨蓝','1a3355',.45)
    mat('号码牌','dbc29b',.42,.47)
    mat('桌角','432219',.31,.18)

def curtain(x,y,width,h):
    # Actual folded fabric, finished hem and an irregular draw.
    nx=round(width*32);nz=9
    v=[];f=[]
    for j in range(nz+1):
        t=j/nz
        for i in range(nx+1):
            a=i/nx; phase=a*round(width*3.7)*tau+.19*sin(11*a+5*t)
            v.append((x+width*(a-.5),y+.071*cos(phase)+.014*cos(2*phase)+.012*sin(3*t+9*a),.56+t*h+.013*sin(phase)*(1-t)))
            k=j*(nx+1)+i
            if i and j:f.append((k-nx-2,k-nx-1,k,k-1))
    mesh(v,f,'深蓝幕布')

def led():
    # Generic holding slide. All curves are separate geometry, no imagery from the website.
    box(0,6.156,2.84,7.93,.035,3.31,'视屏底')
    for k in range(11):
        vs=[];fs=[]
        for i in range(81):
            x=(i-40)*.099
            z=1.63+.13*sin(x*1.4+.081*k)+.037*k+.054*x
            for dz in (0,.128 if k==0 else .006):
                vs.append((x,6.136-.0007*k,z+dz))
            if i:fs.append((2*i-2,2*i,2*i+1,2*i-1))
        mesh(vs,fs,'视屏纹' if k%4==0 else '视屏线')
    sign('四川化工职业技术学院',0,6.115,3.36,.548,'视屏字')
    sign('博  雅  礼  堂',0,6.115,2.71,.309,'视屏字')
    for s in (-1,1):box(s*1.55,6.119,2.721,1.076,.006,.009,'视屏线')

def stage():
    group('博雅礼堂｜台口木饰面、阶梯、侧幕及会议布置')
    kit.col['参考']='2021-12-15 校网第十九届忠山之秋朗诵比赛现场。会标与布景为示意。'
    h=.46*S
    for s in (-1,1):
        box(7.75*s,5,h/2,2.5,2.9,h,'剧场枫木')
        box(7.76*s,6.392,2.55,2.52,.16,5.1,'黑钢架')
        curtain(s*6.515,6.014,4.97,4.6)
        curtain(s*8.35,4.9,1.3,4.6)
        for i in range(3):
            step=(i+1)*(h+.016)/3
            box((9.88-.35*i)*s,4.793,step/2,.35,2.477,step,'剧场枫木')
        for j in range(4):
            x=s*(2.244+j*1.994)
            box(x,3.774,h+.029,.566,.197,.021,'台口格栅')
            for i in range(11):box(x+(i-5)*.048,3.774,h+.041,.013,.182,.004,'dark')
        for x in (2.17,6.51):
            box(s*x,3.513,.189,1.18,.022,.377,'台口格栅')
            for i in range(10):box(s*x,3.497,.036+i*.033,1.151,.014,.01,'dark')
    # Top veneer between 3.55 and 6.31. Leave the existing central desk footprint open.
    for x,y,w,d in [(0,3.885,18,.67),(0,5.615,18,1.39),(-5.75,4.57,6.5,.7),(5.75,4.57,6.5,.7)]:
        box(x,y,h+.008,w,d,.016,'剧场枫木')
    box(0,3.537,(h+.016)/2,18,.026,h+.016,'剧场枫木')
    for i in range(3):
        top=.55+.182*(i+1)
        box(0,5.365+.304*i,(h+.016+top)*.5,7.96,.304,top-h-.016,'深蓝幕布')
        box(0,5.215+.304*i,top-.016,7.969,.01,.016,'steel')
    box(0,5.92,4.906,17.9,.146,.636,'台口格栅')
    for z in (4.636,5.176):box(0,5.837,z,17.4,.013,.012,'吸声板')
    # Recessed lighting bar one bay in front of the proscenium.
    rod((-8.48,3.65,4.965),(8.48,3.65,4.965),.027,'黑钢架',10)
    for j in range(-8,9):
        x=j*1.02
        rod((x,3.65,4.965),(x,3.65,5.244),.019,'黑钢架',7)
        rod((x,3.65,4.965),(x,3.65,4.862),.021,'黑钢架',7)
        rod((x,3.613,4.911),(x,3.755,4.68),.107,'黑钢架',14)
        rod((x,3.744,4.698),(x,3.763,4.667),.115,'black',14)
        rod((x,3.763,4.667),(x,3.768,4.659),.088,'灯槽' if j%2==0 else 'dark',14)
    led()
    # Existing table is retained and fitted out for an empty meeting.
    top=1.22*S
    box(0,4.57,top+.022,5.075,.756,.044,'桌角')
    box(0,4.204,.98,5.02,.031,.845,'桌角')
    for i in range(-2,3):
        x=.975*i
        box(x,4.181,.979,.921,.016,.714,'椅壳')
        box(x,4.17,.979,.861,.01,.662,'桌角')
        box(x,4.44,top+.062,.161,.115,.036,'black')
        rod((x,4.44,top+.08),(x,4.521,top+.286),.008,'dark',7)
        rod((x,4.521,top+.286),(x,4.677,top+.365),.009,'black',7)
        rod((x,4.658,top+.355),(x,4.715,top+.384),.018,'台口格栅',8)
        box(x+.184,4.731,top+.047,.209,.281,.006,'签字纸',.029*i)
        rod((x+.307,4.42,top+.045),(x+.307,4.42,top+.167),.043,'ivory',14)
        rod((x+.307,4.42,top+.167),(x+.307,4.42,top+.178),.047,'white',14)
    for s in (-1,1):
        light('台口面光',(s*3.77,2.34,4.71),(s*2.6,4.86,1.1),3.1,1.2,555,(1,.73,.51))
        light('侧幕冷光',(s*6.58,4.04,4.65),(s*6.32,6.0,2.21),2.05,.43,309,(.43,.5,1))
    light('屏前反光',(0,6.04,2.59),(0,3.52,1.61),6.91,2.58,111,(1,.1,.07))

def chair(x,y,z,new):
    # z is finished level of the existing riser. Existing red blocks have flat cut backs.
    if new:
        box(x,y,z+.193,.099,.254,.386,'黑钢架')
        box(x,y,z+.032,.372,.314,.064,'黑钢架')
        box(x,y,z+.406,.534,.503,.118,'椅壳')
        box(x,y,z+.51,.542,.537,.113,'座椅织物')
        box(x,y-.212,z+.75*S,.56,.164,.59*S,'座椅织物')
        box(x+.29,y,z+.57*S,.055,.51,.075*S,'椅壳')
    box(x+.289,y-.12,z+.309,.048,.183,.613,'黑钢架')
    box(x+.287,y,z+.722,.066,.528,.044,'椅壳')
    box(x,y-.312,z+.785,.566,.031,.707,'椅壳')
    box(x,y-.333,z+.803,.446,.012,.511,'桌角')
    box(x,y-.345,z+.936,.088,.013,.029,'号码牌')
    # Rounded head pad and shallow upholstery darts.
    pts=[]
    for dy in (-.301,-.119):
        pts+=[(x+.275*cos(i*pi/10),y+dy,z+1.045*S+.064*sin(i*pi/10)) for i in range(11)]
    mesh(pts,[tuple(range(11)),tuple(reversed(range(11,22)))]+[(i,i+11,(i+1)%11+11,(i+1)%11) for i in range(11)],'座椅织物')
    for s in (-1,1):
        beam((x+.201*s,y-.122,z+.607),(x+.21*s,y-.116,z+1.181),.009,.011,'椅壳')
    if new:
        box(x,y+.044,z+.563,.524,.41,.034,'座椅织物')
    for s in (-1,1):
        box(x+s*.222,y-.336,z+.549,.021,.014,.043,'黑钢架')

def seating():
    group('博雅礼堂｜红色观众席、台阶与走道')
    kit.col['说明']='延续旧模型椅距，座位数量与侧区排布非测绘。'
    for j in range(13):
        y=2.2-j*1.14;z=STEP*(j+1)
        if j>=6:box(0,y,z/2,13,1.14,z,'地毯')
        for s in (-1,1):
            box(9.58*s,y,z/2,6.16,1.14,z,'地毯')
            for i in range(1,9):chair(.68*i*s,y,z,j>=6)
            for i in range(7):chair((7.41+.68*i)*s,y,z,True)
            box(s*6.57,y+.531,z+.008,1.39,.033,.016,'号码牌')
            box(s*6.57,y+.546,z+.019,.142,.023,.009,'amber')
        box(0,y,z+.006,.754,1.137,.012,'地毯')
        box(0,y+.512,z+.016,.742,.031,.009,'号码牌')
    box(0,-13.918,STEP*6.5,25.32,2.14,13*STEP,'地毯')
    for s in (-1,1):
        for j in range(12):
            h=STEP*(12-j)
            box((12.8+.28*j)*s,-13.918,h/2,.28,2.14,h,'地毯')
    # Rear and side baffles leave two open aisles on either side of the rear wall.
    box(0,-15.42,2.746,26.18,.231,5.492,'吸声板')
    for i in range(-18,19):
        x=i*.697
        box(x,-15.271,3.19,.663,.065,3.79,'剧场枫木' if i%4==1 else '吸声板')
        for j in range(-3,4):box(x+j*.087,-15.226,3.19,.013,.023,3.72,'椅壳')
        if not i%4:box(x,-15.211,4.231,.033,.022,1.232,'灯槽')
    for s in (-1,1):
        box(16.623*s,-3.113,2.736,.183,24.0,5.472,'吸声板')
        for i in range(16):
            y=-14.316+1.457*i
            box(s*16.462,y,2.7,.129,1.41,5.4,'剧场枫木')
            for k in range(9):box(s*16.383,y+(k-4)*.149,2.76,.026,.029,4.76,'吸声板')
            if i%3==1:box(s*16.359,y,2.84,.019,.054,3.37,'灯槽')
        box(s*13.09,6.409,2.683,8.1,.176,5.366,'黑钢架')
        curtain(s*12.732,6.142,7.433,4.59)
    for j in range(9):
        y=4.651-2.355*j
        box(0,y,5.332,33.03,2.195,.174,'台口格栅')
        for i in range(-6,7):
            x=i*2.509
            box(x,y,5.187,2.473,2.045,.116,'吸声板' if j>1 else '台口格栅')
            rod((x,y,5.074),(x,y,5.129),.157,'黑钢架',10)
            rod((x,y,5.061),(x,y,5.075),.12,'灯槽',10)
        if j>=2:box(0,y-1.056,5.208,30.51,.049,.043,'灯槽')
    for y in (-1.4,-7.75,-13.2):
        light('观众厅漫射',(0,y,4.933),(0,y,0),24.099,4.9,1250,(1,.794,.627))

def signup():
    group('06 化院家园酒店｜一层大堂 · 临时报到用品（推定）')
    kit.col['布置说明']='赛事报到地点有公开通知。报到牌、资料袋、签字笔、台面布置及颜色为场景推定。'
    # Work relative to the already modelled countertop. Avoid both monitor bases.
    with local(0,-3.412,1.4855):
        box(0,-.117,.012,.728,.156,.024,'号码牌')
        box(0,-.117,.147,.684,.025,.246,'桌卡')
        box(0,-.132,.239,.629,.003,.003,'号码牌')
        box(0,-.132,.054,.629,.003,.003,'号码牌')
        sign('报 到 处',0,-.136,.146,.14,'签字纸')
        for s in (-1,1):
            # Blank ruled forms. No identities, phone numbers, logos or event-specific data.
            with local(.888*s,-.052,0,-s*.117):
                box(0,0,.009,.398,.474,.018,'墨蓝')
                box(0,0,.021,.296,.389,.006,'签字纸')
                box(0,.192,.029,.117,.035,.01,'steel')
                for i in range(10):
                    box(0,-.152+.031*i,.0244,.251,.0009,.0008,'dark')
                for i in (-.125,-.091,-.021,.045,.125):
                    box(i,-.012,.0244,.0009,.28,.0008,'dark')
                rod((.17,-.105,.026),(.168,.053,.026),.007,'桌角')
                rod((.168,.025,.026),(.168,.031,.026),.008,'号码牌')
            # Stacks of kraft document envelopes and badge inserts.
            for j in range(6):
                with local(s*2.39,.209,j*.016,-s*(.10+.023*cos(j*2))):
                    box(0,0,.008,.352,.249,.016,'号码牌')
                    box(0,0,.0165,.302,.214,.001,'签字纸')
                    box(-.136,0,.0175,.015,.209,.001,'墨蓝')
            with local(s*.589,.394):
                rod((0,0,0),(0,0,.116),.044,'桌角',14)
                for i in range(5):
                    a=i*2.5
                    rod((.025*cos(a),.025*sin(a),.116),(.039*cos(a),.039*sin(a),.162+.009*sin(a)),.005,'墨蓝',7)
            x=1.63*s
            # Monitor foot surrounding the existing pedestal, and a slotted rear cover.
            for d in (-1,1):
                box(x+.121*d,.344,.014,.12,.225,.028,'黑钢架')
                box(x,.344+.085*d,.014,.122,.055,.028,'黑钢架')
            box(x,.265,.455,.475,.042,.27,'黑钢架')
            for j in range(27):
                box(x+(j-13)*.014,.239,.541,.006,.008,.037,'dark')
            box(x,.239,.43,.082,.007,.018,'steel')
            for a,b in [((x,.279,.33),(x+s*.092,.219,.112)),((x+s*.092,.219,.112),(x+s*.12,.28,.038)),((x+s*.12,.28,.038),(x+s*.15,.527,.008))]:
                rod(a,b,.005,'black',6)

def build():
    finishes()
    mat('黑钢架','25232b',.37,.35)
    with local(*anchor('hall'),.68,A):
        with local(0,16):
            stage()
            seating()
    with local(*anchor('hotel'),a=pi/2):
        with local(0,-1.12):
            signup()
    flush()

def shots():
    """Camera and look-at in metres, followed by horizontal 36 mm gate focal length."""
    def point(p):
        x,y,z=p;y+=16
        return (round(anchor('hall')[0]+x*cos(A)-y*sin(A),4),round(anchor('hall')[1]+x*sin(A)+y*cos(A),4),round(.68+z,4))
    for a,b,f in [((0,-10.32,2.93),(0,5.1,2.05),26),((-6.58,-4.26,2.32),(.52,4.91,1.88),23),((4.62,4.17,2.09),(-2.4,-7.2,1.82),22),((.75,-1.78,2.11),(0,5.2,2.33),21)]:
        yield point(a),point(b),f
    x,y=anchor('hotel')
    yield (x+9.08,y+.43,1.82),(x+2.25,y-.11,1.74),26
    yield (x+6.2,y-1.49,2.11),(x+4.52,y+.05,1.57),40
    yield (x-18.84,y+3.85,3.463),(x-11.39,y+5.09,1.99),21
