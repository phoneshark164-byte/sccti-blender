"""Offline, self-contained journal UI. All media references are relative to this project."""
from pathlib import Path
import ast,html,json
root=Path(__file__).resolve().parents[1]
from cut import seq as shots
pairs=[
('建筑体量','pass26/0697.jpg','pass26/0889.jpg','早期试渲中入口藏在湖边，屋顶有重叠面。调整礼堂的入口朝向，增加金属肋、台阶和雨棚。由桥上和草坪侧观察。'),
('实训装置','stills/works.jpg','stills/valve.jpg','梳理钢架遮挡，补充法兰、阀组、保温管段、平台和局部锈蚀。设备内构及走向依据外观推定。'),
('酒谷湖单独建模','stills/jdoor.jpg','stills/jview.jpg','处理交叉路面闪烁，区分食堂与教学楼屋顶，拉开门头和校牌距离。保持独立工程、独立坐标与独立时间线。'),
('酒店前厅','stills/hall4.jpg','stills/hall6.jpg','修正斜看玻璃时一层过暗的问题，加入前台、座椅、灯具和可见的室内纵深。补拍酒店背面的人工文印中心。'),
('同心桥断面','stills/below.jpg','stills/bridge.jpg','依据校方照片与航拍重建上层双翼、分段踏步、北横台和外分的两臂。车行桥从长孔下通过。桥侧与桥下另有复核视角。'),
('草坪与国旗','pass26/0325.jpg','stills/lawn.jpg','移走礼堂前误放的旗台，在桥轴线延长线上的草坪边缘安放白字红心。旗台和化院之睛分置于南门台地，湖水调至带有灰绿反射的色调。'),
('礼堂正面','pass26/0889.jpg','stills/hall0.jpg','调整弧形立面与大屏位置，此轮测试红色入口框，随后根据实拍取消。压入东侧草坪边缘，增加草尖、白色矮栏、彩色路面线与绿篱。'),
('两处跑道','stills/stad.jpg','stills/east.jpg','保留西侧原有红跑道，把二期外圈修正为蓝色，两个半圆区保留红色，内场使用深浅绿条纹。影片在 126 秒和 141 秒分别取景。'),
('西门步行口','pass26/2917.jpg','stills/opposite.jpg','由人行道往校内看，再反打过街位置。校名石在中间，行人从两侧经过。'),
('西门正面','stills/street.jpg','stills/west.jpg','从街对面检查红字校名、1 号宿舍山墙、侧边值班室和弧形顶棚。增加灌木、信号灯及岗亭细窗，扩大取景范围。'),
('桥下快递','pass26/2845.jpg','stills/parcel.jpg','调整商业街标高后发现物流招牌错位。把蓝色招牌、红色底线与灰柱之间的服务区重新对齐，补出货架、笼车和收件柜台。'),
('廊桥步行道','pass26/2953.jpg','pass26/3024.jpg','镜头沿西门向校内移动。机位顺着校内步行铺装向东推进，检查与两侧宿舍和下部商业街的高差。')]
pairs += [
('一期宿舍','stills/courtyard.jpg','stills/dorm.jpg','校准六层和 3.6 米层高。修正通长白阳台、假楼梯窗、裸露平顶和过宽的山墙开窗，改为成对凹阳台、窄小窗、灰蓝坡顶与浅色连接段。'),
('博学楼 E、F','pass26/1177.jpg','stills/study.jpg','校方正照可辨中央挑空层和折返梯。对齐北侧跨度，首层按 5.8 米，二至五层各 4.5 米。对照时左右画面机位略有不同。'),
('博学楼 D','pass26/1081.jpg','stills/dwing.jpg','根据乒乓台后方实拍把折角改成连续弧面，按五层重建窗带及红砖端墙。'),
('日照与幕墙','pass26/1177.jpg','pass26/1273.jpg','测试三档北侧漫射补光。保留窗洞阴影和砖缝，压低屋顶红字高光。'),
('酒店','pass26/2293.jpg','stills/hotel.jpg','定位校方正面六层结构，改建镂空冠部、客房白色竖肋和底层门厅。'),
('西门外人行道','stills/opposite.jpg','stills/street.jpg','西门对面保留人行道、盲道、树木和过街标线。两个角度检查行人视线。'),
('图书馆','pass26/1369.jpg','stills/library.jpg','由对称方楼改为弯曲的高低翼，连廊下留出通道。'),
('西门廊桥','pass26/2989.jpg','stills/shops.jpg','将高架面改为步行铺地。调整下方树冠与招牌标高，消除叶片穿出桥面的情况。'),
('实训基地','pass26/2053.jpg','pass26/2149.jpg','二期总图和简报显示单层钢屋架与室内设备。改造原露天模拟场，管廊、储罐和蓝框设备移入厂房，切到同一项目的内部观察。'),
('二期规划','stills/construction.jpg','stills/works.jpg','依基建办总图与现场图重建折翼、局部两层、四层连桥及五层主体。以在建阶段表达。'),
('酒谷湖总图','stills/jdoor.jpg','stills/jview.jpg','按两次相反方向的航拍重排楼群、广场、红色运动场和南北高差。'),
('酒谷湖主轴','stills/jview.jpg','stills/jstudy.jpg','从南侧看向醇和楼，校准橙色屏风、屋顶字、树列和广场。'),
('酒谷湖公寓','stills/jpond.jpg','stills/jstudy.jpg','原庭院机位对应地段按新航拍重新排布，改拍公寓，核对六层凹窗、橙框和 3A 字样。')]
pairs+=[
('勤学楼','pass26/1561.jpg','stills/qin.jpg','按四层高翼、三层低翼重新组织曲面与第三层窗廊，入口保留通道。'),
('运动场','pass26/3421.jpg','stills/east.jpg','将二期大灯移到跑道外，保留蓝色道面和两端红区。'),
('体育馆','pass26/3145.jpg','stills/gym.jpg','对照校方照片区分长面的水平遮阳与短面的竖向百叶。机位改到侧前方，能同时读到馆名和两种立面。'),
('乐学楼','pass26/1753.jpg','stills/le.jpg','斜向复拍端墙竖字和窗列。乐学楼在实拍中被前方翼楼遮挡，暂未确认完整楼体。')]
gallery='west 西门正面,street 从街对面斜看,opposite 西门内看过街通道,shops 分子市,parcel 物流中心,south 同心桥南望北,overhead 同心桥俯视,side 湖面侧视,below 下层车行桥,bridge 横台与分叉,lawn 草坪装置,eye 化院之睛,east 二期操场,aerial 护国校区,north 北门,study 博学楼,library 图书馆,dorm 宿舍,construction 规划体量,hotel 酒店门厅,print 文印中心,valve 实训阀组,jview 酒谷湖全景,jdoor 酒谷湖南门,jstudy 醇和楼中轴,jpond 公寓3A,jbrew 田径场与醇味苑,qin 勤学楼,gym 体育馆,stad 博毅看台,courtyard 宿舍内院,dwing 博学楼D区,resview 一期宿舍群,office 综合办公楼,le 乐学楼,yixiang 溢香园,qinxiang 沁香园,works 化工实训区,machines 工程实训中心,jblock 醇酿楼'.split(',')
pairs += [
('山墙窗列','stills/two.jpg','stills/three.jpg','比对 2、3 号山墙。调整两楼的楼号朝向和大小窗位置，保留各层砖墙分隔线。没有用同一块无窗墙替换五栋。'),
('礼堂内景','stills/hall1.jpg','stills/hall0.jpg','通过侧面和中轴检查红色座椅、蓝幕、舞台、台口灯光与屏幕反射。'),
('教学空间','stills/hg0.jpg','stills/hg2.jpg','校方实景支持博学楼理论教室的蓝色教学墙和浅色桌面。勤学楼阶梯教室的座席排数和色彩为推定。'),
('两处食堂','stills/hg4.jpg','stills/hg5.jpg','分开沁香园卡座与溢香园窗口，补灯管、桌椅、餐盘和柜台。菜单及布局不作实际依据。'),
('酒谷湖内景','stills/forum.jpg','stills/bar.jpg','按校方室内照片区分阶梯座位的两色排布和调酒操作台，补入柜台上方的吊灯与分格陈列架。'),
('宣传片剪辑','pass26/0073.jpg','stills/jview.jpg','从护国全景起幅，以酒谷湖全景收尾。补入学校公共内景，宿舍仅保留外观。中文配音、可切换字幕以及三条音轨均与 46 个章节同步。')]
gallery+='two 2号楼山墙,three 3号楼山墙,hall0 礼堂中轴,hall1 礼堂侧面,hall2 舞台回看,hall3 剧场前排,hall4 酒店大堂,hall5 前台细节,hall6 酒店背面,hg0 博学楼理论教室,hg1 图书馆自修区,hg2 勤学楼阶梯教室,hg3 乐学楼实训室,hg4 沁香园卡座,hg5 稻粱欢窗口,hg6 篮球场,hg7 游泳馆,stage 醇和楼报告厅,forum 三层阶梯讲堂,bar 醇酿楼调酒实操间,shelf 酒谷湖藏阅区,lobby 学生事务接待台'.split(',')
gallery+='hg8 勤学楼A107,hg9 博雅礼堂A211,hg10 图书馆三层书台,hg11 临窗阅览席'.split(',')
pairs.extend([
 ('校方总图重新落位','stills/aerial.jpg','stills/resview.jpg','以同心广场为原点重描路网及同心湖。按一期航拍确认教室翼楼、运动场长轴和西侧宿舍开口。导览图不能支持厘米级定位。'),
 ('图书馆 · 从原帖到改模','pass26/1465.jpg','stills/hg11.jpg','图书检索屏可辨三楼 A 区第三借阅区。参照视频 01:29 的侧窗、浅木桌、方凳及卷帘，收窄书架与长桌的间距，调低照度并补尽端窗。该座位实际楼层未证实。'),
 ('餐厅对照','pass26/2377.jpg','stills/hg5.jpg','参考 00:22 至 00:35 的供餐窗、蓝色座椅与木纹柱。片段剪辑不能证明全部画面连续位于同一层。'),
 ('体育空间对照','pass26/3337.jpg','stills/hg7.jpg','对照 00:36 泳池露天框架、沿边护网以及上层走廊。分道尺度为估计。')])
