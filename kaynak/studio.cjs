const fs=require('fs'),read=p=>fs.readFileSync(p,'utf8')
let fonts=''
for(let [f,n,w] of [['manrope','M',500],['bodoni-moda','B',400]])for(let sub of ['latin','latin-ext'])fonts+='@font-face{font-family:'+n+';src:url(data:font/woff2;base64,'+fs.readFileSync('node_modules/@fontsource/'+f+'/files/'+f+'-'+sub+'-'+w+'-normal.woff2').toString('base64')+')}'
let old=read('base.js'),js=old.slice(old.indexOf('const $='),old.indexOf('let canvas'))+read('photo.js')+'\n'+old.match(/function mark[^\n]+/)[0]+'\n'+old.slice(old.indexOf('let size,color'),old.indexOf('window.captureState')).replace('cloth.color.set(v);trim.color.set(v).multiplyScalar(.74);if(w)draw()', "shade=i;paint();$('#tone').textContent=tones[i]+(i?' · Renk önizlemesi':'')")
let html=read('page.html').replace(/<section>[\s\S]*?<\/section>/,read('gallery.html')).replace('VERSION','Stüdyo').replace('</style>',read('photo.css')+'</style>').replace('FONTS',fonts).replace('CODE',()=>js).replace('ASSET','data:image/png;base64,'+fs.readFileSync('luna.png').toString('base64'))
fs.writeFileSync('../outputs/velia-studyo.html',html)
