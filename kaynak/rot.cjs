const {chromium}=require('playwright-core');(async()=>{
let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1200,height:810}})
p.on('pageerror',console.error);p.setDefaultTimeout(4000)
await p.goto(require('url').pathToFileURL(require('path').resolve('../outputs/velia-360.html')).href)
await p.waitForTimeout(1100)
for(let i=0;i<=4;i++){
console.log(await p.innerText('#label'));await p.locator('#hero').screenshot({path:'rot'+i+'.jpg',quality:94});await p.click('#next');await p.waitForTimeout(640)}
await b.close()})().catch(e=>{console.log(e);process.exit(1)})
