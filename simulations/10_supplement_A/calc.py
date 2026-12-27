"""Calculations for Supplement A. Edward F. Hillenaar, 2026. Illustrative; no neural or behavioural data."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq,minimize_scalar
# mean field, gamma=1, k0=K/Kc : r'=-r+k0(1-a)(1+b r2) r(1-r2) ; a'=r2(1-a)/T1-a/T2
def rhs(b,k0,T1,T2): return lambda t,y:[y[0]*(-1+k0*(1-y[1])*(1+b*y[0]**2)*(1-y[0]**2)), y[0]**2*(1-y[1])/T1-y[1]/T2]
def eq(b,k0,T1,T2):
    x=np.linspace(1e-9,1-1e-9,200001); a=(x/T1)/(x/T1+1/T2); F=-1+k0*(1-a)*(1+b*x)*(1-x); i=np.where(F[:-1]*F[1:]<0)[0]; o=[]
    for j in i:
        X=x[j];A=a[j]; tr=2*k0*(1-A)*X*(b-1-2*b*X)-X/T1-1/T2   # in (ln r,a)
        J=np.array([[2*k0*(1-A)*X*(b-1-2*b*X), -k0*(1+b*X)*(1-X)],[2*X*(1-A)/T1, -X/T1-1/T2]]); o.append((X**.5,A,tr,np.linalg.det(J)))
    return o
if __name__=="__main__":
  for b in (0,1,1.5,2,2.5,3,5): print('b',b,[tuple(np.round(e,3)) for e in eq(b,2.2,3,30)])
# threshold b for trace>0
def tr(b): return eq(b,2.2,3,30)[0][2]
if __name__=="__main__": print('b*',brentq(tr,1.2,5))
def cyc(b,k0=2.2,T1=3,T2=30,T=400,r0=.02,floor=0):
    s=solve_ivp(rhs(b,k0,T1,T2),(0,T),[r0,0],rtol=1e-9,atol=1e-12,max_step=.05); return s
if __name__=="__main__":
  for b in (1.5,2,2.2,2.4,2.6,3,5):
    s=cyc(b);r=s.y[0]; print(b,'late range',r[s.t>300].min().round(4),r[s.t>300].max().round(3))
