import bpy as B, os
from math import *
from mathutils import Vector as V
from pathlib import Path
dst=Path('../12-model').resolve()
B.ops.wm.read_factory_settings(use_empty=True)
def mat(name,c,rough=.55,metal=0,tex=None):
 m=B.data.materials.new(name);m.use_nodes=True
 nodes=m.node_tree.nodes;link=m.node_tree.links.new;bs=nodes.get('Principled BSDF')
 bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
 bs.inputs['Base Color'].default_value=tuple((x/255)**2.2 for x in c)+(1,)
 if tex:
  for end in ['','n']:
   t=nodes.new('ShaderNodeTexImage');t.image=B.data.images.load(os.path.abspath(tex+'12'+end+'.png'))
   if end:
    t.image.colorspace_settings.name='Non-Color';nm=nodes.new('ShaderNodeNormalMap')
    nm.inputs['Strength'].default_value=.72;link(t.outputs[0],nm.inputs[1]);link(nm.outputs[0],bs.inputs['Normal'])
   else:link(t.outputs[0],bs.inputs['Base Color'])
 return m
rib=mat('Fitilli dokuma',(215,163,152),.56,0,'rib')
silk=mat('Saten',(218,169,156),.49,0,'satin')
trim=mat('Biye',(202,151,141),.54);thread=mat('İplik',(235,194,182),.45);shadow=mat('Dikiş',(174,120,114),.66)
gold=mat('Pudra toka',(205,149,132),.31,.48);inside=mat('Astar',(201,150,143),.79)
def cat(pts,t):
 f=t*(len(pts)-1);i=min(len(pts)-2,int(f));r=f-i
 a,b,c,d=[V(pts[min(len(pts)-1,max(0,i+j))]) for j in [-1,0,1,2]]
 return b+.5*r*((c-a)+r*((2*a-5*b+4*c-d)+r*(3*(b-c)+d-a)))
def mix(a,b,v):return a*(1-v)+b*v
class Part:
 def __init__(self,name):self.name=name;self.p=[];self.f=[];self.uv=[];self.ms=[];self.mi=[]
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
  mesh.from_pydata([(x*sign*sc,-(z-9)*sc,(87-y)*sc) for x,y,z in self.p],[],[f if sign==1 else f[::-1] for f in self.f])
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
    f-=.19*exp(-((x-2)**2+(y-114)**2)/50)
    f-=.12*exp(-((x-60)**2+(y-76)**2)/45)
   if 'alt şerit' in self.name:
    f-=.17*exp(-((x-44)**2+(y-114)**2)/35) if z<0 else .1*exp(-((y-137)**2)/38)
    f-=.19*exp(-((x-9)**2)/8) if z<0 else 0
   if 'köprü' in self.name:f-=.34*exp(-((y-115)**2+x*x)/44)
   if 'askı' in self.name and z<0:f-=.17*exp(-((y-86)**2)/20)
   colors.extend([f,f,f,1])
  col.data.foreach_set('color',colors)
  mesh.update()
def top(u):return V((5+55*u,110-34*u**.73+1.8*sin(pi*u)**2-1.8*sin(2*pi*u),43-20*u*u+10*sin(pi*u)))
def wire(u):
 r=(1-cos(pi*u))/2
 return V((5+63*r,110+35*sin(pi*u),43-32*(1-(1-r*r)**.61)))
def cup(u,v):
 p=mix(top(u),wire(u),v);s=max(0,sin(pi*u)*sin(pi*v))
 p.z+=20.7*s**.62;p.x+=5*s**.85
 return p
def base(u):
 p=wire(u);p.y=142+7*sin(pi*u)**2;p.z-=.65*sin(pi*u);return p
def bridge(u,v):return mix(wire(u),base(u),v)
def band(u,v):
 t=u*pi/2
 return V(((68-v*1.2*sin(pi*u))*cos(t),mix(110+9*sin(t)-5.4*sin(2*t)**2,142-3*sin(t)+2.4*sin(2*t)**2,v),11-59*sin(t)))
def strap(t):
 a=band(.55,0)
 return cat([(60,76,23),(61,53,14),(62,31,4),(61,24,-7),(58,26,-19),(54,40,-28),(50,69,-35),(47,94,-38),tuple(a+V((0,-4,0)))],t)
def width(t):
 vec=(strap(min(1,t+.001))-strap(max(0,t-.001))).normalized()
 w=V((1,0,-.03+.48*t**3));return (w-vec*w.dot(vec)).normalized()
