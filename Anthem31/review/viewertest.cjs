const fs=require("fs"),assert=require("node:assert/strict"),p=require("path"),vm=require("node:vm")
const file=process.argv[2]||"draft39.html",html=fs.readFileSync(file,"utf8"),src=html.split("<script>")[1].split("</script>")[0];
const ix={},nodes=(name)=>ix[name]??=( {style:{},click(){this.onclick()},setAttribute(k,v){this[k]=v},dataset:{group:name},replaceChildren(...v){this.children=v;this.value=v[0].value},focus(){},getContext(){return mock},clientWidth:1440,clientHeight:774,setPointerCapture(){}})
let draws=0,lens,images=0
const mock=new Proxy({getShaderParameter:()=>true,getParameter:()=>8192,drawArrays(){draws++},texImage2D(){images++},uniform4f(_,a,b,c,d){lens=[a,b,c,d];assert(lens.every(Number.isFinite))}},{get:(o,k)=>k in o?o[k]:()=>0})
let callbacks=[]
const doc={querySelector:nodes,querySelectorAll:()=>[nodes('H'),nodes('J')]}
const app={Math,console,window:{},document:doc,location:{hash:""},requestAnimationFrame(f){callbacks.push(f);return 1},devicePixelRatio:1,Option:class{constructor(t,v){this.value=v}},Image:class{set src(s){assert(s.startsWith('data:image/jpeg;base64,/9j/'));this.width=4608;this.onload()}}}
vm.createContext(app)
vm.runInContext(src,app)
const flush=()=>{while(callbacks.length)callbacks.shift()()}
flush();assert.equal(draws,1);assert.equal(nodes('#name').textContent,'湖面望勤学楼')
let names=new Set()
for(let id of ['H','J']){
 nodes(id).onclick();flush()
 let n=nodes('#points').children.length;assert.equal(n,id==='H'?16:3)
 for(let i=0;i<n;i++){names.add(nodes('#name').textContent);assert(nodes('#photo').href.startsWith('https://'));assert(fs.existsSync('facades/'+nodes('#plate').href.split('#')[1].slice(0,3)+'.jpg'));assert(Number(nodes('#film').href.split('#')[1])<=121);nodes('#next').onclick();flush()}
 nodes('#prev').onclick();flush()
 assert.equal(nodes('#points').value,id==='H'?'H16':'J03')
}
const c=nodes('canvas')
const first=lens.slice();c.onpointerdown({pointerId:3,clientX:300,clientY:300});c.onpointermove({pointerId:3,clientX:500,clientY:360});flush();c.onpointerup({pointerId:3})
assert.notEqual(lens[0],first[0]);nodes('#plus').onclick();flush();assert(lens[2]<first[2])
nodes('#zoom').onclick();flush();assert.deepEqual(lens,first)
assert.equal(names.size,19);console.log('Offline viewer logic:',names.size,'views',draws,'draw events',images,'image loads, drag/zoom/reset PASS')
const compare=fs.readFileSync('review/同心桥对照.html','utf8').split('<script>')[1].split('</script>')[0]
let buttons=[nodes('a'),nodes('b'),nodes('c')]
vm.runInNewContext(compare,{document:{querySelector:nodes,querySelectorAll:()=>buttons}})
for(let t of buttons){t.onclick();for(let k of ['#a','#b'])assert(fs.existsSync('review/'+nodes(k).href))}
console.log('All comparison assets resolved')
const road=fs.readFileSync('review/道路与围网对照.html','utf8').split('<script>')[1].split('</script>')[0]
buttons=Array.from({length:9},(_,i)=>nodes('r'+i))
vm.runInNewContext(road,{document:{querySelector:nodes,querySelectorAll:()=>buttons},location:{hash:'#entry'}})
assert.equal(nodes('#b').href,'roads/entry40c.jpg')
for(let t of buttons){t.onclick();for(let k of ['#a','#b'])assert(fs.existsSync('review/'+nodes(k).href))}
console.log('Nine new road, gate and pitch pairs verified')

