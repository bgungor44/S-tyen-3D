import bpy as B, os
from math import *
from mathutils import Vector as V
from pathlib import Path
dst=Path(__file__).resolve().parent
B.ops.wm.read_factory_settings(use_empty=True)
def mat(name,c,rough=.55,metal=0,tex=None):
 m=B.data.materials.new(name);m.use_nodes=True
 nodes=m.node_tree.nodes;link=m.node_tree.links.new;bs=nodes.get('Principled BSDF')
 bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
 bs.inputs['Base Color'].default_value=tuple((x/255)**2.2 for x in c)+(1,)
 if tex:
  for end in ['','n']:
   t=nodes.new('ShaderNodeTexImage');t.image=B.data.images.load(os.path.abspath(tex+'13'+end+'.png'))
   if end:
    t.image.colorspace_settings.name='Non-Color';nm=nodes.new('ShaderNodeNormalMap')
    nm.inputs['Strength'].default_value=.38;link(t.outputs[0],nm.inputs[1]);link(nm.outputs[0],bs.inputs['Normal'])
   else:link(t.outputs[0],bs.inputs['Base Color'])
 return m

def video(name,i,rough):
 m=mat(name,(171,12,29),rough)
 nodes=m.node_tree.nodes
 t=nodes.new('ShaderNodeTexImage')
 t.image=B.data.images.load(str(dst.parent/'16-gercek'/'frames'/('%03d.webp'%i)),check_existing=True)
 m.node_tree.links.new(t.outputs[0],nodes.get('Principled BSDF').inputs['Base Color'])
 return m
elastic=video("Askı | 030",30,.57)
face=video('Kap | 030',30,.79)
wing=video('Kanat | 060',60,.76)
rib=video('Köprü | 060',60,.7)
silk=mat('Saten',(175,12,28),.56)
trim=mat('Biye',(155,7,20),.63)
thread=mat('Nakış',(204,33,42),.54)
shadow=mat('Dikiş',(108,4,14),.69)
gold=mat('Boyalı metal',(173,14,24),.33,.46)
lining=mat('İç astar',(137,7,21),.8)
def cat(pts,t):
 f=t*(len(pts)-1);i=min(len(pts)-2,int(f));r=f-i
 a,b,c,d=[V(pts[min(len(pts)-1,max(0,i+j))]) for j in [-1,0,1,2]]
 return b+.5*r*((c-a)+r*((2*a-5*b+4*c-d)+r*(3*(b-c)+d-a)))
def mix(a,b,v):return a*(1-v)+b*v
class Part:
 def __init__(self,name):self.name='GEO-'+name;self.p=[];self.f=[];self.uv=[];self.ms=[];self.mi=[]
 def grid(self,fn,N,M,material,uv=lambda u,v,p:(u,v),rev=False):
  if material not in self.ms:self.ms.append(material)
  k=len(self.p)
  for i in range(N+1):
   for j in range(M+1):
    u=i/N;v=j/M;p=fn(u,v);self.p.append(p);self.uv.append(uv(u,v,p))
    if i*j:
     h=k+i*(M+1)+j;face=(h-M-2,h-1,h,h-M-1)
     self.f.append(face[::-1] if rev else face);self.mi.append(self.ms.index(material))
 def cord(self,points,r,m,n=6):
  pts=list(map(V,points));e=V((0,0,1));frames=[]
  for i,p in enumerate(pts):
   t=(pts[min(len(pts)-1,i+1)]-pts[max(0,i-1)]).normalized()
   if abs(e.dot(t))>.98:e=t.orthogonal()
   e=(e-e.dot(t)*t).normalized();frames.append((e,e.cross(t)))
  def fn(u,v):
   i=round(u*(len(pts)-1));a,b=frames[i]
   return pts[i]+(a*cos(tau*v)+b*sin(tau*v))*r
  self.grid(fn,len(pts)-1,n,m,rev=True)
 def line(self,fn,n,r,m,sides=6):self.cord([fn(i/n) for i in range(n+1)],r,m,sides)
 def finish(self,sign):
  mesh=B.data.meshes.new(self.name);sc=.00245
  mesh.from_pydata([(x*sign*sc,-(z-9)*sc,(85-y)*sc) for x,y,z in self.p],[],[f if sign==1 else f[::-1] for f in self.f])
  ob=B.data.objects.new(self.name,mesh);B.context.collection.objects.link(ob)
  for m in self.ms:mesh.materials.append(m)
  uv=mesh.uv_layers.new()
  for p,idx in zip(mesh.polygons,self.mi):p.use_smooth=True;p.material_index=idx
  uv.data.foreach_set('uv',[q for l in mesh.loops for q in self.uv[l.vertex_index]])
  # Thread and binding contact shadows baked into the mesh
  col=mesh.color_attributes.new(name='Contact',type='FLOAT_COLOR',domain='POINT')
  colors=[]
  for x,y,z in self.p:
   f=1.
   if 'kap ve' in self.name:
    f-=.28*exp(-((x-2)**2+(y-114)**2)/50)
    f-=.12*exp(-((x-60)**2+(y-76)**2)/45)
   if 'alt şerit' in self.name:
    f-=.17*exp(-((x-44)**2+(y-114)**2)/35) if z<0 else .1*exp(-((y-137)**2)/38)
    f-=.19*exp(-((x-9)**2)/8) if z<0 else 0
   if 'köprü' in self.name:f-=.34*exp(-((y-115)**2+x*x)/44)
   if 'askı' in self.name and z<0:f-=.17*exp(-((y-86)**2)/20)
   if 'askı' in self.name:
    if z< -15:f*=.78
    f-=.25*exp(-((y-75)**2)/8) if z<0 else 0
   if 'kanat' in self.name:
    f*=.94-.1*exp(-((y-117)**2)/20)
   colors.extend([f,f,f,1])
  col.data.foreach_set('color',colors)
  mesh.update()
