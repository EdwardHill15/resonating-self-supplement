"""Figures 9.1 and 9.2 of the book and Simulation S4, and schematic drawings. Edward F. Hillenaar, 2026.
Run simulation.py 1 2 3 first. Needs Source Serif 4."""
import numpy as np, matplotlib, glob, os; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.colors import LinearSegmentedColormap
for f in glob.glob(os.path.expanduser('~/.fonts/SourceSerif4*.ttf')): fm.fontManager.addfont(f)
INK='#1E2647'; GOLD='#8A6A2E'; LG='#D9C9A6'; PALE='#EEF0F5'; BLUE='#4A6FA5'; GR='#8C90A0'; W=5.43
plt.rcParams.update({'font.family':'Source Serif 4','font.size':8.5,'text.color':INK,'axes.edgecolor':INK,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'xtick.labelsize':7.5,'ytick.labelsize':7.5,'axes.labelsize':8.5,'axes.linewidth':.8,'xtick.major.size':2.5,'ytick.major.size':2.5})
def clean(ax): ax.spines[['top','right']].set_visible(False)
def head(ax,s): ax.set_title(s,loc='left',fontsize=8.5,weight='bold',pad=4)
from simulation import KC,G,measures
# ---------------- 12.1
d=np.load('onset.npz'); fig=plt.figure(figsize=(W,4.6)); t=np.linspace(0,2*np.pi,300)
for i,(th,z,nm) in enumerate(zip(d['th'],d['z'],('below the threshold','just above it','well above it'))):
    ax=fig.add_axes([.055+.318*i,.60,.27,.33]); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.25,1.25); ax.set_ylim(-1.25,1.25)
    rot=np.exp(1j*(np.pi/3-np.angle(z))); p=np.exp(1j*th)*rot; z=z*rot; g=np.random.default_rng(1); q=1+g.normal(0,.035,len(th))
    ax.plot(np.cos(t),np.sin(t),color=GR,lw=.6); ax.scatter(p.real*q,p.imag*q,s=5,c=BLUE,alpha=.55,lw=0)
    if abs(z)>.05: ax.annotate('',(z.real,z.imag),(0,0),arrowprops=dict(arrowstyle='-|>',color=GOLD,lw=2.2,mutation_scale=11,shrinkA=0,shrinkB=0)); ax.plot(0,0,'o',color=GOLD,ms=2.5 if abs(z)>.05 else 5)
    ax.set_title(nm,fontsize=8.5,weight='bold',pad=1); ax.text(0,-1.42,'coherence %.2f'%abs(z),ha='center',fontsize=8,style='italic')
ax=fig.add_axes([.1,.095,.86,.375]); clean(ax); x=np.linspace(1,4.1,400); ax.axvspan(0,1,color=PALE,lw=0); ax.axvline(1,color=GR,ls=':',lw=1)
ax.plot(np.r_[0,1,x],np.r_[0,0,np.sqrt(1-1/x)],color=INK,lw=1.6); ax.plot(d['Ks']/KC,d['o'][:,0],'o',ms=4,mfc='white',mec=INK)
ax.set_xlim(0,4.1); ax.set_ylim(0,1); ax.set_xlabel('strength of the coupling, in multiples of the critical value',labelpad=2); ax.set_ylabel('coherence')
ax.text(.5,.55,'mutual influence,\nno pattern',ha='center',va='center',style='italic',fontsize=8); ax.text(1.06,.9,'critical coupling',fontsize=8,color='#6B7080',style='italic')
ax.text(2.6,.42,'a pattern, more or less coherent',ha='center',style='italic',fontsize=8)
fig.savefig('book_fig_9_1_threshold.png',dpi=300,facecolor='white')
# ---------------- 12.2
cyc=LinearSegmentedColormap.from_list('c',[INK,BLUE,'#C9D3E3','#E6D3A3',GOLD,'#4A3A3A',INK])
fig=plt.figure(figsize=(W,6.2)); T0,T1=500,2000
for i,(nm,h) in enumerate((('weak','A   Weak couplings: no pattern'),('patterns','B   Couplings that carry patterns: differentiated coherence'),('unison','C   A strong coupling that treats all areas alike: unison'))):
    ax=fig.add_axes([.085,.79-.205*i,.70,.155]); Z=np.load(f'net_{nm}.npz')['Z']; S=Z[T0:T1:5]; col=cyc((np.angle(S)/(2*np.pi))%1)[...,:3]; m=np.clip((abs(S)-.25)/.55,0,1)[...,None]; img=col*m+(1-m)
    ax.imshow(img.transpose(1,0,2),aspect='auto',interpolation='nearest',extent=[0,30,30,0]); ax.set_yticks([]); ax.set_ylabel('30 areas'); head(ax,h); ax.set_xticks([0,10,20,30])
    if i<2: ax.set_xticklabels([])
    else: ax.set_xlabel('time (arbitrary units)',labelpad=2)
    C,H=measures(Z[T0:T1]); b=fig.add_axes([.835,.79-.205*i,.13,.155]); b.bar([0,1],[C.mean(),H.mean()],color=[BLUE,GOLD],width=.62); b.set_ylim(0,1); b.set_xlim(-.5,1.5); b.set_xticks([0,1]); b.set_xticklabels(['C','H']); b.set_yticks([0,1]); clean(b)
    for k,v in enumerate((C.mean(),H.mean())): b.text(k,v+.03,'%.2f'%v,ha='center',fontsize=7.5)
