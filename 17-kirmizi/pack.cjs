const fs=require('fs'),d=__dirname+'/'
const app=require('esbuild').buildSync({entryPoints:[d+'view.js'],nodePaths:[process.cwd()+'/node_modules'],bundle:true,minify:true,write:false}).outputFiles[0].text
fs.writeFileSync(d+'index.html',fs.readFileSync(d+'page.html','utf8').replace('MODEL17',()=>fs.readFileSync(d+'Kirmizi.glb').toString('base64')).replace('APP17',()=>app))
