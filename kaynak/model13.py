from pathlib import Path
exec(Path('core13.py').read_text('utf-8'))
def cloth(name,source):
 m=mat(name,(211,162,152),.74)
 nodes=m.node_tree.nodes
 t=nodes.new('ShaderNodeTexImage');t.image=B.data.images.load(str(dst.parent/'05-nano-omni'/source),check_existing=True)
 m.node_tree.links.new(t.outputs[0],nodes.get('Principled BSDF').inputs['Base Color'])
 return m
face=cloth('Pudra | Ön örgü','front.jpg')
lining=cloth('Pudra | İç yüzey','rear.jpg')
def pt(x,y,z):return V(((x-360)/3.84,(y-360)/3.84+87,z))
def proj(p):return (360+3.84*p.x,360+3.84*(p.y-87))
def neckline(u):
 x,y,z=cat([(380,448,43),(405,422,47),(449,392,49),(498,370,45),(554,353,37),(578,339,30),(588,322,24)],u)
 return pt(x,y,z)
def wire(u):
 x,y,z=cat([(380,448,43),(389,487,42.9),(405,526,42.5),(440,560,41),(485,577,38),(527,577,33),(568,558,26),(598,518,18),(614,468,10),(618,427,4)],u)
 return pt(x,y,z)
def cup(u,v):
 p=mix(neckline(u),wire(u),v)
 # Round shoulder of the cup, tapered edge next to the underarm.
 p.x+=u**4*sin(pi*v)*1.12
 p.z+=21.5*max(0,sin(pi*u)*sin(pi*v))**.67+u**2*3.75*sin(pi*v)
 return p
def coloruv(u,v,p):
 x,y=proj(p)
 x-=u**3*(p.z-12)*.51*sin(pi*v)**.8
 return ((495+(x-495)*.949+4*(1-u)**12)/720,1-(466+(y-466)*.937)/720)
def lininguv(u,v,p):
 x,y=proj(p)
 return ((467+(x-491)*.39)/720,1-(464+(y-448)*.24)/720)
def hem(u):
 x,y=proj(wire(u))
 x-=26*u**5
 return pt(x,574+25*sin(pi*(x-360)/246)**1.74,43-39*((x-380)/212)**2.6)
def bridge(u,v):
 p=mix(wire(u),hem(u),v)
 p.z+=.34*sin(pi*v)*sin(pi*u)
 return p
def band(u,v):
 t=u*pi*.5
 a=bridge(1,v)
 y=mix(a.y,109+23*v,sin(t)**1.35)
 y+= (3.4-2*v)*sin(2*t)-2.5*sin(3*t)**2*v
 z=a.z-(48+a.z)*sin(t)
 x=a.x*cos(t)+.9*sin(pi*u)**2
 return V((x,y,z))
def strap(t):
 a=band(.513,0)
 return cat([(59.38,77,24.6),(59.5,70,21),(59.25,48,14),(58.6,32,6),(57.9,26,-2),(56.3,24.75,-8),(54.8,26,-15),(52.75,33,-23),(50,47,-30),(48.8,62,-32.4),(47.8,76.5,-33.7),(46.9,90,-34.2),tuple(a+V((.12,-6.05,-.35)))],t)
def width(t):
 vec=(strap(min(1,t+.001))-strap(max(0,t-.001))).normalized()
 w=V((1,0,-.1+.77*t**5));return (w-vec*w.dot(vec)).normalized()
def tape(t,v):
 w=width(t)
 return strap(t)+w*((v-.5)*(4.12+1.04*sin(t*pi*.85)))-V((0,0,.1*cos(v*2*pi)))
def outward(u):return V((cos(u*pi*.5),0,-sin(u*pi*.5)))
def binding(o,fn,n,r):
 o.line(fn,n,r,trim,9)
 o.line(lambda t:fn(t)+V((0,.06,r*.91)),n,.112,thread,5)
def thick(o,fn,span,mat):
 o.grid(lambda u,v:fn(u)+span*v,100,2,mat)
