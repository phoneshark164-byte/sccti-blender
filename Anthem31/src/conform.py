"""Cut to the drum and piano transients of the 2023 school recording. Times in seconds."""
from list31 import *
import math
cuts=[
0,5.18,8.28,10.35,14.49,16.56,18.62,21.16,24.77,28.4,
31.50,33.57,35.64,37.71,39.77,42.62,44.95,48.31,50.64,52.70,
54.77,56.32,59.43,62.52,65.63,68.73,71.85,74.95,79.08,82.18,
85.28,87.36,90.46,93.56,95.64,97.70,100.81,103.36,105.98,108.05,
110.12,112.19,114.25,116.33,118.40,120.46,122.92,124.98,127.05,129.12,
131.19,133.27,135.33,137.40,139.46,141.54,143.62,145.68,147.75,149.81,
152.92,155.00,157.06,159.12,161.19,163.25,168.43,172.05,174.64,176.71,
178.78,180.84,183.95,187.06,189.12,192.22,194.29,196.35,198.42,200.5,
202.57,204.66,206.71,208.78,210.87,216.4]
assert len(cuts)==1+len(table)
# Hand sync refined to the closest musical attack inside a two-frame neighborhood.
import wave
with wave.open(str(root/'Anthem.wav')) as file: secs=file.getnframes()/file.getframerate()
# The prelude and coda retain the existing beat-locked camera lengths.
timing=json.loads((root/'src/times.json').read_bytes())
total=timing[-1][0]
hg=timing[split][0]
for i,r in enumerate(table):
 start,hit=timing[i];end=timing[i+1][0];n=end-start
 r.update(start=start,n=n,hit=hit,local=start+1-(hg if i>=split else 0),source=0,padding=0,full=n)
 if r['src']:
  s,_,dur,_=cut.ranges[r['src']-1]
  if n>dur*24:
   r['src']=0
  else:
   pad=(dur*24-n)//2
   r.update(source=s*24+1+pad,padding=pad,full=dur*24)
 assert n>=35
from impact import expand
cameras=expand(table)
# Regenerate the distant and approach views with the revised auditorium envelope.
# Retain original camera handles so frame numbers and musical hits don't change.
for r in table:
 if r['num'] in (1,2,3,5,6,17,43,44,66):
  r['source']=0
from longmix import insert
table,cameras,hg,physicalsplit,total=insert(table,cameras,cut,root,secs)
# Original shot coordinates are in the earlier local, lake-level datum.
# Apply a rigid shift to interior/entrance shots after the musical conform.
from layout import SOUTH_RISE
for r in table+cameras:
 if r['campus']!='H':continue
 if r['num'] in (22,23,24,25,26,27,28,29,30,37,57,58,59,67,68):
  for k in ('p','q','u','v'):
   x,y,z=r[k];r[k]=[x,y,round(z+SOUTH_RISE,6)]
  r['source']=0
 if r['num'] in (7,11,38,78,79,80,84,97,99):r['source']=0
 if r['num']==8:
  r.update(p=(-16,-84,6.45),q=(-7,-80,5.1),u=(32,-48,7.48),v=(30,-61,7.5),lens=27,source=0,padding=0,full=r['n'])
 if r['num']==79:
  r.update(title='二期运动场 · 围网与南端入口',p=(194,155,1.76),q=(200,151,4.43),u=(182,176,1.31),v=(194,209,.24),lens=29,source=0,padding=0,full=r['n'])
 if r['num'] in (8,51,9,10,52,66) or r["id"]=="hg9":
  a=.26-math.pi/2
  dx,dy=(-10.08,11.59) if r['num'] in (8,51) else (0,-5.2)
  for k in ('p','q','u','v'):
   weight=.67 if r['num']==8 and k in ('p','q') else 1
   x,y,z=r[k]
   r[k]=[x+weight*(dx*math.cos(a)-dy*math.sin(a)),y+weight*(dx*math.sin(a)+dy*math.cos(a)),z]
  r['source']=0
for r in table+cameras:
 if r['campus']=='J' and r['num'] in (72,103,109,115,119):r['source']=0
 if r['id']=='j2':r.update(p=(122,25,46),q=(115,25,42),u=(77,82,16.5),v=(77,82,16.5),lens=24)
 if r['id']=='east':r.update(p=(246,-15.5,9.65))
 if r['id']=='food':r.update(u=(-106,105,5),v=(-106,105,5),lens=27)
 if r['id']=='v39L':r.update(q=(45,-503,36.5))
 if r['id']=='v44':r.update(q=(-49,36,17.5),v=(-18,81,19))
 if r['id']=='v46':r.update(u=(4,-10,6))
 if r['campus']=='H':
  new41={
   'v37':((0,-72,111),(-35,62,243),(0,-246,4),(2,-127,3),33),
   'v10':((-35,-95,23),(-31,-81,18),(-78,-59,6),(-88,-53,6),32),
   'v11':((4,207,5),(8,200,4.2),(8.54,144,11.6),(8.54,144,11.6),21),
   'lab':((247,-245,39),(255,-243,33),(270,-196,5.2),(270,-196,5.2),34),
   'bd':((-133,176,26),(-115,165,20),(-86,106,13),(-84,106,13),30),
   'd5':((-264,318,30),(-279,309,26),(-321,217,12),(-324,220,12),29),
   'v25':((-481,-37,29),(-475,-40,25),(-418,2,12),(-415,2,12),25),
   'qx':((-139,55,24),(-151,55,20),(-166,119,8),(-172,119,8),24),
   'v33':((11.6,202,7.6),(14.6,206,6.9),(45,249,5.3),(46,252,6.3),21),
   'v28':((-402,-56.82,2.21),(-394,-56.82,2.24),(-389,-61.15,3.17),(-383,-62,3.18),20)}
  if r['id'] in new41:
   p,q,u,v,lens=new41[r['id']]
   r.update(p=p,q=q,u=u,v=v,lens=lens,source=0,padding=0,full=r['n'])
  if r['num'] in (18,32,98):r['source']=0
physicalcount=len(cameras)
anchors={r['original']:r['num'] for r in table if r['original']}
pairs36=[anchors[i] for i in (4,33,64,68)]
assert len(table)+4==len(cameras) and sum(r['n'] for r in cameras)==total
if __name__=='__main__':
 print(total,hg,total-hg,len(table),len(cameras),'reuse',sum(r['n'] for r in table if r['source']),'render',sum(r['n'] for r in table if not r['source']))
 print(pairs36,physicalsplit,len(cameras)-physicalsplit)
 (root/'review/shotlist.json').write_text(json.dumps(sorted(cameras,key=lambda r:r['start']),ensure_ascii=False,indent=1),'utf8')
