const {chromium}=require('playwright-core'),assert=require('assert');
(async()=>{
 const b=await chromium.launch({channel:'chrome'}),p=await b.newPage({viewport:{width:1280,height:850},deviceScaleFactor:.65})
 let errors=[];p.on('pageerror',e=>errors.push(String(e)));p.on('requestfailed',r=>errors.push(r.url()))
 await p.goto(require('url').pathToFileURL(require('path').resolve('../Pudra-RIFE-Flow.html')).href)
 await p.waitForFunction(()=>document.querySelector('output').value==='6 / 96'&&cache.size>=9)
 await p.waitForTimeout(180);await p.screenshot({path:'desk9.jpg',fullPage:true})
 await p.click('[data-j="33"]');await p.waitForTimeout(180);assert.equal(await p.innerText('output'),'34 / 96')
 await p.click('#source');await p.waitForTimeout(150);assert.equal(await p.innerText('#type'),'Kaynak kare')
 await p.click('#source');await p.waitForTimeout(150);assert.equal(await p.innerText('output'),'34 / 96')
 await p.click('[data-j="0"]');await p.click('#left');await p.waitForTimeout(150);assert.equal(await p.innerText('output'),'96 / 96')
 await p.click('#play');await p.waitForTimeout(540);await p.click('#play')
 await p.setViewportSize({width:390,height:844});await p.click('text=Kaplar');await p.click('[data-j="24"]');await p.waitForTimeout(160);await p.screenshot({path:'mob9.jpg',fullPage:true})
 const r=await p.locator('canvas').last().boundingBox();await p.mouse.move(r.x+15,r.y+60);await p.mouse.down();await p.mouse.move(r.x+105,r.y+60);await p.mouse.up();await p.waitForTimeout(180)
 console.log(await p.innerText('output'),errors);assert(!errors.length);await b.close()
})().catch(e=>{console.log(e);process.exit(1)})

