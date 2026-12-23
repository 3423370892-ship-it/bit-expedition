const {chromium}=require('playwright');(async()=>{let b=await chromium.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'});try{let p=await b.newPage({viewport:{width:1280,height:760}});p.setDefaultTimeout(4200);p.on('pageerror',e=>console.log(e.message));await p.goto(require("url").pathToFileURL(process.cwd()+"/live.html").href);let snap=async f=>{await p.waitForTimeout(470);await p.screenshot({path:f+'.png'})};console.log(await p.evaluate(()=>{let fails=[];function ptr(type,x,y){let el=$('fieldV4');if(!el)throw Error('no el');let b=el.getBoundingClientRect();let e={clientX:b.x+x*b.width/600,clientY:b.y+y*b.height/340,currentTarget:{setPointerCapture(){}},pointerId:1};({down:grab,move:moveDrag,up:drop})[type](e)}
for(let j=0;j<27;j++){briefing(j);for(let step=0;step<16&&!run.ended;step++){
let a=run, [k,z]=a.next;let src=a.objects.find(o=>o.k===k),dst=a.zones.find(o=>o.k===z);let x=src?.x,y=src?.y,u=dst?.x,v=dst?.y;
if(j===1||j===7){x=370;y=145;u=300;v=145+(j===1&&step===0?-70:70)}
if(j===2){u=x;v=80}
if(j===8){a.time=3.5;renderFight(0);x=u=300;y=213;v=252}
if(j===9){u=x;v=y+z*37}
if(j===13){u=400;v=140}
if(j===24){u=x+(z===2?64:0);v=y+(z===1?50:0)}
ptr('down',x,y);if(j===22&&!a.n){for(let i=0;i<28;i++)ptr('move',229+i%8*23,65+Math.floor(i/8)*23);u=260;v=93}ptr('move',u,v);ptr('up',u,v);
if(!a.ended&&a.n===step&&j!==23){fails.push([j,a.note,src,dst]);break}}
if(!run.ended)fails.push('unfinished '+j);closePop()}return fails}));await p.setViewportSize({width:390,height:844});await p.evaluate(()=>briefing(18));await snap('portrait4')}finally{await b.close()}})()
