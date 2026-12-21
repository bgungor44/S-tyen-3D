o=Part('Sırt • çift kopça')
for a,b,z in [(-9,2,-48.25),(1,9,-49)]:
 fn=lambda u,v:V((mix(a,b,u),109+23*v,z+.005*mix(a,b,u)**2))
 o.grid(fn,24,12,silk,lambda u,v,p:(u*.6,v),False)
 for u in [0,1]:o.line(lambda v:fn(u,v),14,.45,trim)
 for v in [0,1]:o.line(lambda u:fn(u,v),14,.34,trim)
for y in [115,126]:
 for x in [1]:
  o.line(lambda t:V((x+1.05*cos(t*tau),y+1.05*sin(t*tau),-49.2)),24,.24,gold)
 o.cord([(3,y,-49),(1,y,-50),(.4,y,-49),(.6,y,-48)],.31,gold)
o.finish(1)
B.ops.file.pack_all()
B.context.preferences.filepaths.save_version=0
B.ops.wm.save_as_mainfile(filepath=str(dst/'Pudra-II.blend'))
B.ops.export_scene.gltf(filepath=str(dst/'Pudra-II.glb'),export_format='GLB',export_yup=True,export_tangents=True,export_vertex_color="ACTIVE",export_materials='EXPORT')
