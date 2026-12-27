// Outcome of the mean-field equations for Figure A.1, panel A. Edward F. Hillenaar, 2026. gcc -O3 grid.c -lm ; ./a.out > grid.txt
#include <stdio.h>
#include <math.h>
int main(){for(int i=0;i<=160;i++)for(int j=0;j<=100;j++){double b=8.*i/160,k0=1+4.*j/100,r=.02,a=0,dt=.01,mn=1,mx=0;for(int s=0;s<90000;s++){double g=k0*(1-a)*(1+b*r*r)*(1-r*r),dr=r*(g-1),da=r*r*(1-a)/3-a/30;double r2=r+dt/2*dr,a2=a+dt/2*da;g=k0*(1-a2)*(1+b*r2*r2)*(1-r2*r2);r+=dt*r2*(g-1);a+=dt*(r2*r2*(1-a2)/3-a2/30);if(s>60000){if(r<mn)mn=r;if(r>mx)mx=r;}}printf("%g %g %g %g\n",b,k0,mn,mx);}}
