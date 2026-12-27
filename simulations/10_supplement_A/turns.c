// gcc -O3 -march=native -ffast-math turns.c -lm ; release model behind Figure 9.2 of the book, thickness of the turns
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2];static inline uint64_t nx(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static double U(){return (nx()>>11)*(1.0/9007199254740992.0);}
static double Gs(){static int h=0;static double q;if(h){h=0;return q;}double u=U()+1e-300,v=U();double r=sqrt(-2*log(u));q=r*sin(2*M_PI*v);h=1;return r*cos(2*M_PI*v);}
int main(int c,char**v){double b=atof(v[1]),k0=atof(v[2]),D=atof(v[3]);int N=atoi(v[4]);double T=atof(v[5]);s[0]=atoi(v[6])*7919+1;s[1]=88172645463325252ULL;for(int i=0;i<50;i++)nx();
 double dt=.01,K=2*k0,a=0,*w=malloc(N*8),*th=malloc(N*8);for(int i=0;i<N;i++){double x=tan(M_PI*((i+.5)/N-.5));w[i]=x>60?60:x<-60?-60:x;th[i]=2*M_PI*U();}
 int on=0;double last=0;double sq=sqrt(2*D*dt);for(long t=0;t<T/dt;t++){double x=0,y=0;for(int i=0;i<N;i++){x+=cos(th[i]);y+=sin(th[i]);}x/=N;y/=N;double r=sqrt(x*x+y*y),k=K*(1-a)*(1+b*r*r);
 if(!on&&r>.75)on=1;else if(on&&r<.3){on=0;printf("%.2f\n",t*dt-last);last=t*dt;}
 for(int i=0;i<N;i++){double cs=cos(th[i]),sn=sin(th[i]);th[i]+=dt*(w[i]+k*(y*cs-x*sn))+(D>0?sq*Gs():0);}a+=dt*(r*r*(1-a)/3-a/30);}}
