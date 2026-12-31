/* Second example: studio light with two lamps, clear glass, copper, steel nut, varnished wood. */
#define STEP .9f
#define TMAX 12.f
#define BOUNCE 8
#define HAZE 0.f
static const Cam CAM={{0,.34f,.95f},{0,.10f,0},70,.93f,5.6f};
static const Sun SUN={{0,1,0},{0,0,0},.01f};
#define NLAMP 2
static const Rect LAMP[2]={{{-.75f,.75f,-.15f},{0,.0f,.35f},{.25f,.35f,0},{9,7.6f,6}},{{.9f,.5f,-.5f},{0,.35f,0},{.12f,0,.16f},{2.2f,3.2f,5}}};
static V sky(V d){return sc(v3(.05f,.06f,.08f),.4f+.6f*mx(d.y,0));}
static float map(V p,int*id){float d=p.y;int k=0;float r=h2(p.x,p.z);
 float o=sdCylR(r,p.y-.075f,.036f,.075f,.004f),in=sdCylR(r,p.y-.085f,.0325f,.075f,.004f),g=mx(o,-in);if(g<d){d=g;k=1;}
 V q=v3(p.x-.13f,p.y-.035f,p.z+.02f);float u=q.x,v=q.z;float n=sdHex(u,v,q.y,.040f,.035f,.004f);n=mx(n,-(h2(u,v)-.024f));if(n<d){d=n;k=2;}
 float s=sdSphere(v3(p.x+.12f,p.y-.04f,p.z-.03f),.04f);if(s<d){d=s;k=3;}
 if(id)*id=k;return d;}
static void surface(V p,V*n,int id,V view,Mat*m){(void)view;if(id==0){float g=fbm(v3(p.x*4,2,p.z*70),4);*m=mat(mixv(v3(.09f,.040f,.018f),v3(.27f,.135f,.060f),g),.45f+.2f*g,0);m->coat=.6f;m->coatRough=.18f;*n=bump(*n,v3(p.x*.1f,0,p.z),160,.08f,2);}
 else if(id==1){*m=mat(v3(.97f,.99f,.98f),0,0);m->glass=1;m->ior=1.52f;}else if(id==2){Mat s=steel(p);*m=mixm(s,rust(p),ss(.55f,.7f,fbm(sc(p,40),4)));*n=bump(*n,p,200,.1f,2);}else *m=mat(v3(.93f,.62f,.52f),.12f+.15f*fbm(sc(p,50),3),1);}
