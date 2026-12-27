"""Simulation S3. Edward F. Hillenaar, 2026.
A Kuramoto population: time of formation (panel A) and succession of released patterns (panels B, C)."""
import numpy as np
GAM=10.0; KC=2*GAM; DT=5e-4; RC=.5; ROFF=.3; N=1000
def form_theory(K,r0,rc=RC):
    lam=K/2-GAM; b=K/2
    return np.log(rc**2*(lam-b*r0**2)/(r0**2*(lam-b*rc**2)))/(2*lam)
def form_sim(K,R=48,Tmax=3.0,seed=20261225):
    rng=np.random.default_rng(seed+int(K)); om=np.clip(GAM*np.tan(np.pi*((np.arange(1,N+1)-.5)/N-.5)),-40*GAM,40*GAM)
    th=rng.uniform(0,2*np.pi,(R,N)); t=np.full(R,np.nan)
    for s in range(int(Tmax/DT)):
        z=np.exp(1j*th).mean(1); new=np.isnan(t)&(abs(z)>=RC); t[new]=s*DT
        if not np.isnan(t).any(): break
        th+=DT*(om+K*(z[:,None]*np.exp(-1j*th)).imag)
    return t
def run(K,tu,td,T=12.0,seed=3,noise=2.0):
    g=np.random.default_rng(seed); th=g.uniform(0,2*np.pi,N); a=0.; n=int(T/DT); R=np.empty(n)
    w=np.clip(GAM*np.tan(np.pi*(g.random(N)-.5)),-40*GAM,40*GAM); on=False; ev=[]
    for s in range(n):
        z=np.exp(1j*th).mean(); r=abs(z)
        if not on and r>=RC: on=True; ev.append((s*DT,'on'))
        elif on and r<ROFF: on=False; ev.append((s*DT,'off'))
        a+=DT*((1-a)/tu if on else -a/td)
        th+=DT*(w+K*(1-a)*(z*np.exp(-1j*th)).imag)+noise*np.sqrt(DT)*g.standard_normal(N); R[s]=r
    return R,ev
def strokes(ev):
    """list of (release of predecessor, formed, released)"""
    out=[]; off=None
    for (x,k),(y,_) in zip(ev,ev[1:]):
        if k=='on' and off is not None: out.append((off,x,y))
        if k=='on': off=y
    return out
STATES=((140,.05,.03),(60,.10,.05))
if __name__=='__main__':
    Ks=np.array([30,35,40,50,60,80,100,140.]); q=np.array([1e3*np.percentile(form_sim(K),[25,50,75]) for K in Ks]); np.savez('form.npz',Ks=Ks,q=q); print(q.round())
    for i,(K,tu,td) in enumerate(STATES):
        for sd in range(3,8):
            R,ev=run(K,tu,td,seed=sd); st=[s for s in strokes(ev) if 1<=s[1]<11]; th=np.array([c-a for a,b,c in st])*1e3; fo=np.array([b-a for a,b,c in st])*1e3
            print(K,sd,'n',len(st),'thick',th.mean().round(),th.min().round(),th.max().round(),'form',fo.mean().round(),'hold',(th-fo).mean().round())
            if sd==3: np.savez(f'run{i}.npz',R=R,st=np.array(strokes(ev)))
