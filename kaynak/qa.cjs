const {chromium}=require('playwright-core');(async()=>{
let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1280,height:880}})
p.on('pageerror',console.error);p.setDefaultTimeout(4000)
await p.goto(require('url').pathToFileURL(require('path').resolve('../outputs/karsilastir.html')).href)
let [,a,c]=p.frames();await a.click('.views button:last-child');await a.click('.colors button:nth-child(4)');await p.click('nav button:last-child');console.log(await c.evaluate(()=>captureState()))
await c.click('.views button:first-child');await c.click('.colors button:first-child');await p.mouse.move(400,420);await p.mouse.down();await p.mouse.move(550,430,{steps:4});await p.mouse.up();await p.click('nav button:first-of-type');console.log(await a.evaluate(()=>captureState()))
await a.click('.views button:first-child');await p.setViewportSize({width:1380,height:690})
await p.addStyleTag({content:'iframe{visibility:visible!important;width:50%}iframe+iframe{left:50%}nav{justify-content:space-around}span{display:none}button{color:white!important;background:none!important;border:0;font-size:18px}'})
for(let f of [a,c]){await f.addStyleTag({content:'header,article,.tools,.hint,.tag,.views{display:none}main{display:block}section{height:100vh}'});await f.evaluate(()=>document.querySelector(".views button").click())}
await p.waitForTimeout(600);await p.screenshot({path:'../outputs/velia.jpg',quality:94});await b.close()})().catch(e=>{console.log(e);process.exit(1)})

