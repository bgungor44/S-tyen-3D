from refs11 import *
p=dest/'index.html'
s=p.read_text(encoding='utf-8-sig').replace('let pos=0','let cx=.25,cy=.39;let pos=0').replace('w*.25,w*.39','w*cx,w*cy').replace(' c.onpointerdown=',""" c.ondblclick=e=>{
 stop();cx=Math.max(0,Math.min(.5,(on('#zoom')?cx:0)+e.offsetX/c.clientWidth*(on('#zoom')?.5:1)-.25))
 cy=Math.max(0,Math.min(.5,(on('#zoom')?cy:0)+e.offsetY/c.clientHeight*(on('#zoom')?.5:1)-.25))
 $('#zoom').setAttribute('aria-pressed','true');done='';show(pos)}
 c.onpointerdown=""").replace('Oklarla iki turu kare kare inceleyebilirsin.','Detay için istediğin noktaya çift tıkla.').replace("if(!on('#glide'))vel=0;show(pos)","if(!on('#glide'))vel=0;if(!on('#zoom')){cx=.25;cy=.39}show(pos)")
p.write_text(s,encoding='utf-8')
