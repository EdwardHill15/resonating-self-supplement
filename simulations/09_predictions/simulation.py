"""Simulations S14 to S17. Edward F. Hillenaar, 2026.
One mechanism throughout: the mean-field form of the self-supporting pattern of Chapter 9,
   dr/dt = -r + k (1 + b r^2) r (1 - r^2)      k = coupling in multiples of the critical value,
which has a leap at k = 1 on the way up and, if b > 1, a lower one at k = 4b/(b+1)^2 on the way down.
1 worlds     : three ways in which clarity may depend on strength, with identical averages (S14)
2 hysteresis : rising and falling drive; least coherence against width of the loop (S15)
3 thickness  : time of forming near and above the threshold, with and without a resembling predecessor (S16)
4 sleep      : chance that a blind test succeeds, exact binomial (S17)
Illustrative models; constants chosen by hand, no neural or behavioural data. Time in units of the decay of an unsupported pattern."""
import numpy as np
from scipy.stats import binom
def step(z,k,b,dt,D,g):
    r2=np.abs(z)**2
    return z+dt*(-z+k*(1+b*r2)*z*(1-r2))+np.sqrt(D*dt)*(g.standard_normal(z.shape)+1j*g.standard_normal(z.shape))
def low(b): return 4*b/(b+1)**2
def least(b): return np.sqrt((b-1)/(2*b))
if __name__=='__main__':
    g=np.random.default_rng(17); out={}
    # 1
    b=2.; S=np.linspace(.55,1.55,11); n=400; dt=.01
    k=np.repeat(S[:,None],n,1)+.10*g.standard_normal((11,n)); z=np.zeros(k.shape,complex)
    acc=np.zeros(k.shape)
    for s in range(4000):
        z=step(z,k,b,dt,.0004,g)
        if s>=3400: acc+=np.abs(z)
    A=acc/600+.02*g.standard_normal(k.shape); A=np.clip(A,0,1)
    m=A.mean(1); full=A[-1].mean(); base=.05
    p=np.clip((m-base)/(full-base),0,1)
    B=np.where(g.random(k.shape)<p[:,None],full,base)+.035*g.standard_normal(k.shape)          # all or none
    C=m[:,None]+.07*g.standard_normal(k.shape)                                                # graded without a leap
    B+=m[:,None]-B.mean(1,keepdims=True); C+=m[:,None]-C.mean(1,keepdims=True)
    out.update(S=S,A=A,B=B,C=C)
    hit=A>.4; print('share formed',hit.mean(1).round(2)); print('mean of formed',[A[i][hit[i]].mean().round(2) if hit[i].any() else None for i in range(11)])
    # 2
    K=np.linspace(.3,1.5,2401)
    for b in (1.,2.,5.):
        for nm,ks in (('up',K),('down',K[::-1])):
            r=np.full(64,.02 if nm=='up' else .9)+0j; o=[]
            for kk in ks:
                for _ in range(20): r=step(r,kk,b,.05,1e-5,g)
                o.append(np.abs(r).mean())
            out[f'{nm}{int(b)}']=np.array(o if nm=='up' else o[::-1])
        print('b',b,'fold',low(b),'least',least(b))
    out['K']=K; bb=np.linspace(1,40,400); out['bb']=bb; out['fold']=low(bb); out['least']=least(bb)
    x=least(bb)**2; assert np.allclose(1-(x/(1-x))**2,low(bb))
    # 3  first passage to r = .6
    b=2.; ks=np.array([1.05,1.1,1.2,1.4,1.7,2.1,2.6]); T=[]
    for r0 in (0.,.2):
        kk=np.repeat(ks[:,None],600,1); z=r0*np.ones(kk.shape,complex); t=np.full(kk.shape,np.nan)
        for s in range(20000):
            z=step(z,kk,b,.005,.0004,g); q=(np.abs(z)>.6)&np.isnan(t); t[q]=s*.005
            if not np.isnan(t).any(): break
        T.append(t); print('r0',r0,'median',np.nanmedian(t,1).round(1),'iqr',(np.nanpercentile(t,75,1)-np.nanpercentile(t,25,1)).round(1),'nan',np.isnan(t).sum())
    out.update(ks=ks,T0=T[0],T1=T[1])
    # 4
    N=np.arange(10,401); P={}
    for a in (.6,.65,.7,.8):
        c=np.array([binom.isf(.05,x,.5)+1 for x in N]); P[a]=binom.sf(c-1,N,a); print(a,'power at 54',P[a][44].round(2),'needed for .9',N[np.argmax(P[a]>.9)])
    print('crit 54',binom.isf(.05,54,.5)+1,(binom.isf(.05,54,.5)+1)/54)
    out['N']=N; out['P']=np.array(list(P.values()))
    np.savez('pred.npz',**out)
