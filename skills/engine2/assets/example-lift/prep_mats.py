"""Material maps: _c colour, _n bumps, _r (R=dirt/ao, G=roughness, B=metal). Photo scans where we have them, generated tileable maps for the rest. usage: prep_mats.py EXT"""
import cv2,numpy as np,os,sys;X_=sys.argv[1]
N=1024;rg=np.random.default_rng(4);E=X_+'/env/package/asset/';T=X_+'/three.js/examples/textures/';B=X_+'/Assets/meshes/Marble/marble/'
fx=np.fft.fftfreq(N)[:,None]*N;fy=np.fft.rfftfreq(N)[None]*N
def noise(b=1.8,lo=1,hi=400,ax=1.,ay=1.):
    f=np.hypot(fx*ay,fy*ax);a=np.where((f>=lo)&(f<=hi),1/np.maximum(f,1)**b,0);z=np.fft.irfft2(np.fft.rfft2(rg.standard_normal((N,N)))*a,s=(N,N));z=(z-z.mean())/z.std();return z
S=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def nrm(h,k):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;n=np.dstack([-dx,dy,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True);return n*.5+.5
def save(n,c,h,k,r,m=0.,ao=1.,png=0):
    c=np.clip(c,0,1);w=lambda s,x:cv2.imwrite(f'a/t/{n}_{s}.jpg',(np.clip(x,0,1)[...,::-1]*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
    o=np.ones((N,N));w('c',c);w('n',nrm(h,k));w('r',np.dstack([o*ao,o*r,o*m]))
rgb=lambda *a:np.array(a,float)[None,None]/255
mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]
big,mid,fine=noise(2.2,1,40),noise(1.6,6,200),noise(.8,60,500)
scr=np.zeros((N,N),np.float32)
for _ in range(420):
    x,y=rg.integers(0,N,2);a=rg.normal(0,.35)+(rg.random()<.3)*1.4;l=rg.integers(20,160);cv2.line(scr,(int(x),int(y)),(int(x+l*np.cos(a)),int(y+l*np.sin(a))),float(rg.uniform(.3,1)),1,cv2.LINE_AA)
# painted cast iron: old green-black paint, chips down to rust
def paint(n,base,chip=1.5,rough=.42):
    ch=S(chip,chip+.35,mid+.5*big);ed=S(chip-.3,chip,mid+.5*big)*(1-ch)
    c=rgb(*base)*(1+.10*big+.05*fine)[...,None];ru=mix(rgb(92,46,22),rgb(48,26,16),S(-1,1,fine+mid*.4))
    c=mix(c,ru,ch);c=mix(c,c*.6,S(.3,2,big)*.6);c=mix(c,rgb(150,140,120),scr*.25)
    save(n,c,-ch*1.2+ed*.25+fine*.05+mid*.10,2.2,rough+.4*ch+.06*mid+.1*S(0,2,big),.0+.15*ch)
paint('iron',(34,52,44));paint('ironred',(96,30,22),1.9);paint('jaw',(190,84,18),1.75,.38);paint('grey',(92,98,102),2.0,.45);paint('cream',(176,160,128),1.9,.5)
paint('clean',(98,106,112),3.4,.42);paint('cleanred',(128,30,20),2.7,.4)
# rust and oily dark steel
r=mix(rgb(104,54,26),rgb(52,30,20),S(-1,1.2,mid));r=mix(r,rgb(150,86,38),S(.8,2,fine+big*.4)*.6);save('rust',r*(1+.12*fine)[...,None],mid*.3+fine*.25,2.4,.82-.1*S(0,2,big),.25)
br=noise(1.0,4,500,ax=.06,ay=1.)
d=rgb(86,88,92)*(1+.10*br+.12*big)[...,None];oil=S(.4,1.6,big);d=mix(d,rgb(26,23,20),oil*.75);d=mix(d,rgb(190,190,188),scr*.5);save('steel',d,br*.10+scr*.25,1.6,.34+.10*np.abs(br)*.5-.12*oil+.12*S(0,2,mid),1.)
b=rgb(176,178,180)*(1+.07*br+.05*big)[...,None];save('bright',mix(b,rgb(70,60,48),S(1.1,2.3,big+mid*.3)*.6),br*.10+scr*.2,1.4,.24+.07*np.abs(br)+.15*S(.8,2,big),1.)
# concrete with form-board lines, stains, holes
y=np.arange(N)[:,None]*np.ones((1,N));ln=np.exp(-((y%256-128)/2.2)**2);pit=S(2.1,2.6,noise(1.1,30,220))
c=rgb(120,117,110)*(1+.13*big+.05*mid+.05*fine)[...,None];st=S(.2,2,noise(1.8,1,60,ax=1.,ay=.12));c=mix(c,rgb(58,52,44),st*.6);c=mix(c,c*.35,pit);c=mix(c,c*.6,ln);save('concrete',c,-pit*1.5-ln*.9+fine*.10+mid*.14,2.6,.86-.18*st)
# plaster
c=rgb(168,152,126)*(1+.07*big+.03*fine)[...,None];cr=S(.0,.05,np.abs(noise(1.7,2,60)))
c=mix(c*.55,c,cr);c=mix(c,rgb(92,74,52),S(.6,2.4,big)*.6);save('plaster',c,cr*.7+fine*.10+mid*.12,2.2,.8)
# polished stone floor: 4 x 4 slabs
X,Y=np.meshgrid(np.arange(N),np.arange(N));q=N//4;j=np.minimum(np.minimum(X%q,q-X%q),np.minimum(Y%q,q-Y%q));jt=1-S(1.2,3.2,j);tone=rg.uniform(-1,1,(4,4)).repeat(q,0).repeat(q,1)
v=S(.0,.10,np.abs(noise(1.9,2,120)));c=rgb(150,140,126)*(1+.05*big+.08*tone+.05*fine)[...,None];c=mix(c*.72,c,v);dk=((X//q+Y//q)%2);c=mix(c,rgb(70,62,56)*(1+.12*mid)[...,None],dk*.85);c=mix(c,rgb(40,36,32),jt);save('stone',c,-jt*1.0+fine*.015,2.4,.20+.10*S(-1,2,mid)+.5*jt)
# asphalt-like shaft pit / terrazzo
c=rgb(150,146,138)*(1+.05*big)[...,None];sp=noise(.4,120,400);c=mix(c,rgb(66,60,56),S(1.1,1.4,sp));c=mix(c,rgb(196,176,140),S(1.2,1.5,-sp));save('terrazzo',c,fine*.01,1.,.22+.12*S(-1,2,mid))
# ropes: u along, v around. strands twist at an angle
def rope(n,cols,ns,tw,rgh,m,k):
    u=X/N;w=Y/N;ph=(w*ns+u*tw)%1;st=np.sin(np.pi*ph);sub=np.sin(np.pi*((ph*5-u*tw*2.2)%1));h=st**.55*1.0+sub**.6*.28
    c=mix(rgb(*cols[1]),rgb(*cols[0]),np.clip(h/1.28,0,1)**1.2)*(1+.12*fine+.10*big)[...,None];save(n,c,h*3,k,rgh-.1*st,m,.35+.65*st)
rope('hemp',((186,146,92),(58,38,20)),3,6,.88,0,3.);rope('wire',((150,150,150),(24,22,20)),6,8,.36,1.,3.)
# burlap, dark wool, velvet
wv=np.sin(X*np.pi/4)*np.sin(Y*np.pi/4)
c=rgb(140,108,68)*(1+.22*wv+.1*fine+.12*big)[...,None];save('burlap',c,wv*.8+fine*.15,2.,.95)
for n,b_ in(('wool',(38,34,36)),('dress1',(66,28,38)),('dress2',(34,46,66)),('dress3',(84,70,44))):
    st=np.sin(X*2*np.pi/64)**8;c=rgb(*b_)*(1+.12*wv+.10*fine+.10*big+.35*st*(n!='wool'))[...,None];save(n,c,wv*.5+big*.1,1.4,.9)
# hand prints and dust for glass (alpha in colour)
g=S(-.5,2.5,big+.4*mid)*.5+scr*.3;save('smudge',np.dstack([g]*3),mid*.02,.5,.1+.5*g)
# carpet, leather leaf
c=rgb(98,24,28)*(1+.18*fine+.08*big)[...,None];dm=((np.abs((X%128)-64)+np.abs((Y%128)-64))<16);c=mix(c,rgb(168,128,58)*(1+.1*fine)[...,None],dm*.8);save('carpet',c,fine*.3,1.6,.95)
lv=np.exp(-((X-N/2)/9)**2)+.4*np.exp(-(((X+np.abs(Y%90-45)*2)%90-45)/7)**2);c=rgb(44,78,34)*(1+.15*big+.25*lv)[...,None];save('leaf',c,lv*.8,1.4,.5)
# photo scans
def scan(n,c,nn=None,r=None,m=None,sz=1024,mul=1.,bump=None,rc=None,mc=0.,g=0):
    I=lambda p:cv2.resize(cv2.imread(p),(sz,sz),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    a=np.clip(I(c)*mul,0,1);o=np.ones(a.shape[:2],np.float32);W=lambda s,x:cv2.imwrite(f'a/t/{n}_{s}.jpg',(np.clip(x,0,1)*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92]);W('c',a)
    if nn:W('n',I(nn)*1.)
    else:
        h=(I(bump) if bump else a).mean(2);W('n',nrm(h,3.)[...,::-1])
    R_=I(r)[...,1] if r else o*(rc or .7);M=I(m)[...,1] if m else o*mc;W('r',np.dstack([M,R_,o]))
p=E+'brown_planks_04_2k_jpg/brown_planks_04_';scan('planks',p+'diff_2k.jpg',p+'nor_2k.jpg',p+'rough_2k.jpg',mul=.72)
p=E+'WoodFloor041_2K-JPG/WoodFloor041_2K_';scan('floor',p+'Color.jpg',p+'Normal.jpg',p+'Roughness.jpg',sz=2048,mul=.95)
p=E+'Wood027_2K-JPG/Wood027_2K_';scan('mahog',p+'Color.jpg',p+'Normal.jpg',p+'Roughness.jpg',mul=1.15)
p=E+'Wood027_2K-JPG/Wood027_2K_'
I_=cv2.imread(p+'Color.jpg').astype(np.float32)/255;gg=cv2.GaussianBlur(I_,(0,0),1).mean(2,keepdims=True);gg=(gg-gg.mean())/gg.std();oak=np.clip(np.array([.17,.27,.38])*(1+.20*gg),0,1);oak=cv2.rotate(oak,cv2.ROTATE_90_CLOCKWISE);cv2.imwrite(X_+'/oak.png',(oak*255).astype(np.uint8));cv2.imwrite(X_+'/oakr.png',cv2.rotate(cv2.imread(p+'Roughness.jpg'),cv2.ROTATE_90_CLOCKWISE));scan('oak',X_+'/oak.png',r=X_+'/oakr.png')
p=E+'Metal009_2K-JPG/Metal009_2K_';scan('brushed',p+'Color.jpg',p+'Normal.jpg',p+'Roughness.jpg',p+'Metalness.jpg')
p=E+'Metal035_2K-JPG/Metal035_2K_';scan('brass',p+'Color.jpg',p+'Normal.jpg',p+'Roughness.jpg',p+'Metalness.jpg',mul=np.array([.75,.95,1.0]))
p=E+'Fabric026_2K-JPG/Fabric026_2K_';scan('velvet',p+'Color.jpg',p+'Normal.jpg',p+'Roughness.jpg',mul=.7)
p=E+'bark_brown_02_2k_jpg/bark_brown_02_';scan('bark',p+'diff_2k.jpg',p+'nor_2k.jpg',p+'rough_2k.jpg')
p=E+'forrest_ground_03_2k_jpg/forrest_ground_03_';scan('soil',p+'diff_2k.jpg',p+'nor_2k.jpg',p+'rough_2k.jpg',mul=.7)
scan('brick',T+'brick_diffuse.jpg',bump=T+'brick_bump.jpg',r=T+'brick_roughness.jpg',mul=.85)
scan('marble',B+'yellowMarbleTexture.jpg',rc=.25);scan('marbleg',B+'greenMarbleTexture.jpg',rc=.2)
import glob
F=sorted(glob.glob('a/t/*_c.jpg'));S_=np.zeros((-(-len(F)//7)*230,7*230,3),np.uint8)
for i,f in enumerate(F):
    im=cv2.resize(cv2.imread(f),(226,226),interpolation=cv2.INTER_AREA);cv2.putText(im,os.path.basename(f)[:-6],(6,218),0,.6,(0,255,255),2);y_,x_=i//7*230,i%7*230;S_[y_:y_+226,x_:x_+226]=im
cv2.imwrite('mats.jpg',S_)
