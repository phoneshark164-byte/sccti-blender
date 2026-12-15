"""Small location captions in native 4K and centred opening/closing cards."""
from cut import *
head="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,STZhongsong,110,&H00F9FBFF,&H00FFFFFF,&H5010241C,&H62212417,0,0,0,0,100,100,20,0,1,0,2,5,0,0,0,1
Style: Small,Microsoft YaHei,30,&H00F5FAFF,&H00FFFFFF,&H6A12251C,&H74212417,0,0,0,0,100,100,6,0,1,0,1,5,0,0,0,1
Style: Place,Microsoft YaHei,36,&H00FBFBFD,&H00FFFFFF,&Haa192721,&H8515281B,-1,0,0,0,100,100,3,0,1,0.4,1,4,0,0,0,1
Style: Bar,Microsoft YaHei,26,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def time(x):return f'0:{int(x//60):02}:{x%60:05.2f}'
def overlay(a,b,style,tag,txt,layer=2):
 global head
 head+='Dialogue: '+str(layer)+','+time(a)+','+time(b)+','+style+',,0,0,0,,{'+tag+'}'+txt+'\n'
def rect(a,b,x,y,w,h,color,fade,layer=1):
 overlay(a,b,'Bar',fr'\pos({x},{y})\fad({fade})\1c&H{color[-6:]}&\1a&H{color[:2]}&\p1',f'm 0 0 l {w} 0 {w} {h} 0 {h}',layer)
for i,(t,name,d,src) in enumerate(ranges):
 if i in (0,len(ranges)-1):
  a=t+.16;b=t+d-.32
  rect(a,b,0,0,1920,1080,'881E2410','710,760')
  overlay(a,b,'Main',r'\pos(968,489)\fad(850,720)'+(r'\fs64\fsp8' if i else ''),'四川化工职业技术学院' if i else '同心湖畔')
  rect(a+.22,b,878,573,164,3,'0065C9ED','650,720',2)
  overlay(a+.41,b,'Small',r'\pos(963,636)\fad(620,720)','护国  ·  酒谷湖     /     三维重建' if i else '四川化工职业技术学院    /    双校区三维漫游')
  continue
 if i+1 in (5,6,7,10,22,26,37):continue
 title={2:'护国校区南门',4:'同心桥',11:'博学楼',12:'博学楼 · 理论教室',21:'管廊与平台',25:'一期学生宿舍',30:'西门',38:'酒谷湖校区南门'}.get(i+1,name)
 a=t+.22;b=t+d-.24
 w=round(sum(40 if ord(ch)>255 else 17 for ch in title))+64
 rect(a,b,94,882,w,84,'582E3521','265,294')
 rect(a,b,94,882,5,84,'006ACDF3','270,290')
 overlay(a,b,'Place',r'\pos(123,922)\fad(325,309)',title)
Path(__file__).resolve().parents[1].joinpath('titles.ass').write_text(head,'utf8')

