/* Demo: a flanged pipe joint in a refinery after rain, low evening sun.
   Real sizes, 12-inch class 150 flange (ASME B16.5): pipe 324 mm, flange 483 mm, 12 studs of 7/8 inch
   on a 432 mm circle, nuts 36.5 mm across flats. Class 300 would be 521 mm with 16 studs: counts matter.
   Library used: painted metal, rusted metal, wet concrete, bolted joint, puddle, haze. */
#define STEP .92f      /* lower to .7 if thin parts show holes */
#define TMAX 60.f
#define BOUNCE 5
#define HAZE .020f     /* per metre */
static const Cam CAM={{.60f,.95f,1.42f},{.03f,.560f,0},46,1.42f,3.2f};
#define SUNV {.790f,.440f,.427f}
static const Sun SUN={SUNV,{12.5f,7.9f,4.3f},.012f};
#define NLAMP 0
static const Rect LAMP[1]={{{0,0,0},{1,0,0},{0,1,0},{0,0,0}}};
static V sky(V d){float y=mx(d.y,0);V z=v3(.13f,.24f,.46f),h=v3(.80f,.62f,.47f);V c=mixv(h,z,powf(y,.42f));float s=mx(dot(d,norm((V)SUNV)),0);c=add(c,sc(v3(1.2f,.72f,.35f),.55f*powf(s,7)));
 float cloud=fbm(v3(d.x/(y+.22f)*1.7f,1.3f,d.z/(y+.22f)*1.7f),5);c=mixv(c,sc(v3(1.05f,.86f,.74f),.55f+.75f*cloud),ss(.47f,.68f,cloud)*ss(.02f,.2f,y)*.8f);if(d.y<0)c=mixv(c,v3(.10f,.085f,.07f),ss(0,-.15f,d.y));return c;}
enum{GROUND,PIPE,NUT,GASKET,PLINTH,SADDLE,BACK,TANK,GAUGE,DIAL,STUD};
#define PY .62f
static float groundH(float x,float z){return .010f*(fbm(v3(x*1.35f+2.2f,0,z*1.35f+.7f),3)-.5f)*2;}
#define WATER -.0012f
static float map(V p,int*id){float d=1e9f;int k=0;
#define U(e,i) {float _e=(e);if(_e<d){d=_e;k=i;}}
 if(p.y>.04f)U(p.y-.012f,GROUND)else{U((p.y-mx(groundH(p.x,p.z),WATER))*.96f,GROUND)}   /* cheap far away, exact near */
 float y=p.y-PY,z=p.z,r=h2(y,z);
 {float body=r-.162f;float ax=fabsf(p.x);
  body=smin(body,sdCylR(r,ax-.070f,.183f,.035f,.010f),.045f);           /* hub */
  if(body<.05f)body=smin(body,sdTorusR(r,ax-.128f,.162f,.0055f)+.0007f*sinf(atan2f(y,z)*95+3*sinf(atan2f(y,z)*7)),.006f);  /* weld */
  U(body,PIPE)
  U(sdCylR(r,ax-.0185f,.2415f,.0160f,.0030f),PIPE)
  U(sdCylR(r,p.x,.190f,.0030f,.0008f),GASKET)
  float ring=mx(fabsf(r-.216f)-.036f,ax-.095f);
  if(ring<.03f){float u=y,v=z;int i=slice(&u,&v,12);u-=.216f;float q=h2(u,v),tw=hash3(i,3,1)*1.05f,c=cosf(tw),s=sinf(tw),sd=p.x>0?1:-1,ll=.072f+.007f*(hash3(i,5,sd>0)-.5f);
   float th=.0009f*sinf((p.x*2*PI/.0028f)+atan2f(v,u));U(sdCylR(q,p.x,.0111f,ll,.0016f)+(q<.03f?th*.5f:0),STUD)
   U(sdHex(u*c-v*s,u*s+v*c,ax-.0497f,.01825f,.0110f,.0018f),NUT)
   U(sdCylR(q,ax-.0363f,.0220f,.0016f,.0005f),NUT)}
  else U(ring,NUT)}
 {V q=v3(p.x-.74f,p.y-.19f,p.z);U(sdBox(q,v3(.16f,.21f,.27f),.012f),PLINTH)   /* support */
  V s=v3(p.x-.74f,p.y-.43f,p.z);float sad=mx(sdBox(s,v3(.10f,.075f,.155f),.004f),.166f-r);U(sad,SADDLE)U(sdBox(v3(p.x-.74f,p.y-.4055f,p.z),v3(.13f,.0065f,.21f),.002f),SADDLE)
  float bx=fabsf(p.x-.74f)-.105f,bz=fabsf(p.z)-.185f;U(sdHex(bx,bz,p.y-.423f,.017f,.011f,.002f),NUT)}
 {V g=v3(p.x+.33f,p.y-PY-.162f,p.z);if(len(sub(g,v3(0,.12f,0)))<.35f){float rg=h2(g.x,g.z);U(smin(sdCylR(rg,g.y,.021f,.030f,.003f),r-.162f,.012f),PIPE)U(sdHex(g.x,g.z,g.y-.045f,.015f,.014f,.002f),GAUGE)U(rg-.007f>g.y-.12f?rg-.007f+mx(g.y-.12f,0):g.y-.12f,GAUGE)
   V o=sub(g,v3(0,.155f,0));float tc=.5f,cx=o.x*cosf(tc)-o.z*sinf(tc),cz=o.x*sinf(tc)+o.z*cosf(tc);float rr=h2(cx,o.y);U(mx(sdCylR(rr,cz,.058f,.021f,.004f),-sdCylR(rr,cz-.021f,.050f,.0145f,.001f)),GAUGE)U(sdCylR(rr,cz-.004f,.051f,.006f,.0005f),DIAL)}else U(len(sub(g,v3(0,.12f,0)))-.2f,GAUGE)}
 if(p.z>-2.6f&&d>p.z+3.f){U(p.z+3.f,BACK)}else if(p.z<=-2.6f){float b=1e9f;for(int i=0;i<4;i++){float x=-3.1f+i*2.05f;b=mn(b,h2(p.x-x,p.z+4.4f)-.11f);b=mn(b,mx(sdBox(v3(p.x-x,p.y-.12f,p.z+4.4f),v3(.24f,.12f,.24f),.01f),-1));}
  b=mn(b,h2(p.y-1.62f,p.z+4.2f)-.17f);b=mn(b,h2(p.y-2.12f,p.z+4.5f)-.10f);b=mn(b,h2(p.y-.55f,p.z+3.4f)-.13f);b=mn(b,h2(p.y-.95f,p.z+3.7f)-.07f);b=mn(b,h2(p.x+.62f,p.z+3.4f)-.09f);U(b,BACK)
  U(mx(h2(p.x+4.4f,p.z+17)-5.f,p.y-6.5f),TANK)U(mx(h2(p.x-5.2f,p.z+21)-1.1f,p.y-15),TANK)}
 if(id)*id=k;return d;}
