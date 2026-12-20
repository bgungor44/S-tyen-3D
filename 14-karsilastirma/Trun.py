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
    if len(m.faces)>150000 and False:m=m.simplify_quadric_decimation(face_count=150000)
    m.export(name+'.glb')
import gc,json
os.environ.update(ATTN_BACKEND='xformers',SPCONV_ALGO='native')
sys.path.insert(0,'tr')
r=Path('tr/trellis')
for key,content in {'__init__.py':'','pipelines/__init__.py':'from . import samplers','representations/__init__.py':'from .mesh import MeshExtractResult','models/structured_latent_vae/__init__.py':'from .decoder_mesh import SLatMeshDecoder, ElasticSLatMeshDecoder'}.items(): (r/key).write_text(content)
f=r/'representations/mesh/flexicubes/flexicubes.py'
f.write_text(f.read_text().replace('from kaolin.utils.testing import check_tensor','''def check_tensor(x,shape,throw=True):
    valid=torch.is_tensor(x) and len(x.shape)==len(shape) and all(a is None or a==b for a,b in zip(shape,x.shape))
    if not valid and throw: raise ValueError(shape)
    return valid'''))
f=r/'pipelines/trellis_image_to_3d.py'
f.write_text(f.read_text().replace('import rembg','').replace("'facebookresearch/dinov2', name", "'dino', name, source='local'"))
from trellis.pipelines.trellis_image_to_3d import TrellisImageTo3DPipeline as Pipeline
from trellis import models
from trellis.pipelines import samplers
cfg=json.load(open('T1/pipeline.json'))['args']
p=Pipeline()
p.models={}
for k in ['sparse_structure_sampler','slat_sampler']:
    setattr(p,k,getattr(samplers,cfg[k]['name'])(**cfg[k]['args']))
    setattr(p,k+'_params',cfg[k]['params'])
p.slat_normalization=cfg['slat_normalization']
def release():
    p.models.clear();gc.collect();torch.cuda.empty_cache()
def load(k):
    print('load',k)
    p.models[k]=models.from_pretrained('T1/'+cfg['models'][k]).eval().cuda()
@torch.no_grad()
def main():
    p._init_image_cond_model(cfg['image_cond_model']);p.cuda()
    ims=[p.preprocess_image(ref(n)) for n in ['diagonal','front','rear']]
    cond=p.get_cond(ims);cond['neg_cond']=cond['neg_cond'][:1];release();torch.manual_seed(42)
    load('sparse_structure_flow_model');load('sparse_structure_decoder')
    with p.inject_sampler_multi_image('sparse_structure_sampler',3,24,mode='stochastic'):
        coords=p.sample_sparse_structure(cond,1,dict(steps=24))
    print('coords',coords.shape);release();load('slat_flow_model')
    with p.inject_sampler_multi_image('slat_sampler',3,24,mode='stochastic'):
        slat=p.sample_slat(cond,coords,dict(steps=24))
    release();load('slat_decoder_mesh')
    m=p.decode_slat(slat,['mesh'])['mesh'][0]
    color=None if m.vertex_attrs is None else m.vertex_attrs.detach().float().cpu().numpy()[:,:3]
    if color is not None:print('colors',np.quantile(color,[.05,.5,.95]))
    mesh=trimesh.Trimesh(m.vertices.float().cpu().numpy(),m.faces.cpu().numpy(),vertex_colors=None if color is None else np.uint8(np.clip(color,0,1)**2.2*255),process=False)
    save(mesh,'Trellis_multi')
main()