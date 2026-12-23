const {chromium}=require("playwright");
(async()=>{let b=await chromium.launch({executablePath:"C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"});try{let p=await b.newPage({viewport:{width:1280,height:860}});p.on('pageerror',e=>console.log(e));await p.goto(require("url").pathToFileURL(process.cwd()+"/index.html").href);await p.screenshot({path:"view.png"});p.setDefaultTimeout(2000);
for(let width of [1280,390]){
await p.setViewportSize({width,height:860});await p.reload();if(width===390)await p.screenshot({path:"mobile.png"});
for(let [j,seq] of [[3],[0,1,2],[2,1],[0,0],[0,1,4],[0,1,2,3],[1],[2,2]].entries()){
console.log(width,j,await p.locator(".question").innerText());
await p.locator(".box").nth(seq[0]===0?1:0).click();
for(let x of seq)await p.locator(".box").nth(x).click();
await p.locator(".action").click();let n=[0,1,1,0,1,1,0,1][j];await p.locator(".choices button").nth(1-n).click();await p.locator(".choices button").nth(n).click();await p.locator(".action").click()
}
console.log(await p.locator("#heading").innerText());await p.locator("dialog .action").click()}}finally{await b.close()}})()

