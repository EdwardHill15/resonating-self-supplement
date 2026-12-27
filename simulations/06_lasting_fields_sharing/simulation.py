"""Simulations S6, S7 and S8.
Edward F. Hillenaar, 2026. Illustrative; no neural, physical or behavioural data."""
import numpy as np
A,M,N=30,20,12                     # areas, oscillators per area, stored patterns ("things")
def like(Z):                       # likeness of states, regarding only phase relations (common phase removed)
    Z=Z/np.linalg.norm(Z,axis=1,keepdims=True); return np.abs(Z@Z.conj().T)
def code(seed,spread=1.5):         # a person's own code: every thing has a preferred set of phases; similar things, similar sets
    r=np.random.default_rng(seed); u=np.arange(N)/N*2*np.pi; xy=np.c_[np.cos(u),np.sin(u)]
    return (r.uniform(0,2*np.pi,A)[:,None]+r.normal(0,spread,(A,2))@xy.T).T     # (N,A)
def brain(xi,things,a,rng,K=5.,dt=.02,dwell=12.,fat=.55,rec=.05,noise=.35):
    """coupled oscillators with N stored patterns; a pattern that is held wears out and recovers (Chapter 9).
    things: index of the thing in the surroundings per dwell period; a: strength of outer coupling."""
    w=.5*np.tan(np.pi*(rng.uniform(.05,.95,(A,M))-.5)); th=rng.uniform(0,2*np.pi,(A,M)); f=np.zeros(N); E=np.exp(-1j*xi)
    steps=int(dwell/dt); Q=[];Zs=[]
    for k in things:
        for s in range(steps):
            z=np.exp(1j*th).mean(1); q=E@z/A; g=np.abs(q)
            s_=g**3*(1-f); s_/=max((g**2).sum(),.05)
            h=(s_*np.exp(1j*np.angle(q)))@np.exp(1j*xi)               # inner pull per area
            pull=K*(h[:,None]*np.exp(-1j*th)).imag+a*np.sin(xi[k][:,None]-th)
            th+=dt*(w+pull)+np.sqrt(dt)*noise*rng.standard_normal((A,M))
            f+=dt*(fat*(g>.5)*g*(1-f)-rec*f)
            if s%10==0: Q.append(g);Zs.append(z)
    return np.array(Q),np.array(Zs)
def percepts(Q,thr=.5): return np.where(Q.max(1)>thr,Q.argmax(1),-1)
def turns(lab):                    # runs of one and the same pattern
    out=[];i=0
    while i<len(lab):
        j=i
        while j<len(lab) and lab[j]==lab[i]: j+=1
        if lab[i]>=0 and j-i>=4: out.append((i,j,lab[i]))
        i=j
    return out
def standing(n=24):                # a chain of 30 masses vibrating in its third mode, seen once in every period
    j=np.arange(1,A+1); m=3; X=np.sin(m*np.pi*j/(A+1)); om=2*np.sin(m*np.pi/(2*(A+1))); per=2*np.pi/om; dt=per/400
    x=X.copy();v=np.zeros(A);Z=[]
    acc=lambda x:np.r_[x[1:],0]-2*x+np.r_[0,x[:-1]]
    for s in range(400*n):
        if s%400==0:Z.append(x+1j*(-v/om))
        v+=dt/2*acc(x);x+=dt*v;v+=dt/2*acc(x)
    return np.array(Z)
def fed(n=24,off=15,seed=3):       # a pattern that lasts while its coupling is supplied
    r=np.random.default_rng(seed);xi=r.uniform(0,2*np.pi,A);w=.5*np.tan(np.pi*(r.uniform(.05,.95,(A,M))-.5));th=r.uniform(0,2*np.pi,(A,M));Z=[]
    for s in range(200*(n+5)):
        t=s/200-5;K=3. if t<off else 0.
        q=np.exp(1j*(th-xi[:,None])).mean();th+=.02*(w+K*abs(q)*np.sin(np.angle(q)+xi[:,None]-th))+np.sqrt(.02)*.15*r.standard_normal((A,M))
        if t>=0 and s%200==0:Z.append(np.exp(1j*th).mean(1))
    return np.array(Z)
