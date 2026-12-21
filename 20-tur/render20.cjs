const {chromium}=require('playwright-core'),path=require('path'),{pathToFileURL}=require('url'),fs=require('fs')
;(async()=>{
 const b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']})
 try{
 let n=Number(process.argv[2]||8),w=Number(process.argv[3]||420)
 let p=await b.newPage({viewport:{width:w,height:w}})
 p.on('pageerror',e=>console.error(e.message));p.on('console',m=>{if(m.type()==='error')console.log(m.text())})
 await p.goto(pathToFileURL(path.resolve('../S-tyen-3D/17-kirmizi/index.html')).href+'?capture')
 await p.waitForSelector('body[data-ready]',{timeout:12000})
 fs.mkdirSync('guideFrames20',{recursive:true})
 for(let i=0;i<n;i++){
 let data=await p.evaluate(([i,n])=>{window.turn(-Math.PI*2*i/n,.085);return document.querySelector('canvas').toDataURL('image/png').split(',')[1]},[i,n])
 fs.writeFileSync('guideFrames20/'+String(i).padStart(3,'0')+'.png',Buffer.from(data,'base64'))
 if(i%40===0)console.log(i)
 }
 }finally{await b.close()}
})()

