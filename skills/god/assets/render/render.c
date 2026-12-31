/* God skill image maker: a small path tracer for shapes written as distance functions.
   Build: scripts/render.py does it. Units are metres. y is up. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include <stdatomic.h>
#define PI 3.14159265f
typedef struct{float x,y,z;}V;
static inline V v3(float x,float y,float z){return(V){x,y,z};}
static inline V vf(float a){return(V){a,a,a};}
static inline V add(V a,V b){return v3(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V sub(V a,V b){return v3(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,V b){return v3(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline V sc(V a,float s){return v3(a.x*s,a.y*s,a.z*s);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V cross(V a,V b){return v3(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float len(V a){return sqrtf(dot(a,a));}
static inline V norm(V a){return sc(a,1.f/len(a));}
static inline float mn(float a,float b){return a<b?a:b;}
static inline float mx(float a,float b){return a>b?a:b;}
static inline float cl(float a,float lo,float hi){return a<lo?lo:a>hi?hi:a;}
static inline float mix(float a,float b,float t){return a+(b-a)*t;}
static inline V mixv(V a,V b,float t){return add(sc(a,1-t),sc(b,t));}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline float h2(float x,float y){return sqrtf(x*x+y*y);}
/* ---- noise ---- */
static inline float hash3(int x,int y,int z){unsigned n=(unsigned)x*374761393u+(unsigned)y*668265263u+(unsigned)z*1274126177u;n=(n^(n>>13))*1274126177u;return((n^(n>>16))&0xffffff)/16777215.f;}
static float noise(V p){int x=(int)floorf(p.x),y=(int)floorf(p.y),z=(int)floorf(p.z);float u=p.x-x,v=p.y-y,w=p.z-z;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);
 float a=mix(mix(hash3(x,y,z),hash3(x+1,y,z),u),mix(hash3(x,y+1,z),hash3(x+1,y+1,z),u),v),b=mix(mix(hash3(x,y,z+1),hash3(x+1,y,z+1),u),mix(hash3(x,y+1,z+1),hash3(x+1,y+1,z+1),u),v);return mix(a,b,w);}
