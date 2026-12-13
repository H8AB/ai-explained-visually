const {chromium}=require('playwright-core'),fs=require('fs'),path=require('path'),assert=require('assert')
process.chdir(path.resolve(__dirname,'..')); fs.mkdirSync('work',{recursive:true})
;(async()=>{let b=await chromium.launch({channel:'chrome',headless:true});const base='file://'+path.resolve('docs')+'/';let status=[];
try{
for(let w of [1360,390]){
const p=await b.newPage({viewport:{width:w,height:w>600?980:844},deviceScaleFactor:1});let errors=[];
p.setDefaultTimeout(4000);p.on('pageerror',e=>errors.push(e.message));p.on('requestfailed',e=>errors.push(e.url()))
for(let l of ['zh','en']){
 await p.goto(base+(l==='en'?'en/':'')+'index.html')
 assert.equal(await p.locator('.card').count(),72)
 await p.screenshot({path:'work/home-'+l+w+'.png'})
 await p.fill('#q','反向传播');assert(await p.locator('.card:visible').count()>=1);assert(await p.locator('.card:visible').count()<10);await p.click('#clear');assert.equal(await p.locator('.card:visible').count(),72)
 await p.click('#showdemos');assert.equal(await p.locator('.card:visible').count(),12)
 await p.click('#switch');assert.equal(await p.locator('.card:visible').count(),12)
 await p.click('#switch');await p.click('#showdemos');assert.equal(await p.locator('.card:visible').count(),72)
 assert.equal(await p.locator('.path .smallink').count(),72)
 assert(await p.evaluate(()=>document.body.scrollWidth<=innerWidth))
 for(let f of fs.readdirSync('docs/'+l).filter(x=>/^[A-L][0-5].html$/.test(x))){
  await p.goto(base+l+'/'+f)
  let s=await p.evaluate(()=>{for(const x of document.querySelectorAll('details'))x.open=true;
  return [document.title,document.body.scrollWidth,document.querySelector('.poster').naturalWidth,document.querySelector('#switch').href]})
  assert(s[1]<=w,JSON.stringify([f,w,s]));assert(s[2]>=900);assert(s[3].split('?')[0].endsWith('/'+(l==='en'?'zh':'en')+'/'+f));}
}
await p.goto(base+'zh/J1.html')
await p.screenshot({path:'work/lesson-'+w+'.png'})
await p.click('#calc summary')
for(let v of [50,80,95]){
 let t=await p.evaluate(v=>{let s=document.querySelector('#slider');s.value=v;s.dispatchEvent(new Event('input'));return document.querySelector('.demoout').innerText},v)
 assert(t.includes(['复核 4 本，误报 2 本，漏掉 0 本','复核 1 本，误报 0 本，漏掉 1 本','复核 0 本，误报 0 本，漏掉 2 本'][[50,80,95].indexOf(v)]),t)
}
await p.click('#switch');await p.waitForSelector('#calc[open]');assert.equal(await p.locator('#slider').inputValue(),'95');await p.click('#reset');assert.equal(await p.locator('#slider').inputValue(),'50')
await p.click('#expand');await p.click('dialog img');assert(await p.isVisible('dialog.full'));await p.click('#close')
const [popup]=await Promise.all([p.waitForEvent('popup'),p.click('#original')]);await popup.waitForLoadState();assert(popup.url().endsWith('/posters/en/J1.png'));await popup.close()
for(let [id,val] of Object.entries({I2:'5 分钟',D2:'0.72',L1:'700 元',J2:'60%',K2:'2.6 秒',K3:'0.75 元',L3:'少花 6 元',K4:'68.4 元',L4:'600 元',C5:'9 本',L5:'660 分钟'})){
 await p.goto(base+'zh/'+id+'.html');await p.click('#calc summary');let tp=await p.locator('.demoout').innerText();assert(tp.includes(val),tp)
}
for(const [id,v,expected] of [['K3',0,'无法计算'],['L3',2,'多花 6 元'],['K4',40,'118.4 元'],['L4',8,'刚好收回'],['C5',4,'持平'],['L5',135,'持平']]){
 await p.goto(base+'zh/'+id+'.html?open=calc&v='+v)
 assert((await p.locator('.demoout').innerText()).includes(expected),id+' at '+v)
}
await p.goto(base+'zh/L5.html');await p.locator('.pn a').last().click();assert(p.url().endsWith('index.html'))
assert.deepStrictEqual(errors,[]);status.push('Chrome '+w+'px, 2 indexes, 144 lessons, 12 controls, search/zoom/language state/open original OK');console.log(status.at(-1));await p.close()
}
let p=await b.newPage({javaScriptEnabled:false,viewport:{width:320,height:740}})
await p.goto(base+'index.html');assert.equal(await p.locator('.card').count(),72);await p.locator('.card').nth(2).click();await p.click('#mechanism summary');assert(await p.locator('#mechanism .body').isVisible());await p.click('#switch');assert(p.url().endsWith('en/G0.html'));await p.click('#evidence summary');assert(await p.locator('#evidence .body').isVisible());status.push('No JavaScript, 320px, index links, G0 content zh/en and primary sources OK')
const server=require('http').createServer((req,res)=>{let f=path.join(path.resolve('docs'),new URL(req.url,'http://localhost').pathname);if(!fs.existsSync(f)||fs.statSync(f).isDirectory()){res.writeHead(404);res.end();return}res.setHeader('Content-Type',({html:'text/html; charset=UTF-8',png:'image/png',js:'application/javascript',css:'text/css'})[f.split('.').at(-1)]||'application/octet-stream');fs.createReadStream(f).pipe(res)})
await new Promise(done=>server.listen(0,'127.0.0.1',done))
try{let z=await b.newPage();await z.goto('http://127.0.0.1:'+server.address().port+'/zh/J1.html');const [download]=await Promise.all([z.waitForEvent('download'),z.click('a[download]')]);assert.equal(download.suggestedFilename(),'J1-zh.png');assert(!await download.failure());status.push('HTTP J1 Chinese PNG download OK')}finally{server.close()}
const later=await b.newPage({viewport:{width:390,height:844}})
await later.clock.setFixedTime(new Date('2026-12-28T12:00:00Z'));await later.goto(base+'index.html')
assert.equal(await later.locator('small.overdue').count(),5)
await later.goto(base+'zh/E1.html');assert(await later.locator('#evidence summary').innerText().then(s=>s.includes('待复核')))
await later.goto(base+'en/J0.html');assert.equal(await later.locator('small.overdue').count(),0)
status.push('Review dates, 2026-12-28 simulation, 5 reminders, E1 flagged and J0 unchanged OK')
fs.writeFileSync('work/results.log',status.join('\n')+'\n');
}finally{await b.close()}})().catch(err=>{console.error(err);process.exit(1)})