def tape(t,v):return strap(t)+width(t)*((v-.5)*5.1)
for sign in [-1,1]:
 side='Sol' if sign<0 else 'Sağ'
 o=Part(side+' • kap ve astar')
 o.grid(cup,88,56,rib,lambda u,v,p:((p.x+.32*p.z)/22,-(p.y+.39*p.x-.13*p.z+2.4*sin(pi*u))/21),True)
 def liner(u,v):
  p=cup(u,v);return p+V((-.16*sin(pi*u),0,-.76))
 o.grid(liner,60,36,inside)
 for fn in [top,wire,lambda t:cup(1,t)]:
  o.grid(lambda u,v:fn(u)+V((0,0,-.76*v)),80,1,trim)
  o.line(lambda t:fn(t)+V((0,0,-.35)),84,.54 if fn==top else .87,trim,10)
 o.line(lambda t:wire(t)+V((0,.55,.61)),100,.15,thread)
 o.line(lambda t:wire(t)+V((0,-.3,.78)),100,.115,shadow)
 o.line(lambda t:top(t)+V((0,.28,.08)),100,.12,thread)
 o.finish(sign)
 o=Part(side+' • alt şerit ve kanat')
 o.grid(bridge,96,12,rib,lambda u,v,p:(p.y/16,p.x/13),True)
 o.grid(band,88,12,rib,lambda u,v,p:(u*4,-p.y/21),True)
 for fn in [base,lambda u:band(u,1),lambda u:band(u,0)]:
  o.line(fn,100,.74,trim,8)
 for fn in [lambda u:bridge(u,1-1.9/max(3,base(u).y-wire(u).y)),lambda u:band(u,.91),lambda u:band(u,.075)]:
  o.line(lambda t:fn(t)+V((.11,.42*cos(2*pi*t*72),.14)),288,.115,thread,4)
 o.line(lambda t:band(0,t),18,.58,trim)
 for cut in (.026,.942):
  o.line(lambda t:band(cut,t)+V((.24,0,-.24)),20,.23,trim)
  o.line(lambda t:band(cut+.008,t)+V((.22,0,-.22)),48,.095,thread)
 for level in [.026,.97]:
  o.line(lambda t:band(t,level)+V((.15*cos(t*pi/2),0,-.15*sin(t*pi/2))),180,.18,trim)
 for j in range(64):
  o.line(lambda t:wire((j+.68*t)/64)+V((0,.12,.924)),3,.102,thread,4)
 o.finish(sign)
 o=Part(side+' • askı ve ayar tokası')
 o.grid(tape,112,6,silk,lambda t,v,p:(v*.45,t*9))
 for v in [0,1]:o.line(lambda t:tape(t,v),128,.21,trim)
 for v in [.065,.935]:o.line(lambda t:tape(t,v),128,.085,thread,4)
 def loop(p,w,h,a,b,r=.39):
  def shape(t):
   c=cos(tau*t);s=sin(tau*t)
   return p+w*a*copysign(abs(c)**.55,c)+h*b*copysign(abs(s)**.55,s)
  o.line(shape,48,r,gold,9)
 p=strap(.855)+V((0,0,-.29));w=width(.855);h=(strap(.865)-strap(.845)).normalized()
 loop(p,w,h,3.26,2.32,.49);o.cord([p-w*3,p+w*3],.36,gold)
 end=strap(1);w=width(1);h=V((0,1,0))
 loop(end+h*1.7,w,h,3.26,2.13)
 o.grid(lambda u,v:end+w*5*(v-.5)+h*(3.2+u*3),5,4,silk)
 o.line(lambda t:tape(0,t),12,.49,trim)
 o.grid(lambda u,v:mix(tape(0,v),mix(top(.938+.062*v),cup(1,.135),v)+V((0,0,.2)),u),8,12,silk)
 o.line(lambda t:tape(.009,t)+V((0,0,.15)),14,.12,thread)
 o.finish(sign)
o=Part('Orta köprü')
o.grid(lambda u,v:V((-5+10*u,110+32*v,43-.5*sin(pi*u))),12,18,rib,lambda u,v,p:(v*2,u*.68),True)
for y in [110,142]:o.line(lambda t:V((-5+10*t,y,43-.5*sin(pi*t))),18,.74,trim)
o.finish(1)
o=Part('Mikro nakış • papatya')
for i in range(5):
 o.line(lambda u:V((1.34*cos(tau*u),115+1.34*sin(tau*u),42.85+.37*i)),24,.5,trim)
for i in range(11):
 a=i*tau/11;d=V((cos(a),sin(a),0));w=V((-sin(a),cos(a),0))
 def petal(t,v):
  return V((0,115,43.67))+d*(.45+5.6*t)+w*(v*2-1)*(.22+.88*sin(pi*t)**.68)+V((0,0,.8*sin(pi*t)+.2*cos(2*pi*v)))
 o.grid(petal,20,6,trim)
 for v in [0,.5,1]:o.line(lambda t:petal(t,v),21,.235,thread,6)
 o.line(lambda t:petal(t,.5+.44*cos(36*pi*t))+V((0,0,.28)),80,.11,thread,4)
o.line(lambda t:V((1.13*cos(20*pi*t)*t,115+1.13*sin(20*pi*t)*t,45.2-.45*t)),160,.24,thread)
o.finish(1)
o=Part('Sırt • çift kopça')
for a,b,z in [(-10,2,-48.25),(1,10,-49)]:
 fn=lambda u,v:V((mix(a,b,u),119+20*v,z+.005*mix(a,b,u)**2))
 o.grid(fn,24,12,silk,lambda u,v,p:(u*.6,v),False)
 for u in [0,1]:o.line(lambda v:fn(u,v),14,.45,trim)
 for v in [0,1]:o.line(lambda u:fn(u,v),14,.34,trim)
for y in [124,134]:
 for x in [-7,-3,1]:
  o.line(lambda t:V((x+1.22*cos(t*tau),y+1.18*sin(t*tau),-49.2)),24,.24,gold)
 o.cord([(3,y,-49),(1,y,-50),(.4,y,-49),(.6,y,-48)],.31,gold)
o.finish(1)
B.ops.file.pack_all()
B.context.preferences.filepaths.save_version=0
B.ops.wm.save_as_mainfile(filepath=str(dst/'Pudra.blend'))
B.ops.export_scene.gltf(filepath=str(dst/'Pudra.glb'),export_format='GLB',export_yup=True,export_tangents=True,export_vertex_color="ACTIVE",export_materials='EXPORT')
