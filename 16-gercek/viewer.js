const $ = s => document.querySelector(s)
const stage = $('#stage'), photo = $('#photo'), slider = $('input'), play = $('#play')
const count = Number(slider.max)+1
const url = i => 'frames/'+String(i).padStart(3,'0')+'.webp'
const wrap = i => (i%count+count)%count
const images = new Map()
let current=0, timer=0, drag=null, scale=1, x=0, y=0
function load(i){
  i=wrap(i)
  if(!images.has(i)){
    const img=new Image()
    img.onload=()=>{if(current===i) photo.src=img.src}
    img.onerror=()=>images.delete(i)
    images.set(i,img)
    img.src=url(i)
  }
  return images.get(i)
}
function show(index){
  current=wrap(Math.round(index))
  const img=load(current)
  if(img.naturalWidth) photo.src=img.src
  slider.value=current
  const angle=Math.round(current*360/count)
  $('output').value=angle+'°'
  slider.setAttribute('aria-valuetext',angle+'°')
  for(const b of document.querySelectorAll('[data-frame]')) b.setAttribute('aria-pressed',+b.dataset.frame===current)
  for(let n=1;n<=4;n++){load(current+n);load(current-n)}
  for(const i of images.keys()) if(Math.min(wrap(i-current),wrap(current-i))>10) images.delete(i)
}
function stop(){clearInterval(timer);timer=0;play.textContent='Oynat';play.setAttribute('aria-pressed',false)}
function toggle(){
  if(timer)return stop()
  play.textContent='Durdur'
  play.setAttribute('aria-pressed',true)
  timer=setInterval(()=>{if(load(current+1).naturalWidth)show(current+1)},12000/count)
}
function transform(){
  const limit=(scale-1)*Math.min(stage.clientWidth,stage.clientHeight)/2
  x=Math.max(-limit,Math.min(limit,x))
  y=Math.max(-limit,Math.min(limit,y))
  photo.style.transform='translate('+x+'px,'+y+'px) scale('+scale+')'
}
function zoom(){
  scale=scale===1?2.25:1
  $('#zoom').textContent=scale===1?'＋ Büyüt':'− Küçült'
  x=y=0;transform()
}
stage.onpointerdown=e=>{
  if(!e.isPrimary||e.button!==0)return
  stop();stage.setPointerCapture(e.pointerId)
  drag={a:e.clientX,b:e.clientY,i:current,x,y}
}
stage.onpointermove=e=>{
  if(!drag||!e.isPrimary)return
  const dx=e.clientX-drag.a
  if(scale===1)show(drag.i+dx*count/(stage.clientWidth*1.4))
  else{x=drag.x+dx;y=drag.y+e.clientY-drag.b;transform()}
}
stage.onlostpointercapture=()=>drag=null
stage.ondblclick=zoom
$('#zoom').onclick=zoom
play.onclick=toggle
slider.oninput=()=>{stop();show(+slider.value)}
for(const b of document.querySelectorAll('[data-frame]'))b.onclick=()=>{stop();show(+b.dataset.frame)}
function key(k){
  if(k==='ArrowRight'||k==='ArrowLeft'){stop();show(current+(k==='ArrowRight'?1:-1))}
  if(k==='Escape'&&scale!==1)zoom()
}
document.onkeydown=e=>{
  if(['ArrowLeft','ArrowRight','Escape'].includes(e.key)){e.preventDefault();key(e.key)}
}
window.onmessage=e=>{if(e.source===parent)e.data==='stop'?stop():key(e.data)}
document.onvisibilitychange=()=>{if(document.hidden)stop()}
window.onresize=transform
show(0)
if(parent!==window)parent.postMessage({tourNote:$('#note').textContent},'*')
