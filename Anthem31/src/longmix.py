"""Edit the chronological 2023 programme. The campuses use two independent, contiguous local timelines."""
import json,math
from pathlib import Path
def insert(base,prior,cut,root,secs):
 length=math.ceil(secs*24)
 before=base[45]['start']
 extra=length-base[-1]['start']-base[-1]['n']
 assert extra==2159 and before==2891
 tail=before+extra
 new=json.loads((root/'src/bridge36.json').read_bytes())
 assert new[0]['start']==before
 for i,r in enumerate(new):
  a=r['start'];n=(new[i+1]['start'] if i+1<len(new) else tail)-a
  assert n>=21,(r['title'],n)
  src=r.get('src',0)
  r.update(campus=r.get('campus','H'),n=n,padding=0,full=n,hit=a/24,w=n/24,src=src,source=0,original=0)
  if src:
   s,_,dur,_=cut.ranges[src-1]
   _,_,p,q,u,v,f=cut.seq[src-1]
   pad=(dur*24-n)//2
   assert pad>=0
   r.update(source=s*24+1+pad,padding=pad,full=dur*24,p=p,q=q,u=u,v=v,lens=f,inside=False)
 groups={}
 for c in prior:groups.setdefault(c['num'],[]).append(c.copy())
 for r in base:
  r['original']=r['num']
  if r['num']>45:
   r.update(start=r['start']+extra,hit=r['hit']+extra/24)
 table=base[:45]+new+base[45:]
 pos=dict(H=0,J=0);queue=dict(H=[],J=[])
 seq=0
 for num,r in enumerate(table,1):
  old=r['original'];key=r['campus']
  assert r['start']==seq,r
  seq+=r['n'];r['num']=num;r['local']=pos[key]+1
  if old:
   for c in groups[old]:
    d=extra if old>45 else 0
    c.update(num=num,original=old,start=c['start']+d,hit=c['hit']+d/24)
    c['local']=r['local']+c['start']-r['start']
    queue[key].append(c)
  else:
   queue[key].append(r.copy())
  pos[key]+=r['n']
 assert length==seq==pos['H']+pos['J']
 assert len({r['id'] for r in table})==len(table)
 for k,sets in queue.items():
  f=1
  for r in sets:
   assert f==r['local'],r
   f+=r['n']
  assert f==pos[k]+1
 return table,queue['H']+queue['J'],pos['H'],len(queue['H']),length