pairs.extend([
 ('乐学楼取景','pass27/1753.jpg','pass28/1753.jpg','第一次楼名靠近画外。重新调整焦距与起落点，沿端墙移动时保留红字和四层外窗。'),
 ('图书馆入口','pass26/1321.jpg','pass29/1321.jpg','初版起幅经过近处树冠，重新沿中轴进馆。'),
 ('分子市街面','pass26/2713.jpg','pass29/2713.jpg','将机位移到行道树与店铺之间。对深檐阴影作局部提亮。')])
pairs.extend([
 ('酒谷湖三楼讲堂','review/jg26-archive/forum.jpg','stills/forum.jpg','对照 00:34 及 01:29，调整阶梯高度、右侧连续踏步、木色墙面与格栅顶。上行楼板开口按视频估算。'),
 ('酒谷湖藏阅区','review/jg26-archive/shelf.jpg','stills/shelf.jpg','对照 00:40 至 01:15，沿窗增加高出光面地砖的木平台、栏杆和斜腿长桌，区分两所校区的阅览家具。')])
gallery+=['desk 三楼服务台与电梯','issue 自助借还机','hg12 博学楼8C206','hg13 答辩空间样板']
pairs.append(('博学楼机房与答辩室','stills/hg12.jpg','stills/hg13.jpg','校方试讲照片能定位至 8C206。另一组照片有蓝色工作台和书写白板，原帖列出四个答辩教室，画面未具体指明房号。'))
doc="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>同心湖畔 · 三维重建手记</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f3ec;color:#173431;font:16px/1.8 "Microsoft Yahei",sans-serif}main,header,footer{width:min(1250px,92%);margin:auto}header{padding:36px 0 18px}a{color:inherit;text-decoration-thickness:1px;text-underline-offset:5px}nav,.row{display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center}nav{font-size:14px;justify-content:space-between;border-bottom:1px solid #9cafaa;padding-bottom:14px}h1,h2{font-family:STSong,SimSun,serif;line-height:1.22;margin:0}h1{font-size:clamp(40px,6.8vw,94px);letter-spacing:.045em}h2{font-size:clamp(28px,3vw,48px);margin:12px 0 24px}p{max-width:52em;margin:12px 0;color:#395451}label,small,.k{font:600 13px/1.5 Consolas,monospace;color:#99512d;letter-spacing:.08em}section{padding:44px 0;border-bottom:1px solid #abb9b1}section:first-child{padding-top:18px}video,img{display:block;background:#142c2b;width:100%;aspect-ratio:16/9;object-fit:cover}video{margin:22px 0 15px}figure{margin:0}figcaption{font-size:14px;padding:7px 0}.three,.pair,.cuts{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.pair{grid-template-columns:1fr 1fr}.pair img{object-fit:contain}.cuts{grid-template-columns:repeat(auto-fit,minmax(225px,1fr));gap:3px}button{cursor:pointer;text-align:left;border:0;padding:12px 14px;color:inherit;background:#e6e9de;font:14px "Microsoft Yahei",sans-serif}button:hover,button.active{background:#194c47;color:white}button b{margin-right:10px;font:14px Consolas,monospace}#pick{display:flex;flex-wrap:wrap;gap:4px;margin:18px 0}#explain{font-size:17px;min-height:65px}.strip{display:flex;flex-wrap:wrap;gap:12px 27px;margin:20px 0}.strip a{font-size:15px}.brand{font-weight:bold}footer{padding:28px 0 70px}.three img{transition:filter .2s}.three a:hover img{filter:brightness(1.11)}@media(max-width:750px){.three{grid-template-columns:1fr 1fr}.pair{grid-template-columns:1fr}.cuts{grid-template-columns:1fr 1fr}button{padding:9px;font-size:13px}section{padding:29px 0}#explain{min-height:0}}
</style>
<header><nav><span class="brand">四川化工职业技术学院　/　三维重建手记</span><div class="row"><a href="逐层核对.html">逐层核对</a><a href="#cuts">镜头</a><a href="#revision">迭代</a><a href="#gallery">复拍</a><a href="#notes">依据</a></div></nav></header>
<main><section><div class="k">HUGUO　/　JIUGUHU　　　  UHD　24 FPS　192 SEC</div>
<h1>同心湖畔</h1>
<p>从高处看护国，沿同心桥走进课堂与车间，再到宿舍内院、西门廊桥和蓝色跑道。最后四十二秒，穿过酒谷湖南门，沿广场中轴走向醇和楼。</p>
<div class="strip"><a href="Tongxin_4K.mp4">打开 4K 影片 ↗</a><a href="Huguo.blend">护国工程 ↓</a><a href="Jiuguhu.blend">酒谷湖工程 ↓</a><a href="复拍与依据.md">工程说明与来源</a></div>
<video id="film" controls playsinline preload="metadata" poster="stills/bridge.jpg" src="Tongxin_4K.mp4"></video><div id="cuts" class="cuts">"""
t=0
for title,d,*_ in shots:
 doc+=f'<button data-start="{t}"><b>{t//60:02}∶{t%60:02}</b>{title.split(maxsplit=1)[1]}</button>'
 t+=d
doc+='''</div><p>选择镜头可定位播放。默认播放普通话解说，另有配乐与环境声、纯环境声两条音轨。支持切换的播放器也可以打开中文字幕。</p></section>
<section id="revision"><small>01　/　过程对照</small><h2>从结构检查到实景复核</h2><p>按主题查看每轮发现和修改。早期修改保留文字记录，配图统一取自按校方导览图重建的工程。对照图为不同视角或不同轮次的试渲图，分辨率有差异。点击图片打开原图。</p><div id="pick"></div><div class="pair">'''
for i in [0,1]:
 doc+=f'<figure><a id="a{i}" href="{pairs[12][i+1]}"><img id="i{i}" src="{pairs[12][i+1]}" alt="版本对比"></a><figcaption>{["视角 A","视角 B"][i]}　<span id="n{i}"></span></figcaption></figure>'
doc+='''</div><p id="explain"></p></section><section id="gallery"><small>02　/　补充机位</small><h2>从另一个方向看</h2><div class="three">'''
for item in gallery:
 name,label=item.split()
 doc+=f'<figure><a href="stills/{name}.jpg"><img src="stills/{name}.jpg" loading="lazy" alt="{label}"></a><figcaption>{label}</figcaption></figure>'
doc+='''</div></section>
<section id="notes"><small>03　/　资料与误差</small><h2>哪些细节有画面支持</h2>
<p><a href="https://www.douyin.com/video/7680087082832720576">取件路线</a>第 47–50 秒是西门正面依据，<a href="https://www.douyin.com/video/7630059511630722673">校内往外的照片</a>用于对照人行横道和中央隔离栏。右侧门楣文字、室内陈列、店名和坡度尚无足够资料。</p>
<p><a href="https://www.douyin.com/video/7560133517745720585">学校宣传片</a>约 3 秒、13 秒及 2 分 13 秒可核对 I ♥ 四川化院。<a href="https://www.douyin.com/video/7528014336875334963">护国校区航拍</a>用于复核双翼桥和跑道配色。没有采用视频帧作为场景贴片。</p>
<p><a href="https://www.douyin.com/video/7657196472089267519">图书馆介绍</a>在 00:54 显示三楼 A 区第三借阅区。<a href="https://www.douyin.com/video/7386604987566034226">雨天走访</a>可复核博学楼北立面、溢香园和体育设施。<a href="review/复核27.md">查看分段记录</a>。</p><p><a href="https://www.douyin.com/video/7654914198769850618">酒谷湖图书馆走访</a>约 00:23 可见三楼标牌和服务台，01:01 可见窗边阅览平台。</p><p>两份工程均以米建模。现有导览图、楼层资料和影像不足以支持全校一比一复测。酒谷湖楼位、校外山体和部分立面由视觉推定，室内为代表性功能区。近看仍有重复构件、简化植被和低采样带来的细节波动。</p>
<div class="strip"><a href="旁白.md">解说词</a><a href="review/rooms.md">学生公寓核查</a><a href="review/interior_hall.md">剧场和酒店</a><a href="review/interior_hg.md">护国室内</a><a href="review/interior_jg.md">酒谷湖室内</a><a href="review/academic.md">宿舍和博学楼</a><a href="review/architecture.md">建筑</a><a href="review/streets.md">街区</a><a href="review/industry.md">实训</a><a href="review/wine.md">酒谷湖</a><a href="review/Huguo.json">护国工程检查</a><a href="review/Jiuguhu.json">酒谷湖工程检查</a></div></section></main><footer>Blender 5.3　/　Cycles　·　3840 × 2160　·　4,608 帧</footer>
<script>
const pairs='''+json.dumps(pairs,ensure_ascii=False)+''';
const el=id=>document.getElementById(id), film=el('film'), cuts=[...document.querySelectorAll('#cuts button')];
cuts.forEach(b=>b.onclick=()=>{film.currentTime=+b.dataset.start;film.play().catch(()=>{});film.scrollIntoView({block:'center'})});
film.ontimeupdate=()=>cuts.forEach((b,i)=>b.classList.toggle('active',film.currentTime>=+b.dataset.start&&film.currentTime<+(cuts[i+1]?.dataset.start||193)));
pairs.forEach(([title,before,after,note],i)=>{
 const b=document.createElement('button');b.textContent=String(i+1).padStart(2,'0')+'　'+title;el('pick').append(b);
 b.onclick=()=>{[before,after].forEach((file,j)=>{el('i'+j).src=file;el('a'+j).href=file;el('n'+j).textContent=file});el('explain').textContent=note;[...el('pick').children].forEach(t=>t.classList.toggle('active',t===b))};
});el('pick').children[12].click();
</script></html>'''
(root/'迭代记录.html').write_text(doc,'utf8')
print('Journal',len(pairs),'comparisons',len(gallery),'views',t,'seconds')
