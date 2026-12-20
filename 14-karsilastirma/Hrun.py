import os,sys,time,torch,numpy as np,cv2,trimesh
from PIL import Image
from pathlib import Path
start=time.time()
def ref(name):
    x=np.asarray(Image.open(name+'.jpg').convert('RGB').resize((1024,1024)))
    a=cv2.medianBlur(np.uint8(np.clip((x[:,:,0].astype(float)-x[:,:,2]-7)*15,0,255)),5)
    return Image.fromarray(np.dstack([x,a]))
def save(m,name):
    print('RESULT',name,len(m.faces),m.extents,round(time.time()-start),round(torch.cuda.max_memory_allocated()/1e9,2))
    if len(m.faces)>150000:m=m.simplify_quadric_decimation(face_count=150000)
    m.export(name+'.glb')
sys.path.insert(0,'hy')
f=Path('hy/hy3dgen/shapegen/__init__.py')
f.write_text('from .pipelines import Hunyuan3DDiTPipeline, Hunyuan3DDiTFlowMatchingPipeline\n')
from hy3dgen.shapegen import Hunyuan3DDiTFlowMatchingPipeline as Pipe
print('H2 loaded')
p=Pipe.from_pretrained('/content/H2')
print('H2 ready')
for name in ['diagonal','front']:
    m=p(image=ref(name),num_inference_steps=38,octree_resolution=384,num_chunks=7000,generator=torch.Generator('cuda').manual_seed(42))[0]
    save(m,'Hy_'+name)
