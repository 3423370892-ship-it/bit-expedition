const gearNames=['疾行靴','AI 之剑','寻宝徽章'],prices=[[0,20,40],[36,60],[18,36]];
function guild(){show('冒险者协会 · '+S.coins+' 金币','<p>欢迎归队，远征者。完成第一项主线即可接受精英委托。每份委托首通奖励 32 金币。</p><div class="line">'+['双灯逻辑电路','手写查找伪代码','八数码速解'].map((s,i)=>btn((S.guild.includes(i)?'✓ ':'')+s,'contract('+i+')','accent')).join('')+'</div><h3>装备铺 · 购买后自动穿戴</h3>'+gearNames.map((name,j)=>{let l=S.gear[j],cost=prices[j][l];return '<div class="row"><b>'+name+'　Lv.'+l+'</b>'+(cost===undefined?'已满级':cost===0?'首通领取':btn('升级 · '+cost+' 金币','buy('+j+')'))+'</div><p class="note">'+['每级提升移动速度。','一级可离线解答主线，二级可在魔王战每轮代答三题。','每级让新完成的主线多得 2 金币。'][j]+'</p>'}).join('')+'<p id="msg"></p>')}
function buy(j){let cost=prices[j][S.gear[j]];if(!cost||S.coins<cost){$('msg').textContent='金币不足，完成任务或寻找宝箱吧。';return}S.coins-=cost;S.gear[j]++;save();tone();guild()}
let gates,slide,count;
function contract(j){if(!S.done.length){$('msg').textContent='先拿下一项主线，证明你的实力。';return}
if(j===0){gates=['OR','OR','OR'];circuit()}
if(j===1)show('协会委托 · 失落的查找卷轴','<div class="tag">Chap04 · P62–66　顺序查找</div><p>请写一段伪代码，从下标 0 开始查找第一个等于 x 的元素。找不到返回 −1。协会将用空数组、重复值和缺失值验收。</p><p class="note">采用本卷轴的固定语法，补全问号。n 是长度，i 是下标。可用数字、i、n、x、A[i]、+、&lt;、=。每行一条。</p><textarea id="code" spellcheck="false">i ← ?
while i &lt; ?
  if A[i] = ? then return ?
  i ← i + ?
return ?</textarea><div id="msg"></div><div class="actions">'+btn('运行验收','verifyCode()','primary')+btn('提示',"$('msg').textContent='先检查 i 小于长度，再比较当前值。命中返回下标，否则前进一步。'".replaceAll("'","&quot;"))+'</div>');
if(j===2){slide='123746058';count=0;rapid()}}
function rapid(){show('协会委托 · 幻境速解','<div class="tag">Chap10 · P61–74　搜索树</div><p>在 4 步内排成 123 / 456 / 78□。试着让数字逐步靠近目标位置。</p><div class="board"><div class="tiles puzzle">'+[...slide].map((s,j)=>btn(s==='0'?'　':s,'moveFast('+j+')')).join('')+'</div>已移动 '+count+' 步　·　距离估计 '+[...slide].reduce((a,v,j)=>v==='0'?a:a+Math.abs(j%3-(v-1)%3)+Math.abs(Math.floor(j/3)-Math.floor((v-1)/3)),0)+'</div>'+btn('重试','contract(2)')+(count>=4?'　步数已用完。':''))}
function moveFast(j){if(!slideMoves(slide).includes(j)||count>=4)return;slide=shiftTile(slide,j);count++;if(slide==='123456780')award(2);else rapid()}
function circuit(){let logic=(a,b,op)=>op==='AND'?a&b:op==='OR'?a|b:a^b;
let rows=[0,1,2,3,4,5,6,7].map(n=>{let a=n>>2,b=n>>1&1,d=n&1,v=logic(logic(a,b,gates[0]),d,gates[1]),w=logic(a,b,gates[2]);return [a,b,d,v,w,(a^b^d)==v&&(a&b)==w]});
show('协会委托 · 双灯逻辑电路','<div class="tag">Chap01 · P7–13　布尔运算</div><p>警报灯在 A、B、C 中有奇数个 1 时亮。安全灯仅在 A 和 B 都为 1 时亮。切换三个门，让八组输入全部通过。</p><div class="board">'+['A 和 B → 中间信号','中间信号和 C → 警报','A 和 B → 安全'].map((s,i)=>'<div class="row">'+s+btn(gates[i],'cycle('+i+')')+'</div>').join('')+'<pre> A B C   警报  安全\n'+rows.map(([a,b,d,v,w,ok])=>' '+a+' '+b+' '+d+'    '+v+'     '+w+'   '+(ok?'✓':'×')).join('\n')+'</pre></div>'+btn('交付电路',rows.every(r=>r[5])?'award(0)':'circuit();toastFail()','primary')+'<div id="msg"></div>')}
function cycle(j){gates[j]=({OR:'AND',AND:'XOR',XOR:'OR'})[gates[j]];circuit()}
function toastFail(){$('msg').textContent='还有输入未通过。异或能记录 1 的个数是奇数还是偶数。'}
function verifyCode(){
let a=$('code').value.replaceAll('←','=').replaceAll('<-','=').replaceAll('==','=').replace(/\s/g,'').toLowerCase(),m=a.match(/^i=(-?\d+)whilei<(n|\d+)ifa\[i\]=(x|i|n)thenreturn(i|x|n|-?\d+)i=i\+(\d+)return(-?\d+)$/);
if(!m){$('msg').textContent='请按模板填写所有问号，保留变量名和五行结构。';return}
for(let [A,x] of [[[],2],[[4,4],4],[[8,3,5],5],[[2,7,7],7],[[2,3],9]]){let n=A.length,i=+m[1],stop=m[2]==='n'?n:+m[2],res=+m[6],value=v=>({i,x,n})[v]??Number(v);
while(i<stop){if(i<0||i>=n||+m[5]===0){res='越界或循环无法前进';break}if(A[i]===value(m[3])){res=value(m[4]);break}i+=+m[5]}
if(res!==A.indexOf(x)){$('msg').textContent='样例 ['+A+'] 查 '+x+'，期望 '+A.indexOf(x)+'，得到 '+res;return}}
if(m[2]!=='n'){$('msg').textContent='上界需要随数组长度变化。';return}award(1)}
function award(j){let fresh=!S.guild.includes(j);if(fresh){S.guild.push(j);S.coins+=32}save();tone(1050);show('讨伐报告 · 委托达成','<p>'+['两次异或得到三个输入的奇偶性。与门只在两输入都为 1 时亮。','五组样例通过。先判断边界再访问元素，顺序扫描能找到首个匹配位置。','每移动一格只改变一个数字的位置。各数字横纵距离之和能帮助估计还要走多少步。'][j]+'</p><h3>金币 +'+(fresh?32:0)+'</h3>'+btn('返回协会','guild()'))}
let fight=null;
function boss(){if(S.done.length<27)return show('终焉魔王 · 封印中','<p>还差 '+(27-S.done.length)+' 项主线。每项主线对应一道期末试题。集齐 27 枚印记后，训练剑即可挑战。</p>'+btn('查看地图','atlas()'));
if(fight)return battle();
show('终焉魔王 · 期末试炼','<p>27 道题，每题首次答对造成 10 点伤害，答错的题回到队尾。错题会持续出现，直到你击破全部护甲。二级 AI 之剑可代答三次，单独记录。</p>'+btn('拔剑迎战','fight={queue:shuffle(quests),miss:[],used:0};battle()','accent'))}
function battle(){let f=fight,q=f.queue[0];if(!q){let gain=S.win?0:60;S.win=true;S.coins+=gain;save();let mistakes=[...new Set(f.miss)];fight=null;return show('讨伐报告 · 魔王已击败','<h3>首轮独立答对 '+(27-new Set(f.firstMiss).size-f.firstAI)+' / 27　·　金币 +'+gain+'</h3><p>累计错答 '+f.miss.length+' 次，代答 '+f.used+' 次。</p>'+mistakes.map(id=>'<p><b>'+quests[id].name+'</b>　'+quests[id].hint+'</p>').join('')+btn('返回原野','closePop()'))}
if(!f.firstMiss){f.firstMiss=[];f.firstAI=0;f.attempts=0}
show('终焉魔王 · '+f.queue.length*10+' / 270 HP','<div class="bar"><div style="width:'+f.queue.length/27*100+'%"></div></div><div class="board"><canvas id="enemy" width="60" height="56" style="display:block;width:90px;margin:auto"></canvas><p>'+q.exam+'</p><div class="line">'+shuffle(q.opts.map((x,i)=>i)).map(j=>btn(q.opts[j],'strike('+j+')')).join('')+'</div><div class="actions">'+(S.gear[1]===2&&f.used<3?btn('AI 之剑 × '+(3-f.used),'strike(-1)'):'')+btn('暂离','closePop()')+'</div>');c=$('enemy').getContext('2d');stamp(demon,0,0,4);c=ctx}
function strike(j){let f=fight,q=f.queue.shift();if(j<0){f.used++;if(f.attempts<27)f.firstAI++}if(j>0){f.miss.push(q.id);if(f.attempts<27)f.firstMiss.push(q.id);f.queue.push(q)}f.attempts++;tone(j>0?155:830);show(j>0?'护甲未破 · 稍后重试':'命中！魔王 −10 HP','<div class="bar"><div style="width:'+f.queue.length/27*100+'%"></div></div><p>'+q.exam+'<br><b>'+q.opts[0]+'</b></p><p>'+q.info+'</p><small>'+source(q)+'</small><div class="actions">'+btn(f.queue.length?'继续出击':'领取报告','battle()','primary')+'</div>')}
resize();build();requestAnimationFrame(frame);