static float fbm(V p,int o){float s=0,a=.5f,t=0;for(int i=0;i<o;i++){s+=a*noise(p);t+=a;a*=.5f;p=add(sc(p,2.03f),v3(17.1f,9.2f,5.3f));}return s/t;}   /* 0..1, middle .5 */
/* ---- shapes: all return distance in metres ---- */
static inline float sdSphere(V p,float r){return len(p)-r;}
static inline float sdBox(V p,V b,float r){V q=v3(fabsf(p.x)-b.x+r,fabsf(p.y)-b.y+r,fabsf(p.z)-b.z+r);V o=v3(mx(q.x,0),mx(q.y,0),mx(q.z,0));return len(o)+mn(mx(q.x,mx(q.y,q.z)),0)-r;}
static inline float sdCylR(float rad,float ax,float r,float h,float e){float a=rad-r+e,b=fabsf(ax)-h+e;return mn(mx(a,b),0)+h2(mx(a,0),mx(b,0))-e;} /* rad: distance from axis, ax: along axis, h: half length, e: edge radius */
static inline float sdTorusR(float rad,float ax,float R,float r){return h2(rad-R,ax)-r;}
static inline float sdHex(float u,float v,float ax,float apo,float h,float e){u=fabsf(u);v=fabsf(v);float d=mx(u*.8660254f+v*.5f,v)-apo+e,b=fabsf(ax)-h+e;return mn(mx(d,b),0)+h2(mx(d,0),mx(b,0))-e;}
static inline float sdCapsule(V p,V a,V b,float r){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,sc(ba,h)))-r;}
static inline float smin(float a,float b,float k){float h=mx(k-fabsf(a-b),0)/k;return mn(a,b)-h*h*k*.25f;}
/* turn (u,v) into one of n equal slices round the axis; result u points outward */
static inline int slice(float*u,float*v,int n){float a=atan2f(*v,*u),s=2*PI/n,i=floorf(a/s+.5f);float r=h2(*u,*v);a-=i*s;*u=r*cosf(a);*v=r*sinf(a);return((int)i+n)%n;}
/* ---- material ---- */
typedef struct{V col;float rough,metal,coat,coatRough,glass,ior;V emit;}Mat;
static inline Mat mat(V c,float r,float m){Mat a={c,r,m,0,.05f,0,1.5f,{0,0,0}};return a;}
static inline Mat mixm(Mat a,Mat b,float t){Mat r;r.col=mixv(a.col,b.col,t);r.rough=mix(a.rough,b.rough,t);r.metal=mix(a.metal,b.metal,t);r.coat=mix(a.coat,b.coat,t);r.coatRough=mix(a.coatRough,b.coatRough,t);r.glass=t<.5f?a.glass:b.glass;r.ior=t<.5f?a.ior:b.ior;r.emit=mixv(a.emit,b.emit,t);return r;}
typedef struct{V pos,target;float lens,focus,fstop;}Cam;      /* lens in mm on a 36 mm long side */
typedef struct{V dir,col;float size;}Sun;                       /* size: half angle in radians, real sun .0047 */
typedef struct{V c,u,v,e;}Rect;                                 /* lamp: centre, half edges, brightness; shines to the side of the camera target */
static float map(V p,int*id);                                   /* the scene file gives these */
static void surface(V p,V*n,int id,V view,Mat*m);
static V sky(V d);
/* ---- wear helpers, usable inside surface() ---- */
static float edgeAt(V p,V n,float r){return cl(1.f+map(sub(p,sc(n,r)),0)/r,0,1);}   /* 1 on outside edges */
static float gapAt(V p,V n,float r){return cl(1.f-map(add(p,sc(n,r)),0)/r,0,1);}    /* 1 in corners and joints */
static V bump(V n,V p,float s,float amp,int o){float e=.35f/s;float c=fbm(sc(p,s),o);V g=v3(fbm(sc(add(p,v3(e,0,0)),s),o)-c,fbm(sc(add(p,v3(0,e,0)),s),o)-c,fbm(sc(add(p,v3(0,0,e)),s),o)-c);g=sub(g,sc(n,dot(g,n)));return norm(sub(n,sc(g,amp/.35f)));}
/* rust: young orange to old brown */
static Mat rust(V p){float a=fbm(sc(p,55),4),b=fbm(sc(p,240),3);V c=mixv(v3(.045f,.018f,.010f),v3(.30f,.095f,.024f),ss(.35f,.68f,a));c=sc(c,.65f+.7f*b);return mat(c,.86f,0);}
/* bare steel with grinding and thin oxide */
static Mat steel(V p){float a=fbm(sc(p,30),4);return mat(sc(v3(.46f,.45f,.43f),.7f+.5f*a),.26f+.28f*a,1);}
/* layered paint. wear 0..1. Order: paint, primer, steel or rust, dirt in gaps, dust on top */
static Mat paint(V p,V*n,V col,float wear,float r){float ed=edgeAt(p,*n,r),gp=gapAt(p,*n,r*2.2f);
 float a=fbm(sc(p,14),5),b=fbm(add(sc(p,70),v3(3,1,7)),4),k=a*.62f+b*.38f+ed*.24f;float th=mix(.83f,.56f,wear);
 float big=fbm(sc(p,4),3),fine=fbm(sc(p,320),2);
 Mat m=mat(mul(col,vf(.78f+.44f*big)),mix(.34f,.6f,big),0);m.coat=.55f*(1-ss(.45f,.7f,big));m.coatRough=.16f+.2f*fine;
 V orig=*n;*n=bump(*n,p,90,.07f,2);
 float pr=ss(th-.02f,th-.008f,k),co=ss(th+.008f,th+.02f,k);
 if(pr>0){Mat q=mat(v3(.23f,.052f,.030f),.72f,0);m=mixm(m,q,pr);if(co>0){Mat s=steel(p),u=rust(p);float ru=ss(.40f,.56f,fbm(add(sc(p,26),v3(9,2,4)),4)+.10f*(1-ed));m=mixm(m,mixm(s,u,ru),co);}
  float lip=pr*(1-co);if(lip>.02f||co>0)*n=bump(orig,p,co>.5f?210:70,.55f,3);}
 float dirt=gp*ss(.3f,.6f,fbm(sc(p,22),3)+.12f);m=mixm(m,mat(v3(.032f,.026f,.020f),.82f,0),dirt*.85f);
 float dust=ss(.45f,.98f,orig.y)*ss(.36f,.66f,fbm(sc(p,17),4));m=mixm(m,mat(v3(.30f,.255f,.20f),.95f,0),dust*.55f);return m;}
