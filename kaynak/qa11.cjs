const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),{chromium}=require('playwright-core'),assert=require('assert')
const root=path.resolve('../outputs/Sütyen 3D'),d=root+'/11-doku'
;(async()=>{
const b=await chromium.launch({channel:'chrome'}),p=await b.newPage({viewport:{width:1200,height:880},deviceScaleFactor:.55})
try{
p.on('pageerror',e=>console.log(e.message))
await p.goto(pathToFileURL(d+'/index.html').href)
await p.waitForFunction(()=>done==='0,0,false')
await p.mouse.dblclick(210,300);await p.waitForFunction(()=>done==="0,0,true"); await p.click("#zoom");await p.waitForFunction(()=>done==="0,0,false");await p.screenshot({path:'qa11.jpg'})
await p.click('#prev');await p.waitForFunction(()=>done==='239,239,false')
await p.click('nav button:nth-child(3)');await p.waitForFunction(()=>done==='96,96,false')
await p.click('#zoom');await p.click('#play');await p.waitForTimeout(550);await p.click('#play')
console.log(await p.evaluate(()=>done))
await p.mouse.move(300,300);await p.mouse.down();await p.mouse.move(405,300,{steps:10});await p.mouse.up()
console.log(await p.evaluate(()=>[pos,vel]));await p.waitForTimeout(900);console.log(await p.evaluate(()=>[pos,done]))
await p.setViewportSize({width:360,height:740})
console.log(await p.evaluate(()=>[document.body.scrollWidth,innerWidth, new Set(phases.map(x=>{show(x);return index})).size]))
}finally{await b.close()}
})()

