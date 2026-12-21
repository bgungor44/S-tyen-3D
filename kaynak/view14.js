import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
const $=s=>document.querySelector(s),panes=Array.from(document.querySelectorAll('section')),buttons=[...document.querySelectorAll('nav button')]
const cam=new T.OrthographicCamera(-.2,.2,.2,-.2,.01,5);cam.position.set(0,.035,1)
let ctrl=new OrbitControls(cam,panes[1]),motion=null,dirty=true,ready=false,last=0
ctrl.minZoom=.65;ctrl.maxZoom=8;ctrl.enableDamping=true;ctrl.dampingFactor=.13;ctrl.autoRotateSpeed=2.3
const parts=panes.map((el,i)=>{
 const scene=new T.Scene(),r=new T.WebGLRenderer({canvas:el.firstChild,antialias:true,alpha:true})
 r.setPixelRatio(Math.min(2,devicePixelRatio))
 const light=(x,y,z,intensity)=>{let l=new T.DirectionalLight(0xfffcfb,intensity);l.position.set(x,y,z);scene.add(l)}
 scene.add(new T.HemisphereLight(0xfffcfa,0xfff7f4,1.85))
 light(-3,4,4,1.34);light(.2,-4,2,.54);light(4,1,3,.49);light(1,3,-4,1.4)
 return {el,scene,r}
})
function size(){
 const w=panes[1].clientWidth,h=panes[1].clientHeight,span=.39*Math.max(1,h/w)
 cam.top=span/2;cam.bottom=-cam.top;cam.right=cam.top*w/h;cam.left=-cam.right;cam.updateProjectionMatrix()
 for(let {el,r} of parts)if(el.clientWidth)r.setSize(el.clientWidth,el.clientHeight,false)
 dirty=true
}
size();new ResizeObserver(size).observe(panes[1])
function active(idx){buttons.forEach((b,i)=>b.setAttribute('aria-pressed',String(idx===i)))}
function stop(){motion=null;ctrl.autoRotate=false;$('#spin').textContent='▷ Döndür'}
function drag(){stop();active(-1)}
ctrl.addEventListener('change',()=>dirty=true);ctrl.addEventListener('start',drag)
for(const p of panes)p.addEventListener('pointerdown',()=>{if(ctrl.domElement!==p){ctrl.disconnect();ctrl.connect(p)}} ,true)
for(const p of panes)p.addEventListener('wheel',()=>{if(ctrl.domElement!==p){ctrl.disconnect();ctrl.connect(p)}},{capture:true,passive:true})
const poses=[[0,.035],[-.71,.115],[-Math.PI/2,.05],[Math.PI,.145],[0,1.54],[0,-1.54],[-1.88,-.03,2.35,-52,122,-10],[-2.64,.045,3.35,-46,88,-34],[-.23,.04,3.08,-34,108,56],[0,0,5.1,0,116,43]]
function go(i){
 stop();active(i);let [a,b,z=1,x=0,y=87,d=9]=poses[i],q=new T.Spherical().setFromVector3(cam.position.clone().sub(ctrl.target))
 motion={t:performance.now(),a:q.theta+Math.atan2(Math.sin(a-q.theta),Math.cos(a-q.theta)),b:Math.PI/2-b,q,z0:cam.zoom,z,old:ctrl.target.clone(),dest:new T.Vector3(x,87-y,d-9).multiplyScalar(.00245)}
}
buttons.forEach((b,i)=>b.onclick=()=>go(i));active(0)
$('#reset').onclick=()=>go(0)
const matte=new T.MeshStandardMaterial({color:0xe4c8c0,roughness:.83,side:T.DoubleSide})
let flat=false,cloth=false
const knit=new T.TextureLoader().load(window.rib,()=>dirty=true)
knit.wrapS=knit.wrapT=T.RepeatWrapping;knit.colorSpace=T.SRGBColorSpace;knit.anisotropy=8
const fabric=new T.MeshStandardMaterial({map:knit,side:T.DoubleSide,roughness:.69})
fabric.onBeforeCompile=shader=>{
 shader.vertexShader='attribute float knitWeight; varying float amount;\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\namount=knitWeight;')
 shader.fragmentShader='varying float amount;\n'+shader.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\ndiffuseColor.rgb=mix(vec3(0.65,0.369,0.325),diffuseColor.rgb,amount);')
}
function surface(){
 for(let {scene} of parts)scene.traverse(o=>{if(o.isMesh)o.material=flat?matte:cloth&&o.ai?fabric:o.original})
 $('#cloth').setAttribute('aria-pressed',cloth);$('#solo').setAttribute('aria-pressed',flat);dirty=true
}
$('#cloth').onclick=()=>{cloth=!cloth;flat=false;surface()}
$('#solo').onclick=()=>{flat=!flat;cloth=false;surface()}
$('#spin').onclick=()=>{if(ctrl.autoRotate)return stop();drag();ctrl.autoRotate=true;$('#spin').textContent='Ⅱ Durdur'}
for(let k of [-1,1])$(k===1?'#plus':'#minus').onclick=()=>{stop();cam.zoom=T.MathUtils.clamp(cam.zoom*1.27**k,.65,8);cam.updateProjectionMatrix();dirty=true}
function draw(t){
 if(motion){let {q,t:start,a,b,z0,z,old,dest}=motion,f=Math.min(1,(t-start)/520),u=f*f*(3-2*f)
 ctrl.target.lerpVectors(old,dest,u)
 cam.position.setFromSphericalCoords(1,T.MathUtils.lerp(q.phi,b,u),T.MathUtils.lerp(q.theta,a,u)).add(ctrl.target)
 cam.zoom=T.MathUtils.lerp(z0,z,u);cam.updateProjectionMatrix();dirty=true;if(f>=1)motion=null}
 ctrl.update(Math.min(.07,(t-last)/1000));last=t
 if(dirty&&ready){for(let {el,r,scene} of parts)if(el.clientWidth)r.render(scene,cam);dirty=false}
 requestAnimationFrame(draw)
}
async function modelLoad({scene,r},i,n){
 let raw=Uint8Array.fromBase64?Uint8Array.fromBase64(window.models[n]):Uint8Array.from(atob(window.models[n]),x=>x.charCodeAt(0));window.models[n]=null
 let gltf=await new GLTFLoader().parseAsync(raw.buffer,'')
 gltf.scene.traverse(o=>{if(o.isMesh){o.material.side=T.DoubleSide;if(o.material.map)o.material.map.anisotropy=Math.min(12,r.capabilities.getMaxAnisotropy())}})

 let model=gltf.scene
 if(i===2)model.rotation.x=-Math.PI/2
 if(i===1)model.rotation.y=0
 const box=new T.Box3().setFromObject(model,true),c=box.getCenter(new T.Vector3()),s=.33/(box.max.x-box.min.x)
 
 model.scale.multiplyScalar(s);model.position.copy(c).multiplyScalar(-s)
 model.traverse(o=>{if(o.isMesh){
 if(!o.geometry.attributes.normal)o.geometry.computeVertexNormals()
 if(i)o.material=new T.MeshStandardMaterial({color:i===1?0xd5a399:0xffffff,vertexColors:!!o.geometry.attributes.color,side:T.DoubleSide,roughness:.78})
 o.original=o.material;o.ai=!!i
 if(i){
 let pos=o.geometry.attributes.position,w=[],uv=[],p=new T.Vector3()
 for(let j=0;j<pos.count;j++){
 p.fromBufferAttribute(pos,j).applyMatrix4(o.matrixWorld).sub(c).multiplyScalar(s)
 let {x,y,z}=p,front=T.MathUtils.smoothstep(z,-.045,.092),a=Math.sqrt(x*x+.00005)
 let v=y-front*(a-.086)*.255;w.push(1-T.MathUtils.smoothstep(y,-.024,.008))
 uv.push((x-Math.sign(x)*z*T.MathUtils.smoothstep(a,.03,.115))/.046,v/.046)
 }
 o.geometry.setAttribute('knitWeight',new T.Float32BufferAttribute(w,1));o.geometry.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
 }
 }})
 scene.add(model);model.visible=n===i
 return model
}
Promise.all([0,1,2,1,2].map((i,n)=>modelLoad(parts[i],i,n))).then(models=>{
 for(let [i,n] of [[1,3],[2,4]]){
 const select=$('#mode'+i)
 function apply(){models[i].visible=select.value==='0';models[n].visible=!models[i].visible;dirty=true}
 select.onchange=apply;apply()
 }
}).then(()=>{surface();ready=true;$('#msg').hidden=true;document.body.dataset.ready='yes';requestAnimationFrame(draw)}).catch(e=>{$('#msg').textContent=e.message})

