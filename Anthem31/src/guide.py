"""Single source for orthographic view selection, storey boundaries and the offline reference index."""
from pathlib import Path
import json
from urllib.parse import quote
from layout import SOUTH_RISE
root=Path(__file__).resolve().parents[1]
def manifest(campus):
    if campus not in ('H','J'):raise ValueError(campus)
    specs=[]
    def add(label,keys,angle,h,b=0,*,topic=None,labels=None,extra=()):
        if isinstance(keys,str):keys=[keys]
        seq=labels if labels else [f'{i+1}F' for i in range(len(h))]
        assert len(h)==len(seq) and all(v>0 for v in h)
        specs.append(dict(name=label,keys=keys,extra=list(extra),angle=angle,base=b,heights=h,
                      topic=topic or label.split(' · ')[0],labels=seq,img=f'{campus}{len(specs)+1:02d}.jpg'))
    if campus=='J':
        for name,angle in [('醇学楼',90),('醇酿楼',-90),('醇雅楼',0)]:
            add(name,name+' •',angle,[5.1]+[4.2]*4,6)
        add('醇创园','醇创园 •',0,[7.2]+[4.2]*3)
        add('醇和楼','05 · 醇和楼',0,[5.4,4.8,4.2,4.2,4.2],6)
        add('醇味苑','醇味苑 •',0,[4.9,5.8])
        for i in [2,3]:
            for wing,angle in [('南面',0),('北面',180)]:
                add(f'公寓 {i} 栋 · {wing}',f'0{i+5} • 学生公寓{i}栋',angle,[3.6]*6,6,topic=f'学生公寓{i}栋 {wing} 外立面')
        add('东区公寓 · 编号待核','东区公寓体量',0,[3.6]*6,6,topic='东侧学生公寓 外立面')
        add('南门 · 1 号门房','01 · 南门 •',0,[3.92],6)
        add('东门 · 2 号门房','02 · 东门',90,[3.51],6.125)
        add('西门 · 3 号门房','03 · 西门',-90,[3.51],.125)
        add('北门 · 4 号车库入口','04 · 北门',180,[5.28],0,topic='北门 地下车库入口',labels=['B1 入口'])
    else:
        for i in range(1,10):
            add(f'{i} 号宿舍'+(' · 规划' if i>5 else ''),('二期 ' if i>5 else '')+f'{i}# 学生宿舍',
                180 if i in (5,8) else 0,[3.6]*6,.194 if i>5 else .21,topic=f'{i}号学生宿舍 外立面')
        for code in 'ABCDEFGH':
            add('博学楼 '+code,'08 博学楼 '+code,110 if code=='D' else 90 if code in 'EF' else 0,
                [4.8 if code=='A' else 5.8]+[4.5]*(3 if code in 'ABC' else 4),.21,topic=f'博学楼{code}区')
        add('博学楼 E、F 北立面',['08 博学楼 E','08 博学楼 F','08 EF'],180,[5.8]+[4.5]*4,.21)
        add('博学楼 L 环廊','08 L',0,[4.8,4.5])
        add('博雅礼堂','博雅礼堂 ·',-75,[6,5.5,4.6],.68)
        add('图书馆',['图书馆 A','图书馆 B','图书馆 · 三层'],62,[5.4]*4,round(SOUTH_RISE+.293,3))
        add('勤学楼',['11 勤学楼 A','11 勤学楼 B','勤学楼 · 三层'],-62,[5.4]*4,round(SOUTH_RISE+.293,3))
        add('乐学楼','乐学楼 ·',35,[4.5]*4,round(SOUTH_RISE+.293,3))
        add('综合办公楼','综合办公楼 ·',-35,[5.1]+[4.5]*3,round(SOUTH_RISE+.293,3))
        add('体育馆','体育馆 ·',0,[11.6,11.6],.295)
        add('沁香园','沁香园 ·',0,[6,6],.135)
        add('溢香园','溢香园 ·',-90,[5.4,6.4],.135)
        add('化院家园酒店',['06 化院家园酒店 | 14','06 化院家园酒店 | 六','06 化院家园酒店 | 背'],90,[4.5,4.2,4.2,3.6,3.6,3.6])
        add('10 号食堂 · 规划','二期 10# 食堂',0,[5.42,6.84],.24,topic='二期 10号食堂 室内场馆')
        add('12 号化工工程实训基地','12# 化工工程实训基地',0,[10],extra=['12# •'])
        add('工程实训中心','工程实训中心 • 16#',90,[12],extra=['工程实训中心 • 数控','工程实训中心 • 台面'])
        add('11 号新材料实训基地 · 规划',['11# 化工新材料','11# 在建 · 南翼','11# 在建 · 北翼','11# 在建 · 东侧'],90,[5.,5.13]+[4.5]*3,.17)
        for i in range(1,6):
            face='西向山墙' if i<4 else '东向山墙'
            add(f'{i} 号宿舍 · {face}',f'{i}# 学生宿舍',-90 if i<4 else 90,[3.6]*6,.21,topic=f'{i}号学生宿舍 {face} 外立面')
        add('游泳馆','游泳馆 ·',-24,[8.82],.1)
        add('17 号化学实验室 · 待核','17# 化学实验室',0,[4.91],.164,labels=['示意层'])
        for name,key,ang,n in [('图书馆 A 区','图书馆 A',55,3),('图书馆 B 区','图书馆 B',-125,4),
                               ('勤学楼 A 区','11 勤学楼 A',125,4),('勤学楼 B 区','11 勤学楼 B',-55,3)]:
            add(name,key,ang,[5.4]*n,round(SOUTH_RISE+.293,3))
        add('后勤用房 · 14 号楼西南翼','06 后勤用房',-90,[4.5,4.2,4.2])
        add('西门廊桥 · 物流服务中心','04 西门廊桥',-90,[5.105],.1515,topic='西门廊桥 快递物流服务中心')
        add('分子市商业街','05 分子市',180,[4.687],.134)
        add('卫生所 · 待核','05 卫生所',180,[4.231],.14,labels=['示意层'])
        add('南门 · 岗亭','01 南门 | 护国大道 · 镜池',0,[2.90],11.595)
        add('北门 · 门廊','02 北门 | 双向',180,[4.56],.04,labels=['门廊'])
        add('西门 · 值班室',['03 西门 · 北侧值班室','03 西门 · 南侧值班室'], -90,[3.79],8.435,extra=['03 西门 · 校名'])
    return specs

