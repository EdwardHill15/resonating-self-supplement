"""Simulation S2. Outer and inner resonance in a small network of coupled phase oscillators.
Illustrative model; parameters chosen by hand, not estimated from data. Edward F. Hillenaar, 2026.
  dtheta_i = w_i + a*g(t)*sin(xi_i^s - theta_i)                      outer resonance (drive towards pattern s)
           + k*sum_mu (1-f_mu) * (1+b|z_mu|^2)|z_mu| * sin(arg z_mu + xi_i^mu - theta_i)   inner resonance (patterns left available;
                                                                      b makes the patterns compete)
           + noise
  z_mu = mean(exp(i(theta-xi^mu)))   coherence with pattern mu ;  f_mu = fatigue, which releases a pattern
"""
import numpy as np
def run(a,k,seed,T=60.,dt=.02,N=400,M=4,gam=.5,D=.25,rc=.5,tu=3.,td=8.,b=5.):
    g=np.random.default_rng(seed)
    xi=g.uniform(0,2*np.pi,(M,N)); w=np.clip(gam*np.tan(np.pi*(g.random(N)-.5)),-4,4)
    th=g.uniform(0,2*np.pi,N); f=np.zeros(M); n=int(T/dt); R=np.zeros((n,M)); S=-np.ones(n,int)
    # surroundings: a new event every 5 units, lasting 3
    order=[0,1,2,3,1,0,3,2,0,2,1,3]
    ph=np.exp(1j*xi)
    for j in range(n):
        t=j*dt; e=int(t//5); on=(t%5)>1. and (t%5)<4.; s=order[e%12]
        z=(np.exp(1j*th)*ph.conj()).mean(1); R[j]=abs(z)
        d=w.copy()
        if on:
            S[j]=s; d+=a*np.sin(xi[s]-th)
        h=(k*(1-f)*(1+b*abs(z)**2)*z)[:,None]*ph
        d+=np.imag(h.sum(0)*np.exp(-1j*th))
        th=th+dt*d+np.sqrt(2*D*dt)*g.standard_normal(N)
        f+=dt*np.where(R[j]>rc,(1-f)/tu,-f/td)
    return R,S
def percepts(R,rc=.5,dt=.02,mn=.3):
    m=R.max(1)>rc; w=R.argmax(1); out=[];i=0
    while i<len(m):
        if m[i]:
            j=i
            while j<len(m) and m[j] and w[j]==w[i]: j+=1
            if (j-i)*dt>=mn: out.append((i*dt,j*dt,w[i]))
            i=j
        else:i+=1
    return out
C={'waking':(2.4,1.8),'dream':(.15,1.8),'dreamless':(.15,.5),'inner lost':(2.4,0.)}
if __name__=='__main__':
    for n,(a,k) in C.items():
        for s in range(1,11):
            R,S=run(a,k,s); p=percepts(R); 
            tot=sum(b-a_ for a_,b,_ in p)
            offdrive=sum(1 for x in p if S[int(x[0]/.02)]<0)
            out=sum((S[int(x0/.02):int(x1/.02)]<0).sum()*.02 for x0,x1,_ in p)
            print(n,s,'n',len(p),'mean dur %.2f'%(tot/max(len(p),1)),'begun without event',offdrive,'time above thr without event %.1f'%out,'max r %.2f'%R.max(),'mean r %.2f'%R.max(1).mean())
