const {sin,cos,PI,pow}=Math,hero=$('#hero'),canvas=document.createElement('canvas'),detail=document.createElement('canvas')
hero.append(canvas,detail);canvas.className='active';detail.width=detail.height=622
let r=new T.WebGLRenderer({canvas,alpha:true,antialias:true}),scene=new T.Scene(),cam=new T.OrthographicCamera(-315,315,315,-315,1,3000),model=new T.Group()
scene.add(model);cam.position.z=1200
let sun=new T.DirectionalLight(0xfff6ef,1.18);sun.position.set(-4,6,4)
scene.add(sun,new T.HemisphereLight(0xfff9f8,0xffebe6,2.42))
const V=(...p)=>new T.Vector3(...p)
let angle=-.24,tilt=.055,zoom=1,shade=0,macro=false,playing=false,frame,drag,ready=false
const images=[new Image(),new Image()],maps=[],thumbs=[]
function material(i){let t=new T.CanvasTexture(document.createElement('canvas'));t.colorSpace=T.SRGBColorSpace;t.anisotropy=Math.min(8,r.capabilities.getMaxAnisotropy());maps[i]=t;return new T.MeshStandardMaterial({map:t,roughness:.93,side:T.DoubleSide})}
const fabric=material(0),side=material(1),edge=new T.MeshStandardMaterial({color:0x641528,roughness:.86}),metal=new T.MeshStandardMaterial({color:0xffce83,metalness:.28,roughness:.24})
function surface(m,n,k,point,uv){
let g=new T.PlaneGeometry(1,1,n,k),p=g.attributes.position,tc=g.attributes.uv
for(let i=0;i<=n;i++)for(let j=0;j<=k;j++){
let u=i/n,v=1-j/k,a=point(u,v),[x,y]=uv(u,v),idx=j*(n+1)+i
p.setXYZ(idx,a.x,a.y,a.z);tc.setXY(idx,x/(m===side?1536:1254),1-y/(m===side?1024:1254))}
g.computeVertexNormals();model.add(new T.Mesh(g,m))}
function pipe(fn,w=1.65,m=edge){const curve=new T.CatmullRomCurve3(Array.from({length:65},(_,j)=>fn(j/64)));model.add(new T.Mesh(new T.TubeGeometry(curve,110,w,7),m))}
const mix=(a,b,f)=>a+(b-a)*f
function sample(arr,t){let z=Math.min(arr.length-1.00001,Math.max(0,t)*(arr.length-1)),i=Math.floor(z);return mix(arr[i],arr[i+1],z-i)}
const band=(a,v)=>V((246+v*4)*sin(a),-246+56*v+3*cos(2*a),(161+v*2)*cos(a))
for(let s of [-1,1]){
surface(fabric,80,12,(u,v)=>band(s*u*PI/2,v),(u,v)=>[313+s*242*(u+.66*u*(1-u)),543-47*v+3*sin(u*PI)])
surface(fabric,80,12,(u,v)=>band(s*(PI-u*PI/2),v),(u,v)=>[326-s*(s===1?265:232)*(u+.92*u*(1-u)),1184-81*v-8*u])
for(let v of [0,1])pipe(t=>band(s*t*PI,v),1.4)
const split=1.39,apex=.8
function cup(a,v){
let q=a/apex,b=(a-apex)/(split-apex)
let height=a<=apex?6+282*pow(q,.98):88+200*pow(1-b,2.35)
let p=band(s*a,1),bulge=pow(Math.max(0,sin(a*PI/split)),1.45)*pow(Math.max(0,sin(PI*v)),.79)
p.x+=s*(26*bulge+v*6*sin(2*a));p.y+=height*v-10*sin(PI*Math.min(1,q))*v;p.z+=81*bulge-12*v*sin(a);return p}
function cupUV(u,v){
let a=u*split,q=a/apex,b=(a-apex)/(split-apex)
let topX=a<=apex?sample([8,30,64,106,148,184],q):sample([184,197,215,232,246,258],b)
let topY=a<=apex?482-267*q:sample([215,250,283,320,356,398],b)
let bottom=9+234*pow(u,.86)
let x=mix(bottom,topX,v)+11*sin(v*PI)*sin(u*PI)
return [313+s*x,mix(486,topY,v)]}
surface(fabric,160,84,(u,v)=>cup(u*split,v),cupUV)
pipe(t=>cup(t*apex,1),2.35);pipe(t=>cup(apex+(split-apex)*t,1),2.1)
function wing(u,v){
let a=split+u*(PI-split),p=band(a*s,1)
p.y+=v*(20+68*pow(1-u,2.55));p.x+=s*v*6*sin(2*a);p.z-=12*v*sin(a);return p}
surface(side,94,22,wing,(u,v)=>[286+109*u,916-v*(13+59*pow(1-u,2.55))])
pipe(t=>wing(t,1),2.2);pipe(t=>wing(0,t),1.65)
let A=cup(apex,1).add(V(0,-4,0)),B=wing(.52,1)
let strapCurve=new T.CatmullRomCurve3([A,V(s*188,173,93),V(s*184,242,45),V(s*182,262,-2),V(s*184,240,-62),V(s*187,158,-110),B])
let strap=(t,d=0)=>strapCurve.getPointAt(t).add(V(d*(.26+.74*Math.min(1,t*38)),0,0))
surface(fabric,8,170,(u,v)=>strap(v,(u-.5)*21),(u,v)=>[116+14*u,195-38*((v*11)%1)])
for(let d of [-10,10])pipe(t=>strap(t,d),1.05)
for(let t of [.105,.835]){
let point=(x,y)=>strap(t+y/610,x).add(V(0,0,t<.5?3:-3))
for(let k of [-1,1]){pipe(u=>point(24*u-12,k*8),1.85,metal);pipe(u=>point(k*12,16*u-8),1.55,metal)}}
}
function paint(){
if(!ready)return
maps.forEach((t,i)=>{
let p=t.image,src=images[i];p.width=src.width;p.height=src.height;let n=p.width,ctx=p.getContext('2d',{willReadFrequently:true})
ctx.drawImage(src,0,0)
COLORFUNC
t.needsUpdate=true})
edge.color.set(['#681427','#be877c','#ac8061','#647963','#201a1c'][shade])
thumbs.forEach((b,i)=>{let ctx=b.getContext('2d');ctx.drawImage(maps[0].image,(i%2)*627+2,Math.floor(i/2)*627+2,622,622,0,0,180,180)})
detail.getContext('2d').drawImage(maps[0].image,629,629,622,622,0,0,622,622)
draw()}
const labels=['Ön','Çapraz','Arka','Kumaş detayı']
labels.forEach((v,i)=>{let b=document.createElement('button'),t=document.createElement('canvas');t.width=t.height=180;thumbs.push(t);b.title=v;b.append(t);$('#rail').append(b);b.onclick=()=>go(i)})
function draw(){
if(!ready)return;model.rotation.set(tilt,angle,0,'XYZ');cam.zoom=zoom;cam.updateProjectionMatrix();r.render(scene,cam)
let deg=(Math.round(-angle*180/PI)%360+360)%360
$('#label').textContent=macro?'Kumaş detayı':deg+'° / 360°'
mark('#rail',macro?3:deg<20||deg>340?0:deg>155&&deg<205?2:1)
}
function resize(){r.setPixelRatio(Math.min(2,window.devicePixelRatio||1));r.setSize(hero.clientWidth,hero.clientWidth,false);draw()}
new ResizeObserver(resize).observe(hero)
function stop(){cancelAnimationFrame(frame);playing=false;$('#spin').textContent='▷  360°';$('#spin').title='Otomatik döndür'}
function showDetail(on){macro=on;detail.classList.toggle('active',on);canvas.classList.toggle('active',!on);hero.classList.toggle('macro',on)}
function changeZoom(v){zoom=v;$('#plus path').setAttribute('d',zoom===1?icons.plus:icons.minus);$('#plus').title=zoom===1?'Yakınlaştır':'Uzaklaştır';detail.style.transform='scale('+zoom+')';model.position.y=zoom>1?94:0;draw()}
function rotateTo(target){stop();showDetail(false)
let a=angle,d=Math.atan2(sin(target-angle),cos(target-angle)),time=performance.now()
function step(now){let x=Math.min(1,(now-time)/520);angle=a+d*(.5-.5*cos(PI*x));draw();if(x<1)frame=requestAnimationFrame(step)}
frame=requestAnimationFrame(step)}
function go(i){stop();changeZoom(1);tilt=.055;if(i===3){showDetail(true);draw()}else rotateTo([0,-.85,-PI][i])}
$('#next').onclick=()=>rotateTo(angle-PI/4);$('#prev').onclick=()=>rotateTo(angle+PI/4)
$('#plus').onclick=()=>changeZoom(zoom===1?1.75:1)
$('#spin').onclick=()=>{if(playing)return stop();stop();showDetail(false);playing=true;$('#spin').textContent='Ⅱ  Dur';$('#spin').title='Durdur'
let last=performance.now();function loop(now){angle-=Math.min(now-last,80)*PI/5800;last=now;draw();frame=requestAnimationFrame(loop)}frame=requestAnimationFrame(loop)}
$('#closeup').onclick=()=>go(macro?0:3)
hero.onpointerdown=e=>{if(e.target!==hero)return;stop();drag=[e.clientX,e.clientY,angle,tilt];hero.setPointerCapture(e.pointerId)}
hero.onpointermove=e=>{if(!drag)return;let dx=e.clientX-drag[0],dy=e.clientY-drag[1]
if(macro&&Math.abs(dx)<12)return
showDetail(false);angle=drag[2]+dx*PI*1.55/hero.clientWidth;tilt=T.MathUtils.clamp(drag[3]+dy*.004,-.59,.59);draw()}
hero.onlostpointercapture=()=>drag=null
hero.onkeydown=e=>{if(e.key==='ArrowLeft')$('#prev').click();if(e.key==='ArrowRight')$('#next').click();if(e.key==='Escape')go(0)}
images[0].src='ASSET';images[1].src='TURNIMAGE'
Promise.all(images.map(i=>i.decode())).then(()=>{ready=true;paint();resize()})


