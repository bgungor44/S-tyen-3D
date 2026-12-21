const {chromium}=require('playwright-core');(async()=>{
let b=await chromium.launch({channel:'chrome'}),p=await b.newPage({viewport:{width:1360,height:850}})
p.on('pageerror',console.error);p.setDefaultTimeout(3000)
await p.goto(require('url').pathToFileURL(require('path').resolve('../outputs/velia-studyo.html')).href)
await p.waitForTimeout(690);await p.screenshot({path:'../outputs/studyo.jpg',quality:93})
await p.click('.colors button:nth-child(2)');await p.mouse.move(610,380);await p.mouse.down();await p.mouse.move(390,390);await p.mouse.up();await p.waitForTimeout(500);console.log(await p.innerText('#label'))
await p.click('#plus');await p.click('#next');await p.click('#next');await p.click('.sizes button:nth-child(3)');await p.click('#add');console.log(await p.innerText('dialog'));await p.click('#close')
await p.setViewportSize({width:390,height:844});await p.waitForTimeout(550);await p.screenshot({path:'mobile3.jpg'});await b.close()})().catch(e=>{console.log(e);process.exit(1)})