def validate_raw(campus,rows):
    specs=manifest(campus)
    assert len(rows)==len(specs),(campus,len(rows),len(specs),'请在对应新工程中重新输出全部立面')
    for row,spec in zip(rows,specs):
        for k in ('name','heights','base','img','angle','labels'):
            assert row.get(k)==spec[k],(row.get('img'),k,row.get(k),spec[k])
        groups=row['collections']
        assert all(any(n.startswith(key) for n in groups) for key in spec['keys']),(row['img'],groups)
        assert all(n.startswith(tuple(spec['keys']+spec['extra'])) for n in groups),(row['img'],groups)
        for z in (row['base'],row['base']+sum(row['heights'])):
            assert row['z0']-.08<=z<=row['z1']+.08,(row['img'],z,row['z0'],row['z1'])
            assert abs(z-row['center'])<row['scale']*544/2560,(row['img'],z)
    return specs

def searches(campus,spec):
    topic='四川化工职业技术学院 '+('护国校区' if campus=='H' else '酒谷湖校区')+' '+spec['topic']
    def links(query):
        q=quote(query,safe='')
        return [('抖音','https://www.douyin.com/search/'+q),
                ('小红书','https://www.xiaohongshu.com/search_result?keyword='+q),
                ('哔哩哔哩','https://search.bilibili.com/all?keyword='+q)]
    words=['一楼','二楼','三楼','四楼','五楼','六楼']
    def term(i,lab):
        if lab.startswith('B1'):return '地下一层 入口'
        if lab in ('门廊','示意层'):return '外观 层数'
        if spec['name'] in ('图书馆','图书馆 A 区') and i==2:return 'A区 三楼 第三借阅区'
        return words[i]
    return [links(topic)]+[links(topic+' '+term(i,lab)) for i,lab in enumerate(spec['labels'])]