static void surface(V p,V*n,int id,V view,Mat*m){V g=*n;(void)view;switch(id){
 case GROUND:{float h=groundH(p.x,p.z),w=1-ss(WATER-.0002f,WATER+.0055f,h);if(h<WATER){*n=v3(0,1,0);*n=bump(*n,p,9,.010f,2);*m=mat(v3(.020f,.017f,.013f),.6f,0);m->coat=1;m->coatRough=.022f;
   float leaf=ss(.77f,.79f,fbm(v3(p.x*24,3,p.z*24),2));m->col=mixv(m->col,v3(.10f,.055f,.02f),leaf);}else{*m=concrete(p,n,w*.92f);
   float jx=fabsf(p.x+.98f),jz=fabsf(p.z+1.05f);float j=1-ss(.004f,.008f,mn(jx,jz));m->col=sc(m->col,1-.8f*j);
   float drip=ss(.62f,.2f,h2(p.x*1.5f,p.z*1.6f))*ss(.45f,.62f,fbm(v3(p.x*13,8,p.z*13),4));*m=mixm(*m,mat(v3(.018f,.013f,.010f),.32f,0),drip*.75f);   /* oil under the joint */
   float gr=ss(.80f,.86f,noise(v3(p.x*95,2,p.z*95)))*ss(.48f,.62f,fbm(v3(p.x*3,7,p.z*3),3));m->col=mixv(m->col,v3(.30f,.25f,.19f),gr*.6f);}break;}
 case PIPE:{float ax=fabsf(p.x);float w=.42f+.34f*ss(.10f,.0f,ax);*m=paint(p,n,v3(.022f,.105f,.200f),w,.006f);
   float r=h2(p.y-PY,p.z);if(ax<.040f&&ax>.030f&&r>.185f){float u=p.y-PY,v=p.z;slice(&u,&v,12);float dd=h2(u-.216f,v);float run=ss(.030f,.012f,fabsf(p.z-roundf(p.z/.058f)*.058f))*ss(.42f,.6f,fbm(v3(p.x*4,p.y*7,p.z*60),3));float rr=mx(ss(.033f,.023f,dd),run*.8f*ss(.02f,-.1f,p.y-PY));*m=mixm(*m,rust(p),rr*.85f);}
   if(ax<.012f&&r>.2f)*m=mixm(*m,mat(v3(.03f,.02f,.014f),.5f,0),.7f);
   if(fabsf(p.x+.72f)<.035f||fabsf(p.x-.40f)<.026f){float e=fbm(sc(p,30),3);if(m->metal<.2f&&e<.62f){m->col=mixv(m->col,v3(.62f,.45f,.05f),.85f);}}   /* line colour band */
   break;}
 case NUT:{float e=edgeAt(p,g,.004f);Mat s=steel(p),r=rust(p);float k=ss(.40f,.60f,fbm(sc(p,44),4)+.05f-.20f*e);*m=mixm(s,r,k);m->col=mixv(m->col,sc(m->col,.45f),gapAt(p,g,.012f));*n=bump(*n,p,260,.35f*(.3f+k),3);break;}
 case STUD:{*m=mixm(steel(p),rust(p),ss(.36f,.56f,fbm(sc(p,60),4)));m->rough=mx(m->rough,.42f);*m=mixm(*m,mat(v3(.05f,.035f,.02f),.35f,0),.35f*gapAt(p,g,.008f));break;}
 case GASKET:*m=mat(v3(.035f,.033f,.030f),.8f,0);break;
 case PLINTH:{float up=ss(.16f,.02f,p.y);*m=concrete(add(p,v3(4,1,2)),n,up*.8f);float st=ss(.42f,.62f,fbm(v3(p.x*16,p.y*1.6f,p.z*16),3));m->col=mul(m->col,mixv(vf(1),v3(.62f,.44f,.32f),st*ss(.12f,.4f,p.y)*.7f));float moss=ss(.09f,.0f,p.y)*ss(.5f,.62f,fbm(sc(p,28),3));*m=mixm(*m,mat(v3(.035f,.055f,.015f),.95f,0),moss*.7f);break;}
 case SADDLE:*m=paint(p,n,v3(.13f,.135f,.13f),.62f,.005f);break;
 case BACK:{float s=noise(v3(p.x*.7f,p.y*.9f,3));V c=p.y>1.9f?v3(.34f,.33f,.31f):p.y>1.35f?v3(.30f,.29f,.27f):p.z>-3.55f?v3(.20f,.045f,.03f):v3(.17f,.18f,.18f);*m=mat(mul(c,vf(.6f+.6f*s)),.5f,0);*m=mixm(*m,rust(sc(p,.5f)),ss(.62f,.74f,fbm(sc(p,3.1f),5))*.85f);break;}
 case TANK:{float s=fbm(v3(atan2f(p.z+17,p.x+4.4f)*40,p.y*.35f,2),4);*m=mat(mixv(v3(.52f,.49f,.44f),v3(.20f,.11f,.06f),ss(.55f,.8f,s)),.6f,0);float ln=fabsf(p.y/1.6f-roundf(p.y/1.6f));m->col=sc(m->col,ln<.01f?.6f:1);break;}
 case GAUGE:{float a=fbm(sc(p,60),3);*m=mat(v3(.62f,.44f,.20f),.24f+.2f*a,1);if(p.y>PY+.23f)*m=mat(v3(.50f,.50f,.49f),.20f+.25f*a,1);*m=mixm(*m,mat(v3(.03f,.025f,.02f),.8f,0),.7f*gapAt(p,g,.008f));break;}
 case DIAL:{V o=v3(p.x+.33f,p.y-PY-.162f-.155f,p.z);float tc=.5f,cx=o.x*cosf(tc)-o.z*sinf(tc),r=h2(cx,o.y),a=atan2f(cx,o.y);*m=mat(v3(.74f,.72f,.66f),.4f,0);m->coat=1;m->coatRough=.03f;
   float s=fabsf(a)<2.36f?fabsf(a/.0942f-roundf(a/.0942f))*.0942f*r:1,b=fabsf(a)<2.36f?fabsf(a/.471f-roundf(a/.471f))*.471f*r:1;if((s<.0005f&&r>.041f&&r<.046f)||(b<.0010f&&r>.036f&&r<.046f)||(fabsf(r-.0465f)<.0004f&&fabsf(a)<2.36f))m->col=vf(.03f);
   if(a>1.45f&&a<2.36f&&fabsf(r-.0335f)<.0013f)m->col=v3(.55f,.03f,.02f);float na=.35f,px=cx*cosf(na)-o.y*sinf(na),py=cx*sinf(na)+o.y*cosf(na);if((fabsf(px)<.0011f*(1.25f-py/.05f)&&py>-.012f&&py<.040f)||r<.0045f)m->col=vf(.02f);break;}
 }}
