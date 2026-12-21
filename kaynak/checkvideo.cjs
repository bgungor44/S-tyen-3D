const {chromium}=require('playwright-core');(async()=>{
const browser=await chromium.launch({channel:'chrome'}),p=await browser.newPage()
p.on('pageerror',console.error)
await p.goto(require('url').pathToFileURL(require('path').resolve('../outputs/velia-video-360.html')).href)
await p.evaluate(async()=>{
const c=document.createElement('canvas'),g=c.getContext('2d'),chunks=[],r=new MediaRecorder(c.captureStream(30),{mimeType:'video/webm'});r.ondataavailable=e=>chunks.push(e.data)
let done=new Promise(ok=>r.onstop=ok);r.start()
for(let n=0;n<50;n++){g.fillStyle='hsl('+n*7+' 60% 50%)';g.fillRect(0,0,300,150);await new Promise(ok=>setTimeout(ok,38))}
r.stop();await done;load(new File(chunks,'test.webm',{type:'video/webm'}))})
await p.waitForTimeout(450);console.log(await p.innerText('#status'),await p.evaluate(()=>v.duration))
if(await p.isVisible('#build')){await p.click('#build');await p.waitForSelector('#auto',{timeout:18000});await p.click('#auto');await p.waitForTimeout(400);console.log(await p.innerText('#angle'),await p.innerText('#status'))}
await browser.close()})().catch(e=>{console.log(e);process.exit(1)})
