const {chromium}=require('playwright-core'),path=require('path'),{pathToFileURL}=require('url'),assert=require('assert')
;(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1280,height:830}})
try{
let errors=[];p.on('pageerror',e=>errors.push(e.message))
await p.goto(pathToFileURL(path.resolve('../14-karsilastirma/index.html')).href)
await p.waitForSelector('body[data-ready]',{timeout:14000})
const snap=async()=>Promise.all([0,1,2].map(i=>p.locator('canvas').nth(i).screenshot({type:'jpeg'})))
let a=await snap()
for(let x of [200,610,1010]){
 await p.mouse.move(x,350);await p.mouse.down();await p.mouse.move(x+120,385,{steps:8});await p.mouse.up();await p.waitForTimeout(700)
 let next=await snap()
 console.log('drag',x,next.map((x,i)=>!x.equals(a[i])));a=next
}
await p.click('#reset');await p.waitForTimeout(850)
await p.click('#spin');await p.waitForTimeout(450);await p.click('#spin');await p.click('#reset')
await p.click('#solo');await p.waitForTimeout(800)
await p.screenshot({path:'solo14.jpg',quality:96})
await p.click('#solo');await p.setViewportSize({width:380,height:790});await p.waitForTimeout(450);await p.screenshot({path:'mob14.jpg'})
console.log(errors,await p.evaluate(()=>[document.body.scrollWidth,document.body.scrollHeight]))
}finally{await b.close()}})()
