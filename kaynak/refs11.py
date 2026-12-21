from motion10 import *
dest=base/'11-doku'
dest.mkdir(exist_ok=True)
(dest/'kare').mkdir(exist_ok=True)
def read(p):return cv.imdecode(np.frombuffer(p.read_bytes(),np.uint8),1)
def frame(i,folder=out):return read(folder/'kare'/('%03d.webp'%(i%240)))
def thumb(im,s=200):return cv.resize(im,(s,s),interpolation=cv.INTER_AREA)
if __name__=='__main__':
 refs=[read(base/'05-nano-omni'/(k+'.jpg')) for k in ['front','diagonal','rear']]+[read(base/'07-12-aci/12-kare.jpg')]
 print([x.shape for x in refs])
 cv.imwrite('views11.jpg',np.vstack([np.hstack([thumb(x) for x in refs])]+[np.hstack([thumb(frame(i)) for i in ks]) for ks in [[0,12,24,43],[65,80,96,124],[156,185,207,230]]]))
