from refs11 import *
# Map the yarn relief of the sample to periodic fine knit and satin material channels.
x=read(base/'05-nano-omni/ref/fabric.jpeg')
z=cv.cvtColor(x,cv.COLOR_BGR2GRAY).astype('f')
y,u=np.mgrid[:512,:512].astype('f')/512
for name,n in [('rib',10),('satin',0)]:
 p=cv.remap(z,900+(u-.5)*468,2700+(y-.5)*468+(u-.5)*162,cv.INTER_CUBIC)
 g=(p-cv.GaussianBlur(p,(0,0),3))*np.minimum(1,(np.sin(np.pi*u)*np.sin(np.pi*y))*12)
 r=(1+np.cos(y*n*2*np.pi))/2
 h=(g*.55+2.5-33*r**13+6*r**4) if n else g*.61+np.sin(u*2*np.pi*75)*3
 tex=np.clip([151,164,211]+h[:,:,None],0,255).astype('uint8')
 cv.imwrite(name+'13.png',tex)
 dx=(np.roll(h,1,1)-np.roll(h,-1,1))*.014
 dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.014
 normal=np.stack([np.ones_like(h),dy,dx],2)
 normal/=np.linalg.norm(normal,axis=2)[:,:,None]
 cv.imwrite(name+'13n.png',np.uint8(127.5+127.5*normal))