propertyurl='https://lianqiai-public.oss-cn-hangzhou.aliyuncs.com/upload/source_ztb/fd31b78008c4ff2312e49e9333fd8fb8.pdf#page='
aerial=('护国航拍 00′02″ 至 00′20″','7528014336875334963')
promo=('校方宣传片 01′28″','7560133517745720585')
jg=('酒谷湖航拍 00′25″','7628532210128529518')
plan=('二期总平面与东入口效果图','https://jjbgs.sccc.edu.cn/info/1031/3685.htm')
venue=('校园示意图 · 第 6 页','https://sicsve.cdp.edu.cn/webapp/accessory/ueditor/sicsve.cdp.edu.cn/upload/file/2026-01-05/1767583335663075710.pdf#page=6')
libvideo='7657196472089267519'
parcel='7680087082832720576'
def annotate(campus,i,raw,spec):
    row=raw.copy()
    n=len(row['heights'])
    tag='参考层高有表可查'
    note=''
    levels=['楼板和外立面按整栋资料分层。本层窗格及室内细分待核。']*n
    refs=[];src='architecture';page=None
    if campus=='J':
        src='wine';page=9
        refs=[jg,('酒谷湖反向 00′00″、00′16″','7238570290874305796')]
        if i<=3:
            note='航拍可见两翼关系和天井。新楼名与建筑的对应位置仍待核，橙色窗框跨层。'
            levels[0]=['按校方教室照布置浅木桌、蓝椅和中央屏。教室所在楼层待核。','调酒实操台、灯带陈列架与酒具按川酒学院活动照。实际楼层、酿造罐及陶坛分布待核。','经管实训用途按委托，开间与房号待核。'][i-1]
            refs.append([('校方教室照片',88801),('川酒学院调酒实操','https://cj.sccc.edu.cn/info/1035/10771.htm'),('经管学院活动记录','https://jgx.sccc.edu.cn/info/1032/19244.htm')][i-1])
        elif i==4:
            note='球场旁的白色建筑，航拍 00′04″ 可见。按物业 1 号创新创业中心配对。'
            levels=['首层体育空间按委托，场线与球架待核。']+['社团与创业活动用途，分区待核。']*3
        elif i==5:
            note='屋顶红字、蓝灰玻璃和橙色格栅有正面照片。报告厅和图书馆讲堂能局部比照，朝向与房间位置待核。'
            levels=['107 学术报告厅可见木饰面舞台与红座椅。学生事务大厅陈设待核。','心理咨询与广播功能按委托。广播工位为示意，房间待核。','00′23″ 楼层索引和服务台、00′34″ 讲堂、01′01″ 临窗平台。座位和朝向待核。','藏阅空间按委托，书架与座位分配待核。','公开信息支持办公用途。会议桌与具体办公室位置待核。']
            refs.extend([('三楼实拍 00′13″ 至 01′39″','7654914198769850618'),('校方广场正面',88791),('107 报告厅','https://jgx.sccc.edu.cn/info/1032/17464.htm'),('三楼讲堂','https://jgx.sccc.edu.cn/info/1032/17364.htm'),('行政办公资料','https://cj.sccc.edu.cn/info/1027/11051.htm')])
        elif i==6:
            tag='高度估算';page=None;note='运动场北侧建筑。校方照片能确认窄竖窗及两段式外观。'
            refs.append(('运动场反看食堂',88761));levels=['底部玻璃带，取餐区待核。','竖向遮阳肋与浅色屋面，室内待核。']
        elif i<=11:
            note='只展示外立面。两排楼翼暂按 A、B 区配置，前后次序待核。'
            levels=['凹窗、水平层带及外机位。具体开间数量和本层立面待核。']*n
            if i==11:
                tag='编号与层数待核';page=None;note='北侧公寓群东端另见相似长楼，暂按六层体量。编号、层数及用途待核。'
            refs.append(('运动场远景',88761))
        else:
            page=None;tag='门体尺寸估算'
            note='标注仅为门房或车库入口的可见高度。遮檐与标牌不作为楼层。'
            levels=[['校方照片可辨白色门房、岗亭斜墙与中间校名石，净高待核。','按委托设置东侧岗亭与车行出入口，位置与外观待核。','按委托设置西侧岗亭，位置与外观待核。','北侧地势参照反向航拍。仅有地下车库入口段，车库内部、净高及层数待核。'][i-12]]
            if i==12:refs.append(('南校门',88771))
    elif i<=5 or 33<=i<=37:
        num=i if i<=5 else i-32
        src='academic';page=2 if num<=2 else 3
        note='按物业面积分配双翼及连接段。'+('可见西端数字、窄窗与楼梯竖窗。' if num==1 else '航拍核对屋顶与相邻院落，未取得全立面近照。')
        refs=[aerial,('西门方向 00′47″ 至 00′50″',parcel)]
        levels=['入口与白色连接段，走廊门位待核。']+['红砖深窗、退入阳台、栏杆及小窗。本层逐开间情况待核。']*4+['坡屋面下的顶层。屋脊和楼号尺寸待核。']
        if num in (2,3):
            note='外立面近景可见白色楼号、主窗及小方窗。'+('楼号在画面左侧，连接段为白墙及蓝色竖窗。' if num==2 else '楼号在画面右侧，窄窗在主窗左侧。')+'另一端待核。'
            refs.append(('2、3 号外墙与阳台','https://www.douyin.com/note/7348641045611072820'))
    elif i<=9 or i==29:
        src='industry';tag='在建 / 规划';refs=[plan,venue]
        if i==29:
            note='总图标注地上两层、地下一层，层高字样遮挡。模型楼板标高 0.24、5.66、12.50 米，仅示意停车场地面入口。'
            levels=['食堂与场馆入口，东侧卸货区。两层具体用途分配及地下车库待核。','上层窗带和屋面按规划推定，内部分隔与高度待核。']
        else:
            note=['北翼比南翼短，庭院向东。','两翼等长，庭院向东。','北翼转向南，白灰横带参照效果图左侧。','南翼接西侧折翼，红砖山墙参照效果图右侧。'][i-6]+'总图标注六层、21.6 米，按平均层高分段。效果图不代表建成状态。'
            levels=['总图有入口标志，门洞位置及本层实际立面待核。']+['按东入口效果图延续窗列与墙面分格，本层实拍待核。']*4+['顶层窗列与屋顶构架示意，屋面形态待核。']
    elif i<=19:
        src='academic';page=4 if i<13 else 5;refs=[aerial]
        note='航拍定位翼楼和长向，层数与层高参考物业表。门窗节奏与具体室内布局待核。'
        if i in (14,15,18):
            refs=[('校方北立面',85401),promo];note='北立面图中 F 在左，E 在右。砖山墙、浅色竖窗带和中间挑空梯廊可见，背面待核。'
            levels=['挑高首层，入口与台阶可见，开间待核。']+['窗间墙和梯廊参照北立面，分隔与房号待核。']*3+['顶层窗与楼号，屋顶字高待核。']
            if i!=14:
                levels[1]='F204 可参考蓝色教学墙和中央屏，具体轴线、座位数待核。'
                refs.append(('F204 教学活动索引','https://www.sccc.edu.cn/index/xsfc/95.htm'))
        elif i==19:
            refs.append(('乒乓台方向',87941));levels=['底层柱廊，环线开口待核。','二层栏板和屋面，节点待核。']
        else:
            levels[0]='实训空间示意，机具及位置待核。'
            if i==13:refs.append(('球场望 D 区',87941));note='侧照显示弧形长立面和砖端墙。精确半径待核。'
            if i==11:
                refs.append(('8B108 教学纪要','https://jgx.sccc.edu.cn/jyjx/zyjx/7.htm'))
                levels[0]='学院活动记录提到 8B108 教室，开间陈设待核。'
            if i==12:
                refs.append(('8C206 试讲照片','https://zdhx.sccc.edu.cn/info/1047/9185.htm'))
                levels[1]='8C206 的蓝色前墙、黑屏电脑与中间通道有同室照片。数量和位置待核。'
            if i in (16,17):
                refs.append(('答辩现场两张照片','https://www.sccc.edu.cn/info/1001/51261.htm'))
                for key in (['G303'] if i==16 else ['H101','H308','H404']):
                    levels[int(key[1])-1]='8'+key+' 有答辩活动记录。该组照片中的蓝桌、白板和设备具体属于哪室待核。'
    elif i in (21,40,41):
        page=6
        refs=[('图书馆外观',85381),('00′54″ · 三楼 A 区第三借阅区检索屏',libvideo),
              ('01′29″–01′34″ · 书架旁长桌',libvideo),('01′53″ · 橙白沙发与木架自修区，楼层待核',libvideo),
              ('自修区照片','https://lib.sccc.edu.cn/images/zixiuzhuanqu-huguo1.jpg'),
              ('第二学术报告厅','https://www.sccc.edu.cn/info/1011/55601.htm')]
        note='低翼 A 区三层，高翼 B 区四层。视频 00′54″ 的检索屏能辨认三楼 A 区第三借阅区。01′29″–01′34″ 可见书架旁长桌，01′53″ 可见橙白沙发及木架，这两处的楼层待核。'
        A=['A 区藏阅功能按委托，首层分区待核。','A 区自修样板暂置二楼。橙白沙发及木架所在楼层待核。','00′54″ 检索屏可核 A 区三楼第三借阅区，书架及长桌的准确位置待核。']
        B=['B 区校史馆按功能配置，位置待核。','B 区窗带按外观配置，室内待核。','B 区三楼与窗廊衔接处待核。','仅 B 区高翼。第二报告厅有报道，第一厅是否同层待核。']
        levels=A if i==40 else B if i==41 else [a+b for a,b in zip(A,B)]+B[3:]
    elif i in (22,42,43):
        page=7;refs=[('勤学楼',85391),('宣传片 00′57″','7560133517745720585'),('11A105 · 专题课','https://jxgcx.sccc.edu.cn/info/1067/20271.htm'),('11A107 · 阶梯与排椅','https://www.sccc.edu.cn/info/1051/153331.htm'),('00′00″ · 化院教室，楼号未明','7386604987566034226')]
        note='连廊横跨车道，图示四层高翼和三层低翼。A、B 区朝向与内部平面待核。'
        levels=['B 区门厅与教室位置待核。' if i==43 else '校方实拍可核对 11A105 讲台与 11A107 阶梯、长桌及翻椅。两间的实际朝向、排数及相对位置待核。',
                'A 区通道处退让，室内待核。' if i==42 else 'B 区阶梯教室暂放二层，实际层位待核。',
                '三层窗廊，接口与室内待核。']+(['仅 A 区高翼，具体教室待核。'] if n==4 else [])
    elif i<=28 or i==38:
        page={20:7,23:7,24:6,25:8,26:3,27:4,28:7,38:None}[i]
        key,note={
            20:(('礼堂 00′10″','7680587159384416997'),'三层椭圆幕墙。大屏外沿白框向左延伸一跨，白梁上有四枚独立金字，后方是玻璃幕墙。'),
            23:(('由勤学楼望后方',85391),'远景楼名有遮挡，白色端墙和弧形转角可辨，整体立面推定。'),
            24:(('综合办公楼',88261),'位于食堂和图书馆之间，转角与竖向格栅有照片。'),
            25:(('体育馆',85431),'主馆分上下两个体育空间，泳池另见游泳馆。'),
            26:(('看台后方立面',85421),'临场立面仅局部可辨。物业表食堂编号按面积推断。'),
            27:(('溢香园',85411),'双入口、玻璃上层和外梯可辨。物业表食堂编号按面积推断。'),
            28:(('酒店正面',88341),'白肋、红砖、玻璃与镂空冠部有照片。后勤翼单独展示。'),
            38:(('体育馆与泳池外观',88411),'游泳馆按一个通高空间示意。参考高度到屋面板中心，附属房间和内部层数待核。')}[i]
        refs=[key,aerial]
        if i==20:
            refs.append(('校方 · 同心桥高清原图','https://www.sccc.edu.cn/info/1391/85361.htm'))
            refs.extend([('川观 · 礼堂全景','https://cbgc.scol.com.cn/news/4433143'),('学校 · 舞台与排椅','https://www.sccc.edu.cn/info/1001/61021.htm')])
            refs.append(('校方短片 01′14″','7560133517745720585'))
            levels=['剧场按实拍重建白色弧顶、五屏、木墙灯带及红色座席，后墙、挑空界限及大厅与形体房等分区待核。','孵化园、广播站、活动室，A211 会议室陈设待核。','展厅及社团用房，布置待核。']
        if i==23:
            refs.append(('实验室调研照片','https://www.sccc.edu.cn/info/1001/45941.htm'))
            levels[1]='实拍可见不锈钢设备和圆形视窗，样板暂置二层，实际层位待核。'
        if i==25:levels=['羽毛球、乒乓球及排球，场线待核。','篮球场及看台，座席和标高待核。']
        if i==26:
            refs.append(('食堂图集',88001))
            levels[0]='取餐台、餐桌、软包坐席与绿植按校内照片做样板。排布待核。'
        if i==27:levels=['稻粱欢学生食堂，档口和留样设备位置待核。','教职工食堂，内部分隔待核。']
        if i==28:
            src='streets';refs.append(('酒店入口 00′15″','7680587159384416997'))
            levels=['雨棚与大厅，背面文印位置待核。','门厅上方横向窗，分区待核。','酒店字标和深色横楣，室内待核。','竖肋与双格窗，客房待核。','开启窗数量与分区待核。','冠部下方窗格，屋顶构架尺寸待核。']
        if i==38:
            tag='单层通高推定';levels=['按委托与外观示意水池、泳道及起跳台。尺寸与室内实拍待核。']
    elif i<=32 or i==39:
        src='industry';refs=[plan];tag='总图与实拍'
        if i==30:
            refs.append(('建设简报 · 第 5、6、10、12、16 页','https://jjbgs.sccc.edu.cn/info/1030/1052.htm'));note='84.5 × 97 米单层厂房，高窗与蓝框有资料。';levels=['蓝框装置设在厂内。管廊、储罐及阀组示意，位置、数量待核。']
        if i==31:
            refs.append(('工位与厂房','https://jxgcx.sccc.edu.cn/xygk/sxjd.htm'));note='总图标 12 米，物业表另记 16 米，测量基准待核。';levels=['数控与普通机床、台钳及焊接工位。设备型号与位置待核。']
        if i==32:
            tag='在建 / 规划';refs.append(('基建办四向照片','https://jjbgs.sccc.edu.cn/info/1032/3625.htm'));note='总图标出二层低翼、四层桥段及五层主体。层高按模型标高拆分，施工进度待核。'
            levels=['首层院落与通道，门厅待核。','两层裙房到顶，房间待核。','浅色横带及两翼窗墙，桥底净高待核。','连桥及四层屋面，支座待核。','主翼顶层与开孔女儿墙，机房待核。']
        if i==39:
            tag='层数待核';refs.append(venue);note='总图仅标 500 ㎡ 和位置，未确认层数。标注反映示意体块的墙身高度。'
            levels=['17 号化学实验室按一块体量表达，外观、层数与房间均待核。']
    else:
        src='streets';tag='模型高度估算';refs=[venue]
        note,levels={
            44:('按校图中的酒店西南折翼表达，三层为模型推定。',['后勤入口待核。','分层和窗格待核。','顶层与屋顶设备待核。']),
            45:('上方是廊桥通行面，模型标高至桥面。',['蓝底门头、寄件台和货架有局部照片。库区全貌待核。']),
            46:('外立面参考取件路线中的木色格栅、黄伞与圆点铺装。',['沿街商铺为一层示意。各店顺序及铺面尺寸待核。']),
            47:('示意图确认西环路南侧位置，暂以低层体块表达。',['模型按单层呈现，实际层数、窗墙和室内待核。']),
            48:('仅按岗亭高度标注，旗杆和两侧门架不计入。',['门廊与镜池可见，岗亭和设备位置待核。']),
            49:('按两侧外墙窗带高度展示门廊，未推定独立房间。',['校方照片可核中央开口和两侧门框，内部待核。']),
            50:('两侧值班室与人行闸道。仅标注值班室墙身高度。',['两端门窗参考地面近照。背面与内部待核。'])}[i]
        if i==44:page=7
        if i in (45,46):refs.extend([('取件路线 00′05″–00′26″',parcel),('物流中心门头','7678557037470537829')])
        if i==48:refs.append(('南门俯瞰',88251))
        if i==49:refs.append(('北校门',88361))
        if i==50:refs.append(('西门外观 00′47″–00′50″',parcel))
    tour='7386604987566034226'
    if campus=='H':
        if i in (14,15,18):
            refs.append(('00′04″ · E、F 北面五层与白色梯廊',tour))
            note+=' 00′04″ 正面可数五层，能辨认 F 在左、E 在右及白色连桥楼梯。'
        if i==25:
            refs.extend([('00′07″ · 体育馆白竖百叶',tour),('00′10″–00′12″ · 操场售货机',tour),
                         ('00′39″–00′41″ · 羽毛球场',tour)])
            note+=' 00′07″ 可见白色竖向百叶和暗红字。00′10″–00′12″ 操场旁有白蓝售货机，具体场地待核。'
            levels[0]='00′39″–00′41″ 可见白柱、绿色羽毛球场、灰梁与落地玻璃。按委托归入首层，房间位置、乒乓球与排球分区待核。'
        if i in (26,27):
            refs.append(('00′22″–00′31″ · 食堂内景，地点待核',tour))
            note+=' 00′22″–00′31″ 可见蓝椅、浅木桌、深色顶面及浅木色柱。楼名和层位不明，不据此指定本栋室内。'
        if i==27:
            refs.append(('00′33″–00′35″ · 溢香园外观',tour))
            levels=['00′33″–00′35″ 可见稻粱欢食堂金色字标。档口与留样设备位置待核。','视频可见二层外推窗与右侧外楼梯。教职工餐厅功能按委托，内部待核。']
        if i==38:
            refs.append(('00′36″–00′38″ · 游泳池',tour))
            levels=['00′36″–00′38″ 可见蓝色池底、浅灰梁和黑色网。泳道数、起跳台及净高待核。']
        if i<=5 or 33<=i<=37:
            refs.append(('00′43″ · 宿舍公共热水房',tour))
            note+=' 00′43″ 公共热水房见钢制饮水机。字幕称各层均有，未逐栋逐层拍到，分布待核。'
    if page:refs.append(('物业表 · 第 '+str(page)+' 页起',propertyurl+str(page)))
    def href(url):
        if isinstance(url,int):return 'https://www.sccc.edu.cn/info/'+('1391' if campus=='H' else '1411')+'/'+str(url)+'.htm'
        return url if url.startswith('https://') else 'https://www.douyin.com/video/'+url
    assert n==len(levels) and all('待核' in s for s in levels),(row['name'],levels)
    urls=[(t,href(u)) for t,u in refs]+[('分项说明','review/'+src+'.md')]
    if campus=='J' and i<=6:urls.append(('室内核验','review/interior_jg.md'))
    if campus=='H' and i in (15,18,21,22,23,25,26,27,38,40,41,42,43):urls.append(('室内核验','review/interior_hg.md'))
    if campus=='H' and i==20:urls.append(('第 38 轮 · 入口字牌','review/礼堂字牌.md'))
    if campus=='H' and i==20:urls.append(('第 31 轮 · 剧场更新','review/boya31.md'))
    if campus=='H' and i in (22,42,43):urls.append(('第 31 轮 · 两间教室','review/qinxue31.md'))
    if campus=='H' and i in (21,22,23,24,40,41,42,43):
        urls.append(('第 39 轮 · 台地标高（道路见后续修订）','review/同心桥对照.html'))
        note+=' 该片区按入口与南门接平推算，整体上移约 11.53 米。'
    if campus=='H' and i in (*range(1,21),26,27,*range(33,38)):
        urls.append(('迁校前公开实景','https://www.sczjw.com.cn/newdetails-4380.html'))
    if campus=='H' and i in (19,20,21,22,23,24,25,40,41,42,43,48):
        urls.append(('第 40 轮 · 道路和围网','review/道路与围网对照.html'))
        if i==25:urls.append(('二期运动场 · 基建办实拍','https://jjbgs.sccc.edu.cn/info/1032/3625.htm'))
        if i==20:note+=' 礼堂旁环路已沿草坪重绘，东侧梯道与入口错开。'
        if i in (21,22,48):note+=' 南门两侧引桥在门内广场分叉，线位为估计。'
    sheet='酒谷湖复核41' if campus=='J' else '护国教学复核41' if 10<=i<=25 or 38<=i<=43 else '护国生活实训复核41'
    urls.append(('第 41 轮 · 现场依据与缺口','review/'+sheet+'.md'))
    if campus=='H':
        drone='https://www.douyin.com/video/7680008706817297706'
        if i<=5 or 33<=i<=37:
            urls.append(('00′03″ 与 00′22″ · 连廊窗列',href(aerial[1])))
            note+=' 连接楼窗列及端墙据双向航拍估计。'
            if i in (4,5,36,37):
                urls.append(('校方运动场反看四、五号宿舍',href(85421)))
                note+=' 5 号数字在朝红跑道的灰白短墙。北面见 H05。'
        if i==8:
            urls.append(('校方主体封顶报道','https://www.sccc.edu.cn/info/1001/159931.htm'));note+=' 8 号楼已有主体封顶报道，饰面仍按规划示意。'
        if 10<=i<=19:
            urls.append(('00′07″–00′20″ · 各翼外观与坡梯',href(aerial[1])))
            if i in (10,12):note+=' 西山墙有外露折返楼梯，A、C 两翼位置相反。'
            if i==19:note+=' 湖侧有宽梯与屋顶开口，尺寸按投影推算。'
        if i in (19,20,25,38,48):
            urls.append(('第 41 轮 · 同角度对照','review/现场对照41.html'))
            urls.append((('00′22″–00′31″ · 馆前草坪及泳池' if i in (25,38) else '02′05″、02′21″ 与 04′14″ · 桥与门区'),drone))
        if i==20:note+=' 横台往南调整约 12 米。两条下行梯在分开的铺地落脚。车道两侧有楔形绿岛，礼堂长轴按总图调整。'
        if i==23:urls.append(('04′45″ · 乐学楼白色外墙与红字',drone))
        if i in (25,38):
            urls.extend([('馆前两片围网球场及转角铺地',href(88411)),('00′00″、00′06″、00′08″ · 草坪装置',href(aerial[1]))])
            note+=' 体育馆与网球场之间临路绿篱后有彩色运动造型。位置和主要色块可辨。五片剪影的个数、动作及高度待核。'
        if i==26:
            urls.append(('由红跑道看食堂灰色窗组',href(85421)));note+=' 临跑道侧约七组深窗框，靠门为三列，远端为两列。'
    else:
        if i in (1,2):
            urls.extend([('内广场方向',href(88791)),('由运动场反看',href(88761)),('由南门反看',href(88771))])
            note+=' 广场内侧靠南门留橙框，北端按实拍改玻璃竖缝。'
        if i==1:
            urls.append(('醇学楼 105','https://jgx.sccc.edu.cn/info/1034/19924.htm'))
            levels[0]+=' 有 105 房间活动记录，教室照是否同处待核。'
        if i==3:
            urls.extend([('醇雅楼 102','https://jgx.sccc.edu.cn/info/1041/19444.htm'),('103','https://jgx.sccc.edu.cn/info/1034/17024.htm'),('205','https://jgx.sccc.edu.cn/info/1034/17524.htm'),('306、403','https://jgx.sccc.edu.cn/jyjx/zyjx/8.htm')])
            for j,key in enumerate(('102 和 103','205','306','403')):levels[j]=key+' 见公开教学记录。具体门位、窗格与内部待核。'
        if i==5:
            note+=' 物业表列首层报告厅挑高 9.1 米，未明确房号。模型尚未表现这一处完整挑空。'
        if i==6:note+=' 东端另设三窗短翼，进深及招牌位置待核。'
        if i==15:note+=' 已补下降坡道与内侧横向车道。正投影隐藏更深处的车道，地库余部未复原。'
    if campus=='H' and i in (19,21,22,40,41,42,43,48):
        urls.extend([('第 42 轮 · 下穿前后','review/南门下层对照.html'),('航拍逐段判读','review/南门航拍判读42.md')])
        note+=' 两条低路从沿湖环路分出，沿三角草坪两边的坡底绕行。两翼连桥跨在车道上方。校界内侧的丁字口与护国大道隔开，隐蔽段未核实。'
    row.update(campus=campus,tag=tag,levels=levels,note=note,refs=urls,search=searches(campus,spec))
    return row

def read_rows():
    rows=[]
    for campus in 'HJ':
        raw=json.loads((root/'facades'/(campus+'.json')).read_text('utf8'))
        specs=validate_raw(campus,raw)
        rows.extend(annotate(campus,i,row,spec) for i,(row,spec) in enumerate(zip(raw,specs),1))
    return rows

def html(rows):
    return (root/'src/plates.html').read_text('utf8').replace('__ROWS__',json.dumps(rows,ensure_ascii=False))

if __name__=='__main__':
    rows=read_rows()
    (root/'逐层核对.html').write_text(html(rows),encoding='utf8')
    print('Elevations',len(rows),'storey selections',sum(len(r['heights']) for r in rows))

