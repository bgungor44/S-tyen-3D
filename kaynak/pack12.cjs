const fs=require('fs'),d='../12-model/'
const app=require('esbuild').buildSync({entryPoints:['view12.js'],bundle:true,minify:true,write:false}).outputFiles[0].text
fs.writeFileSync(d+'index.html',fs.readFileSync('layout12.html','utf8').replace('MODEL12',()=>fs.readFileSync(d+'Pudra.glb').toString('base64')).replace('APP12',()=>fs.readFileSync(d+'../10-gelistirilmis/phase.js','utf8')+';'+app))
