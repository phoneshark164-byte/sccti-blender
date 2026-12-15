from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
folder=root/'review'
base=(folder/'同心桥对照.html').read_text('utf8')
views=[
 ('square','礼堂旁的路','沿草坪边的黑色路面走一圈。原来的路钻入了台阶，修订后在字牌右侧向内转，绕过礼堂再回到环廊。东梯与幕墙分离。'),
 ('arc','礼堂入口','从桥头看四个金字、入口广场和黑色环路。这是固定机位对照，正片第 8 章另有移动镜头。'),
 ('entry','南门两翼','门内为上方、护国大道在下方。顺着左边图书馆、右边勤学楼的黑栏引桥看，两条桥在进门之后汇入广场。'),
 ('roof','门轴俯视','旧桥在门外接入，新桥退回门轴内至少约 4 米。数值是模型相对距离，门轴只用于区分门内外。'),
 ('gate2','勤学楼方向','从校外斜看右门楼。新桥被门楼遮住一段，另一端接勤学楼窗廊下的入口。'),
 ('track','二期围网','从二期南端入口看深色立柱、横杆和菱形网。之前的一圈稀疏横杆已拆除。球场门洞可以通过。'),
 ('blue','二期全场','蓝色跑道外的围网沿弯道布置，球场侧的直道有伸出段。网孔尺寸、开口数量与分布为模型推定。'),
 ('apron','礼堂临湖侧','礼堂背面临水步道沿外缘连接北侧铺地和入口，台阶外保留连续的步行空间。'),
 ('cross','桥下望广场','下层道路接入广场，后端护栏收在湖岸交叉口之前。桥下可看见白字和红心。')
]
for name,_,_ in views:
 for v in ('39','40c'):assert (folder/f'roads/{name}{v}.jpg').is_file()
s=base[:base.index('<nav>')].replace('同心桥与南门两翼','礼堂环路、南门与二期围网').replace('第 39 轮','第 40 轮').replace('同心桥与南门两侧高度对照','道路与围网对照')
s+='<nav>'+''.join(f'<button>{t}</button>' for _,t,_ in views)+'</nav>\n'
s+=base[base.index('<figure>'):base.index('<footer>')].replace('datum-bridge39','roads/square40c').replace('datum-bridge38','roads/square39').replace('新台地','修正后').replace('原地面','修正前')
s+='<footer>图片均为 Blender 渲染。同一组的相机位置、朝向、焦距保持一致。实拍请打开下方原帖或校方图片。<br>'
for t,u in [('护国航拍 · 第 3、6、14 秒','https://www.douyin.com/video/7528014336875334963'),('校方 · 同心桥','https://www.sccc.edu.cn/info/1391/85361.htm'),('校方 · 南门','https://www.sccc.edu.cn/info/1391/88251.htm'),('基建办 · 图 1 左下与图 2 上方','https://jjbgs.sccc.edu.cn/info/1032/3625.htm'),('检查记录','路网围栏.md')]:
 s+=f'<a target="_blank" rel="noopener" href="{u}">{t}</a>'
s+='</footer></main><script>\nconst views='+json.dumps([[name,desc] for name,_,desc in views],ensure_ascii=False)+'\n'
s+=base[base.index('const buttons='):].replace("'datum-'+name+'38.jpg'","'roads/'+name+'39.jpg'").replace("'datum-'+name+'39.jpg'","'roads/'+name+'40c.jpg'").replace('buttons[0].click()',"""const active=views.findIndex(v=>v[0]===location.hash.slice(1))
buttons[active<0?0:active].click()""")
s=s.replace("find('#desc').textContent=txt;","find('#desc').textContent=txt;try{history.replaceState(null,'','#'+name)}catch{};")
(folder/'道路与围网对照.html').write_text(s,'utf8')
print('Matched views',len(views))
