const fs=require('fs'),d='../14-karsilastirma/',v=require('./validate12/node_modules/gltf-validator')
for(let f of fs.readdirSync(d).filter(f=>f.endsWith('.glb')))v.validateBytes(new Uint8Array(fs.readFileSync(d+f))).then(({issues:i,info:t})=>console.log(f,i.numErrors,i.numWarnings,t.totalTriangleCount,i.messages.slice(0,1)))
