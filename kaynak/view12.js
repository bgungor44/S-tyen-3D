import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
const $=s=>document.querySelector(s),box=$('#scene'),canvas=$('canvas')
let r=new T.WebGLRenderer({canvas,alpha:true,antialias:true})
r.setPixelRatio(Math.min(2,devicePixelRatio))
let s=new T.Scene(),cam=new T.PerspectiveCamera(23,1,.008,6),c=new OrbitControls(cam,canvas)
c.enableDamping=true;c.dampingFactor=.095;c.minDistance=.18;c.maxDistance=2.45;c.autoRotateSpeed=2.2
let light=(x,y,z,k,color)=>{let l=new T.DirectionalLight(color,k);l.position.set(x,y,z);s.add(l)}
s.add(new T.HemisphereLight(0xfff9f7,0xf5dcde,1.63))
light(-3,4,3,1.87,0xfff9f5);light(3,1,2,.54,0xfffaff);light(1,2,-3,1.8,0xfff8f0)
let split=false,prev=-1;let radius=.8,anim=null
const angles=[[0,.025],[-.72,.13],[-Math.PI/2,.02],[Math.PI,.04],[0,1.44],[0,-1.32]]
function resize(){cam.aspect=box.clientWidth/box.clientHeight;cam.updateProjectionMatrix();r.setSize(box.clientWidth,box.clientHeight,false);radius=(split?1.02:.99)*Math.max(1,1.06/cam.aspect)}
function go(i,instant=false){
 stop();let [a,b]=angles[i];if(split)b=.064;let end=new T.Vector3(Math.sin(a)*Math.cos(b),Math.sin(b),Math.cos(a)*Math.cos(b)).multiplyScalar(radius)
 if(instant){cam.position.copy(end);c.target.set(0,0,0);c.update();return}
 let q=new T.Spherical().setFromVector3(cam.position.clone().sub(c.target))
 anim={q,a:q.theta+Math.atan2(Math.sin(a-q.theta),Math.cos(a-q.theta)),b:Math.PI/2-b,t:performance.now(),target:c.target.clone()}
}
function stop(){anim=null;c.autoRotate=false;$('#spin').textContent='▷  Döndür'}
resize();go(0,true);window.onresize=()=>{resize();go(0,true)}
c.addEventListener('start',stop)
document.querySelectorAll('[data-view]').forEach(el=>el.onclick=()=>go(+el.dataset.view))
$('#spin').onclick=()=>{if(c.autoRotate)return stop();anim=null;c.autoRotate=true;$('#spin').textContent='Ⅱ  Durdur'}
for(let k of [-1,1])$(k===1?'#far':'#near').onclick=()=>{stop();cam.position.sub(c.target).multiplyScalar(1.24**k).add(c.target)}
let buf=Uint8Array.from(atob(window.pudra),x=>x.charCodeAt(0));window.pudra=null
new GLTFLoader().parse(buf.buffer,'',g=>{
 g.scene.traverse(o=>{if(o.isMesh){o.material.side=T.DoubleSide;if(o.material.map)o.material.map.anisotropy=8}})
 s.add(g.scene);redraw=true;$('#msg').hidden=true;document.body.dataset.ready='yes'
},e=>{$('#msg').textContent=e.message})
const ref=$('#ref'),pic=$('#ref img')
let drag=null
ref.onpointerdown=e=>{stop();ref.setPointerCapture(e.pointerId);drag=e.clientX}
ref.onlostpointercapture=()=>drag=null
ref.onpointermove=e=>{
 if(drag===null)return
 const q=new T.Spherical().setFromVector3(cam.position)
 q.theta-=(e.clientX-drag)*5/ref.clientWidth;drag=e.clientX;cam.position.setFromSpherical(q)
}
$('#compare').onclick=()=>{
 split=!split;document.body.classList.toggle('split',split)
 $('#compare').textContent=split?'Tek model':'240 kareyle karşılaştır'
 c.minPolarAngle=split?Math.PI/2-.064:0;c.maxPolarAngle=split?Math.PI/2-.064:Math.PI;c.enablePan=!split
 $('p').textContent=split?'Yatay sürükle · Açılar yaklaşıktır':'Sürükleyerek döndür · İki parmakla yakınlaştır'
 resize();go(0,true);redraw=true
}
pic.onerror=()=>{ref.querySelector('b').textContent='240 kare klasörü bulunamadı'}
function sync(){
 let p=(-c.getAzimuthalAngle()/(Math.PI*2)+1)%1
 let i=phases.findIndex(t=>t>=p);if(i<0)i=240
 if(i&&p-phases[i-1]<(phases[i]??1)-p)i--
 i%=240
 if(i!==prev){prev=i;pic.src='../10-gelistirilmis/kare/'+String(i).padStart(3,'0')+'.webp';ref.querySelector('b').textContent=(i+1)+' / 240'}
}
let redraw=true,last=performance.now()
c.addEventListener('change',()=>redraw=true)
window.addEventListener('resize',()=>redraw=true)
r.setAnimationLoop(()=>{
 if(anim){let {a,b,q,t,target}=anim,f=Math.min(1,(performance.now()-t)/570);let x=f*f*(3-2*f)
 c.target.copy(target).multiplyScalar(1-x);cam.position.setFromSphericalCoords(T.MathUtils.lerp(q.radius,radius,x),T.MathUtils.lerp(q.phi,b,x),T.MathUtils.lerp(q.theta,a,x)).add(c.target)
 if(f>=1)anim=null}
 let now=performance.now();c.update(Math.min(.08,(now-last)/1000));last=now;if(split)sync();if(redraw||anim||c.autoRotate){r.render(s,cam);redraw=false}
})