/* concrete with patches, pits and optional wet amount 0..1 */
static Mat concrete(V p,V*n,float wet){float a=fbm(sc(p,2.3f),5),b=fbm(sc(p,34),4),c=fbm(sc(p,190),3);float pit=ss(.79f,.84f,noise(add(sc(p,62),v3(5,5,1))))*ss(.45f,.6f,fbm(sc(p,5),2));
 V k=sc(v3(.30f,.285f,.26f),(.42f+.78f*a)*(.80f+.26f*b)*(.82f+.36f*c)*(1-.6f*pit));Mat m=mat(k,.9f,0);*n=bump(*n,p,60,.35f*(1-wet),4);
 if(wet>0){m.col=mul(m.col,mixv(vf(1),v3(.36f,.35f,.34f),wet));m.rough=mix(.9f,.42f,wet);m.coat=wet;m.coatRough=mix(.3f,.03f,wet);}return m;}
#include SCENE
/* ---- renderer ---- */
typedef struct{unsigned long long s;}Rng;
static inline float rf(Rng*r){r->s=r->s*6364136223846793005ULL+1442695040888963407ULL;unsigned x=(unsigned)(((r->s>>18)^r->s)>>27),o=(unsigned)(r->s>>59);x=(x>>o)|(x<<((-o)&31));return(x>>8)*(1.f/16777216.f);}
static int march(V o,V d,float tmax,float sgn,float*T,int*id){float t=0;for(int i=0;i<300;i++){V p=add(o,sc(d,t));float h=sgn*map(p,0);if(h<mx(.00008f,.00022f*t)){map(p,id);*T=t;return 1;}t+=h*STEP;if(t>tmax)return 0;}if(t<tmax*.98f){V p=add(o,sc(d,t));float h=map(p,id);if(fabsf(h)<.004f*(1+t)){*T=t;return 1;}}return 0;}
static V normal(V p,float t){float e=mx(.00012f,.0003f*t);V a=v3(1,-1,-1),b=v3(-1,-1,1),c=v3(-1,1,-1),d=v3(1,1,1);return norm(add(add(sc(a,map(add(p,sc(a,e)),0)),sc(b,map(add(p,sc(b,e)),0))),add(sc(c,map(add(p,sc(c,e)),0)),sc(d,map(add(p,sc(d,e)),0)))));}
static inline void basis(V n,V*t,V*b){*t=fabsf(n.y)<.9f?norm(cross(v3(0,1,0),n)):norm(cross(v3(1,0,0),n));*b=cross(n,*t);}
static inline V toW(V a,V n){V t,b;basis(n,&t,&b);return add(add(sc(t,a.x),sc(b,a.y)),sc(n,a.z));}
static inline float Dg(float nh,float a){float a2=a*a,k=nh*nh*(a2-1)+1;return a2/(PI*k*k+1e-12f);}
static inline float G1(float c,float a){return 2*c/(c+sqrtf(a*a+(1-a*a)*c*c));}
static inline float sch(float f,float c){float m=cl(1-c,0,1);return f+(1-f)*m*m*m*m*m;}
static inline float al(float r){return mx(r*r,.0015f);}
typedef struct{float pc,ps,pd;}Pr;
static Pr probs(const Mat*m,float nv){Pr p;float fc=m->coat*sch(.04f,nv);p.pc=fc;float f0=mix(.04f,mx(m->col.x,mx(m->col.y,m->col.z)),m->metal),sp=sch(f0,nv),df=(1-m->metal)*mx(m->col.x,mx(m->col.y,m->col.z));float s=mx(sp,.08f),k=(1-fc)/(s+df+1e-6f);p.ps=s*k;p.pd=df*k;return p;}
static V evalB(const Mat*m,V n,V v,V l,float*pdf){float nl=dot(n,l),nv=dot(n,v);*pdf=0;if(nl<=0||nv<=0)return vf(0);V h=norm(add(v,l));float nh=mx(dot(n,h),0),vh=mx(dot(v,h),1e-4f);Pr p=probs(m,nv);
 float a=al(m->rough),D=Dg(nh,a),G=G1(nl,a)*G1(nv,a);V F0=mixv(vf(.04f),m->col,m->metal);V F=v3(sch(F0.x,vh),sch(F0.y,vh),sch(F0.z,vh));
 V r=sc(F,D*G/(4*nv));float kd=(1-m->metal)*nl/PI;r=add(r,mul(sc(m->col,kd),sub(vf(1),F)));*pdf=p.ps*D*nh/(4*vh)+p.pd*nl/PI;
 if(m->coat>0){float ac=al(m->coatRough),Dc=Dg(nh,ac),Fc=m->coat*sch(.04f,vh);r=add(sc(r,1-Fc),vf(Fc*Dc*G1(nl,ac)*G1(nv,ac)/(4*nv)));*pdf+=p.pc*Dc*nh/(4*vh);}return r;}
