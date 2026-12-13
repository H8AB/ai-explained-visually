const fs=require("fs"),path=require("path"),{chromium}=require("playwright-core")
process.chdir(path.resolve(__dirname,'..')); fs.mkdirSync('work',{recursive:true})
;(async()=>{const b=await chromium.launch({channel:'chrome'});try{
const page=await b.newPage({viewport:{width:320,height:480}})
const out=path.resolve("docs")
for(const l of ['zh','en'])for(const file of fs.readdirSync(out+'/posters/'+l)){
const src=out+'/posters/'+l+'/'+file,dest=out+'/thumbs/'+l+'/'+file.slice(0,-4)+'.jpg';if(fs.existsSync(dest)&&fs.statSync(dest).mtimeMs>fs.statSync(src).mtimeMs)continue
fs.writeFileSync('work/thumb.html','<body style="margin:0;background:#fff4df"><img width="320" height="480" style="object-fit:contain" src="file://'+src+'">')
await page.goto("file://"+path.resolve('work/thumb.html')+'?l='+l+file);await page.evaluate(()=>document.images[0].decode())
await page.screenshot({type:"jpeg",quality:82,path:dest})
}
}finally{await b.close()}})()
