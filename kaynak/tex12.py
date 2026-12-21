from refs11 import *
x=read(base/'05-nano-omni/ref/fabric.jpeg')
z=cv.cvtColor(x,cv.COLOR_BGR2GRAY).astype('f')
a=np.abs(np.fft.rfft2((z[2480:2870,710:1100]-cv.GaussianBlur(z[2480:2870,710:1100],(0,0),15))*np.outer(np.hanning(390),np.hanning(390))))
print(np.unravel_index(a[-16:-5,1:9].argmax(),(11,8)))
for slope in [.32,.36,.4,.44]:
 y,u=np.mgrid[-190:190,-190:190].astype('f')
 p=cv.remap(z,900+u,2700+y+u*slope,cv.INTER_LINEAR)
 q=np.abs(np.fft.rfft((p-cv.GaussianBlur(p,(0,0),14)).mean(1),2048))
 print(slope,q[30:70].argmax()+30,q[30:70].max())
# A periodic textile material. Preserve photographed yarn detail while separating studio illumination.
y,u=np.mgrid[:512,:512].astype('f')/512
for name,n in [('rib',9),('satin',0)]:
 p=cv.remap(z,900+(u-.5)*468,2700+(y-.5)*468+(u-.5)*162,cv.INTER_CUBIC)
 grain=p-cv.GaussianBlur(p,(0,0),2.5)
 g=grain*np.minimum(1,(np.sin(np.pi*u)*np.sin(np.pi*y))*14)
 rib=np.cos(y*n*2*np.pi)
 h=(g*.52+rib*8-13*((1-rib)*.5)**10) if n else g*.32+np.sin(u*2*np.pi*80)*3
 tex=np.clip([153,166,211]+h[:,:,None],0,255).astype('uint8')
 cv.imwrite(name+'12.png',tex)
 dx=(np.roll(h,1,1)-np.roll(h,-1,1))*.011
 dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.011
 normal=np.stack([np.ones_like(h),dy,dx],2)
 normal/=np.linalg.norm(normal,axis=2)[:,:,None]
 cv.imwrite(name+'12n.png',np.uint8(127.5+127.5*normal))