ax=fig.add_axes([.1,.065,.865,.22]); d=np.load('sweep.npz'); ax.plot(d['us'],d['sw'][:,0],'-o',color=BLUE,ms=4,mfc='white',lw=1.5); ax.plot(d['us'],d['sw'][:,1],'-o',color=GOLD,ms=4,mfc='white',lw=1.5)
ax.set_xlim(-.2,10.2); ax.set_ylim(0,1.05); clean(ax); ax.set_xlabel('strength of the coupling that treats all areas alike',labelpad=2); head(ax,'D   More synchrony, less differentiation'); ax.text(6.2,.78,'coherence C',color=BLUE,fontsize=8.5,weight='bold'); ax.text(6.2,.09,'articulation H',color=GOLD,fontsize=8.5,weight='bold')
fig.savefig('S04_unison.png',dpi=300,facecolor='white')
# ---------------- 12.3
fig=plt.figure(figsize=(W,5.0)); x=np.linspace(0,.9995,2000)
for i,(b,h) in enumerate(((0,'A   Exhaustion only'),(5,'B   Exhaustion and self-support'))):
    ax=fig.add_axes([.095+.485*i,.475,.40,.465]); clean(ax); D=np.load(f'rel{b}.npz'); k=D['K']*(1-D['a'])/KC; r=D['r']; c=1/((1+b*x**2)*(1-x**2)); j=np.argmin(c) if b else 0
    ax.plot([0,1],[0,0],color=INK,lw=1.6); ax.plot([1,2.6],[0,0],color=INK,lw=1.2,ls=(0,(2,2)))
    ax.plot(c[j:],x[j:],color=INK,lw=1.6)
    if b: ax.plot(c[:j],x[:j],color=INK,lw=1.2,ls=(0,(2,2)))
    n=9000; ax.plot(np.convolve(k,np.ones(9)/9,'valid')[:n],np.convolve(r,np.ones(9)/9,'valid')[:n],color=GOLD,lw=1.1,alpha=.9); ax.plot(k[0],r[0],'o',color=GOLD,ms=4)
    ax.set_xlim(0,2.4); ax.set_ylim(-.03,1.04); head(ax,h); ax.set_xlabel('available coupling',labelpad=2)
    if i==0:
        ax.set_ylabel('coherence'); ax.plot(k[-3000:].mean(),r[-3000:].mean(),'o',color=GOLD,ms=8,mfc='white',mew=1.6,zorder=6); ax.annotate('comes to rest:\none pattern,\nno succession',(k[-3000:].mean()+.05,r[-3000:].mean()-.05),(1.36,.17),fontsize=8,style='italic',va='center',arrowprops=dict(arrowstyle='-',color=GR,lw=.7))
    else:
        for tx,xy,ro in (('is held',(1.15,1.0),0),('is let go',(.27,.30),0),('gathers',(.36,.06),0),('forms',(1.56,.42),0)): ax.text(*xy,tx,fontsize=8,style='italic',ha='center',va='center',color=GOLD,weight='bold')
D=np.load('rel5.npz'); r=D['r']; from simulation import turns
ax=fig.add_axes([.095,.085,.885,.225]); clean(ax); tt=np.arange(len(r))*.01; ev=turns(r); off=[0]+[i for i,q in ev if q==0]
for n,(p,q) in enumerate(zip(off,off[1:]),1):
    on=[i for i,w in ev if w==1 and p<=i<q][0]; ax.fill_between(tt[p:on],0,r[p:on],color=PALE,lw=0); ax.fill_between(tt[on:q],0,r[on:q],color=LG,lw=0); ax.plot([tt[q]]*2,[0,1.06],color=INK,lw=.7,ls=(0,(2,2)))
    ax.annotate('',(tt[p],1.12),(tt[q],1.12),arrowprops=dict(arrowstyle='<|-|>',color=INK,lw=.7,mutation_scale=5,shrinkA=0,shrinkB=0)); ax.text((tt[p]+tt[q])/2,1.15,str(n),ha='center',va='bottom',fontsize=8)
ax.plot(tt[:off[-1]],r[:off[-1]],color=INK,lw=.9); ax.set_xlim(0,tt[off[-1]]); ax.set_ylim(0,1.33); ax.set_yticks([0,.5,1]); ax.set_xlabel('clock time (arbitrary units)',labelpad=2); ax.set_ylabel('coherence'); head(ax,'C   The turns of B, laid out on a clock')
fig.savefig('book_fig_9_2_release.png',dpi=300,facecolor='white')