def pt(x,y,z):return V(((x-360)/3.84,(y-360)/3.84+87,z))
def proj(p):return (360+3.84*p.x,360+3.84*(p.y-87))

def neckline(u):
 return V(cat([(4,110,43),(10,103,50),(21,97,54),(34,93,52),(46,90,46),(55,86,37),(59,79,27)],u))
def wire(u):
 return V(cat([(4,110,43),(6,119,44),(10,127,44),(17,134,43),(27,138,40),(38,139,35),(48,136,29),(57,130,22),(63,120,15),(66,111,9)],u))
def cup(u,v):
 p=mix(neckline(u),wire(u),v)
 p.x+=u**4*sin(pi*v)*1.9
 p.z+=17.6*max(0,sin(pi*u)*sin(pi*v))**.80+u**2*4*sin(pi*v)
 return p
def coloruv(u,v,p):
 top=cat([(691,323),(662,244),(594,190),(494,143),(379,106),(278,80),(212,49)],u)
 low=cat([(691,323),(667,407),(626,495),(548,566),(461,601),(363,618),(268,591),(190,541),(134,465),(106,367)],u)
 x,y=mix(top,low,v)
 x+=sin(pi*v)*(42*sin(pi*u)-18*u**3)
 return ((250+x)/1200,1-(650+y)/1600)
def hem(u):
 p=wire(u)
 return V((p.x-5*((p.x-4)/62)**4,138+6*sin(pi*(p.x-4)/62)**1.5+1.5*u**8,43-34*(.38*u**4+.62*((p.x-4)/62)**2.5)))
def bridge(u,v):
 p=mix(wire(u),hem(u),v)
 p.z+=.25*sin(pi*v)*sin(pi*u)
 return p
def band(u,v):
 t=u*pi*.5
 a=bridge(1,v)
 y=mix(a.y,117+14*v,sin(t)**1.5)+(5-2*v)*sin(2*t)-1.4*v*sin(2*t)**2
 z=a.z-(48+a.z)*sin(t)
 x=a.x*cos(t)+1.5*sin(pi*u)**2
 return V((x,y,z))
def winguv(u,v,p):
 x=615-472*u
 y=147+78*u+v*(176-83*u)-.00039*(x-295)**2
 return ((150+x)/1200,1-(1000+y)/1600)
def centeruv(u,v,p):
 return ((406+(p.y-109)*7)/1200,1-(1232+abs(p.x)*6-(p.y-109)*1.65)/1600)
def strap(t):
 a=band(.513,0)
 return cat([(59,79,27),(58,71,22),(56.5,56,15),(54.2,39,6),(53,30,-3),(52,27,-10),(51,29,-17),(50,38,-25),(49,51,-30),(48,67,-33),(47,83,-34),(46,97,-34),tuple(a+V((.12,-6.05,-.35)))],t)
