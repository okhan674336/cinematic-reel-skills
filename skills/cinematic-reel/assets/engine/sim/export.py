import numpy as np,cv2,os
# R = energy envelope, G = crests (signed, .5 = zero). fixed scale through time, so fading is real
for m,ow,oh,ref in (('g',800,800,.30),('a',900,554,.42),('b',900,554,.42),('c',900,554,.42)):
    a=np.memmap(f'sim/{m}.raw',np.float32,'r').reshape(-1,oh,ow,2); os.makedirs(f'tex/w{m}',exist_ok=True)
    for i,f in enumerate(a):
        e=cv2.GaussianBlur(np.array(f[...,1])**2,(0,0),2.2)**.5
        E=np.clip(e/ref,0,1)**.80; C=np.clip(.5+.5*np.array(f[...,0])/(e*1.6+1e-4),0,1)
        im=np.zeros((oh,ow,3),np.uint8); im[...,2]=E*255; im[...,1]=C*255*(E>.02)+127*(E<=.02); cv2.imwrite(f'tex/w{m}/{i:03d}.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,93])
    print(m,len(a))
