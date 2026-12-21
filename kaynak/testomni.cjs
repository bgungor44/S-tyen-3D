const {chromium}=require('playwright-core');(async()=>{
const browser=await chromium.launch({channel:'chrome'}),p=await browser.newPage({viewport:{width:390,height:844}})
p.on('pageerror',console.error)
await p.goto(require('url').pathToFileURL(require('path').resolve('../index.html')).href)
await p.click('text=Omni turu');await p.click('button');await p.waitForTimeout(500);await p.mouse.move(80,135);await p.mouse.down();await p.mouse.move(240,135);await p.mouse.up();await p.waitForTimeout(350);console.log(await p.evaluate(()=>[v.duration,v.currentTime,v.paused,document.body.scrollWidth]));await p.click('text=orijinal yakın çekimi');console.log(await p.innerText('#note'));await browser.close()})().catch(e=>{console.log(e);process.exit(1)})