def field(seed=1,n=1500,T=120,dt=.02,bridge=False):   # one line of oscillators, coupled to neighbours, more strongly in three places
    r=np.random.default_rng(seed);x=np.linspace(0,1,n);K=.35+3.2*sum(np.exp(-((x-c)/.045)**4) for c in(.2,.5,.8))
    if bridge:K=np.where((x>.2)&(x<.5),3.55,K)
    w=.5*np.tan(np.pi*(r.uniform(.03,.97,n)-.5))+.075*np.tanh((x-.35)/.03)+.075*np.tanh((x-.65)/.03);th=r.uniform(0,2*np.pi,n);h=75;ker=np.ones(2*h+1)/(2*h+1);R=0;P=[];c=0
    norm=np.convolve(np.ones(n),ker,'same')
    for s in range(int(T/dt)):
        z=np.convolve(np.exp(1j*th),ker,'same')/norm
        th+=dt*(w+K*(z*np.exp(-1j*th)).imag)+np.sqrt(dt)*.2*r.standard_normal(n)
        if s*dt>20:
            R=R+abs(z);c+=1;P.append([np.exp(1j*th[abs(x-m)<.035]).mean() for m in(.2,.5,.8)])
    P=np.array(P);P/=abs(P);return x,K,R/c,[abs((P[:,i]*P[:,j].conj()).mean()) for i,j in((0,1),(1,2),(0,2))]
if __name__=='__main__':
    out={}
    out['A']=like(standing(20));out['B']=like(fed(20,12.5))
    xi=[code(11),code(29)]
    Q,Z=brain(xi[0],[0]*30,0.,np.random.default_rng(5)); tu=turns(percepts(Q)); print('turns',len(tu),[t[2] for t in tu][:30])
    out['C']=like(np.array([Z[i:j].mean(0) if 0 else Z[(i+j)//2] for i,j,_ in tu[:20]]))
    for nm,br in(('f',False),('b',True)):
        x,K,R,_=field(bridge=br);out.update({nm+'x':x,nm+'K':K,nm+'R':R})
        pcs=np.array([field(q,bridge=br)[3] for q in range(1,11)]);out[nm+'p']=pcs
        print('bridge' if br else 'separate','locking 1-2, 2-3, 1-3: mean',pcs.mean(0).round(2),'max',pcs.max(0).round(2),'min',pcs.min(0).round(2))
    r=np.random.default_rng(7);seq=[]
    while len(seq)<14:
        k=int(r.integers(N))
        if not seq or k!=seq[-1]:seq.append(k)
    out['seq']=np.array(seq)
    for nm,a in(('wake',2.),('sleep',0.)):
        for p in(0,1):
            out[f'{nm}{p}']=percepts(brain(xi[p],seq,a,np.random.default_rng(100+p))[0])
        print(nm,'same thing %.2f'%np.mean((out[nm+'0']==out[nm+'1'])&(out[nm+'0']>=0)))
    al=np.array([0,.25,.5,.75,1,1.5,2,3]);ag=[]
    for a in al:
        v=[]
        for rep in range(5):
            s=np.random.default_rng(200+rep).permutation(N)
            l=[percepts(brain(xi[p],s,a,np.random.default_rng(1000*rep+p+7))[0]) for p in(0,1)]
            ok=(l[0]>=0)&(l[1]>=0);v.append((l[0]==l[1])[ok].mean() if ok.any() else np.nan)
        ag.append(v);print(a,np.round(v,2))
    out['al']=al;out['ag']=np.array(ag)
    # patterns themselves and relations among them, while each thing is present
    P=[]
    for p in(0,1):
        P.append(np.array([brain(xi[p],[k],2.,np.random.default_rng(50+p*20+k))[1][-20:].mean(0) for k in range(N)]))
    S=[like(q) for q in P];iu=np.triu_indices(N,1)
    X=np.abs((P[0]/np.linalg.norm(P[0],axis=1,keepdims=True)*(P[1]/np.linalg.norm(P[1],axis=1,keepdims=True)).conj()).sum(1))
    r_=np.random.default_rng(0);nul=np.mean([abs(np.exp(1j*r_.uniform(0,6.283,A)).mean()) for _ in range(5000)])
    print('likeness of the patterns themselves %.2f (chance %.2f)'%(X.mean(),nul),' correlation of relations %.2f'%np.corrcoef(S[0][iu],S[1][iu])[0,1])
    out['S0'],out['S1'],out['X']=S[0][iu],S[1][iu],X
    np.savez('co.npz',**out)
