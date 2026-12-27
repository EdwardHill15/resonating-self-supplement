"""Figures 9.1 and 9.2 of the book and Simulation S4. Edward F. Hillenaar, 2026.
1  onset      : coherence of a Kuramoto population as a function of the coupling (Figure 9.1 of the book)
2  regimes    : one network of 30 areas in three regimes; coherence C and articulation H (S4)
3  release    : exhaustion with and without self-support; a turn as a unit (Figure 9.2 of the book)
Illustrative models; constants chosen by hand, not estimated from data. The variable t is the clock of the description."""
import numpy as np, sys
G=1.0; KC=2*G
def lor(N): return np.clip(G*np.tan(np.pi*((np.arange(1,N+1)-.5)/N-.5)),-60,60)
# ---------- 1
def onset(Ks,N=1000,R=6,T=60,dt=.02,seed=1):
    g=np.random.default_rng(seed); w=lor(N); out=[]; snap=[]
    for K in Ks:
        th=g.uniform(0,2*np.pi,(R,N)); acc=[]
        for s in range(int(T/dt)):
            z=np.exp(1j*th).mean(1); th+=dt*(w+K*(z[:,None]*np.exp(-1j*th)).imag)
            if s*dt>T/2: acc.append(abs(z))
        acc=np.array(acc).mean(0); out.append((acc.mean(),acc.min(),acc.max())); snap.append((th[0],z[0]))
    return np.array(out),snap
# ---------- 2
def network(kp,ku,T=60.,dt=.02,A=30,n=20,M=4,seed=5,b=5.,tu=3.,td=8.,D=.25,rc=.5,gam=.5):
    """areas A of n oscillators; M patterns that give every area a phase of its own.
    kp: strength of the couplings that carry the patterns; ku: strength of a coupling that treats all alike."""
    g=np.random.default_rng(seed); N=A*n; ar=np.repeat(np.arange(A),n)
    xi=g.uniform(0,2*np.pi,(M,A)); ph=np.exp(1j*xi)[:,ar]; w=np.clip(gam*np.tan(np.pi*(g.random(N)-.5)),-4,4)
    th=g.uniform(0,2*np.pi,N); f=np.zeros(M); S=int(T/dt); Z=np.empty((S,A),complex); Q=np.empty((S,M))
    for s in range(S):
        e=np.exp(1j*th); z=(e*ph.conj()).mean(1); q=abs(z); u=e.mean()
        h=((kp*(1-f)*(1+b*q**2)*z)[:,None]*ph).sum(0)+ku*u
        Z[s]=e.reshape(A,n).mean(1); Q[s]=q
        th=th+dt*(w+(h*e.conj()).imag)+np.sqrt(2*D*dt)*g.standard_normal(N)
        f+=dt*np.where(q>rc,(1-f)/tu,-f/td)
    return Z,Q
def measures(Z,win=50):
    """per window: C = mean strength of the phase relations held between areas; H = C minus the part that is mere unison"""
    A=Z.shape[1]; off=~np.eye(A,dtype=bool); C=[];H=[]
    for s in range(0,len(Z)-win+1,win):
        X=Z[s:s+win]; W=(X.T@X.conj())/win; w=W[off]; c=abs(w).mean(); C.append(c); H.append(c-abs(w.mean()))
    return np.array(C),np.array(H)
# ---------- 3   K_eff = K(1-a)(1+b r^2);  a' = r^2(1-a)/tu - a/td   (no criterion is entered anywhere)
def release(b,K,tu=3.,td=30.,T=150.,dt=.01,N=2000,seed=2,D=.02):
    g=np.random.default_rng(seed); w=lor(N); g.shuffle(w); th=g.uniform(0,2*np.pi,N); a=0.; S=int(T/dt); r_=np.empty(S);a_=np.empty(S)
    for s in range(S):
        e=np.exp(1j*th); z=e.mean(); r=abs(z); r_[s]=r;a_[s]=a
        th=th+dt*(w+K*(1-a)*(1+b*r*r)*(z*e.conj()).imag)+np.sqrt(2*D*dt)*g.standard_normal(N)
        a+=dt*(r*r*(1-a)/tu-a/td)
    return r_,a_
def turns(r,hi=.75,lo=.3):
    on=False; ev=[]
    for i,x in enumerate(r):
        if not on and x>hi: on=True; ev.append((i,1))
        elif on and x<lo: on=False; ev.append((i,0))
    return ev
if __name__=='__main__':
    if '1' in sys.argv:
        Ks=np.array([.2,.4,.6,.8,.9,1.,1.1,1.2,1.4,1.6,1.8,2.,2.5,3.,3.5,4.])*KC; o,_=onset(Ks); print(np.c_[Ks/KC,o,np.sqrt(np.clip(1-KC/Ks,0,1))].round(3))
        _,sn=onset(np.array([.6,1.3,3.])*KC,N=300,R=1,seed=4); np.savez('onset.npz',Ks=Ks,o=o,th=[s[0] for s in sn],z=[s[1] for s in sn])
    if '2' in sys.argv:
        for nm,kp,ku in (('weak',.5,0),('patterns',1.8,0),('unison',1.8,8)):
            for sd in range(5,10):
                Z,Q=network(kp,ku,seed=sd); C,H=measures(Z[500:]); print(nm,sd,'C %.2f H %.2f'%(C.mean(),H.mean()),'maxQ',Q[500:].max().round(2), 'r',abs(Z[500:].mean(1)).mean().round(2))
                if sd==5: np.savez(f'net_{nm}.npz',Z=Z,Q=Q)
        us=np.arange(0,10.1,1.); sw=[]
        for ku in us:
            v=[measures(network(1.8,ku,seed=sd,T=40)[0][500:]) for sd in range(5,10)]; sw.append([np.mean([x[0].mean() for x in v]),np.mean([x[1].mean() for x in v])]); print(ku,np.round(sw[-1],2))
        np.savez('sweep.npz',us=us,sw=np.array(sw))
    if '3' in sys.argv:
        for b,K in ((0,2.2*KC),(5,2.2*KC)):
            for sd in (2,3,4):
                r,a=release(b,K,seed=sd); ev=turns(r); on=[i*.01 for i,k in ev if k==1]; off=[i*.01 for i,k in ev if k==0]; d=np.diff([0]+off); print(b,sd,'turns',len(off),'thickness',d.round(1),'time to form',np.round([x-y for x,y in zip(on,[0]+off)],1),'late r sd',r[6000:].std().round(3),'mean',r[6000:].mean().round(2))
                if sd==2: np.savez(f'rel{b}.npz',r=r,a=a,K=K)
