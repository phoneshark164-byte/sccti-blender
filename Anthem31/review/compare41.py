"""Generate the local evidence viewer from the two Blender scenes. No captured video is mixed into the film."""
import sys,json,html
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'src'))
from guide import read_rows
from conform import cameras
from PIL import Image
elev={r['img'].split('.')[0]:r for r in read_rows()}
links="""48 48 48 20 20 20 20 20 20 20
19 10 11 12 12 13 18 15 16 17 16
21 21 40 22 22 42 42 23 23 39 31 30 30 30 32 24
28 44 28 27 27 50 45 45 25 25 25 38 19 20 20
48 48 31 30 40 40 40 30 30 20 20 20 25 20 23 23 31 31 30
05 25 25 48 48 30 30 25 01 19 46 47 01 02 03 04 05 26 26
07 06 08 09 29 25 25 25 38 25 49 20
12 05 05 05 05 01 02 02 03 13 11 07 09 15 06 14 06 04 05""".split()
assert len(links)==121
def ref(n):
    code=('J' if n==72 or n>=103 else 'H')+links[n-1]
    if n in (1,2,3,22,23,25,26,102):return '南门与低路 · 第 42 轮','南门下层对照.html',code
    if n in (73,74,79,100):return '二期场地围网','https://jjbgs.sccc.edu.cn/info/1032/3625.htm',code
    if n in (46,65,96):return '运动场与看台','https://www.sccc.edu.cn/info/1391/85421.htm',code
    if n==119:return '酒谷湖操场','https://www.sccc.edu.cn/info/1411/88761.htm',code
    if n in (4,5,6,7,62,63,64,81,102):return '航拍 00′13″ 和 00′19″','https://www.douyin.com/video/7528014336875334963',code
    if n in (9,10,52,66):return '校庆剧场','https://cbgc.scol.com.cn/news/4433143',code
    if n in (97,99):return '馆前航拍 00′22″–00′31″','https://www.douyin.com/video/7680008706817297706',code
    if n in (84,85,86,87,88):return '宿舍外观 00′03″ 和 00′22″','https://www.douyin.com/video/7528014336875334963',code
    t,url=next(((a,b) for a,b in elev[code]['refs'] if b.startswith('https:')),('核对记录','../逐层核对.html#'+code))
    return t,url,code
p=root/'review';v='41d'
for name in ['aerial40','aerial'+v,'south'+v,'islands'+v,'reference']:
    assert (p/'bridge41'/(name+('.png' if name=='reference' else '.jpg'))).is_file(),name
e=html.escape
page="""<!DOCTYPE html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>校景复核 · 41</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#141f22;color:#ebefe8;font:16px/1.78 system-ui,"Microsoft YaHei",sans-serif}main{width:min(1430px,94%);margin:auto;padding:35px 0 120px}a{color:#a6ddd0;text-decoration:none}a:hover{text-decoration:underline}
nav{display:flex;gap:20px;flex-wrap:wrap}h1{font:600 clamp(28px,4vw,56px) 'SimSun',serif;letter-spacing:.06em;margin:.6em 0}h2{margin-top:52px}p,small{color:#c1cecc}p{max-width:960px}figure{margin:0}img{display:block;width:100%;border-radius:4px}figcaption{margin:.3em 0 1em;color:#d8c394}section{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.row{padding:18px 0;border-top:1px solid #3b4e53;scroll-margin:70px}.row h3{font-size:19px;margin:0 0 9px}strong{color:#ecc890;font-weight:500}.row span{color:#9badaa;margin-left:1em;font-size:14px}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.row a{display:inline-block;margin-right:18px}.grid a{margin:0}.find{position:sticky;top:0;padding:10px 0;display:flex;gap:15px;align-items:center;background:#141f22;z-index:3}input{background:#263b40;border:1px solid #5c8179;color:white;font-size:16px;border-radius:6px;padding:.7em;width:min(400px,68%)}.row:target{background:#233638}button{background:#b9e3d4;border:none;color:#132728;padding:.7em 1em;border-radius:5px;cursor:pointer}
@media(max-width:750px){section{grid-template-columns:1fr}.grid{gap:3px}.row h3{font-size:16px}}
</style><main><nav><strong>SCCTI　 /　 41</strong><a href="../逐层核对.html">分楼层查看</a><a href="../镜头索引.html">校歌片索引</a><a href="#gym">体育馆草坪</a><a href="#shots">逐镜试拍</a></nav>
<h1>从同心桥到博雅礼堂</h1><p>左侧取自委托方圈出的实景，右侧是 Blender 三维复拍。按道路交点、桥面和环线拟合机位。视角和场地尺寸均为估算，画面可点击放大。试拍图未经成片调色。</p>
<section>"""
def pic(f,lab):
    assert (p/f).exists(),f
    return f'<figure><a href="{f}" target="_blank"><img src="{f}" alt="{lab}"></a><figcaption>{lab}</figcaption></figure>'
