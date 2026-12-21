import bpy as B, os
from math import *
from mathutils import Vector as V
from pathlib import Path
dst=Path('../13-atolye').resolve()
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
rib=mat('Fitilli dokuma',(215,163,152),.56,0,'rib')
silk=mat('Saten',(218,169,156),.49,0,'satin')
trim=mat('Biye',(203,156,149),.54);thread=mat('İplik',(230,187,175),.45);shadow=mat('Dikiş',(156,103,96),.66)
gold=mat('Pudra toka',(205,149,132),.31,.48);inside=mat('Astar',(197,143,134),.79)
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
