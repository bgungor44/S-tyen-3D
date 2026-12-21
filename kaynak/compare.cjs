const fs=require('fs'),read=n=>fs.readFileSync(n+'.html','utf8')
fs.writeFileSync('../outputs/karsilastir.html',read('compare').replace('PAGES',()=>JSON.stringify(['base','skill'].map(s=>read('../outputs/'+s))).replaceAll('<','\\u003c')))
