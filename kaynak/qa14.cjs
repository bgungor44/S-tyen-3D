const {chromium}=require('playwright-core'),path=require('path'),{pathToFileURL}=require('url')
;(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1120,height:760},deviceScaleFactor:1})
try{
p.on('console',m=>console.log(m.text().slice(0,100)));p.on('pageerror',e=>console.log(e.message))
await p.goto(pathToFileURL(path.resolve('../14-karsilastirma/index.html')).href)
await p.waitForSelector('body[data-ready]',{timeout:14000})
for(let i of [0,1,2,3,4]){
await p.locator('nav button').nth(i).click();await p.waitForTimeout(760);await p.locator('main').screenshot({path:'v14'+i+'.jpg',quality:96})
if(i===0)await p.screenshot({path:'full14.jpg',quality:95})
}
}finally{await b.close()}})()
