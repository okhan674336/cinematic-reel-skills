"""Dress and age one stock model: cloth colours, beard, brows. The beard map (colour + soft alpha) is drawn on 8 thin shells by scenes.js."""
import cv2,numpy as np
rg=np.random.default_rng(2);k=2048/800
b=cv2.imread('a/p/m015_body_color.jpg').astype(np.float32)/255;hsv=b.mean(2)
# shirt (light grey-green cloth) -> cream linen; waistcoat -> deep wine; trousers stay dark
sh=np.zeros(b.shape[:2],np.uint8);S=lambda x0,y0,x1,y1:cv2.rectangle(sh,(int((x0-800)*k),int(y0*k)),(int((x1-800)*k),int(y1*k)),255,-1)
S(800,345,1040,662);S(1378,345,1600,662);S(1028,55,1072,480);S(1326,55,1380,480);S(1158,430,1240,560)
m=cv2.GaussianBlur((sh>0).astype(np.float32),(0,0),3)*np.clip((hsv-.20)/.12,0,1);g=hsv[...,None]
cream=np.clip(g*1.75,0,1)*np.array([.74,.88,.98]);o=b*(1-m[...,None])+cream*m[...,None]
v=np.zeros_like(sh);cv2.rectangle(v,(int(240*k),int(55*k)),(int(572*k),int(690*k)),255,-1);v=cv2.GaussianBlur((v>0).astype(np.float32),(0,0),3)*(1-m)*(hsv<.42)*(hsv>.04)
o=o*(1-v[...,None])+np.clip(g*1.7,0,1)*np.array([.30,.24,.78])*v[...,None];cv2.imwrite('a/p/otis_body_color.jpg',(np.clip(o,0,1)*255).astype(np.uint8),[1,93])
h=cv2.imread('a/p/m015_head_color.jpg');P=lambda *a:np.array([[x*k,y*k] for x,y in a],np.int32)
mk=np.zeros(h.shape[:2],np.uint8);L=[(222,215),(240,215),(250,285),(288,345),(340,350),(354,318),(372,295),(400,299)];Lo=[(400,452),(340,440),(285,412),(245,370),(224,320)]
A=L+[(800-x,y) for x,y in L[::-1]]+[(800-x,y) for x,y in Lo[::-1]]+Lo;cv2.fillPoly(mk,[P(*A)],255);cv2.ellipse(mk,(int(400*k),int(325*k)),(int(37*k),int(12*k)),0,0,360,0,-1);cv2.fillPoly(mk,[P((388,340),(412,340),(420,352),(380,352))],200)
soft=cv2.GaussianBlur(mk,(0,0),9).astype(np.float32)/255
o=h.astype(np.float32)/255;o=o*(1-soft[...,None]*.80)+np.array([.055,.075,.10])*soft[...,None]*.80
hair=np.zeros(h.shape[:2],np.float32);ys,xs=np.nonzero(soft>.35);ix=rg.integers(0,len(ys),26000)
for i in ix:
    x,y=xs[i],ys[i];a=np.pi/2+(x-1024)/2048*1.3+rg.normal(0,.28);l=rg.uniform(14,34);cv2.line(hair,(int(x),int(y)),(int(x+l*np.cos(a)),int(y+l*np.sin(a))),float(rg.uniform(.35,1)),1,cv2.LINE_AA)
c=np.where(rg.random(h.shape[:2])>.5,.22,.16)[...,None]*np.array([.62,.82,1.]);o=o*(1-hair[...,None]*.6)+c*hair[...,None]*.6
# brows and short grey-brown side hair
sd=np.zeros_like(mk);cv2.fillPoly(sd,[P((0,150),(90,150),(150,190),(172,225),(165,330),(80,345),(0,345))],255);cv2.fillPoly(sd,[P((800,150),(710,150),(650,190),(628,225),(635,330),(720,345),(800,345))],255);sd=cv2.GaussianBlur(sd,(0,0),16)/255.
o=o*(1-sd[...,None]*.75)+np.array([.07,.09,.12])*sd[...,None]*.75
cv2.imwrite('a/p/otis_head_color.jpg',(np.clip(o,0,1)*255).astype(np.uint8),[1,93])
dt=cv2.distanceTransform((mk>120).astype(np.uint8),cv2.DIST_L2,5);al=np.clip((dt-4)/125,0,1)*(hair*.75+.28)
col=np.clip((.55+.75*hair)[...,None]*np.array([.075,.096,.121]),0,1);cv2.imwrite('a/p/otis_beard.png',(np.dstack([col,np.clip(al,0,.996)])*255).astype(np.uint8))
cv2.imwrite('h.jpg',cv2.resize(np.hstack([cv2.imread('a/p/otis_head_color.jpg'),cv2.imread('a/p/otis_body_color.jpg')]),(1600,800)))
# crowd: no purple shirt; smaller maps for people who stay far away
b=cv2.imread('a/p/m016_body_color.jpg');H=cv2.cvtColor(b,cv2.COLOR_BGR2HSV);q=(H[...,0]>125)&(H[...,0]<170)&(H[...,1]>60);H[...,1][q]=18;H[...,2][q]=np.clip(H[...,2][q]*1.15,0,225);cv2.imwrite('a/p/m016_body_color.jpg',cv2.cvtColor(H,cv2.COLOR_HSV2BGR),[1,93])