def width(t):
 vec=(strap(min(1,t+.001))-strap(max(0,t-.001))).normalized()
 w=V((1,0,-.22+.87*t**4));return (w-vec*w.dot(vec)).normalized()
def tape(t,v):
 w=width(t)
 return strap(t)+w*((v-.5)*(4.72+.48*sin(t*pi*.85)))-V((0,0,.1*cos(v*2*pi)))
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
 o.grid(liner,76,50,lining)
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
 def basal(u,v,p):
  if u<=.34:return centeruv(u,v,p)
  t=(u-.34)/.66
  return ((260+500*t)/1200,1-(1000+245+v*70-100*t*t)/1600)
 o.grid(lambda u,v:bridge(.34*u,v),42,14,rib,centeruv,True)
 o.grid(lambda u,v:bridge(.34+.66*u,v),80,14,rib,lambda u,v,p:basal(.34001+.65999*u,v,p),True)
 o.grid(band,120,18,wing,winguv,True)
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
 def elasticuv(u,v,p):
  y=297+240*u
  return ((130+207+(y-297)*.326+43*v)/1200,1-(120+y)/1600)
 def back(t,v):
  along=(strap(min(1,t+.001))-strap(max(0,t-.001))).normalized()
  return tape(t,v)+width(t).cross(along)*.38
 o.grid(tape,160,9,elastic,elasticuv)
 o.grid(back,160,9,elastic,elasticuv,True)
 for sidev in [0,1]:
  o.grid(lambda u,v:mix(tape(u,sidev),back(u,sidev),v),160,2,trim)
 for sidet in [0,1]:
  o.grid(lambda u,v:mix(tape(sidet,u),back(sidet,u),v),10,2,trim)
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
o.grid(web,32,22,rib,centeruv,True)
for v in [0,1]:binding(o,lambda t:web(t,v),28,.54)
o.line(lambda u:web(u,.89)+V((0,.29*sin(u*59),.16)),85,.11,thread,4)
o.line(lambda u:web(u,.948)+V((0,0,.16)),40,.128,thread)
o.finish(1)
o=Part('Mikro nakış • papatya')
# Stitched button base joins the centre embroidery to the bridge.
o.grid(lambda u,v:V((1.3*cos(tau*u),114.4+1.3*sin(tau*u),42.41+1.99*v)),28,3,trim)
for i in range(11):
 a=i*tau/11;d=V((cos(a),sin(a),0));w=V((-sin(a),cos(a),0))
 def petal(t,v):
  return V((0,114.4,43.36))+d*(.45+4.36*t)+w*(v*2-1)*(.11+.66*sin(pi*t)**.64)+V((0,0,.72*sin(pi*t)+.24*cos(2*pi*v)+.52*t))
 o.grid(petal,16,6,shadow)
 o.line(lambda t:petal(t,.54)+V((0,0,.47)),15,.135,shadow,5)
 for v in [0,1]:o.line(lambda t:petal(t,v),21,.255,thread,7)
 o.line(lambda t:petal(t,.49+.42*cos(26*pi*t))+V((0,0,.32)),64,.112,thread,4)
o.line(lambda t:V((1.15*cos(15*pi*t)*t,114.4+1.15*sin(15*pi*t)*t,44.57-.35*t)),130,.23,thread)
o.finish(1)
o=Part('Sırt • çift kopça')
for a,b,z in [(-9,2,-48.25),(1,9,-49)]:
 fn=lambda u,v:V((mix(a,b,u),117+14*v,z+.005*mix(a,b,u)**2))
 o.grid(fn,24,12,silk,lambda u,v,p:(u*.6,v),False)
 for u in [0,1]:o.line(lambda v:fn(u,v),14,.45,trim)
 for v in [0,1]:o.line(lambda u:fn(u,v),14,.34,trim)
for y in [120,127]:
 for x in [1]:
  o.line(lambda t:V((x+1.05*cos(t*tau),y+1.05*sin(t*tau),-49.2)),24,.24,gold)
 o.cord([(3,y,-49),(1,y,-50),(.4,y,-49),(.6,y,-48)],.31,gold)
o.finish(1)
B.ops.file.pack_all()
B.context.preferences.filepaths.save_version=0

B.ops.export_scene.gltf(filepath=str(dst/'Kirmizi.glb'),export_format='GLB',export_yup=True,export_tangents=True,export_vertex_color="ACTIVE",export_materials='EXPORT')

