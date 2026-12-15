"""护国四人间与七人间。房型实拍见 review/rooms.md。米，门在 +Y，阳台在 -Y。"""
from kit import *
import kit
pale='寝室浅榉木';tube='寝室粉末涂层';wall='寝室乳胶漆';door='寝室灰门'
def palette():
 for name,c,r,m,t in [(pale,'dbb885',.48,0,'wood'),(tube,'bbc4bf',.36,.38,'plain'),(wall,'eeefed',.85,0,'plain'),(door,'9a8875',.6,.14,'plain'),('绒蓝','344663',.9,0,'plain'),('青帘','4f9692',.85,0,'plain'),('寝室地砖','d9d7ce',.27,0,'plain'),('寝室蘑菇灰','949793',.4,.25,'plain'),('牙白','faf8f3',.2,0,'plain')]:
  mat(name,c,r,m,texture=t)
 mat('浴镜','eeeeee',.043,.991)
 mat('白灯管','f1f8ff',.32,emit=7)
def lamp(x,y,z,power,size,color):
 lt=bpy.data.lights.new('寝室柔光','AREA');lt.shape='DISK';lt.size=size;lt.energy=power;lt.color=color
 o=bpy.data.objects.new('寝室柔光',lt);kit.link(o);o.matrix_world=kit.T@Matrix.Translation((x,y,z))
def pipe(a,b,r=.016,m=tube):rod(a,b,r,m,10)
def chair(x,y,a):
 with local(x,y,0,a):
  for i in (-1,1):
   for j in (-1,1):pipe((i*.184,j*.17,.022),(i*.171,j*.15,.84 if j==1 else .46),.014,'steel')
  box(0,0,.467,.394,.37,.043,'寝室蘑菇灰')
  box(0,.16,.782,.39,.029,.22,'寝室蘑菇灰')
def curtain(x,y,z,h,w,material):
 # Vertically pleated cloth
 n=45;verts=[];fs=[]
 for i in range(n):
  k=i/(n-1);u=w*(k-.5)
  for j in range(7):
   verts.append((x+u*(1+.095*j/6),y+.043*sin(12*pi*k+.08*j)+.018*sin(j),z-h*j/6+.014*cos(10*pi*k)))
   if i*j:
    v=i*7+j;fs.append((v-8,v-1,v,v-7))
 mesh(verts,fs,material)
def bed(side,cy,x,k,seven,detail):
 # Two single beds flanking a common ladder or fitted drawer staircase
 cx=side*(x-.51);rail=side*(x-.98);h=1.61 if seven else 1.94
 for z in ([.39,h] if seven else [h]):
  box(cx,cy,z,.94,2.015,.066,pale)
  for i in [-1,1]:
   box(cx+.457*i,cy,z,.043,2.052,.114,tube)
  if detail and seven and k==5 and z<h:
   for j,cl in enumerate(['绒蓝','steel','dark']):
    box(cx,cy+.65*(j-1),z+.19,.75,.56,.305,cl)
    box(cx,cy+.65*(j-1),z+.188,.764,.571,.034,'dark')
    box(rail,cy+.65*(j-1),z+.238,.05,.17,.037,'black')
  elif detail and (not seven or k in [1,4,7] or z<h):
   box(cx,cy,z+.076,.88,1.96,.095,'white')
   ball(cx,cy+.704,z+.192,.408,.248,.09,'white')
   box(cx,cy-.616,z+.17,.859,.598,.1,'绒蓝' if k%3 else '青帘')
   box(cx,cy-.616,z+.242,.854,.57,.045,'绒蓝' if k%3 else '青帘')
 for i in [-1,1]:
  for j in (-1,1):pipe((cx+.454*i,cy+j,.05),(cx+.454*i,cy+j,h+.38),.027)
  pipe((cx-.45,cy+i,h+.354),(cx+.45,cy+i,h+.354),.024)
 # Center guard and number on the upper bed
 pipe((rail,cy-.695,h+.369),(rail,cy+.695,h+.369),.022)
 for j in range(6):pipe((rail,cy-.695+.278*j,h),(rail,cy-.695+.278*j,h+.369),.016)
 if not seven:box(rail,cy,h+.126,.025,1.395,.214,pale)
 if detail:sign(str(k),rail-side*.035,cy,h+(.0 if seven else .13),.115,'red',-side*pi/2)
 if not seven:
  end=1 if cy>4.4 else -1
  box(cx,cy+.731*end,.974,.912,.52,1.846,pale)
  box(rail,cy+.731*end,.954,.04,.499,1.80,pale)
  box(rail-side*.027,cy+.54*end,.97,.024,.023,.205,'dark')
  box(cx+side*.131,cy-.266*end,.796,.671,1.444,.047,pale)
  box(cx+.217*side,cy-.789*end,.411,.563,.38,.724,pale)
  box(cx-.082*side,cy-.789*end,.68,.023,.139,.028,'dark')
  for j in range(3):box(cx+.294*side,cy-.262*end,1.142+j*.325,.341,1.465,.028,pale)
  for j in (-.56,.066):box(cx+.293*side,cy+j*end,1.335,.349,.029,1.058,pale)
  chair(cx-.409*side,cy,.5*pi*side)
  if detail:
   for j in range(6):box(cx+.26*side,cy+.054*j*end-.446*end,1.284,.187,.045,.25+.03*sin(j),['绒蓝','white','青帘','brick'][j%4])
   box(cx-.043*side,cy,.837,.281,.2,.022,'white',.125)
 if seven:
  edge=cy+(.766 if cy<4.4 else -.766)
  for j in (-.19,.19):pipe((rail-side*.14,edge+j,.08),(rail-side*.013,edge+j,h+.38),.022,'steel')
  for j in range(5):
   dx=rail-side*(.121-.017*j)
   pipe((dx,edge-.19,.31+j*.31),(dx,edge+.19,.31+j*.31),.019,'steel')
  if detail:
   for u in [-1,1]:pipe((cx+u*.44,cy-1,2.87),(cx+u*.44,cy+1,2.87),.011,'steel')
   for j in [-1,1]:
    pipe((cx+.44,cy+j,2.87),(cx-.44,cy+j,2.87),.011,'steel')
    pipe((cx-.44,cy+j,h+.352),(cx-.44,cy+j,2.87),.012,'steel')
   if k==1:curtain(cx,cy-.9,2.87,1.037,.603,'绒蓝')
