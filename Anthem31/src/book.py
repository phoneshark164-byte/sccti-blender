from conform import *
def page(n):
 if n<=3 or 38<=n<=40 or 43<=n<=47 or n==65:
  note='按校门、道路与公共区域实拍核对。店面尺寸、标识和局部布置含推定。'
  if n==47:note='校图标出卫生所位置。层数、窗列、门面和室内布置待核。'
  return note,[('门区及酒店','review/streets.md'),('护国导览','https://www.douyin.com/video/7386604987566034226')]
 if n<=7 or n==66:return '对照一期航拍与图书馆走访视频，区分同心桥、双翼、下层道路及湖面。',[('湖面动态','review/同心湖.md'),('实拍复核','review/复核27.md'),('护国航拍','https://www.douyin.com/video/7528014336875334963')]
 if n==8:return '四枚金字立在屏幕白梁上，左侧白框延伸到玻璃幕墙。按同心桥实拍校核，字高、屏宽、檐深按相对比例估算。',[('校方原图','https://www.sccc.edu.cn/info/1391/85361.htm'),('入口调整','review/礼堂字牌.md'),('立面','facades/H20.jpg')]
 if n<=10:return '白色弧顶、五块屏幕、三组线阵音箱和连续弧形座席据校庆照片重建。后区和挑空范围依照片估算，屏幕为自制校名、校训。',[('川观会场全景','https://cbgc.scol.com.cn/news/4433143'),('学校舞台与座席','https://www.sccc.edu.cn/info/1001/61021.htm'),('剧场复核','review/boya31.md')]
 if n<=21 or 48<=n<=52:
  note='按楼号、屋面、连廊和物业层高核对。院落尺寸与个别窗列为估计。'
  if n==15:return '据校方发布的 8C206 机房照片布置屏幕和成排机位。家具数量和准确平面待核。',[('校方实拍','https://zdhx.sccc.edu.cn/info/1047/9185.htm'),('博学楼记录','review/academic.md')]
  if n==21:note='校内实训桌与器材可核对。画面取自 H 区实训空间样板，准确房号和位置待核。'
  if n==18:note='按教学空间实拍搭设的理论课教室样板，房间位置、所在楼层和桌椅数量待核。'
  if n>=48:note='只拍宿舍外立面，按楼号、砖红山墙、凹阳台、坡屋面、连廊和楼层核对。'
  return note,[('博学楼与公寓','review/academic.md'),('护国航拍','https://www.douyin.com/video/7528014336875334963')]
 if 25<=n<=28:
  return '校方报道标明 11A105 与 11A107。可核对前墙、讲台、灰帘、阶梯与木质连排翻椅。抖音 00:00–00:03 仅为同校教室细节参考。两间房相对方位、排数和阶高是估计值。',[('11A105','https://jxgcx.sccc.edu.cn/info/1067/20271.htm'),('11A107','https://www.sccc.edu.cn/info/1051/153331.htm'),('抖音原片','https://www.douyin.com/video/7386604987566034226'),('阶梯教室复核','review/qinxue31.md')]
 if 31<=n<=36 or 55<=n<=59:
  note='依据校方基建总图和实训区影像。分清教学楼与二期实训基地的相同编号。管线、阀组及设备布局用于场景表现。'
  if n==31:note='17 号实验室仅有总图位置及约 500 ㎡ 占地线索，画面保留示意体量。层数、立面和建设状态待核。'
  if n==36 or 55<=n<=59:note='按项目指定的在建或规划状态展示。总图支持轮廓与相对位置，立面和建成状态待核。'
  return note,[('实训与二期建筑','review/industry.md'),('学校基建办','https://jjbgs.sccc.edu.cn/info/1031/3685.htm')]
 if n>=67:
  note='按酒谷湖校区航拍与物业资料核对。局部场地高差、绿化与道路为估计。'
  if n in (76,80,82):note='门房及道路按校区地形衔接，方向、接坡长度与细节仍待实测。北门只表现车库入口段。'
  if n==77:note='航拍可见东侧公寓体量，尚无充分证据确定对应楼号。'
  if n in (70,71):return '依校方图书馆走访视频核对三楼入口、服务台及红灰阶梯座席。镜头之间没有连续路径，位置与尺寸为推定。',[('图书馆实拍','https://www.douyin.com/video/7654914198769850618'),('醇和楼室内','review/interior_jg.md')]
  return note,[('酒谷湖记录','review/wine.md'),('酒谷湖实拍','https://www.douyin.com/video/7628532210128529518')]
 return '依据校方照片、短片和物业层高资料搭建。室内按能辨认的器物与空间建模，未核实的分区见对应记录。',[('建筑外观','review/architecture.md'),('公共空间室内','review/interior_hg.md'),('校园走访','https://www.douyin.com/video/7386604987566034226')]
