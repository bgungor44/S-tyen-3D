const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),{chromium}=require('playwright-core'),assert=require('assert')
const root=path.resolve('../outputs/Sütyen 3D'),d=root+'/10-gelistirilmis'
let file=root+'/index.html',s=fs.readFileSync(file,'utf8')
if(!s.includes('10-gelistirilmis'))fs.writeFileSync(file,s.replace('<small>Mankensiz deneme</small>','<a style="display:inline-block;margin:10px 0;background:#592f3c;color:white;padding:10px 16px;border-radius:26px;text-decoration:none" href="10-gelistirilmis/index.html">96 ve 240 kareyi karşılaştır ↗</a><br><small>Mankensiz deneme</small>'))
;(async()=>{
const b=await chromium.launch({channel:'chrome'}),p=await b.newPage({viewport:{width:1200,height:880},deviceScaleFactor:.55})
try{
p.on('pageerror',e=>console.log(e.message))
await p.goto(pathToFileURL(d+'/index.html').href)
await p.waitForFunction(()=>done==='0,0,false')
await p.screenshot({path:'qa10.jpg'})
await p.click('#prev');await p.waitForFunction(()=>done==='0,239,false')
await p.click('nav button:nth-child(3)');await p.waitForFunction(()=>done==='48,96,false')
await p.click('#zoom');await p.click('#play');await p.waitForTimeout(550);await p.click('#play')
console.log(await p.evaluate(()=>done))
await p.mouse.move(300,300);await p.mouse.down();await p.mouse.move(405,300,{steps:10});await p.mouse.up()
console.log(await p.evaluate(()=>[pos,vel]));await p.waitForTimeout(900);console.log(await p.evaluate(()=>[pos,done]))
await p.setViewportSize({width:360,height:740})
console.log(await p.evaluate(()=>[document.body.scrollWidth,innerWidth, new Set(phases.map(x=>{show(x);return index})).size]))
}finally{await b.close()}
})()