def balcony(x,flip,detail):
 with local(0,0):
  for j in (-1,1):box(j*x,1.014,1.7,.085,2.058,3.378,wall)
  d=flip
  box(-d*(x-.575),.342,1.7,1.125,.085,3.345,wall)
  box(-d*(x-1.13),1.684,1.693,.087,.515,3.36,wall)
  box(-d*(x-1.13),.445,1.693,.087,.204,3.36,wall)
  box(-d*(x-1.13),.994,2.83,.087,.969,1.075,wall)
  pipe((-d*(x-.61),.44,.848),(-d*(x-.61),.44,2.197),.021,'steel')
  pipe((-d*(x-.61),.44,2.197),(-d*(x-.61),.68,2.197),.016,'steel')
  pipe((-d*(x-.61),.68,2.203),(-d*(x-.61),.68,2.165),.093,'aluminium')
  box(-d*(x-.61),.92,.041,.435,.691,.053,'牙白')
  box(-d*(x-1.13),.973,1.17,.046,.819,2.20,'dark')
  box(-d*(x-1.085),.973,1.17,.032,.761,2.102,'haze')
  box(-d*(x-1.05),1.26,1.15,.038,.109,.033,'steel')
  for j in [-1,1]:box(d*(x-.278),1.03+.36*j,.48,.54,.7,.877,pale)
  box(d*(x-.284),1.03,.942,.58,1.455,.068,'牙白')
  box(d*(x-.068),1.05,1.62,.025,1.411,.884,'浴镜')
  for j in (-1,1):
   y=1.03+.348*j;ball(d*(x-.334),y,.973,.199,.247,.05,'white')
   ball(d*(x-.334),y,.994,.17,.21,.038,'寝室地砖')
   pipe((d*(x-.151),y,.989),(d*(x-.151),y,1.152),.018,'steel')
   pipe((d*(x-.151),y,1.152),(d*(x-.292),y,1.152),.016,'steel')
   if detail:
    for k,m in enumerate(('青帘','white','apricot')):pipe((d*(x-.235),y+j*.251+.08*k,.986),(d*(x-.235),y+j*.251+.08*k,1.15+.025*k),.032,m)
  box(0,.184,.498,2*x-.08,.084,.989,'寝室乳胶漆')
  for i in [-1,1]:
   box(d*(x-.571),1.039+.46*i,.71,.041,.041,.181,'dark')
  pipe((-.725,.583,2.842),(.725,.583,2.842))
  if detail:
   lamp(0,1.1,3.07,28,.8,(.91,.955,1))
   for j in (-1,1):box(d*(x-.295),1.03+.615*j,1.16,.049,.04,.315,'blue')