page+=pic('bridge41/reference.png','实拍　·　桥下路、双岛及两条分叉梯道')+pic('bridge41/aerial'+v+'.jpg','41　·　调整礼堂轴向、横台和北岸落脚点')
page+=pic('bridge41/aerial40.jpg','40　·　东梯过于贴近礼堂，双岛及落脚铺地偏小')+pic('bridge41/islands'+v+'.jpg','41　·　从正上方检查双岛、丁字口和两侧梯道')
page+=pic('bridge41/south'+v+'.jpg','41　·　由南向北复看礼堂、环路与 L 区阶梯')+pic('roads/arc41c.jpg','41　·　低机位检查路面与礼堂金字')
page+='''</section><p>可对照<a href="https://www.douyin.com/video/7528014336875334963">一期航拍 00′13″、00′19″</a>及<a href="https://www.douyin.com/video/7680008706817297706">长航拍 02′05″、02′21″、04′14″</a>。环路、桥下道路、南岸横路及两条梯道沿九条线取样。几何检查只说明模型中的通行情况。航拍所见粉白线状物用途不明，未当作永久设施。湖色、岸形、铺地分缝、植被、楼距及礼堂机房仍有差异。</p>
<h2 id="gym">体育馆前的彩色装置</h2><p><a href="Gym_4K_41.mp4">播放 4K 无声试片</a>　<a href="../模型全景.html#H14">在草坪前转动视角</a></p><p>实际位置在北门内道路东侧，介于绿篱和两片球场之间。<a href="https://www.douyin.com/video/7528014336875334963">短航拍 00′00″、00′06″、00′08″</a>及<a href="https://www.douyin.com/video/7680008706817297706">长航拍 00′22″、00′26″、00′31″</a>支持位置及大体色块。人数、动作、材料与尺寸待近照确认。下图是五片独立造型的示意，未添加活动人物。</p><section>'''
page+=pic('roads/runners'+v+'.jpg','临路侧　·　橙、红、蓝、青、黄五片暂定轮廓')+pic('roads/tennis'+v+'.jpg','俯看　·　两片带围网球场、折线铺地和篮球区')
page+=pic('roads/gymdoor'+v+'.jpg','长立面　·　窗塔、入口和水平遮阳')+pic('roads/gym'+v+'.jpg','斜侧　·　短面竖百叶，泳池位于主馆侧后方')
page+='''</section><h2 id="shots">逐镜试拍与资料入口</h2><p><a href="南门下层对照.html">第 42 轮 · 南门下穿道路</a>　南门及周边镜头已更新，横台、体育馆的第 41 轮对照留作历史记录。</p><p>121 章中有四章分长焦和广角两镜。按剪辑顺序列出 125 组首、中、尾帧，共 375 张。章节号与帧号均从 1 起算。资料链接标出可比对的区域，有些只能证明功能或邻接关系。图册逐层列出证据缺口。空镜只拍宿舍外部和露天院落。</p>
<div class="find"><input id="filter" type="search" placeholder="按楼名、镜号或 H25 检索" aria-label="筛选试拍"><button id="reset">全部</button><small id="count">125 镜</small></div>'''
seen=set()
for s in sorted(cameras,key=lambda r:r['start']):
    n=s['num'];title=e(s['title']);t,url,code=ref(n)
    frames=[s['start']+k+1 for k in (0,s['n']//2,s['n']-1)]
    loc=str(n) if n not in seen else str(n)+'w';seen.add(n)
    page+=f'<div class="row" id="c{loc}"><h3><strong>{n:03}</strong>　{title}<span>{s["lens"]:g} mm　{frames[0]} — {frames[-1]}</span></h3><div class="grid">'
    for fr in frames:
        f='camera41/%04d.jpg'%fr
        with Image.open(p/f) as im:assert im.width>600;im.verify()
        page+=f'<a target="_blank" href="{f}"><img loading="lazy" src="{f}" alt="第 {fr} 帧" width="844" height="475" style="height:auto"></a>'
    page+=f'</div><a href="../逐层核对.html#{code}" target="_blank">{code}　{e(elev[code]["name"])}</a><a target="_blank" href="{e(url)}">{e(t)} ↗</a><a href="../镜头索引.html#{n}">镜头说明</a></div>'
assert len(seen)==121
page+="""
<script>const input=document.querySelector('#filter');function run(){let n=0;for(let el of document.querySelectorAll('.row')){el.hidden=!el.textContent.toLowerCase().includes(input.value.toLowerCase().trim());if(!el.hidden)n++}document.querySelector('#count').textContent=n+' 镜'}input.oninput=run;document.querySelector('#reset').onclick=()=>{input.value='';run()};</script></main></html>"""
(p/'现场对照41.html').write_text(page,'utf8')
print('VERIFIED',len(seen),'chapters',len(cameras)*3,'camera samples')

