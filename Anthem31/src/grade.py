"""Titles and colour treatment in the final BT.709 conform. Only the edited 3D footage and the school song."""
from conform import *
import captions
from pathlib import Path
head="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,STZhongsong,110,&H00F5FAFF,&H00FFFFFF,&H80252B1F,&H88212417,0,0,0,0,100,100,22,0,1,0,2,5,0,0,0,1
Style: Small,Microsoft YaHei,30,&H00F5FAFF,&H00FFFFFF,&H80252B1F,&H74212417,0,0,0,0,100,100,6,0,1,0,1,5,0,0,0,1
Style: Place,Microsoft YaHei,38,&H00FAFCFF,&H00FFFFFF,&Ha6192721,&H50211C12,-1,0,0,0,100,100,2,0,1,0,1,4,0,0,0,1
Style: Bar,Microsoft YaHei,26,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
head=head.replace('[Events]',captions.styles+'\n[Events]')
def time(x):
 cs=round(x*100)
 return f'0:{cs//6000:02}:{cs//100%60:02}.{cs%100:02}'
def line(a,b,sty,tag,s,layer=2):
 global head
 head+='Dialogue: '+str(layer)+','+time(a)+','+time(b)+','+sty+',,0,0,0,,{'+tag+'}'+s+'\n'
def rect(a,b,x,y,w,h,color,fade,layer=1):
 line(a,b,'Bar',fr'\pos({x},{y})\fad({fade})\1c&H{color[-6:]}&\1a&H{color[:2]}&\p1',f'm 0 0 l {w} 0 {w} {h} 0 {h}',layer)
meta=';FFMETADATA1\ntitle=化作光芒 · 四川化工职业技术学院双校区三维漫游\n'
for r in table:
 a,b=r['start']/24,(r['start']+r['n'])/24
 title=r['title'];n=r['num']
 meta+=f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(a*1000)}\nEND={round(b*1000)}\ntitle={title}\n"
 if n in (1,len(table)):
  last=n>1
  a+=.18 if not last else .68;b-=.31
  rect(a,b,0,0,1920,1080,'951D2311','810,600')
  t=a+.62 if not last else a+.2
  line(t,b,'Main',r'\pos(968,486)\fad(570,500)'+(r'\fs67\fsp9' if last else ''),'四川化工职业技术学院' if last else '化作光芒')
  rect(t+.28,b,871,578,178,3,'0067D3EE','510,560',2)
  line(t+.55,b,'Small',r'\pos(964,641)\fad(500,550)','校歌《化作光芒》    /    三维漫游' if last else '四川化工职业技术学院    /    护国 · 酒谷湖')
  continue
 # Place names and project status stay available in chapters and the offline index.
captions.write(root,line)
(root/'titles.ass').write_text(head,'utf8')
(root/'chapters.txt').write_text(meta,'utf8')
def correct(gamma,ids):
 rows=[r for r in table if r['id'] in ids]
 t='+'.join(f"between(n,{r['start']},{r['start']+r['n']-1})" for r in rows)
 return f",eq=gamma={gamma}:enable='{t}'"
# Darker north-facing glazing gets a small lift. Preserve highlights on the lecture hall floors.
filters="scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,eq=contrast=1.025:saturation=1.046:gamma=1.025"
filters+=correct(1.24,['v28','v29','health','park'])
filters+=correct(1.115,['d5','v11','bg','bd','create','yi','qx','north','ri01','ri02','ri06','ri07','ri09','rb10','rc08'])
filters+=correct(.94,['hg8','hg14','v24','desk'])
filters+=f",unsharp=5:5:0.20:3:3:0,ass=titles.ass,fade=t=in:st=0:d=.86,fade=t=out:st=304.77:d=1.48".replace('d=.86','d=0.86')

