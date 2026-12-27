"""Simulations S12 and S13.
Edward F. Hillenaar, 2026. Same model as ../07_self_and_loop/simulation.py. Illustrative; no clinical data."""
import numpy as np
DEP=.05; N,k=60,6; CORE=np.arange(6)
def world(age,rng):
    e=np.zeros(N); e[CORE]=.6; i=np.arange(6,N); e[i]+=np.exp(-((i-6-44*age)/7.)**2); return e*rng.uniform(.3,1.,N)
def turn(W,r,f,e,rng,gi=2.,go=1.,noise=.25):
    h=W@r; d=gi*h/(np.linalg.norm(h)+.05)+go*e+noise*rng.standard_normal(N)-1.6*f
    x=np.zeros(N); x[np.argsort(d)[-k:]]=1; return x
def run(seed,T,W=None,event=None,grip=0.,gi=2.,t0=0,L=6000,go=1.,noise=.25,hold=15,plastic=True):
    """event: six features pressed upon the system for `hold` turns, `t0` turns after the start.
    grip: extra strengthening each time the event comes back and is taken up as what one is."""
    rng=np.random.default_rng(seed); rem=0; W=np.zeros((N,N)) if W is None else W.copy(); r=np.zeros(N); f=np.zeros(N); X=[]
    for t in range(T):
        e=world((t+(0 if event is None else 3000))/L,rng)
        on=event is not None and t0<=t<t0+hold
        if on: e=e+3.*np.isin(np.arange(N),event)
        elif event is not None and t>=t0+hold:
            if rem==0 and rng.random()<.02: rem=5; cue=rng.choice(event,2,False)     # now and then something recalls it
            if rem: e[cue]+=1.5; rem-=1
        x=turn(W,r,f,e,rng,gi,go,noise); r=.7*r+.3*x; f=.8*f+.2*x
        if plastic:
            eta=(.0015+.02*np.exp(-t/600)) if event is None else .0015
            W=(1-eta)*W+eta*np.outer(x,x)
            if on: W+=DEP*np.outer(x,x)
            elif event is not None and x[event].sum()>=4: W+=grip*np.outer(x,x)*np.outer(np.isin(np.arange(N),event),np.isin(np.arange(N),event))
            np.fill_diagonal(W,0)
        X.append(x)
    return np.array(X),W
if __name__=='__main__':
    o={}; grips=[0.,.03,.08]; EV=np.array([7,16,41,48,53,58]); R=np.zeros((3,24,24))
    for s in range(24):
        W0=run(100+s,3000)[1]
        for g,gr in enumerate(grips):
            X=run(500+s,2400,W0,EV,gr,t0=200)[0]; R[g,s]=(X[:,EV].sum(1)>=4).reshape(24,100).mean(1)*100
    o['R']=R; print(np.round(R.mean(1),1)); print('last 500 turns per run',np.round(R[:,:,-5:].mean(2),0))
    W=run(3,3600)[1]; T=300; rng=np.random.default_rng(4)
    B=np.zeros((N,N))
    for b in([8,12,20,25,31,36],[14,22,29,37,44,50],[17,28,40,47,54,57]): B[np.ix_(b,b)]=.5
    np.fill_diagonal(B,0); p=rng.permutation(N); Z=np.zeros((N,N))
    def seq(W,gi,go,noise,seed=9,slow=0.):
        r_=np.random.default_rng(seed); r=np.zeros(N);f=np.zeros(N);g=np.zeros(N);X=[]
        for t in range(T):
            x=turn(W,r,f+slow*g,world(.55+.1*t/T,r_),r_,gi,go,noise); r=.7*r+.3*x; f=.8*f+.2*x; g=.985*g+.015*x; X.append(x)
        return np.array(X)
    o['A']=seq(W,2.,1.,.25); B1=np.zeros((N,N)); b=[14,22,29,37,44,50]; B1[np.ix_(b,b)]=.5; np.fill_diagonal(B1,0); o['B']=seq(W+B1,9.,1.,.45); o['C']=seq(B,9.,1.,.45,slow=5.); o['D']=seq(Z,0.,.15,.9)
    for n in 'ABCD':
        X=o[n]; print(n,'different percepts',len({tuple(np.nonzero(v)[0]) for v in X}),'overlap next',np.round((X[1:]*X[:-1]).sum(1).mean()/k,2))
    np.savez('suf.npz',**o)
