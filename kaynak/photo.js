const hero=$('#hero'),names=['Ön','Yan','Arka','Kumaş detayı'],photos=[],thumbs=[]
let pos=0,start,shade=0
const src=new Image()
src.onload=()=>{const n=src.width/2-4
names.forEach((name,i)=>{
let photo=document.createElement('canvas'),thumb=document.createElement('canvas'),btn=document.createElement('button')
photo.width=photo.height=n;thumb.width=thumb.height=180
photo.setAttribute('aria-label',name);btn.title=name;btn.append(thumb);$('#rail').append(btn);btn.onclick=()=>go(i)
hero.append(photo);photos.push(photo);thumbs.push(thumb)
})
paint();go(pos)}
src.src='ASSET'
function paint(){
photos.forEach((p,i)=>{
const n=p.width,ctx=p.getContext('2d',{willReadFrequently:true})
ctx.drawImage(src,(i%2)*src.width/2+2,Math.floor(i/2)*src.width/2+2,n,n,0,0,n,n)
if(shade){
let pixels=ctx.getImageData(0,0,n,n),d=pixels.data
const target=[[0,0,0],[222,161,156],[189,149,114],[121,145,127],[40,36,38]][shade]
for(let k=0;k<d.length;k+=4){
let R=d[k],G=d[k+1],B=d[k+2],m=Math.min(1,Math.max(0,(R-G-9)*.075),Math.max(0,(B-G+9)/13),Math.max(0,(206-G)/68))
if(!m)continue
let value=(R*.72+G*.28)/90,light=Math.pow(value,shade===4?1.18:.64)
for(let j=0;j<3;j++){let t=target[j]*light;d[k+j]=d[k+j]*(1-m)+m*(t>220?220+35*(1-Math.exp((220-t)/35)):t)}
}
ctx.putImageData(pixels,0,0)}
thumbs[i].getContext('2d').drawImage(p,0,0,180,180)
})}
function zoom(on){hero.classList.toggle('zoom',on);$('#plus').title=on?'Uzaklaştır':'Yakınlaştır';$('#plus path').setAttribute('d',on?icons.minus:icons.plus)}
function go(i){pos=(i+4)%4;zoom(false);mark('#rail',pos);photos.forEach((p,j)=>p.classList.toggle('active',j===pos));$('#label').textContent='0'+(pos+1)+' / 04　'+names[pos]}
$('#next').onclick=()=>go(pos+1);$('#prev').onclick=()=>go(pos-1);$('#plus').onclick=()=>{photos[pos].style.transformOrigin='center';zoom(!hero.classList.contains('zoom'))}
hero.onkeydown=e=>{if(e.key==='ArrowLeft')go(pos-1);if(e.key==='ArrowRight')go(pos+1);if(e.key==='Escape')zoom(false)}
function focusAt(e){let b=hero.getBoundingClientRect();photos[pos].style.transformOrigin=Math.max(0,Math.min(100,(e.clientX-b.x)*100/b.width))+'% '+Math.max(0,Math.min(100,(e.clientY-b.y)*100/b.height))+'%'}
hero.onpointerdown=e=>{if(e.target!==hero||!photos.length)return;start=e;hero.setPointerCapture(e.pointerId)}
hero.onpointermove=e=>{if(hero.classList.contains('zoom'))focusAt(e)}
hero.onpointercancel=()=>start=null
hero.onpointerup=e=>{if(!start)return;let dx=e.clientX-start.clientX,dy=e.clientY-start.clientY;start=null
if(Math.hypot(dx,dy)<9){focusAt(e);zoom(!hero.classList.contains('zoom'))}
else if(!hero.classList.contains('zoom')&&Math.abs(dx)>30)go(pos+(dx<0?1:-1))}
