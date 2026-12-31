// 2D linear acoustic wave equation, rigid walls. usage: wave MODE OUT
// MODE g: whispering gallery circle R=18.95 m, 900 Hz burst aimed along the wall
// MODE a/b/c: Rayleigh strip, 12 ft semicircle, 2 cm wave. a=open b=block on straight line c=2 inch lath at wall
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int main(int n,char**v){char m=v[1][0];int G=m=='g';double c=343,lam=G?.38:.02,dx=lam/16,R=G?18.95:1.1643;
 double X0=G?-19.3:-1.42,X1=G?19.3:1.42,Y0=G?-19.3:-.45,Y1=G?19.3:1.30;int nx=(X1-X0)/dx,ny=(Y1-Y0)/dx;size_t N=(size_t)nx*ny;
 float*p=calloc(N,4),*q=calloc(N,4),*ma=calloc(N,4),*sp=malloc(N*4);double dt=dx/(c*sqrt(2))*.98;float k=c*c*dt*dt/dx/dx;
 #define XX(i) (X0+((i)+.5)*dx)
 #define YY(j) (Y0+((j)+.5)*dx)
 for(int j=0;j<ny;j++)for(int i=0;i<nx;i++){double x=XX(i),y=YY(j),r=hypot(x,y);int air=1;
  if(G)air=r<R; else{ if(r>=R&&r<R+.03&&y>-.005)air=0;
   if(m=='b'&&fabs(x)<.012&&fabs(y)<.30)air=0;            // big block across the straight line
   if(m=='c'&&fabs(x)<.006&&y>R-.0508&&y<R)air=0;}         // 2 inch lath touching the wall
  ma[j*(size_t)nx+i]=air; double s=1;if(!G){double e=fmin(fmin(i,nx-1-i),fmin(j,ny-1-j))*dx;if(e<.12)s=1-.06*pow(1-e/.12,2);} sp[j*(size_t)nx+i]=s;}
 double f=c/lam,cyc=G?7:14,T=G?.375:.0150;int st=T/dt,F=G?200:150;int ow=G?800:900,oh=ow*(double)ny/nx;FILE*o=fopen(v[2],"wb");
 // source: phased line across the first metres next to the wall at angle 180 deg, beam direction = tangent
 double sw=G?1.1:.075;int ns=sw/dx; double er=0,det=0;FILE*dq=NULL;
 fprintf(stderr,"%d x %d, %d steps, out %dx%d\n",nx,ny,st,ow,oh);
 double *D=calloc(st,8);
 for(int s=0;s<st;s++){double t=s*dt;
  #pragma omp parallel for schedule(static)
  for(int j=1;j<ny-1;j++){size_t a=j*(size_t)nx;float*P=p+a,*Q=q+a,*M=ma+a,*S=sp+a;
   #pragma GCC ivdep
   for(int i=1;i<nx-1;i++){float u=P[i];float l=M[i-1]*(P[i-1]-u)+M[i+1]*(P[i+1]-u)+M[i-nx]*(P[i-nx]-u)+M[i+nx]*(P[i+nx]-u);Q[i]=M[i]*S[i]*(u+(u-Q[i])*S[i]+k*l);}}
  float*tmp=p;p=q;q=tmp;
  // two rows a quarter wave apart -> one-way (towards +y) beam
  for(int g=0;g<2;g++){double tt=t-(g?0:.25/f);double w=(tt>0&&tt<cyc/f)?pow(sin(M_PI*tt*f/cyc),2)*sin(2*M_PI*f*tt):0;
   if(w!=0)for(int a=0;a<ns;a++){double x=-R+(a+1.5)*dx,y=(g?-.25*lam:0)+(G?.02:.03);double ww=pow(cos(1.5708*(a+.5)/ns),2);int i=(x-X0)/dx,j=(y-Y0)/dx;size_t z=j*(size_t)nx+i;if(ma[z])p[z]+=ww*w*.5;}}
  {double x=R-(G?.35:.02),y=G?0:.03;double e=0;int i=(x-X0)/dx,j=(y-Y0)/dx;for(int a=-3;a<=3;a++){float u=p[j*(size_t)nx+i+a];e+=u*u;}D[s]=e/7;}
  if((s+1)*(long)F/st!=s*(long)F/st){ // signed field, box-averaged
   for(int J=0;J<oh;J++)for(int I=0;I<ow;I++){int i0=(double)I/ow*nx,j0=(double)(oh-1-J)/oh*ny,b=nx/ow+1;float a=0,e=0;for(int y=0;y<b;y++)for(int x=0;x<b;x++){float u=p[(size_t)fmin(ny-1,j0+y)*nx+(int)fmin(nx-1,i0+x)];a+=u;e+=u*u;}float r[2]={a/(b*b),sqrtf(e/(b*b))};fwrite(r,4,2,o);}}
 }
 fclose(o);char nm[200];sprintf(nm,"%s.det",v[2]);dq=fopen(nm,"wb");fwrite(D,8,st,dq);fclose(dq);double mx=0,su=0;for(int s=0;s<st;s++){if(D[s]>mx)mx=D[s];su+=D[s];}printf("%c peak %.3e energy %.3e dt %.3e\n",m,mx,su*dt,dt);}
