const fs=require('fs'),read=p=>fs.readFileSync(p,'utf8')
let fonts=''
for(let [f,n,w] of [['manrope','M',500],['bodoni-moda','B',400]])for(let sub of ['latin','latin-ext'])fonts+='@font-face{font-family:'+n+';src:url(data:font/woff2;base64,'+fs.readFileSync('node_modules/@fontsource/'+f+'/files/'+f+'-'+sub+'-'+w+'-normal.woff2').toString('base64')+')}'
let old=read('base.js'),js=old.slice(old.indexOf('const $='),old.indexOf('let canvas'))+read('photo.js')+'\n'+old.match(/function mark[^\n]+/)[0]+'\n'+old.slice(old.indexOf('let size,color'),old.indexOf('window.captureState')).replace('cloth.color.set(v);trim.color.set(v).multiplyScalar(.74);if(w)draw()', "shade=i;paint();$('#tone').textContent=tones[i]+(i?' · Renk önizlemesi':'')")
const es=require('esbuild')
let photo=read('photo.js'),fill=photo.slice(photo.indexOf('if(shade)'),photo.indexOf('thumbs[i]')).replace('0,0,n,n','0,0,n,p.height')
js=old.slice(0,old.indexOf('let canvas'))+read('spin.js').replace('COLORFUNC',fill)+'\n'+js.slice(js.indexOf('function mark'))
let bundle=es.buildSync({stdin:{contents:js,resolveDir:process.cwd()},bundle:true,minify:true,write:false}).outputFiles[0].text
let gallery=read('gallery.html').replace('<button id=prev','<button id=spin title="Otomatik döndür">▷  360°</button><button id=closeup>Detay</button><button id=prev').replace('Sürükleyerek incele','Döndürmek için sürükle')
let html=read('page.html').replace(/<section>[\s\S]*?<\/section>/,gallery).replace('VERSION','Stüdyo 360°').replace('</style>',read('photo.css')+read('spin.css')+'</style>').replace('FONTS',fonts).replace('CODE',()=>bundle).replace('ASSET',()=> 'data:image/png;base64,'+fs.readFileSync('luna.png').toString('base64')).replace('TURNIMAGE',()=> 'data:image/png;base64,'+fs.readFileSync('turn.png').toString('base64'))
fs.writeFileSync('../outputs/velia-360.html',html)