static V sampleB(const Mat*m,V n,V v,Rng*r){Pr p=probs(m,mx(dot(n,v),0));float x=rf(r),u=rf(r),w=rf(r)*2*PI;if(x<p.pc+p.ps){float a=al(x<p.pc?m->coatRough:m->rough);float c=sqrtf((1-u)/(1+(a*a-1)*u)),s=sqrtf(mx(0,1-c*c));V h=toW(v3(s*cosf(w),s*sinf(w),c),n);return norm(sub(sc(h,2*dot(v,h)),v));}float s=sqrtf(u);return norm(toW(v3(s*cosf(w),s*sinf(w),sqrtf(1-u)),n));}
static float shadow(V p,V l,float tmax){float t,k=1;int id;V o=p;for(int i=0;i<4;i++){if(!march(o,l,tmax,1,&t,&id))return k;V q=add(o,sc(l,t)),n=normal(q,t);Mat m=mat(vf(.5f),1,0);surface(q,&n,id,sc(l,-1),&m);if(!m.glass)return 0;k*=.9f;float te;int i2;V in=add(q,sc(l,.002f));if(!march(in,l,tmax,-1,&te,&i2))return k;o=add(in,sc(l,te+.003f));tmax-=t+te;}return k;}
static inline V lampN(int i){V n=norm(cross(LAMP[i].u,LAMP[i].v));return dot(n,sub(CAM.target,LAMP[i].c))<0?sc(n,-1):n;}   /* a lamp always shines to the side where the camera looks */
static int hitRect(V o,V d,float*T,int*k){int h=0;for(int i=0;i<NLAMP;i++){V n=lampN(i);float c=dot(d,n);if(c>-1e-4f)continue;float t=dot(sub(LAMP[i].c,o),n)/c;if(t<=.001f||t>=*T)continue;V q=sub(add(o,sc(d,t)),LAMP[i].c);float a=dot(q,LAMP[i].u)/dot(LAMP[i].u,LAMP[i].u),b=dot(q,LAMP[i].v)/dot(LAMP[i].v,LAMP[i].v);if(fabsf(a)<1&&fabsf(b)<1){*T=t;*k=i;h=1;}}return h;}
static V hazeCol(V d){V c=sky(norm(v3(d.x,.04f,d.z)));float f=mx(dot(d,SUN.dir),0);return add(sc(c,.9f),sc(SUN.col,.035f*powf(f,6)));}
static V trace(V o,V d,Rng*r,V*alb,V*nrm){V L=vf(0),T=vf(1);float pd=-1,sgn=1;int first=1;for(int b=0;b<BOUNCE;b++){float t=TMAX;int id=0;int h=march(o,d,TMAX,sgn,&t,&id);if(!h)t=TMAX;int k=0;float tr=t;int lamp=hitRect(o,d,&tr,&k);
  float tt=lamp?tr:t;if(sgn>0&&HAZE>0){float a=expf(-HAZE*(h||lamp?tt:TMAX));V c=mul(T,sc(hazeCol(d),(1-a)));L=add(L,(h||lamp)?c:vf(0));if(h||lamp)T=sc(T,a);}
  if(lamp){V n=lampN(k);float w=1;if(pd>0){float A=4*len(cross(LAMP[k].u,LAMP[k].v)),pl=tr*tr/(mx(-dot(d,n),1e-4f)*A*NLAMP);w=pd*pd/(pd*pd+pl*pl);}V c=mul(T,sc(LAMP[k].e,w));if(b){float q=mx(c.x,mx(c.y,c.z));if(q>14)c=sc(c,14/q);}L=add(L,c);break;}
  if(!h){V c=mul(T,sky(d));if(b){float q=mx(c.x,mx(c.y,c.z));if(q>4)c=sc(c,4/q);}L=add(L,c);if(first){*alb=vf(1);*nrm=vf(0);}break;}
  V p=add(o,sc(d,t)),ng=normal(p,t);if(sgn<0)ng=sc(ng,1);V n=ng,v=sc(d,-1);Mat m=mat(vf(.5f),.8f,0);surface(p,&n,id,v,&m);
  if(m.glass>.5f){V N=sgn>0?ng:sc(ng,-1);float eta=sgn>0?1/m.ior:m.ior,c=mx(dot(v,N),0),k2=1-eta*eta*(1-c*c),F=1;if(k2>0){float ct=sqrtf(k2),a=(eta*c-ct)/(eta*c+ct),q=(c-eta*ct)/(c+eta*ct);F=.5f*(a*a+q*q);}
   if(sgn<0){T=mul(T,v3(powf(m.col.x,t*40),powf(m.col.y,t*40),powf(m.col.z,t*40)));}
   if(rf(r)<F){d=norm(sub(sc(N,2*c),v));o=add(p,sc(N,.0012f));}else{d=norm(add(sc(d,eta),sc(N,eta*c-sqrtf(k2))));o=sub(p,sc(N,.0012f));sgn=-sgn;}pd=-1;if(first){*alb=vf(1);*nrm=n;first=0;}continue;}
  if(dot(n,v)<.02f)n=norm(add(n,sc(v,.04f-dot(n,v))));if(dot(ng,v)<0)break;
  if(first){*alb=add(m.col,vf(.02f));*nrm=n;first=0;}
  L=add(L,mul(T,m.emit));V q=add(p,sc(ng,mx(.0006f,.0006f*t)));
  {float u=rf(r),w=rf(r)*2*PI,s=SUN.size*sqrtf(u);V l=norm(add(SUN.dir,toW(v3(s*cosf(w),s*sinf(w),0),SUN.dir)));float pp;V f=evalB(&m,n,v,l,&pp);if(f.x+f.y+f.z>1e-5f&&dot(ng,l)>0&&SUN.col.x+SUN.col.y+SUN.col.z>0){float sh=shadow(q,l,TMAX);V c=sc(mul(mul(T,f),SUN.col),sh);float z=mx(c.x,mx(c.y,c.z)),lim=b?2.5f:12;if(z>lim)c=sc(c,lim/z);L=add(L,c);}}
  if(NLAMP>0){int i=(int)(rf(r)*NLAMP);if(i>=NLAMP)i=NLAMP-1;Rect R=LAMP[i];V lp=add(R.c,add(sc(R.u,rf(r)*2-1),sc(R.v,rf(r)*2-1))),l=sub(lp,q);float D=len(l);l=sc(l,1/D);V ln=lampN(i);float cs=-dot(l,ln);if(cs>1e-3f&&dot(ng,l)>0){float pp;V f=evalB(&m,n,v,l,&pp);float A=4*len(cross(R.u,R.v)),pl=D*D/(cs*A*NLAMP);if(f.x+f.y+f.z>1e-6f){float sh=shadow(q,l,D-.002f);float w=pl*pl/(pl*pl+pp*pp);V c=sc(mul(mul(T,f),R.e),sh*w/pl);float z=mx(c.x,mx(c.y,c.z)),lim=b?6:30;if(z>lim)c=sc(c,lim/z);L=add(L,c);}}}
  V l=sampleB(&m,n,v,r);if(dot(l,ng)<=0)break;float pp;V f=evalB(&m,n,v,l,&pp);if(pp<1e-6f)break;T=mul(T,sc(f,1/pp));float z=mx(T.x,mx(T.y,T.z));if(!(z>1e-4f))break;if(b>1){float k3=mn(z,.95f);if(rf(r)>k3)break;T=sc(T,1/k3);}pd=pp;o=q;d=l;}
 if(!(L.x+L.y+L.z<1e6f))return vf(0);return L;}
