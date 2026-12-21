const {chromium}=require('playwright-core');(async()=>{
const browser=await chromium.launch({channel:'chrome'}),p=await browser.newPage({viewport:{width:1250,height:850},deviceScaleFactor:.5});
p.on('pageerror',console.error)
await p.goto(require('url').pathToFileURL(require('path').resolve('../05-nano-omni/index.html')).href)
console.log(await p.evaluate(()=>[...document.images].map(x=>x.naturalWidth)))
await p.click('#detail');await p.click('text=Yan yana');await p.click('#play');await p.waitForTimeout(900);await p.click('#play');
console.log(await p.evaluate(()=>vs.map(v=>[v.duration,v.currentTime,v.paused])))
await p.screenshot({path:'nano-compare.jpg'});await p.setViewportSize({width:390,height:844});await p.click('text=Üç referans');await p.mouse.move(90,210);await p.mouse.down();await p.mouse.move(240,210);await p.mouse.up();await p.waitForTimeout(400);console.log(await p.evaluate(()=>[vs[0].currentTime,document.body.scrollWidth]));await p.screenshot({path:'nano-phone.jpg',fullPage:true});await browser.close()})().catch(e=>{console.log(e);process.exit(1)})