def tc(x):return f'{x//1440:02d}:{(x//24)%60:02d}:{x%24:02d}'
cards=[]
log=['| 镜 | 起点（分、秒、帧） | 校区 | 工程内首帧 | 地点 |','|---:|---:|---|---:|---|']
for r in table:
 n=r['num'];k=r['original'];code=r['id']
 tag='护国校区' if r['campus']=='H' else '酒谷湖校区'
 if k:
  note,links=page(k)
  if k in (27,28):tag+='阶梯教室'
  if 48<=k<=59 and k not in [53,54]:tag+='公寓学生宿舍'+r['title'].replace('学生宿舍 · ','').split(' ')[0]+'号宿舍'
  if k in [78,79]:tag+='宿舍公寓'+str(7 if k==78 else 8)+'号楼'
  if k==36:tag+='11号化工新材料产教融合实训基地'
  if k in [33,34,35]:tag+='12号化工工程实训基地'
  if k in [9,10]:tag+='礼堂剧场'
  if k in [22,23,24,25,26,61,62,63,64,65,66,67]:tag+='快唱 合唱'
 else:
  via={'rb01':2,'rb02':2,'rb03':3,'rb04':3,'rb05':8,'rb06':9,'rb07':10,'rb08':4,'rb09':4,'rb10':11,'rb11':7,'rv20':33,'rv26':48,'rv36':64,'rv39':68,'rise':66}
  original=via.get(code,33 if code.startswith('ri') else (24 if n in [57,58,59] else 30))
  note,links=page(original)
  if 53<=n<=78:tag+='快唱 说唱 Rap '
  if n in [53,54,73,74,75,76]:tag+='长焦 超广角 焦段'
  if n in [57,58,59]:tag+='图书馆'
  if n in [73,74,79]:tag+='二期运动场 蓝跑道'
  if code in ['rc10','rc09']:tag+='博毅运动场'
  note=f"补拍机位　{r['lens']:g} mm。"+note
  links.insert(0,('校庆版校歌','review/song31.md'))
 if n in (1,2,4,22,23,25,26,29,37,63,64,102):
  links.insert(0,('第 39 轮 · 台地对照','review/同心桥对照.html'))
  if n==64:
   tag+='勤学楼 同心桥 南门台地'
   note='从湖面向东侧抬升。勤学楼和同心桥的相对高度依引桥接平推算。'
   links.append(('同心湖 · 720 云','https://www.720yun.com/t/cdvkzm8lzpe?scene_id=83050750'))
 if n in (1,2,4,5,6,7,8,22,23,25,26,51,53,54,62,63,64,73,74,79,100,102):
  links.insert(0,('第 40 轮 · 道路与围网','review/道路与围网对照.html'))
  if n in (73,74,79,100):
   links.append(('基建办实拍','https://jjbgs.sccc.edu.cn/info/1032/3625.htm'))
   tag+=' 蓝跑道 围网 围栏 铁丝网'
   note='蓝跑道围网按基建办照片补足立柱、网片和直道加长段。颜色、网孔、门位与尺寸为推定。'
  if n==8:note+=' 对照航拍重绘草坪与礼堂之间的弯道，改用 27 mm 机位。'
  if n in (2,22,23,25,26):note+=' 两座引桥在门后接入广场。'
 links.insert(0,('第 41 轮 · 逐镜试拍','review/现场对照41.html'))
 if n in (46,47,48,49,96,97,98,99):
  links.insert(1,('体育馆前 00′22″–00′31″','https://www.douyin.com/video/7680008706817297706'))
 if n==97:
  note='草坪靠路一侧可见固定彩色装置，后方有折线路径及两片围网球场。模型为五片运动剪影，造型与数量待核。'
  tag+=' 运动剪影 人形 小人'
  links.insert(1,('第 97 章 · 4K 无声试片','review/Gym_4K_41.mp4'))
 if n in (11,12,13,14,15,16,17,18,19,20,21):
  links.insert(1,('教学组逐项核对','review/护国教学复核41.md'))
 if n in range(84,91):
  links.insert(1,('生活区实景比对','review/护国生活实训复核41.md'))
 if n==88:note='楼号参照学校红跑道实拍放在灰白连接楼的短墙上，隔操场向西南取景。窗格按可见位置推算。'
 if n==116:note='入口向下，通往台地内的横向车道。车库深处、净高及线路分布待核。'
 if n==105:note+=' 物业表列首层报告厅挑高 9.1 米，未标房号。107 厅示意尚未按此高度开洞。'
 if n in (1,2,3,4,6,22,23,25,26,53,54,63,64,75,76,102):
  links.insert(1,('下穿道路对照','review/南门下层对照.html'))
  if n in (1,2,23,26,102):note+=' 沿湖环路分出的两支从南门内侧引桥下方穿过。转弯半径与桥下净空是模型估值。'
  if n==102:note='从同心湖向南门回望，画面先交代上下层关系，再升高后退，带出湖岸和两翼。'
 cards.append({**{k:r[k] for k in ['num','id','title','campus','start','n','local']},'tags':tag,'note':note,'links':links})
 if n in pairs36:
  cards[-1]['pair']=[dict(kind=q['id'][-1],lens=q['lens'],start=q['start']) for q in cameras if q['num']==n]
  cards[-1]['tags']+='超长焦超广角焦段'
  cards[-1]['links'].insert(0,('镜头试验','review/焦段试拍.md'))
 log.append(f"| {n} | {tc(r['start'])} | {tag[:4]} | {r['local']} | [{r['title']}](镜头索引.html#{n}) |")
 for _,s in links:
  if not s.startswith('https:'):assert (root/s).exists(),s
(root/'镜头索引.html').write_text((root/'src/index31.html').read_text('utf8').replace('__SHOTS__',json.dumps(cards,ensure_ascii=False)),'utf8')
(root/'复拍说明.md').write_text((root/'src/making.md').read_text('utf8')+'\n\n## 全片机位\n\n'+'\n'.join(log)+'\n','utf8')
print('Indexed',len(cards))

