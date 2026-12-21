import * as T from 'three'
const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)]
const icons={menu:'M2 8H22M2 16H17',heart:'M12 21L3 12C-3 3 8 0 12 7C16 0 27 3 21 12Z',bag:'M4 7H20L21 22H3ZM8 9V6A4 4 0 0 1 16 6V9',cube:'M12 1L22 6.5V17L12 23L2 17V6.5ZM2 6.5L12 12L22 6.5M12 12V23',plus:'M5 12H19M12 5V19',minus:'M5 12H19',reset:'M4 10A8 8 0 1 1 5 17M4 4V10H10',turn:'M5 8C-6 13 10 20 20 14C25 11 20 8 14 8M9 13L13 17L9 20'}
all('[data-i]').forEach(e=>e.innerHTML='<svg viewBox="0 0 24 24"><path d="'+icons[e.dataset.i]+'"/></svg>')
let canvas=$('canvas'),r=new T.WebGLRenderer({canvas,alpha:true,antialias:true}),scene=new T.Scene(),cam=new T.OrthographicCamera(),model=new T.Group()
scene.add(model);cam.position.z=10;cam.near=.1;cam.far=30
const V=(...a)=>new T.Vector3(...a),{cos,sin,PI,sqrt,pow}=Math
let sun=new T.DirectionalLight(0xfff5f0,2.2);sun.position.set(-4,6,4);scene.add(sun,new T.HemisphereLight(0xfffaff,0xf5d4d0,1.56))
const cloth=new T.MeshStandardMaterial({side:T.DoubleSide,roughness:.74}),trim=cloth.clone(),gold=new T.MeshStandardMaterial({color:0xeeb77c,metalness:.38})
function mesh(g,m){let o=new T.Mesh(g,m);model.add(o);return o}
function panel(f,m=cloth,n=120,k=40){
let g=new T.PlaneGeometry(1,1,n,k),p=g.attributes.position
for(let j=0;j<=k;j++)for(let i=0;i<=n;i++){let a=f(i/n,1-j/k);p.setXYZ(j*(n+1)+i,a.x,a.y,a.z)}
g.computeVertexNormals();return mesh(g,m)}
function line(f,w=.017,m=trim){mesh(new T.TubeGeometry(new T.CatmullRomCurve3(Array.from({length:101},(_,i)=>f(i/100))),128,w,8,false),m)}
const band=(u,v)=>V(2*sin(2*PI*u),-1.33+.37*v,1.18*cos(2*PI*u))
panel(band,trim,180,5)
for(let v of [0,1])line(u=>band(u,v))
for(let s of [-1,1]){
function cup(u,v){
let a=u*PI,x=2*sin(a),h=u<.25?.32+1.19*pow(u*4,1.09):.33+.18*sin((u-.25)*PI/.75)+1.18*Math.exp(-11*(u-.25))
let bulge=u<.5?.68*pow(Math.max(0,sin(a*2)),1.65)*pow(sin(v*PI),.72):0
return V(s*(x+.095*bulge),-.96+v*h,1.18*cos(a)+bulge)}
panel(cup);line(u=>cup(u,1),.028)
let strap=t=>V(s*(1.414-.17*t),.508+1.28*sin(t*PI)-1.11*t*t,(.835+.088*t)*cos(t*PI))
panel((u,t)=>strap(t).add(V((u-.5)*.135,0,0)),trim,6,100)
for(let d of [-1,1])line(t=>strap(t).add(V(d*.067,0,0)),.009)
for(let t of [.12,.156]){let o=mesh(new T.BoxGeometry(.171,.026,.048),gold);o.position.copy(strap(t))}
}
let angle=-.29,tilt=.11,zoom=1,w,h
function draw(){ document.querySelector(".hint").hidden=zoom>1.1;document.querySelector(".hint").style.display=zoom>1.1?"none":"flex";document.querySelector(".tag").style.opacity=zoom>1.1?0:1;let span=Math.max(4.92*h/w,5.32)/zoom
cam.top=span*.5;cam.bottom=-cam.top;cam.right=span*w/h/2;cam.left=-cam.right;cam.updateProjectionMatrix()
model.rotation.set(tilt,angle,0,'XYZ');model.position.y=span*.053-.19+Math.max(0,zoom-1)*.41; r.render(scene,cam)}
new ResizeObserver(()=>{w=canvas.clientWidth;h=canvas.clientHeight;r.setPixelRatio(Math.min(devicePixelRatio,2));r.setSize(w,h,false);draw()}).observe(canvas)
let drag
canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY,angle,tilt]}
canvas.onlostpointercapture=()=>drag=null
canvas.onpointermove=e=>{if(!drag)return;angle=drag[2]+(e.clientX-drag[0])*.013;tilt=T.MathUtils.clamp(drag[3]+(e.clientY-drag[1])*.008,-1.35,1.35);mark('.views',-1);draw()}
function mark(c,i){all(c+' button').forEach((b,j)=>{b.classList.toggle('on',i===j);b.setAttribute('aria-pressed',i===j)})}
all('.views button').forEach((b,i)=>b.onclick=()=>{angle=[-.29,-PI/2,PI,-.52][i];tilt=i===3?.28:.11;zoom=i===3?1.93:1;mark('.views',i);draw()})
all('.tools button').forEach((b,i)=>b.onclick=()=>{if(i===2)return $('.views button').click();zoom=T.MathUtils.clamp(zoom*(i?.83:1.2),.65,3.5);draw()})
let size,color,cart=[]
function options(c,items,select){items.forEach((v,i)=>{let b=document.createElement('button');if(v[0]==='#')b.style.background=v;else b.textContent=v;$(c).append(b);b.onclick=()=>{mark(c,i);select(v,i)};if(i===0)b.click()})}
let tones=['Vişne','Pudra','Kum','Adaçayı','Siyah']
options('.colors',['#80203f','#dfaaa5','#c6a383','#869987','#242126'],(v,i)=>{color=$('#tone').textContent=tones[i];cloth.color.set(v);trim.color.set(v).multiplyScalar(.74);if(w)draw()})
all('.colors button').forEach((b,i)=>b.title=tones[i])
options('.sizes',['XS','S','M','L','XL'],v=>size=v)
function show(title,body){$('#content').innerHTML='<h2>'+title+'</h2>'+body;$('dialog').showModal()}
$('#close').onclick=()=>$('dialog').close()
$('#guide').onclick=()=>show('Beden rehberi','<p>Örnek göğüs çevresi ölçüleri (cm)</p>XS　78–82<br>S　83–87<br>M　88–92<br>L　93–97<br>XL　98–102')
$('#menu').onclick=()=>show('Essentials','<p>01　Luna · Balensiz mikro bralet</p><button class=link>Renkleri incele</button>') 
$('#content').onclick=e=>{if(e.target.matches('.link')){$('dialog').close();$('.colors').scrollIntoView({block:'center'})}}
$('#fav').onclick=e=>{let on=e.currentTarget.classList.toggle('filled');show('Favoriler',on?'Luna favorilerine eklendi.':'Luna favorilerinden çıkarıldı.')}
function bag(){$('#count').textContent=cart.length;show('Sepetim',cart.length?cart.map((v,i)=>'<p>Luna · '+v+'　<button data-remove="'+i+'">Sil</button></p>').join('')+'Toplam　'+(cart.length*1290).toLocaleString('tr-TR')+' TL<p>Demo sepet · Ödeme alınmaz.</p>':'Sepetin boş.');all('[data-remove]').forEach(b=>b.onclick=()=>{cart.splice(+b.dataset.remove,1);bag()})}
$('#bag').onclick=bag;$('#add').onclick=()=>{cart.push(color+' · '+size);bag()}



window.captureState=()=>({angle,tilt,zoom,color:tones.indexOf(color),size:['XS','S','M','L','XL'].indexOf(size),view:all('.views button').findIndex(b=>b.classList.contains('on')),y:scrollY,cart:cart.slice(),fav:$('#fav').classList.contains('filled')})
window.restoreState=a=>{angle=a.angle;tilt=a.tilt;zoom=a.zoom;mark('.views',a.view);all('.sizes button')[a.size].click();all('.colors button')[a.color].click();scrollTo(0,a.y);cart=a.cart;$('#count').textContent=cart.length;$('#fav').classList.toggle('filled',a.fav)}


