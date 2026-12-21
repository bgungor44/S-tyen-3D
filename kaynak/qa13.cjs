const {chromium}=require('playwright-core'),path=require('path'),{pathToFileURL}=require('url')
;(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1400,height:910},deviceScaleFactor:1})
try{
p.on('pageerror',e=>console.log(e.message))
await p.goto(pathToFileURL(path.resolve('../13-atolye/index.html')).href)
await p.waitForSelector('body[data-ready]',{timeout:14000})
for(let i of [0,1,2,3,4,5,6,7,8,9]){
await p.locator('nav button').nth(i).click();await p.waitForTimeout(760);await p.locator('canvas').last().screenshot({path:'v13'+i+'.jpg',quality:96})
if(i===0)await p.screenshot({path:'full13.jpg',quality:95})
}
}finally{await b.close()}})()
