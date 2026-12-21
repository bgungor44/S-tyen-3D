const {chromium}=require('playwright-core'),path=require('path'),{pathToFileURL}=require('url')
;(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:840,height:760},deviceScaleFactor:.62})
try{
p.on('pageerror',e=>console.log(e.message))
await p.goto(pathToFileURL(path.resolve('../12-model/index.html')).href)
await p.waitForSelector('body[data-ready]',{timeout:8000})
for(let i of [0,1,2,3,4,5]){
if(i)await p.click('[data-view="'+i+'"]')
await p.waitForTimeout(900);await p.locator('main').screenshot({path:'qa12'+i+'.jpg',quality:95})}
await p.setViewportSize({width:390,height:780});await p.waitForTimeout(450);await p.screenshot({path:'qa12m.jpg'})
}finally{await b.close()}})()
