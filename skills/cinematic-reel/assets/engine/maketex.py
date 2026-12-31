import numpy as np, cv2
rng=np.random.default_rng(7)
def tile_noise(h,w,beta,seed,lo=1,hi=1e9):
    r=np.random.default_rng(seed); f=np.fft.fft2(r.standard_normal((h,w)))
    fy=np.fft.fftfreq(h)[:,None]*h; fx=np.fft.fftfreq(w)[None]*w
    k=np.sqrt(fx**2+fy**2); k[0,0]=1
    a=np.where((k>=lo)&(k<=hi),k**(-beta/2),0)
    n=np.real(np.fft.ifft2(f*a)); n-=n.min(); return n/n.max()
# water height -> normal (tileable)
N=1024
h=tile_noise(N,N,2.7,1,3,160)*1.0
# directional wind waves
r=np.random.default_rng(5); f=np.fft.fft2(r.standard_normal((N,N)))
fy=np.fft.fftfreq(N)[:,None]*N; fx=np.fft.fftfreq(N)[None]*N
k=np.hypot(fx,fy); k[0,0]=1; th=np.arctan2(fy,fx)
a=k**-1.5*np.exp(-((k-14)/12)**2)*np.abs(np.cos(th-.5))**4
w=np.real(np.fft.ifft2(f*a)); w/=w.std()*6
H=(h-h.mean())/h.std()*.10+w*.9
dx=(np.roll(H,-1,1)-np.roll(H,1,1)); dy=(np.roll(H,-1,0)-np.roll(H,1,0))
s=26
n=np.dstack([-dx*s*.5,-dy*s*.5,np.ones_like(dx)*1.0]); n/=np.linalg.norm(n,axis=2,keepdims=True)
cv2.imwrite('tex/wn.png',((n[:,:,::-1]*.5+.5)*255).astype(np.uint8))
# grime RGB: r blotch g streak b fine
g=np.dstack([tile_noise(512,512,1.2,4,20),tile_noise(512,512,1.6,3,2),tile_noise(512,512,2.4,2,1)])
g=np.stack([np.clip((g[...,i]-np.percentile(g[...,i],2))/(np.percentile(g[...,i],98)-np.percentile(g[...,i],2)),0,1) for i in range(3)],-1)
cv2.imwrite('tex/grime.png',(g*255).astype(np.uint8))
# sky equirect, sun direction azimuth u=0.62 elevation 24deg
W,Hh=4096,2048
v=(np.arange(Hh)+.5)/Hh; el=(0.5-v)*np.pi; u=(np.arange(W)+.5)/W
EL,U=np.meshgrid(el,u,indexing='ij')
az=(U-.5)*2*np.pi
d=np.dstack([np.cos(EL)*np.cos(az),np.sin(EL),np.cos(EL)*np.sin(az)]).astype(np.float32)
sun=np.array([np.cos(np.radians(13))*np.cos(np.radians(128)),np.sin(np.radians(13)),np.cos(np.radians(13))*np.sin(np.radians(128))])
print('sun',sun)
c=np.clip(d@sun,-1,1)
e=np.clip(EL/(np.pi/2),0,1)
hor=np.array([1.0,.66,.40]);mid=np.array([.50,.52,.70]);zen=np.array([.08,.16,.38])
t=e[...,None]**.55
col=np.where(t<.45,hor+(mid-hor)*(t/.45),mid+(zen-mid)*((t-.45)/.55))
glow=np.exp(-(1-c)*7)[...,None]*np.array([.75,.38,.10])+np.exp(-(1-c)*60)[...,None]*np.array([.7,.5,.28])
col=col+glow
# clouds planar projection
n1=tile_noise(2048,2048,4.3,11,3,300); n2=tile_noise(2048,2048,3.6,12,10,420)
def samp(n,sc,ox):
    y=np.maximum(d[...,1],.03)+.07
    X=(d[...,0]/y*sc+ox)%1*2047; Y=(d[...,2]/y*sc+ox*.7)%1*2047
    return cv2.remap(n.astype(np.float32),X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def den(ox=0): return samp(n1,.10,.13+ox)*.74+samp(n2,.13,.4+ox)*.34
D=den(); D2=den(.006)
P=np.percentile(D[EL>0.05],[56,90]); cov=np.clip((D-P[0])/(P[1]-P[0]),0,1); cov=cov*cov*(3-2*cov)
cov*=np.clip((EL-.015)/.09,0,1)
light=np.clip(.92+(D-D2)*7-np.clip(D-P[1],0,1)*1.2,.62,1.12)[...,None]
cc=light*np.array([1.08,.80,.66])+np.exp(-(1-c)*5)[...,None]*np.array([.5,.25,.06])
cc=cc*(1-.25*(1-light))+ (1-light)*np.array([.02,.05,.10])
col=col*(1-cov[...,None]*.9)+cc*cov[...,None]*.9
haze=np.exp(-np.clip(EL,0,2)*16)[...,None]
col=col*(1-haze*.75)+hor*haze*.75+glow*haze*.4
col[EL<0]=hor*.95
col=np.clip(col,0,1.6)/1.6
cv2.imwrite('tex/sky.jpg',(np.clip(col,0,1)**(1/2.2)*255).astype(np.uint8)[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,94])
# plaster (interior/exterior), stone paving, grass, wood
def mix(a,b,t): return a+(b-a)*t[...,None]
def save(n,c,q=93): cv2.imwrite(n,(np.clip(c,0,1)*255).astype(np.uint8)[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,q])
S=1024; n1=tile_noise(S,S,2.6,21,2); n2=tile_noise(S,S,1.4,22,20); n3=tile_noise(S,S,2.0,23,5)
st=lambda x:np.clip((x-np.percentile(x,3))/(np.percentile(x,97)-np.percentile(x,3)),0,1)
n1,n2,n3=st(n1),st(n2),st(n3)
pl=mix(np.array([.80,.70,.55]),np.array([.94,.88,.76]),n1*.65+n2*.35); pl*=(1-.14*np.clip((n3-.78)/.2,0,1))[...,None]; save('tex/plaster.jpg',pl)
k=8; yy,xx=np.mgrid[0:S,0:S]/S*k; row=yy.astype(int); xs=(xx+.5*(row%2)); cell=(np.floor(xs%k)*7.13+row*3.77); tone=(np.sin(cell*12.9898)*43758.5453)%1
ed=np.minimum(np.minimum(xs%1,1-xs%1)*1.0,np.minimum(yy%1,1-yy%1)); j=np.clip(ed/.022,0,1)
pv=mix(np.array([.17,.155,.145]),np.array([.36,.33,.30]),tone*.55+n1*.25+n2*.2)*(.35+.65*j)[...,None]; save('tex/paving.jpg',pv)
gr=mix(np.array([.16,.22,.06]),np.array([.42,.42,.16]),n2*.6+n1*.4); save('tex/grass.jpg',gr)
w=tile_noise(S,S,1.8,31,2); g=np.repeat(st(cv2.resize(tile_noise(64,S,1.5,32,3),(S,64))).mean(0)[None],S,0); g=st(np.sin((g*26+st(w)*3)*2.2)*.5+n2*.35)
save('tex/wood.jpg',mix(np.array([.16,.08,.04]),np.array([.42,.23,.11]),g*.8+n1*.2))
