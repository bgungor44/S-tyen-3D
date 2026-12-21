const fs=require('fs'),d='../13-atolye/'
const app=require('esbuild').buildSync({entryPoints:['view13.js'],bundle:true,minify:true,write:false}).outputFiles[0].text
fs.writeFileSync(d+'index.html',fs.readFileSync('layout13.html','utf8').replace('DATA13',()=>JSON.stringify(['../12-model/Pudra.glb','Pudra-II.glb'].map(f=>fs.readFileSync(d+f).toString('base64')))).replace('APP13',()=>app))
