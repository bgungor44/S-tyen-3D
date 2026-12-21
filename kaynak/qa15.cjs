const {chromium}=require('playwright-core'),path=require('path'),{pathToFileURL}=require('url'),assert=require('assert')
;(async()=>{let b=await chromium.launch({channel:'chrome'}),p=await b.newPage({viewport:{width:1250,height:845}})
try{
let errors=[];p.on('pageerror',e=>errors.push(e.message));p.on('requestfailed',r=>errors.push(r.url().slice(-70)))
let site=pathToFileURL(path.resolve('../')).href+'/'
await p.goto(site+'15-studyo/index.html');await p.waitForFunction(()=>document.querySelector('#photo').naturalWidth>0)
await p.screenshot({path:'desk15.jpg',quality:93})
for(let opt of await p.locator('option').all()){await p.selectOption('select',await opt.getAttribute('value'))
for(let a of [90,180,45,0]){await p.click('[data-a="'+a+'"]');assert.equal(await p.locator('output').innerText(),a+'°')}
await p.mouse.move(280,280);await p.mouse.down();await p.mouse.move(470,270,{steps:8});await p.mouse.up();assert.notEqual(await p.locator('output').innerText(),'0°')}
await p.click('#play');await p.waitForTimeout(240);await p.click('#play')
for(let i of await p.locator('.refs button').all()){await i.click();await p.waitForFunction(()=>document.querySelector('#photo').naturalWidth>0);await p.click('#return')}
await p.setViewportSize({width:390,height:830});await p.selectOption('select','0');await p.click('[data-a="90"]');await p.screenshot({path:'mob15.jpg'})
console.log(await p.evaluate(()=>[document.body.scrollWidth,document.querySelector('#photo').src.split('/').slice(-2)]))
await p.goto(site+'index.html');await p.frameLocator('#tour').locator('#photo').waitFor({state:'visible',timeout:5000});console.log('root',errors.slice(0,6))
}finally{await b.close()}})()

