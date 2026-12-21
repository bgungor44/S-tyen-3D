const fs=require('fs'),v=require('./validate12/node_modules/gltf-validator')
v.validateBytes(new Uint8Array(fs.readFileSync('../13-atolye/Pudra-II.glb'))).then(({issues:i,info:t})=>console.log(i.numErrors,i.numWarnings,t.totalTriangleCount,t.materialCount,i.messages.slice(0,2)))

