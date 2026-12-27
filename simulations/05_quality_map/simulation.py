"""Simulation S5. Edward F. Hillenaar, 2026.
Twelve inputs lie on a closed loop. Each drives a network of 30 areas x 20 coupled phase oscillators.
For every run the pattern that forms is recorded only as a set of phase RELATIONS between the areas.
From the likeness of these relations a map of the twelve patterns is reconstructed.
Illustrative; no neural or behavioural data, and no claim that the brain works in this way."""
import numpy as np
A,M,N=30,20,12
def loop(kind):
    u=np.arange(N)/N*2*np.pi
    if kind=='even': return np.c_[np.cos(u),np.sin(u)]
    u=u+.38*np.sin(u-.6)+.12*np.sin(2*u+.4); r=1+.28*np.cos(u-1.1)   # uneven spacing, uneven reach
    return np.c_[r*np.cos(u),r*np.sin(u)]
def run(xy,rng,K,a=.6,T=60,dt=.02,B=None,base=None):
    """phases preferred by the areas depend smoothly on the place of the input on the loop"""
    xi=(base+B@xy)[:,None]                                  # (areas,1)
    w=.5*np.tan(np.pi*(rng.uniform(.05,.95,(A,M))-.5)); th=rng.uniform(0,2*np.pi,(A,M)); W=np.zeros((A,A),complex); n=0
    for s in range(int(T/dt)):
        q=np.exp(1j*(th-xi)).mean()                         # coherence with the pattern
        th+=dt*(w+K*abs(q)*np.sin(np.angle(q)+xi-th)+a*np.sin(xi-th))+np.sqrt(dt)*.15*rng.standard_normal((A,M))
        if s*dt>30 and s%25==0:
            z=np.exp(1j*th).mean(1); W+=np.outer(z,z.conj()); n+=1
    return W/n
def likeness(Ws):
    iu=np.triu_indices(A,1); V=np.array([w[iu] for w in Ws]); V/=np.linalg.norm(V,axis=1,keepdims=True); return (V@V.conj().T).real
def mds(S):
    D2=2-2*S; J=np.eye(N)-1/N; e,v=np.linalg.eigh(-.5*J@D2@J); i=np.argsort(e)[::-1]; return v[:,i[:2]]*np.sqrt(e[i[:2]]),e[i]
def mismatch(X,Y):
    """rms distance after the best rotation/reflection and scale-free centring"""
    X=X-X.mean(0);Y=Y-Y.mean(0); X/=np.linalg.norm(X);Y/=np.linalg.norm(Y); s=np.linalg.svd(X.T@Y)[1]; return np.sqrt(max(0,1-s.sum()**2))
def make(kind,seed,K=3.):
    rng=np.random.default_rng(100); base=rng.uniform(0,2*np.pi,A); B=rng.normal(0,.55,(A,2)); r=np.random.default_rng(seed)
    return likeness([run(p,r,K,B=B,base=base) for p in loop(kind)])
if __name__=='__main__':
    out={}
    for kind in('even','uneven'):
        S1,S2=make(kind,1),make(kind,2); X,e=mds(S1); Y,_=mds(S2)
        sh=[mismatch(X,np.roll(Y,-k,0)) for k in range(N)]; rf=[mismatch(X,np.roll(Y[::-1],-k,0)) for k in range(N)]
        print(kind,'var in 2 dims %.2f'%(e[:2].sum()/e[e>0].sum()),'shift',np.round(sh,2),'mirror min %.2f'%min(rf))
        out.update({kind+'_S':S1,kind+'_X':X,kind+'_sh':sh,kind+'_rf':rf})
    np.savez('qual.npz',**out)
