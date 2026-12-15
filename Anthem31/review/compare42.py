"""Compile a portable before/after page from matched Blender cameras."""
from pathlib import Path
import json
from PIL import Image
p=Path(__file__).resolve().parent
a=json.loads((p/'low42d.json').read_bytes())
assert a['clear'] and all(not i['ray_limits_reached'] for i in a['paths'].values())
pts=sum(i['stations'] for i in a['paths'].values())
def image(name,title):
    fn='south42/'+name+('.png' if name=='marked' else '.jpg')
    with Image.open(p/fn) as im:im.verify()
    return f'<figure><a href="{fn}"><img loading="lazy" src="{fn}" alt="{title}"></a><figcaption>{title}</figcaption></figure>'
out="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>护国校区 • 南门下穿道路</title>
<style>*{box-sizing:border-box}body{margin:auto;padding:4vw 5vw 7vw;max-width:1500px;background:#f4f3ef;color:#142d31;font:16px/1.75 system-ui,'Microsoft YaHei',sans-serif}a{color:#126863;text-underline-offset:4px}nav{display:flex;flex-wrap:wrap;gap:1.5em;margin:16px 0}b,small{color:#826128;letter-spacing:.1em}h1,h2{line-height:1.3}h1{font-size:clamp(28px,4.2vw,60px);letter-spacing:-.02em;margin:.4em 0}h2{margin-top:2.1em;font-size:clamp(22px,2vw,32px)}p{max-width:56em}section{display:grid;grid-template-columns:1fr 1fr;gap:1.5rem}figure{margin:0}img{width:100%;display:block;background:#deded6}figcaption{font-size:14px;color:#405451;padding:.42em 0}.pair img{aspect-ratio:16/9;object-fit:contain}.n{font-size:1.2em}aside{border-top:1px solid #9eaaa5;margin-top:38px;padding-top:22px}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #cad3ce;padding:10px 0;text-align:left}summary{cursor:pointer}@media(max-width:740px){section{grid-template-columns:1fr;gap:8px}nav{gap:.8em}td,th{font-size:.84em}}</style>
<main><small>四川化工职业技术学院　 /　护国校区　 /　42</small>
<h1>南门两侧，车道从桥下穿过</h1>
<p class="n">从同心湖回望，沿湖环路分出两条弯道，分别绕过绿地，沿三角草坪下方前行。东侧车道穿过勤学楼引桥下方，西侧车道穿过图书馆引桥下方。两条路都没有接上门楼前的高台。</p>
<nav><a href="#pair">同机位前后对照</a><a href="South42_4K.mp4">4K 拉远试拍</a><a href="#test">通行检查</a><a href="../模型全景.html#H15">桥下环视</a><a href="../模型全景.html#H16">校内回望</a><a href="../镜头索引.html#102">正片第 102 章</a></nav>"""
out+=image('inside42d','从校园内看向南门　·　重拍的第 102 章起始机位，画面左边是勤学楼方向。')
out+='''<h2>航拍中的定位依据</h2><p><a href="https://www.douyin.com/video/7528014336875334963">护国校区航拍</a>开头俯拍的右边是护国大道。先找横桥，再看低路在它的另一侧重新出现。第 1 秒能看到横桥下的阴影和桥墩。第 10 至 14 秒可看西侧台地。<a href="https://jjbgs.sccc.edu.cn/info/1032/1055.htm">校方建设期航拍</a>还可辨出施工中的桥板和两侧丁字口。</p><nav><a href="南门航拍判读42.md">定位记录及像素坐标</a><a href="https://www.douyin.com/video/7680008706817297706">长航拍 02′21″、04′14″</a></nav>'''
out+='<section>'+image('refplane','航拍首帧局部　·　护国大道在右侧，环路在左侧。')+image('vertical42d','Blender 正投影　·　以环路、桥、校界和两个丁字口为对照点。')+image('refair','航拍约第 1.2 秒　·　从校内朝南。')+image('drone242d','Blender 斜俯视　·　两条深色低路穿过亮色引桥后重新出现。')+'</section>'
out+='<p>两帧航拍局部取自上方链接中的一期航拍，仅用来核对模型。模型与实景的桥面宽度、路弯和两侧楼间距仍有偏差。校门外的建筑、场地没有按航拍复原。</p>'
out+='<section>'+image('marked','反馈截图　·　红框中是第 41 轮误建的坡道。')+image('gate42d','修订后　·　上层保留步行铺地、草坪、雕塑和升旗台。')+'</section>'
out+='<h2 id="pair">同机位对照</h2><p>每一对图均使用相同的相机位置、目标点和焦距。点击图片可查看原图。旧图留作核对，工程只包含修订后的道路。</p>'
for f,t in [('gate','南门向北'),('reverse','同心桥向南'),('east','勤学楼侧'),('west','图书馆侧'),('plan','俯视两翼'),('fromlake','湖上斜视'),('front','门外高位')]:
    out+='<section class="pair">'+image(f+'41',t+'　·　修订前')+image(f+'42d',t+'　·　修订后')+'</section>'
out+='<h2>沿下层车道看</h2><section>'
for n,t in [('drive','东侧接近引桥　·　检查梁底、挡墙和墩位'),('under','西侧回望校内　·　弯道与桥面分层'),('edge','南侧丁字口　·　和护国大道之间留有围界，路端为估计'),('pocket','同心桥南端　·　低处停放的车辆与支撑按航拍示意')]:
    out+=image(n+'42d',t)
out+='</section><h2 id="test">通行检查</h2>'
out+=f'<p>每段道路沿横断面取九条线，纵向采样间距不超过 10 厘米。共检查 {pts:,} 个点，核对路面连续性，同时检查路面上方 4.5 米内的障碍。表内长度和净空取自模型，不能作为实地测量数据。</p>'
out+='<table><tr><th>位置</th><th>曲线长度</th><th>采样点</th><th>最低上跨净空</th><th>检查</th></tr>'
for n,d in a['paths'].items():
    h=d['overhead_min_m']
    out+='<tr>'+''.join('<td>'+v+'</td>' for v in [n,format(d['axis_m'],'.1f')+' 米',format(d['stations'],','),format(h,'.2f')+' 米' if h else '无上跨构件','通过' if d['status']=='clear' else '待修'])+'</tr>'
out+='''</table><aside><b>仍待核实</b><p>现场照片没有给出标高、断面或桥墩间距。两端各自的短横路按可见范围收止，遮挡区内是否另有地下连通道仍不明确。本轮未把它们画成通往护国大道的通道。草坡、种植、挡墙和停放车辆的细部按比例推定。</p>
<nav><a href="low42a.json">初次冲突</a><a href="low42d.json">下层复检</a><a href="section42.json">上层引桥</a><a href="ring42d.json">湖边环路</a><a href="现场对照41.html#shots">完整试拍索引</a></nav></aside></main></html>'''
(p/'南门下层对照.html').write_text(out,'utf8')
print('South road image links verified',pts)

