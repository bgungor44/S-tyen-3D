const $=s=>document.querySelector(s),stage=$('#stage'),photo=$('#photo'),sel=$('#version'),slider=$('#range'),ret=$('#return'),links=[...document.querySelectorAll('[data-a]')]
if(location.search.includes('embed'))document.body.className='embed'
let t=0,v,ref=-1,scale=1,x=0,y=0,drag,playing=false,last=0,cache=[],token=0
const names=['Ön','Çapraz','Arka','Kumaş'],refs=['front','diagonal','rear','fabric'].map((f,i)=>{
 let b=document.createElement('button');b.innerHTML='<img alt="" src="../05-nano-omni/ref/'+f+'.jpeg">'+names[i];b.onclick=()=>reference(i);$('.refs').append(b);return b
})
function zoom(s){scale=s;x=y=0;$('#zoom').textContent=s===1?'＋ Büyüt':'− Küçült';transform()}
function transform(){photo.style.transform='translate('+x+'px,'+y+'px) scale('+(ref<0&&v.mirror&&t>180?-scale:scale)+','+scale+')'}
function frame(a){
 t=(a%360+360)%360;let deg=Math.round(t)%360
 slider.value=deg;$('#angle').textContent=deg+'°'
 if(ref>=0)return
 let phase=(v.mirror?Math.min(t,360-t):t)/22.5,j=Math.min(v.marks.length-2,Math.floor(phase))
 let n=Math.min(v.frames.length-1,Math.round(v.marks[j]+(phase-j)*(v.marks[j+1]-v.marks[j])))
 if(photo.getAttribute('src')!==v.frames[n])photo.src=v.frames[n]
 links.forEach(b=>b.setAttribute('aria-pressed',Number(b.dataset.a)===deg))
 transform()
}
function stop(){playing=false;$('#play').textContent='▷ Oynat'}
function reference(i){
 stop();ref=i;ret.hidden=i<0;$('.bar').hidden=i>=0
 refs.forEach((b,j)=>b.setAttribute('aria-pressed',i===j))
 $('#compare').textContent=i<0?'En yakın fotoğrafı aç':'360° tura dön'
 $('#kind').textContent=i<0?'360° · Yapay zekâ':'Fotoğraf · '+names[i]
 zoom(1);photo.style.objectFit=i<0?'contain':'cover'
 if(i<0)frame(t)
 else{photo.src=refs[i].firstChild.src;links.forEach(b=>b.setAttribute('aria-pressed','false'));zoom(i===3?1.15:1.34);y=-stage.clientHeight*(i===3?.09:.1);transform()}
}
function go(a){reference(-1);frame(a)}
function choose(){
 v=tours[sel.value];cache=[];let key=++token
 go(t);$('#hint').textContent=v.note
 if(parent!==window)parent.postMessage({tourNote:v.note},'*')
 let j=0;function preload(){if(key!==token||j>=v.frames.length)return;let img=new Image;cache.push(img);img.onload=img.onerror=preload;img.src=v.frames[j++]}
 for(let k=0;k<5;k++)preload()
}
tours.forEach((item,i)=>sel.add(new Option(item.name,i)));sel.onchange=choose;choose()
links.forEach(b=>b.onclick=()=>go(+b.dataset.a))
$('#compare').onclick=()=>{let a=Math.min(t,360-t);reference(ref>=0?-1:a<23?0:a<113?1:2)}
ret.onclick=()=>reference(-1)
$('#zoom').onclick=()=>{stop();zoom(scale>1.4?1:2.3)}
slider.oninput=()=>{stop();frame(+slider.value)}
function step(s){
 stop();if(ref>=0)reference(-1)
 const old=photo.getAttribute('src')
 for(let k=0;k<24&&photo.getAttribute('src')===old;k++)frame(t+s*.25)
}
$('#prev').onclick=()=>step(-1);$('#next').onclick=()=>step(1)
function keypress(k){if(k==='ArrowRight')step(1);if(k==='ArrowLeft')step(-1);if(k==='stop')stop()}
window.onkeydown=e=>{if(e.target===sel||e.target===slider)return;if(e.key.startsWith('Arrow'))e.preventDefault();keypress(e.key)}
window.onmessage=e=>{if(e.source===parent)keypress(e.data)}
$('#play').onclick=()=>{
 if(playing)return stop()
 playing=true;$('#play').textContent='Ⅱ Dur';last=performance.now()
 function loop(now){if(!playing)return;frame(t+Math.min(now-last,90)*.036);last=now;requestAnimationFrame(loop)}
 requestAnimationFrame(loop)
}
stage.onpointerdown=e=>{if(e.target!==photo&&e.target!==stage)return;stop();stage.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY,t,x,y]}
stage.onpointermove=e=>{if(!drag)return;let [u,w,a,b,c]=drag,dx=e.clientX-u,dy=e.clientY-w
 if(scale>1||ref>=0){let m=stage.clientWidth*scale*.36,h=stage.clientHeight*scale*.36;x=Math.max(-m,Math.min(m,b+dx));y=Math.max(-h,Math.min(h,c+dy));transform()}
 else frame(a+dx/stage.clientWidth*245)
}
stage.onlostpointercapture=stage.onpointerup=stage.onpointercancel=()=>drag=null
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()})
