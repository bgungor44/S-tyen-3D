const fs=require('fs'),read=p=>fs.readFileSync(p,'utf8')
let fonts=''
for(let [f,n,w] of [['manrope','M',500],['bodoni-moda','B',400]])for(let sub of ['latin','latin-ext'])fonts+='@font-face{font-family:'+n+';src:url(data:font/woff2;base64,'+fs.readFileSync('node_modules/@fontsource/'+f+'/files/'+f+'-'+sub+'-'+w+'-normal.woff2').toString('base64')+')}'
let id=process.argv[2],js=require('esbuild').buildSync({entryPoints:[id+'.js'],bundle:true,minify:true,write:false}).outputFiles[0].text
fs.writeFileSync('../outputs/'+id+'.html',read('page.html').replace('VERSION',id==='base'?'Becerisiz sürüm':'CloudAI').replace('FONTS',fonts).replace('CODE',()=>js.replaceAll('</script','<\\/script')))
