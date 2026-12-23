const {chromium}=require("playwright");
(async()=>{let b=await chromium.launch({executablePath:"C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"});try{let p=await b.newPage({viewport:{width:1280,height:860}});p.on('pageerror',e=>console.log(e));await p.goto(require("url").pathToFileURL(process.cwd()+"/expanded.html").href);await p.screenshot({path:"expanded.png"});p.setDefaultTimeout(2000);await p.evaluate(()=>{document.querySelector("#book").click();document.querySelector("details .labBtns button").click()});await p.locator("#labExit").click();await p.locator("dialog .square").click();
for(let width of [1280,390]){
await p.setViewportSize({width,height:860});await p.reload();if(width===390)await p.screenshot({path:"phone.png"});
for(let [j,seq] of [[3],[0,1,2],[2,1],[0,0],[0,1,4],[0,0,0,0],[1],[2,2]].entries()){
await p.locator("#lab").click();
if(j===3)await p.screenshot({path:"queue"+width+".png"});
await p.evaluate(()=>{let n=0;while(document.querySelector(".answer")&&n++<6){let a=document.querySelectorAll(".answer");let k=labs[i][4][labPos[i]][3];a[1-k].click();if(!document.querySelector("#labMsg.wrong"))throw Error("no feedback");a[k].click();if(document.querySelector("dialog").scrollWidth>document.querySelector("dialog").clientWidth+1)throw Error("overflow")};if(!badges.includes(i))throw Error("not complete")});
await p.locator("#labExit").click();
console.log(width,j,await p.locator(".question").innerText());
await p.locator(".box").nth(seq[0]===0?1:0).click();
for(let x of seq)await p.locator(".box").nth(x).click();
await p.locator("#task .action").click();let n=[0,1,1,0,1,1,0,1][j];await p.locator("#task .choices button").nth(1-n).click();await p.locator("#task .choices button").nth(n).click();await p.locator("#task .action").click()
}
console.log(await p.locator("#heading").innerText());await p.locator("dialog .action").click()}}finally{await b.close()}})()



