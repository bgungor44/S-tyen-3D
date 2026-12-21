const {chromium}=require('playwright-core'),assert=require('assert');(async()=>{
let b=await chromium.launch({channel:'chrome'}),p=await b.newPage({viewport:{width:1190,height:790},deviceScaleFactor:.65})
p.on('pageerror',console.error);p.on('requestfailed',r=>console.error(r.url()))
await p.goto(require('url').pathToFileURL(require('path').resolve('../index.html')).href)
let f=p.frames()[1];await f.waitForFunction(()=>cache.size===10&&[...cache.values()].every(a=>a.naturalWidth))
await p.screenshot({path:'wide8.jpg'});await f.click('#prev');assert.equal(await f.innerText('output'),'10 / 10');await f.click('#next');assert.equal(await f.innerText('output'),'1 / 10')
await f.click('#old');await f.waitForFunction(()=>cache.size===106&&[...cache.values()].every(a=>a.naturalWidth),{},{timeout:6000})
await f.click('#play');await p.waitForTimeout(500);console.log(await f.innerText('output'));await p.click('text=Kumaş');await p.click('text=360° döndür');await f.click('#new')
await p.setViewportSize({width:390,height:844});let r=await f.locator('canvas').boundingBox();await p.mouse.move(r.x+30,r.y+150);await p.mouse.down();await p.mouse.move(r.x+170,r.y+150);await p.mouse.up();console.log(await f.innerText('output'));await p.screenshot({path:'phone8.jpg',fullPage:true});await f.click('#zoom');await p.screenshot({path:'zoom8.jpg'});await b.close()})().catch(e=>{console.log(e);process.exit(1)})
