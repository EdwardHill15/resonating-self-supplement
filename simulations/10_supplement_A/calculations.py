"""Calculations for Supplement A. Edward F. Hillenaar, 2026. Illustrative; no neural or behavioural data."""
import numpy as np
from calc import rhs,eq
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
print('=====')
def turns_det(b,k0,T1=3,T2=30,T=400,r0=.022,a0=0.):
    ev=lambda t,y:y[0]-.3
    ev.direction=-1
    s=solve_ivp(rhs(b,k0,T1,T2),(0,T),[r0,a0],rtol=1e-10,atol=1e-13,max_step=.1,events=ev); return s.t_events[0],s.y_events[0]
for k0 in(1.6,2.2,3.):
    t,y=turns_det(5,k0); print('k0',k0,'times of return',np.diff(np.r_[0,t])[:6].round(3),'a at release',np.array([q[1] for q in y[:4]]).round(4))
# F : a at release -> a at next (r fixed .3 falling)
print('map a->a', [ (a0,turns_det(5,2.2,T=120,r0=.2999,a0=a0)[1][0][1].round(5) if len(turns_det(5,2.2,T=120,r0=.2999,a0=a0)[1]) else None) for a0 in(.6,.7,.8,.9)])
# formation times (unit 1/gamma); from formula & ODE
def Tf(k,r0,rc): lam=k-1; return np.log(rc**2*(lam-k*r0**2)/(r0**2*(lam-k*rc**2)))/(2*lam)
def Tn(k,r0,rc):
    e=lambda t,y:y[0]-rc
    e.terminal=True; s=solve_ivp(lambda t,y:[-y[0]+k*y[0]*(1-y[0]**2)],(0,1e4),[r0],events=e,rtol=1e-10,atol=1e-13); return s.t_events[0][0]
print('k',' from .03',' from .15')
for k in(1.4,1.5,2,3,5,7,10): print(k,round(Tf(k,.03,.5),3),round(Tn(k,.03,.5),3),round(Tf(k,.15,.5),3),'r_inf',round((1-1/k)**.5,2))
# width - least coherence for other shapes s(r)
S={'r^2':lambda r:r**2,'r':lambda r:r,'r^4':lambda r:r**4,'sat':lambda r:r**2/(r**2+.1)}
for n,s in S.items():
    o=[]
    for b in(1.5,2,3,5,10,20):
        r=np.linspace(0,.9999,200001); g=(1+b*s(r))*(1-r**2); i=g.argmax(); o.append((b,round(r[i],2),round(1-1/g[i],2)))
    print(n,o)
# H for travelling wave, unison, random
A=30; off=~np.eye(A,dtype=bool)
def CH(z): w=np.outer(z,z.conj())[off]; return abs(w).mean(),abs(w).mean()-abs(w.mean())
g=np.random.default_rng(1); print('wave',CH(np.exp(2j*np.pi*np.arange(A)/A)),'unison',CH(np.ones(A)),'random',np.mean([CH(np.exp(1j*g.uniform(0,2*np.pi,A)))[1] for _ in range(2000)]),'two halves',CH(np.r_[np.ones(15),-np.ones(15)]))
