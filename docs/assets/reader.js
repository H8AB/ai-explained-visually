'use strict';
const el=id=>document.getElementById(id),all=s=>Array.from(document.querySelectorAll(s));
const zh=document.documentElement.lang.startsWith('zh'),tr=(a,b)=>zh?a:b;
const code=document.body.dataset.id;
function syncSwitch(){
 const opened=all('details[open]').map(e=>e.id);
 let url=new URL(el('switch').href);url.hash=location.hash;url.search='';
 if(opened.length)url.searchParams.set('open',opened.join(','));
 if(el('q')&&el('q').value)url.searchParams.set('q',el('q').value);
 if(el('slider'))url.searchParams.set('v',el('slider').value);
 el('switch').href=url.href
}
const params=new URLSearchParams(location.search);
if(el('q')){
 const input=el('q'),cards=all('.card'),allSeasons=all('.season');
 document.querySelector('.tools').hidden=false;
 const quick=el('showdemos')||document.createElement('button');
 if(!quick.parentElement)document.querySelector('.tools').appendChild(quick);
 quick.parentElement.hidden=false;
 quick.onclick=()=>{
  input.value=quick.getAttribute('aria-pressed')==='true'?'':tr('互动演示','interactive');
  filter()
 };
 function filter(){
   const phrase=input.value.trim().toLowerCase();
   const showing=phrase==='互动演示'||phrase==='interactive';
   quick.setAttribute('aria-pressed',String(showing));
   quick.textContent=showing?tr('返回全部 72 课','Show all 72 lessons'):tr('只看 12 个互动演示','Show 12 interactive examples');
   let count=0;
   for(const c of cards){
     c.hidden=phrase!==''&&!(c.dataset.find+' '+c.textContent).toLowerCase().includes(phrase);
     if(!c.hidden)count++
   }
   for(const section of allSeasons)section.hidden=!section.querySelector('.card:not([hidden])');
   document.querySelector('.seasons').hidden=!!phrase;
   el('results').textContent=phrase?tr('找到 '+count+' 课',count+' lessons found'):'';
   syncSwitch()
 }
 for(const a of all('a[href^="#s"]'))a.addEventListener('click',()=>{if(input.value){input.value='';filter()}});
 input.value=params.get('q')||'';input.addEventListener('input',filter);
 el('clear').onclick=()=>{input.value='';filter();input.focus()};
 filter();
}
if(el('image')&&el('zoom').showModal){
 const modal=el('zoom'),large=modal.querySelector('img');
 function enlarge(ev){ev.preventDefault();large.src=el('image').href;modal.classList.remove('full');modal.showModal();modal.scrollLeft=0;modal.scrollTop=0}
 el('image').onclick=el('expand').onclick=enlarge;
 large.onclick=()=>modal.classList.toggle('full');el('close').onclick=()=>modal.close()
}
const f=n=>String(+n.toFixed(3));
const demos={
 K3:[0,100,1,80,tr('办成的咨询数','Cases resolved'),v=>{
   const unit=v?f(60/v):null;
   return tr('100 件咨询共花 60 元。','100 incoming cases cost 60 yuan. ')+(v?tr('办成一件平均花 '+unit+' 元。','Each resolution costs '+unit+' yuan on average.'):tr('没有一件办成，无法计算每件办成的费用。','No successes. Cost per resolution is undefined.'))
 }],
 L3:[0,12,1,3,tr('每月处理的批数','Batches per month'),v=>{
   const cost=30+60*v,old=72*v,saving=old-cost;
   return tr('原来 '+old+' 元，现在 '+cost+' 元，含月费 30 元。','Old cost '+old+' yuan. New cost '+cost+' yuan including a 30-yuan fee. ')+(saving>0?tr('每月少花 '+saving+' 元。接入费 120 元，需 '+Math.ceil(120/saving)+' 个整月才能收回。','Monthly saving '+saving+' yuan. Recover the 120-yuan setup fee by month '+Math.ceil(120/saving)+'.'):tr('每月多花 '+(-saving)+' 元，无法收回接入费。','Monthly cost rises by '+(-saving)+' yuan. Setup is never recovered at this volume.'))
 }],
 K4:[0,60,1,15,tr('每件投诉返工费用（元）','Rework per complaint (yuan)'),v=>{
   const cost=38.4+2*v;
   return tr('模型费 38.4 元，加上两件投诉返工 '+2*v+' 元，共 '+f(cost)+' 元。','Model fees 38.4 yuan plus '+2*v+' for two complaints gives '+f(cost)+' yuan. ')+tr('原来 100 元，现'+(cost>100?'多花':'少花')+f(Math.abs(100-cost))+' 元。','Compared with the original 100, that is '+f(Math.abs(100-cost))+' yuan '+(cost>100?'more.':'less.'))
 }],
 L4:[0,24,1,6,tr('换服务后使用的月数','Months after switching'),v=>{
   const net=300*v-2400;
   return tr('每月省 300 元，迁移费 2,400 元。','Save 300 yuan a month after a 2,400-yuan migration. ')+(net===0?tr('刚好收回迁移费。','Exactly breaks even.'):net>0?tr('累计净省 '+net+' 元。','Net saving '+net+' yuan.'):tr('还差 '+(-net)+' 元才能收回迁移费。',(-net)+' yuan left to recover.'))
 }],
 C5:[0,14,1,5,tr('新书单的退货人数','Returns on the new list'),v=>{
   const diff=14-v-10;
   return tr('每组 100 人。旧书单留下 10 本，新书单买了 14 本，留下 '+(14-v)+' 本。','Each group has 100 readers. The old list kept 10 books. Buyers on the new list keep '+(14-v)+' of 14. ')+(diff===0?tr('两组持平。','The groups tie.'):tr('新书单'+(diff>0?'多':'少')+'留下 '+Math.abs(diff)+' 本。',Math.abs(diff)+' '+(diff>0?'more':'fewer')+' on the new list.'))+tr('点击人数仍是旧版 30、新版 45。',' Clickers remain 30 vs. 45.')
 }],
 L5:[50,250,5,150,tr('每周咨询件数','Weekly inquiries'),v=>{
   const total=v*4+60,delta=total-600;
   return tr('现在每件 4 分钟，另需复核 60 分钟，每周共 '+total+' 分钟。','Four minutes per case and 60 for review give '+total+' minutes a week. ')+(delta===0?tr('与原来的 600 分钟持平。','Equal to the original 600 minutes.'):tr('比原来每周'+(delta>0?'多用':'少用')+Math.abs(delta)+' 分钟。',Math.abs(delta)+' minutes '+(delta>0?'above':'below')+' the original 600.'))
 }],

 J1:[0,100,5,50,tr('报警门槛','Alert threshold'),v=>{
 const books=[[90,true],[70,false],[55,true],[50,false],[30,false],[10,false]];
 let flag=0,miss=0,falseAlarm=0;
 const rows=books.map(([s,damaged])=>{
    const alert=s>=v;if(alert)flag++;if(!alert&&damaged)miss++;if(alert&&!damaged)falseAlarm++;
    const status=alert?(damaged?tr('检出','Hit'):tr('误报','False alert')):(damaged?tr('漏掉','Miss'):tr('放行','Clear'));
    return '<span class="'+(alert?'flag':damaged?'miss':'')+'">'+s+'<br>'+status+'</span>'}).join('');
 return '<div class="lot">'+rows+'</div><p>'+tr('复核 '+flag+' 本，误报 '+falseAlarm+' 本，漏掉 '+miss+' 本。破损的两本得 90 和 55 分，达到门槛就检查。','Review '+flag+' books. False alerts: '+falseAlarm+'. Misses: '+miss+'. The damaged copies score 90 and 55. Scores at or above the cut trigger review.')+'</p>'}],
 L1:[0,40000,1000,10000,tr('每月调用次数','Monthly calls'),v=>{
   const a=600+0.01*v,b=0.04*v;
   return tr('自建 '+f(a)+' 元，购买服务 '+f(b)+' 元。','Self-hosted CNY '+f(a)+', hosted CNY '+f(b)+'. ')+(a===b?tr('两种方案费用相同。','Equal cost.'):tr((a>b?'购买服务':'自建')+'少花 '+f(Math.abs(a-b))+' 元。',(a>b?'Hosted':'Self-hosted')+' saves CNY '+f(Math.abs(a-b))+'.'))+'<br>'+tr('自建每月 600 元另加每次 0.01 元，外购每次 0.04 元。','Self-hosting costs 600 plus 0.01 per call. Hosted access costs 0.04 per call.') }],
 D2:[0,0.6,0.05,0.1,tr('学习步长','Learning rate'),v=>{
    const w=1+4*v,p=2*w,c=(p-4)**2/2;
    return tr('新权重 ','New weight ')+f(w)+tr('，预测值 ','. Prediction ')+f(p)+tr('，损失 ','. Loss ')+f(c)+'<br>'+tr('从原权重 1 出发，只更新一次。原损失为 2。步长过大会越过最低点。','One update from weight 1. Initial loss is 2. A large step can overshoot the minimum.') }],
 I2:[0,100,5,50,tr('需要排队的概率（%）','Chance of a queue (%)'),v=>{
   const minutes=2+6*v/100;
   return tr('近路平均用时 '+f(minutes)+' 分钟。远路固定 5 分钟。','The shortcut averages '+f(minutes)+' minutes. The detour always takes 5. ')+(minutes===5?tr('平均相同，近路有时要用 8 分钟。','Equal means. The shortcut can take 8 minutes.'):minutes<5?tr('近路平均更快。','The shortcut is faster on average.'):tr('远路平均更快。','The detour is faster on average.'))}],
 J2:[0,50,1,30,tr('实际破损的件数','Damaged parcels'),v=>{
 const gap=2*v-80;return tr('50 件中有 '+v+' 件破损，实际占 '+(v*2)+'%。预测为 80%。','Of 50 parcels, '+v+' were damaged ('+(2*v)+'%). The estimate was 80%. ')+(gap===0?tr('这批两者相符。','They match for this batch.'):tr('预测比实际'+(gap>0?'低':'高')+Math.abs(gap)+' 个百分点。','Forecast is '+Math.abs(gap)+' percentage points '+(gap>0?'below':'above')+' the observed share.')) }],
 K2:[0.2,3,0.1,1.2,tr('处理输入用时（秒）','Input processing (s)'),v=>{
   return tr('首个词元出现需 '+f(v+.4)+' 秒，回答结束需 '+f(v+1.4)+' 秒。','First token after '+f(v+.4)+' s. Completion after '+f(v+1.4)+' s. ')+'<br>'+tr('排队 0.3 秒，首个词元生成 0.1 秒，接着生成 20 个词元共 1 秒。忽略网络用时。','Queue 0.3 s, generate the first token in 0.1 s, then 20 more in 1 s. Network time is omitted.') }]
};
if(el('demo')&&demos[code]){
 const [min,max,step,base,label,draw]=demos[code];
 el('demo').hidden=false;
 el('demo').innerHTML='<details id="calc"><summary>'+tr('调整数字，看结果怎么变','Interactive example')+'</summary><div class="body"><div class="demohead"><label for="slider">'+label+'</label><output for="slider"></output></div><input type="range" id="slider" min="'+min+'" max="'+max+'" step="'+step+'"><div class="ticks"><span>'+min+'</span><span>'+max+'</span></div><div class="demoout" aria-live="polite"></div><p class="dim">'+tr('虚构数据，仅用于说明计算。','Illustrative data only.')+'</p><button id="reset">'+tr('恢复原例','Reset')+'</button></div></details>';
 const s=el('slider');
 function update(){document.querySelector('output').textContent=s.value;document.querySelector('.demoout').innerHTML=draw(+s.value);syncSwitch()}
 s.value=params.get('v')||base;s.oninput=update;el('reset').onclick=()=>{s.value=base;update()};update();
}
const ids=(params.get('open')||'').split(',');
for(const d of all('details')){if(ids.includes(d.id)||location.hash==='#'+d.id)d.open=true;d.ontoggle=syncSwitch}
window.onhashchange=syncSwitch;el('switch').addEventListener('click',syncSwitch);syncSwitch();
let restore=[];window.onbeforeprint=()=>{restore=all('details').map(d=>d.open);all('details').forEach(d=>d.open=true)};
window.onafterprint=()=>{all('details').forEach((d,i)=>d.open=restore[i])}


const download=document.querySelector('a[download]');
if(download&&location.protocol==='file:'){
 download.target='_blank';download.rel='noopener';download.removeAttribute('download');
 download.id='original';download.textContent=tr('打开原图另存 ↗','Open original ↗');
}

// Compare calendar dates locally. No network calls or background updates.
const now=new Date(),today=[now.getFullYear(),String(now.getMonth()+1).padStart(2,'0'),String(now.getDate()).padStart(2,'0')].join('-');
for(const item of all('[data-due]')){
 if(item.dataset.due<today){
  item.classList.add('overdue');
  item.textContent=tr('待复核 · 原计划 ','Review pending · previously due ')+item.dataset.due+tr('。产品信息请以原文为准。','. Check the source for changes.');
 }
}
for(const block of all('details')){
 if(block.querySelector('.overdue')){
  const tag=document.createElement('span');tag.className='overdue';
  tag.textContent=tr('　有资料待复核',' · Review pending');block.querySelector('summary').appendChild(tag)
 }
}