static int W,H,SPP;static float*buf;static atomic_int row;
static void*work(void*_){(void)_;Cam c=CAM;V f=norm(sub(c.target,c.pos)),rt=norm(cross(f,v3(0,1,0))),up=cross(rt,f);float k=36.f/c.lens/(W>H?W:H),ap=c.fstop>0?c.lens*.0005f/c.fstop:0;int y;
 while((y=atomic_fetch_add(&row,1))<H){for(int x=0;x<W;x++){Rng r={((unsigned long long)(y*W+x)+1)*0x9E3779B97F4A7C15ULL};for(int i=0;i<4;i++)rf(&r);V s=vf(0),A=vf(0),N=vf(0);
  for(int i=0;i<SPP;i++){float jx=x+rf(&r)-.5f+rf(&r)-.5f+.5f,jy=y+rf(&r)-.5f+rf(&r)-.5f+.5f;V d=norm(add(f,add(sc(rt,(jx-W*.5f)*k),sc(up,(H*.5f-jy)*k))));V fp=add(c.pos,sc(d,c.focus/dot(d,f)));float a=rf(&r)*2*PI,q=sqrtf(rf(&r))*ap;V o=add(c.pos,add(sc(rt,cosf(a)*q),sc(up,sinf(a)*q)));V al2=vf(0),nn=vf(0);s=add(s,trace(o,norm(sub(fp,o)),&r,&al2,&nn));A=add(A,al2);N=add(N,nn);}
  float*b=buf+(y*W+x)*9;s=sc(s,1.f/SPP);A=sc(A,1.f/SPP);N=sc(N,1.f/SPP);b[0]=s.x;b[1]=s.y;b[2]=s.z;b[3]=A.x;b[4]=A.y;b[5]=A.z;b[6]=N.x;b[7]=N.y;b[8]=N.z;}
  if(y%(H/20+1)==0){fprintf(stderr,"%d%% ",y*100/H);fflush(stderr);}}return 0;}
int main(int n,char**a){W=atoi(a[1]);H=atoi(a[2]);SPP=atoi(a[3]);int th=atoi(a[4]);buf=malloc(sizeof(float)*9*W*H);pthread_t t[64];if(th>64)th=64;for(int i=0;i<th;i++)pthread_create(t+i,0,work,0);for(int i=0;i<th;i++)pthread_join(t[i],0);fprintf(stderr,"done\n");FILE*f=fopen(a[5],"wb");if(!f)return 1;fwrite(buf,36,(size_t)W*H,f);fclose(f);(void)n;return 0;}