def suite(width,seven,detail=False):
 x=width/2-.041
 # Entry and actual passage to the balcony
 for s in [-1,1]:
  box(s*x,4.61,1.726,.078,5.412,3.36,wall)
  box(s*(x-.049),4.61,.126,.031,5.412,.192,'granite')
  box(s*(x/2+.253),7.274,1.706,x-.49,.098,3.385,wall)
  box(s*.514,7.234,1.51,.078,.135,2.997,door)
  box(s*(x/2+.446),1.95,1.727,x-.87,.13,3.386,wall)
  box(s*.893,1.947,1.48,.062,.124,2.863,'dark')
 box(0,7.273,3.156,1.06,.13,.491,wall)
 box(0,7.273,2.64,.961,.057,.52,'haze')
 box(0,7.273,2.348,1.079,.14,.061,door)
 box(0,7.273,1.184,.983,.083,2.273,door)
 box(.396,7.203,1.099,.091,.074,.271,'steel')
 box(.321,7.136,1.107,.164,.038,.042,'dark')
 d=-1 if seven else 1
 box(0,1.963,3.11,1.86,.16,.54,wall)
 box(0,1.948,2.366,1.8,.139,.061,'dark')
 box(0,1.948,2.802,1.81,.13,.079,'dark')
 box(0,1.95,1.416,.054,.13,2.799,'dark')
 box(d*.45,1.949,.477,.845,.14,.913,wall)
 box(d*.45,1.95,.96,.846,.125,.07,'dark')
 for i in (-1,1):box(i*.45,1.949,2.587,.801,.03,.352,'haze')
 box(d*.468,1.944,1.658,.772,.023,1.279,'haze')
 curtain(d*.817,2.123,2.949,2.852,.469,'青帘')
 box(0,2.163,3.065,1.073,.337,.298,'牙白')
 box(0,2.336,2.996,.973,.032,.052,'dark')
 for s in [-1,1]:
  bed(s,3.256,x,(3 if s<0 else 5) if seven else (2 if s<0 else 3),seven,detail)
  bed(s,5.818,x,(1 if s<0 else 7) if seven else (1 if s<0 else 4),seven,detail)
  if not seven:
   for j in range(5):
    dep=.997-j*.182
    box(s*(x-dep/2),4.531,.212+.361*j,dep,.517,.355,pale)
    box(s*(x-dep-.01),4.531,.31+.361*j,.025,.204,.036,'dark')
 if seven:
  box(-.132,3.718,.806,.752,1.316,.039,pale)
  box(-.132,4.35,.694,.711,.028,.179,'寝室蘑菇灰')
  for s in [-1,1]:
   for k in [-1,1]:pipe((-.132+s*.33,3.71+.598*k,.04),(-.132+s*.33,3.71+.598*k,.8),.019,'steel')
  chair(-.15,4.59,0);chair(-.146,2.862,pi)
  for x1,y in [(.023,3.992),(-.302,3.316)]:pipe((x1,y,.834),(x1,y,1.011),.044,'绒蓝')
  box(-.576,5.246,.401,.29,.29,.052,'wood')
  for i in (-.1,.1):
   for j in (-.1,.1):box(-.576+i,5.246+j,.206,.036,.036,.371,'wood')
  for i in range(12):
   a=i*tau/12;pipe((.457+.08*sin(a),4.219+.08*cos(a),.04),(.457+.132*sin(a),4.219+.132*cos(a),.327),.004,'wood')
  for j in range(4):
   for i in range(12):
    u=i*tau/12;v=(i+1)*tau/12;r=.08+j*.015
    pipe((.457+r*sin(u),4.219+r*cos(u),.04+.096*j),(.457+r*sin(v),4.219+r*cos(v),.04+.096*j),.005,'wood')
  for k in [1,2,3,4]:
   box(-x+.259,7.01,.292+.51*(k-1),.41,.413,.485,'寝室蘑菇灰')
   box(-x+.259,6.797,.36+.51*(k-1),.114,.037,.019,'dark')
 balcony(x,d,detail)
 for y in [3.14,5.974]:
  box(0,y,3.348,.159,1.251,.067,'white')
  for i in (-1,1):pipe((i*.039,y-.573,3.299),(i*.039,y+.573,3.299),.024,'白灯管')
 pipe((0,4.774,3.37),(0,4.774,2.973),.024,'dark')
 ball(0,4.774,2.918,.144,.144,.101,'dark')
 for i in range(3):
  a=tau*i/3;box(.242*cos(a),4.774+.242*sin(a),2.919,.32,.112,.038,'寝室蘑菇灰',a)
 for j in range(3):box(x-.047,6.971-.108*j,1.238,.029,.096,.091,'white')
 box(0,4.608,3.395,2*x,5.431,.036,wall)
 box(0,4.608,.031,2*x,5.431,.041,'寝室地砖')
 if detail:
  for i in range(7):box((i-3)*.6,4.608,.055,.005,5.42,.004,'granite')
  for i in range(9):box(0,2.234+.6*i,.055,2*x,.005,.004,'granite')
  for y in [3.14,5.974]:lamp(0,y,3.225,68,1.15,(.965,.978,1))
  lamp(0,4.56,2.87,16,1.7,(1,.93,.84))