for sign in [-1,1]:
 side='Sol' if sign<0 else 'Sağ'
 o=Part(side+' • kap ve astar')
 o.grid(cup,108,68,face,coloruv,True)
 def liner(u,v):return cup(u,v)+V((-.24*sin(pi*u),0,-.87))
 o.grid(liner,76,50,lining,lininguv)
 for fn in [neckline,wire,lambda t:cup(1,t)]:
  thick(o,fn,V((0,0,-.87)),trim)
  binding(o,lambda t:fn(t)+V((0,0,-.39)),122,.47)
 # Embroidered casing covers the edge on both sides of the wire.
 def casing(t,v):
  a=wire(t);h=(wire(min(t+.001,1))-wire(max(t-.001,0))).normalized()
  w=V((-h.y,h.x,0)).normalized()
  return a+w*(1-.81*t**8)*(v*2.32-.35)+V((0,0,.46+.46*sin(pi*v)))
 o.grid(casing,140,8,silk,lambda u,v,p:(u*8,v*.24))
 for v in [.09,.93]:o.line(lambda u:casing(u,v),150,.108,shadow)
 for v in [.21,.79]:
  for j in range(112):
   o.line(lambda t:casing((j+.76*t)/112,v)+V((0,0,.14)),2,.105,thread,4)
 o.line(lambda t:casing(t,.47+.23*sin(t*150*pi))+V((0,0,.12)),450,.093,thread,4)
 o.line(lambda t:cup(1,t)+V((.13,0,.09)),100,.46,silk)
 o.line(lambda t:cup(.994,t)+V((.16,0,.12)),100,.14,thread)
 o.line(lambda t:liner(t,1)+V((0,0,-.2)),110,.66,trim)
 o.finish(sign)
 o=Part(side+' • alt şerit ve kanat')
 o.grid(bridge,116,14,rib,lambda u,v,p:(p.y/15,(p.x-.31*p.z)/18),True)
 o.grid(band,120,18,rib,lambda u,v,p:(u*5,-(p.y+.49*(132-band(u,.8).y))/16.3),True)
 binding(o,hem,110,.54)
 def edge(t,v,k):
  a=band(t,k+(1-2*k)*v*2.18/(band(t,1).y-band(t,0).y))
  return a+outward(t)*(.08+.32*sin(v*pi))
 for k in (0,1):
  o.grid(lambda u,v:edge(u,v,k),116,5,silk,lambda u,v,p:(u*6,v*.2),not k)
  o.line(lambda t:edge(t,0,k),120,.36,trim)
  o.line(lambda t:edge(t,.67+.21*cos(2*pi*t*91),k)+outward(t)*.13,364,.10,thread,4)
  o.line(lambda t:edge(t,.97,k),120,.12,shadow)
 for cut in [.038,.921]:
  for j in range(24):
   o.line(lambda t:band(cut,(j+.74*t)/24)+outward(cut)*.18,2,.104,thread,4)
 for cut in [0,.021,.915]:
  o.line(lambda t:band(cut,t)+outward(cut)*.16,36,.27,trim)
  o.line(lambda t:band(cut+.004,t)+outward(cut)*.19,36,.105,thread)
 o.line(lambda t:bridge(t,1-1.7/(hem(t).y-wire(t).y))+V((0,.26*cos(t*136*pi),.19)),272,.1,thread,4)
 o.finish(sign)
 o=Part(side+' • askı ve ayar tokası')
 o.grid(tape,160,9,silk,lambda u,v,p:(v*.46,u*9))
 for v in [.02,.98]:o.line(lambda t:tape(t,v),152,.194,trim)
 for v in [.064,.936]:o.line(lambda t:tape(t,v),152,.082,thread,4)
 def loop(p,w,h,a,b,r=.39):
  def shape(t):
   c=cos(tau*t);s=sin(tau*t)
   return p+w*a*copysign(abs(c)**.50,c)+h*b*copysign(abs(s)**.50,s)
  o.line(shape,44,r,gold,9)
 t=.844;p=strap(t);w=width(t);h=(strap(t+.005)-strap(t-.005)).normalized()
 loop(p+V((0,0,-.18)),w,h,3.05,1.96,.34)
 o.cord([p-w*3,p+w*3],.31,gold)
 def fold(t,v):
  j=.84+.16*t
  return tape(j,v)+V((.04,0,.43+.32*exp(-((t-.08)/.078)**2)))
 o.grid(fold,38,6,silk,lambda u,v,p:(v*.46,u*1.35))
 for v in [.01,.99]:o.line(lambda t:fold(t,v),50,.13,trim)
 for t in [.24,.28,.81]:o.line(lambda v:fold(t,v)+V((0,.09*cos(v*pi*16),.16)),36,.10,thread,4)
 end=strap(1);w=width(1);h=V((0,1,0))
 loop(end+h*2.02,w,h,2.88,2.07,.39)
 o.grid(lambda u,v:end+w*4.4*(v-.5)+h*(3.6+u*4.1)+V((0,0,-.28)),5,6,silk)
 # Fine horizontal folded layers at slider and embroidered strap ends
 o.grid(lambda t,v: p+w*(v-.5)*4.9+h*(t-.5)*2+V((0,0,-.55-.36*sin(pi*t))),9,9,silk,lambda t,v,p:(v*.33,t*.2))
 for tv in [.14,.16,.94]:
  o.line(lambda v:fold(tv,v)+V((0,.086*cos(v*28),.25)),40,.103,shadow,4)
 for tt in [.005,.97]:
  o.line(lambda v:tape(tt,v)+V((0,.05*cos(v*16*pi),.14)),48,.10,thread,4)
 def tab(t,v):
  return mix(tape(.023,v),mix(neckline(.927+.068*v),cup(1,.089),v)+V((0,0,.22)),t)+V((0,0,.27*sin(t*pi)))
 o.grid(tab,12,10,silk,lambda t,v,p:(v*.6,t*.44))
 for v in [0,1]:o.line(lambda t:tab(t,v),20,.22,trim)
 for t in [.38,.73,.8]:o.line(lambda v:tab(t,v)+V((0,.12*sin(v*31),.14)),36,.097,thread,4)
 o.finish(sign)
