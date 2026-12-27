"""Simulations S9, S10 and S11.
Edward F. Hillenaar, 2026. Illustrative; no neural, clinical or behavioural data."""
import numpy as np
N,k=60,6                                    # features; features per percept
GI=2.                                        # weight of the inner source
CORE=np.arange(6)                           # what is always there: body, name, voice
def world(age,rng):                         # surroundings: a core that stays and themes that come and go in the course of a life
    e=np.zeros(N); e[CORE]=.6
    c=6+44*age; i=np.arange(6,N); e[i]+=np.exp(-((i-c)/7.)**2); return e*rng.uniform(.3,1.,N)
def strange(rng): e=np.zeros(N); e[rng.permutation(N)[:14]]=1.; return e*rng.uniform(.3,1.,N)
def turn(W,r,f,e,rng,gi=GI,go=1.,noise=.25):   # f: what has just been held is worn out for a while (Chapter 9)
    h=W@r; d=gi*h/(np.linalg.norm(h)+.05)+go*e+noise*rng.standard_normal(N)-1.6*f
    x=np.zeros(N); x[np.argsort(d)[-k:]]=1; return x
def life(seed=1,T=6000,gi=GI):
    """each percept begins in the readiness r left by the last one (inner), meets the surroundings e (outer),
    and strengthens the connections among what occurs together; what is not renewed fades."""
    rng=np.random.default_rng(seed); W=np.zeros((N,N)); r=np.zeros(N); f=np.zeros(N); X=[];S=[]
    for t in range(T):
        x=turn(W,r,f,world(t/T,rng),rng,gi); r=.7*r+.3*x; f=.8*f+.2*x
        eta=.0015+.02*np.exp(-t/600); W=(1-eta)*W+eta*np.outer(x,x); np.fill_diagonal(W,0); X.append(x)
        if t%100==99: S.append(W.copy())
    return np.array(X),np.array(S),W
def cos(Z): Z=Z/np.linalg.norm(Z,axis=1,keepdims=True); return Z@Z.T
def own(x,W): return x@W@x                  # how strongly the parts of a percept belong together in this person's pattern
def supports(W0,rng,inner,carry,familiar,n=800):
    W=W0*inner; r=np.zeros(N); f=np.zeros(N); v=[]
    for t in range(n):
        e=world(rng.uniform(.6,1.),rng) if familiar else strange(rng)
        x=turn(W,r if carry else np.where(e>=np.sort(e)[-k],1.,0),f,e,rng);   # nothing carried over: only what is present calls up its associates
        r=.7*r+.3*x; f=.8*f+.2*x; v.append(own(x,W0))
    return np.mean(v[50:])
def group(c,rng,n=200,T=40.,dt=.02):        # a percept (one group in step) and the self-loop (another), coupled with strength c
    w=np.r_[1.+rng.normal(.0,.45)+.15*rng.standard_cauchy(n).clip(-8,8),.75+.1*rng.standard_cauchy(n).clip(-8,8)]
    th=rng.uniform(0,2*np.pi,2*n); R=[];P=[]
    for s in range(int(T/dt)):
        zp,zl=np.exp(1j*th[:n]).mean(),np.exp(1j*th[n:]).mean()
        f=np.r_[(1.6*zp+c*zl)*np.exp(-1j*th[:n]),(1.6*zl+c*zp)*np.exp(-1j*th[n:])].imag
        th+=dt*(w+f)
        if s*dt>10: R.append(abs(zp)); P.append(np.exp(1j*(np.angle(zp)-np.angle(zl))))
    return np.mean(R),abs(np.mean(P))
if __name__=='__main__':
    X,S,W=life(); o={}
    o['P']=cos(X[::100]); o['S']=cos(S.reshape(len(S),-1))
    m=o['S']; print('self: next %.2f, half a life %.2f, first-last %.2f'%(np.diag(m,1)[5:].mean(),np.diag(m,30).mean(),m[0,-1]),'late next',m[-1,-2].round(3),'young/old 10 apart',m[2,12].round(2),m[-11,-1].round(2))
    p=o['P'];print('percepts apart: mean',p[np.triu_indices(60,5)].mean().round(2),'next turn',np.mean([X[i]@X[i+1]/k for i in range(1000,5999)]).round(2))
    for gi in(0,1,2,4,8,16):
        q=life(3,6000,gi)[0][-1500:]; print('inner weight',gi,'different percepts in the last 1500 turns',len({tuple(np.nonzero(v)[0]) for v in q}))
    B=[]
    for s in range(12):
        W0=life(s+1)[2]; rng=np.random.default_rng(900+s); ch=np.mean([own((np.isin(np.arange(N),rng.permutation(N)[:k])*1.),W0) for _ in range(2000)])
        full=supports(W0,rng,1.,True,True)
        B.append([(supports(W0,rng,i,c,f)-ch)/(full-ch) for f in(True,False) for i,c in((1.,True),(1.,False),(.0,False))])
    o['B']=np.array(B); print('supports',o['B'].mean(0).round(2),o['B'].std(0).round(2))
    cs=np.linspace(0,1.2,13); G=[]
    for c in cs:
        G.append([group(c,np.random.default_rng(1000+q)) for q in range(24)])
    o['cs'],o['G']=cs,np.array(G); print(np.c_[cs,o['G'].mean(1)].round(2))
    np.savez('self.npz',**o)
