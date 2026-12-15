from optic import pairs,pitch
def add(a,b):
 return [round(x+y,5) for x,y in zip(a,b)]
def pair(cam,shift,aim=(0,0,0)):
 p,u,f=cam
 return dict(p=p,q=add(p,shift),u=u,v=add(u,aim),lens=f)
# A narrow angle from a distant tripod. A very close rectilinear angle follows on the hit.
spec={
4:(298,'同心桥',pair(pairs['arch'][2][0],(0,26,-8),(0,1.8,.4)),
   pair(((0,-177,13.8),(0,-113,7.8),12),(0,31,-3.45),(0,5.5,-.25))),
33:(2196,'化工工程实训基地',pair(pairs['plant'][0][0],(-16,4,-3),(0,0,0)),
    pair(((418,0,3.8),(396,0,6),11),(1.5,-20,-1.3),(0,0,0))),
64:(3844,'二期运动场',pair(pairs['blue'][1][0],(-2,12,-5)),
    pair((pitch(-91,3.25,-1),pitch(-8,1.5),12),tuple(x-y for x,y in zip(pitch(-84.5,1.4,-1),pitch(-91,3.25,-1))))),
68:(4155,'醇和楼',pair(((45,-520,37),(45,0,21.5),260),(0,17,-2.15),(0,0,.1)),
    pair(((45,-54,9.8),(45,0,19.8),11),(0,17,-1.85),(0,0,-1.2)))
}
for key in ['p','q']:spec[33][3][key]=add(spec[33][3][key],(0,-98,0))
for key in ['u','v']:spec[33][3][key]=add(spec[33][3][key],(0,-117,0))
def expand(table):
 out=[]
 for r in table:
  if r['num'] not in spec:
   out.append(r);continue
  hit,label,x,y=spec[r['num']]
  r.update(source=0,padding=0,src=0,full=r['n'])
  for suffix,n,t,c in [('长焦',hit-r['start'],0,x),('超广',r['start']+r['n']-hit,hit-r['start'],y)]:
   assert n>=24
   out.append(dict(r,**c,id=r['id']+('L' if not t else 'W'),title=label+' · '+suffix+' '+str(c['lens'])+' mm',n=n,full=n,start=r['start']+t,hit=(hit/24 if t else r['hit']),local=r['local']+t))
 return out