o=Part('Orta köprü')
def web(u,v):
 p=bridge(0,v);p.x*=2*u-1;p.y+=sin(pi*u)*(.98-1.5*v);p.z-=.29*sin(pi*u);return p
o.grid(web,32,22,rib,lambda u,v,p:(p.y/15,p.x/20),True)
for v in [0,1]:binding(o,lambda t:web(t,v),28,.54)
o.line(lambda u:web(u,.89)+V((0,.29*sin(u*59),.16)),85,.11,thread,4)
o.line(lambda u:web(u,.948)+V((0,0,.16)),40,.128,thread)
o.finish(1)
o=Part('Mikro nakış • papatya')
# Stitched button base joins the centre embroidery to the bridge.
o.grid(lambda u,v:V((1.3*cos(tau*u),116.5+1.3*sin(tau*u),42.41+1.99*v)),28,3,trim)
for i in range(11):
 a=i*tau/11;d=V((cos(a),sin(a),0));w=V((-sin(a),cos(a),0))
 def petal(t,v):
  return V((0,116.5,43.36))+d*(.45+5.23*t)+w*(v*2-1)*(.135+.72*sin(pi*t)**.64)+V((0,0,.72*sin(pi*t)+.24*cos(2*pi*v)+.52*t))
 o.grid(petal,16,6,shadow)
 o.line(lambda t:petal(t,.54)+V((0,0,.47)),15,.135,shadow,5)
 for v in [0,1]:o.line(lambda t:petal(t,v),21,.255,thread,7)
 o.line(lambda t:petal(t,.49+.42*cos(26*pi*t))+V((0,0,.32)),64,.112,thread,4)
o.line(lambda t:V((1.15*cos(15*pi*t)*t,116.5+1.15*sin(15*pi*t)*t,44.57-.35*t)),130,.23,thread)
o.finish(1)
exec(Path('end13.py').read_text('utf-8'))
