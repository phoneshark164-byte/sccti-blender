"""Subtitles checked against local six-frame-per-second reference strips and the original stereo mix."""
# 1-based sample numbers. Each endpoint is exclusive. No time stretching.
chorus=[
 '爱我的 每个坚定和迷惘 青春无恙',
 '爱我的 每个冲动和思量 依然滚烫',
 '爱我的 每个成功和跌宕 教泽绵长',
 '爱我的 未来现在与过往 初心不忘']
sheet=[
 (128,174,'蜀韵悠悠 酒城流芳'),
 (179,222,'化工学府 情润两江'),
 (225,249,'感念筚路蓝缕'),
 (252,273,'知味沐露沾霜'),
 (275,323,'薪火相传 接力守望 桃李芬芳'),
 (326,373,'香樟树下 惟实励新 不负寒窗'),
 (375,433,'红军楼上 笃行致远 不息自强'),
 (435,481,chorus[0]),(484,530,chorus[1]),(533,579,chorus[2]),(582,634,chorus[3]),
 (725,773,'碧水漾漾 菁菁学堂'),
 (777,821,'臻心育材 匠心筑梁'),
 (821,845,'子衿志鸣朝阳'),
 (846,868,'韶华淬火成钢'),
 (869,921,'强国梦 育大国工匠 眺望远方'),
 (923,971,'勤学乐学 立志立德 笔墨沉香'),
 (974,1029,'党建引航 德技并修 共谱华章'),
 (1031,1079,chorus[0]),(1081,1129,chorus[1]),(1131,1177,chorus[2]),(1181,1229,chorus[3]),
 (1236,1264,'化作光芒')]
# Bar attacks for the quick choral responses. A restrained sweep of warm white follows the voice.
attacks={326:[54.23,56.30,58.88],375:[62.52,64.59,67.17],
         923:[153.92,155.99,158.57],974:[162.21,164.28,166.86]}
# Entrance of the first and second half-lines in the 2023 anniversary MV.
# The horizontal strokes and visual indent are retained, with no history cards.
rap=[
 (133.56,134.66,'她诞生于','一九五三'),
 (135.96,136.87,'“一五”计划','民族振兴的开端'),
 (138.51,139.80,'百废待兴','开启工业化的梦想'),
 (141.62,142.71,'迎着时代浪花','扬起风帆'),
 (143.93,145.23,'几十年的风霜','几代人的沧桑'),
 (146.87,148.01,'撑起西部化工','职教育苗温床'),
 (149.54,150.58,'续启新章','她也变了模样'),
 (152.34,153.20,'播下种子','智美之花遍地绽放'),
 (154.85,156.16,'或许是春风路过','偶然洒了颜料'),
 (157.53,158.91,'云朵飘过她的上空','揽尽全貌'),
 (160.32,161.31,'花丛环抱的','同心湖和林间小道'),
 (162.95,163.88,'博毅操场的','同学们在练习跑跳'),
 (165.31,166.35,'学长的介绍','声情并茂'),
 (167.43,168.34,'有化工医药','智能制造'),
 (169.24,170.61,'数字经济、食品饮料','物流经贸'),
 (171.66,172.57,'开设N个专业','满足市场需要'),
 (173.66,174.57,'多个产业学院','培养骨干持续深造'),
 (176.14,177.36,'漫步酒谷湖','守望五谷熟'),
 (178.87,180.11,'她在追梦路上','没有休止符'),
 (181.60,183.28,'踔厉奋发 毅勇前行','把劲鼓足'),
 (184.40,185.59,'十万学子','来绘蓝图'),
 (187.12,189.87,'分子原子聚合在一起','护国青春燃烧在一起'),
 (192.37,195.07,'酿造奇迹创大国利器','化作光芒 润泽天与地')]
styles=r"""Style: Lyric,KaiTi,54,&H00F5FCFF,&H00FFFFFF,&H52161A13,&H7910100E,-1,0,0,0,100,100,2,0,1,1.32,1.35,5,0,0,0,1
Style: Verse,Microsoft YaHei,50,&H00F9FCFF,&H00FFFFFF,&H6A181610,&H6A12100A,-1,-1,0,0,100,100,2,0,1,1.25,2,4,0,0,0,1
"""
def stamp(t):
 t=round(t*1000)
 return f'{t//3600000:02}:{t//60000%60:02}:{t//1000%60:02},{t%1000:03}'
def write(root,line):
 cues=[]
 for i,j,s in sheet:
  shift=.012 if i<700 else 89.972
  a,b=(i-1)/6+shift,(j-1)/6+shift
  text=s
  if i in attacks:
   parts=[]
   for group,t in zip(s.split(),attacks[i]):
    start=max(0,round((t+shift-a)*1000)-45)
    end=start+125
    parts.append(fr'{{\1c&HDFEBED&\t({start},{end},\1c&H91E4FF&)\t({start+1000},{start+1320},\1c&HF5FCFF&)}}'+group)
   text=' '.join(parts)
  line(a,b,'Lyric',r'\pos(960,984)\fad(195,200)\blur0.42',text,5)
  cues.append((a,b,s))
 for k,(a,t,p,q) in enumerate(rap):
  b=rap[k+1][0] if k+1<len(rap) else 197.32
  assert a<t<b-.42
  cues.append((a,b,p+'\n'+q))
  # Two-step reading, with the answer appearing slightly ahead of its downbeat.
  line(a,b,'Verse',r'\move(117,904,128,904,0,135)\fad(80,78)\blur0.38',p,5)
  line(t-.19,b,'Verse',r'\move(190,973,201,973,0,125)\fad(70,78)\blur0.38',q,5)
  line(t-.19,b,'Bar',r'\pos(132,974)\1c&H91E4FF&\fad(85,90)\p1','m 0 0 l 46 0 45 4 -1 4',4)
 for a,b,y in [(20.75,106.0,983),(133.28,197.63,914),(210.28,300.63,983)]:
  line(a,b,'Bar',fr'\pos(-310,{y})\1c&H181510&\1a&H9E&\blur64\fad(340,370)\p1','m 0 0 l 2540 0 2540 360 0 360',0)
 rec=[];prev=0
 for num,(a,b,text) in enumerate(sorted(cues),1):
  assert prev<=a<b<=306.36 and '学校' not in text and '专科' not in text
  rec.append(f'{num}\n{stamp(a)} --> {stamp(b)}\n{text}\n')
  prev=b
 assert len(rec)==46
 (root/'校歌字幕.srt').write_text('\n'.join(rec),encoding='utf-8-sig',newline='\r\n')
