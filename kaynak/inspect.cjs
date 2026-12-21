const {chromium}=require('playwright-core');(async()=>{
const browser=await chromium.launch({channel:'chrome'}),p=await browser.newPage({viewport:{width:1150,height:770},deviceScaleFactor:0.5})
p.on('pageerror',console.error)
await p.goto(require('url').pathToFileURL(require('path').resolve('../index.html')).href)
for(let i=0;i<8;i++){await p.locator('.options button').nth(i).click();await p.evaluate(()=>pic.decode());await (i?p.locator('section'):p).screenshot({path:'q'+i+'.jpg'});if(i===1){await p.click('#play');await p.waitForTimeout(620);console.log(await p.innerText('#count'));await p.click('#prev')}}
await p.setViewportSize({width:390,height:844});await p.click('text=Kumaş');await p.click('#zoom');await p.screenshot({path:'q8.jpg',fullPage:true});console.log(await p.evaluate(async()=>{let v=document.createElement('video');v.src=document.querySelector('footer a').href;await v.play();return [v.duration,v.videoWidth,document.body.scrollWidth]}))
await browser.close()})().catch(e=>{console.log(e);process.exit(1)})
