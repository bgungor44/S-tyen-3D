import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
const $=s=>document.querySelector(s),canvas=$('canvas')
const scene=new T.Scene(),cam=new T.OrthographicCamera(-.19,.19,.19,-.19,.01,4)
const r=new T.WebGLRenderer({canvas,antialias:true,alpha:true,preserveDrawingBuffer:true})
const ctrl=new OrbitControls(cam,canvas)
ctrl.minZoom=.62;ctrl.maxZoom=5;ctrl.enablePan=false
function light(x,y,z,k){let l=new T.DirectionalLight(0xfffbfb,k);l.position.set(x,y,z);scene.add(l)}
scene.add(new T.HemisphereLight(0xfffbfb,0xffe7e2,1.47))
light(-3,4,4,1.52);light(3,1,2,.67);light(2,3,-4,1.68);light(-2,-1,-3,.62)
let spin=false,last=0,az=0
function draw(){r.render(scene,cam)}
function size(){
 const w=canvas.clientWidth,h=canvas.clientHeight
 cam.top=.194*Math.max(1,h/w);cam.bottom=-cam.top;cam.right=cam.top*w/h;cam.left=-cam.right
 cam.updateProjectionMatrix();r.setPixelRatio(Math.min(2,devicePixelRatio));r.setSize(w,h,false);draw()
}
function set(a,h=.084){az=a;cam.position.set(Math.sin(a),h,Math.cos(a));cam.lookAt(0,0,0);draw()}
function play(on){spin=on;$('#play').textContent=spin?'Durdur':'Döndür';last=performance.now();az=Math.atan2(cam.position.x,cam.position.z)}
function tick(t){if(spin){az-=Math.min(60,t-last)*Math.PI/6000;set(az,cam.position.y)}last=t;requestAnimationFrame(tick)}
ctrl.addEventListener('start',()=>play(false));ctrl.addEventListener('change',draw)
window.onresize=size;size();set(0)
$('#play').onclick=()=>play(!spin)
for(const b of document.querySelectorAll('[data-angle]'))b.onclick=()=>{play(false);cam.zoom=1;cam.updateProjectionMatrix();set(+b.dataset.angle*Math.PI/180)}
document.onkeydown=e=>{if(['ArrowLeft','ArrowRight'].includes(e.key)){play(false);set(az+(e.key==='ArrowRight'?-.08:.08))}}
new GLTFLoader().parse(Uint8Array.from(atob(window.model),x=>x.charCodeAt(0)).buffer,'',g=>{
 g.scene.traverse(m=>{if(m.isMesh){m.material.side=T.DoubleSide;m.material.shadowSide=T.DoubleSide}})
 scene.add(g.scene);draw();document.body.dataset.ready='yes';window.turn=set;requestAnimationFrame(tick)
},console.error)
