"""Simulations S12 and S13, and schematic drawings. Edward F. Hillenaar, 2026.
Run simulation.py first. Needs Source Serif 4."""
import numpy as np, matplotlib, glob, os; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.colors import ListedColormap
for f in glob.glob(os.path.expanduser('~/.fonts/SourceSerif4*.ttf')): fm.fontManager.addfont(f)
INK='#1E2647'; GOLD='#8A6A2E'; LG='#D9C9A6'; BLUE='#4A6FA5'; LB='#C9D6E8'; GR='#8C90A0'; W=5.43
plt.rcParams.update({'font.family':'Source Serif 4','font.size':8.5,'text.color':INK,'axes.edgecolor':INK,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'xtick.labelsize':7.5,'ytick.labelsize':7.5,'axes.linewidth':.8,'xtick.major.size':2.5,'ytick.major.size':2.5})
d=np.load('suf.npz')
def head(ax,s): ax.set_title(s,loc='left',fontsize=8.5,weight='bold',pad=4)
# ---- 16.1
R=d['R']; fig=plt.figure(figsize=(W,2.5)); ax=fig.add_axes([.095,.175,.70,.78]); x=np.arange(24)*100+50-215; m=R.mean(1); se=R.std(1)/np.sqrt(R.shape[1])
s=x>100
for g,(c,n) in enumerate(((BLUE,'not taken up'),(GR,'taken up a little'),(GOLD,'taken up strongly'))):
    ax.fill_between(x[s],m[g][s]-se[g][s],m[g][s]+se[g][s],color=c,alpha=.18,lw=0); ax.plot(x[s],m[g][s],color=c,lw=1.6); ax.text(x[-1]+40,m[g][-3:].mean(),n,color=c if g!=1 else '#6B7080',va='center',fontsize=8)
ax.axvspan(-60,0,color=INK,lw=0,alpha=.85); ax.text(25,12.4,'the event',fontsize=8,va='center'); ax.set_ylim(0,14); ax.set_xlim(-120,x[-1]); ax.spines[['top','right']].set_visible(False); ax.set_xlabel('turns after the event',labelpad=1); ax.set_ylabel('returns per hundred turns',labelpad=2); ax.set_xticks([0,500,1000,1500,2000])
fig.savefig('S12_two_darts.png',dpi=300,facecolor='white')
# ---- 16.2
fig=plt.figure(figsize=(W,2.05)); u=np.linspace(0,1,500); C=[.18,.5,.82]; n=['the victim','the achiever','the failure']
def land(dep): return .75-sum(q*np.exp(-((u-c)/.085)**2) for q,c in zip(dep,C))
for i,(dep,h) in enumerate((((.5,.56,.62),'A   Another self'),((.12,.15,.17),'B   The same selves, less deep'))):
    ax=fig.add_axes([.01+.505*i,.03,.475,.84]); y=land(dep); ax.fill_between(u,-.05,y,color=LG,lw=0); ax.plot(u,y,color=GOLD,lw=1.5); ax.set_xlim(0,1); ax.set_ylim(-.05,1.12); ax.axis('off'); head(ax,h)
    for c,q in zip(C,n): ax.text(c,.005,q,ha='center',fontsize=8)
    f=lambda v:np.interp(v,u,y)
    if i==0:
        ax.scatter([C[1]],[f(C[1])+.05],s=70,color=INK,zorder=5); ax.scatter([C[2]],[f(C[2])+.05],s=70,fc='white',ec=INK,lw=1,zorder=5); ax.annotate('',(C[2],f(C[2])+.13),(C[1],f(C[1])+.13),arrowprops=dict(arrowstyle='-|>',color=INK,lw=1,mutation_scale=8,connectionstyle='arc3,rad=-1.9'))
    else:
        t=np.linspace(.08,.92,200); ax.plot(t,f(t)+.12,color=INK,lw=1,ls=(0,(3,2))); ax.annotate('',(.95,f(.95)+.12),(.915,f(.915)+.12),arrowprops=dict(arrowstyle='-|>',color=INK,lw=1,mutation_scale=8)); ax.scatter([.34],[f(.34)+.05],s=70,color=INK,zorder=5)
fig.savefig('schematic_depth.png',dpi=300,facecolor='white')
# ---- 16.3
fig=plt.figure(figsize=(W,3.75))
for i,(k,h,c) in enumerate((('A','A   Turning with what goes on',GOLD),('B','B   Stuck in one self',INK),('C','C   Stuck in several selves by turns',INK),('D','D   Coming apart',BLUE))):
    ax=fig.add_axes([.06+.485*(i%2),.60-.475*(i//2),.43,.345]); ax.imshow(d[k].T,aspect='auto',cmap=ListedColormap(['white',c]),interpolation='nearest',origin='lower',extent=(0,300,0,60)); head(ax,h); ax.set_yticks([]); ax.set_xticks([0,100,200,300]) 
    if i<2: ax.set_xticklabels([])
    else: ax.set_xlabel('turns',labelpad=0)
    if i%2==0: ax.set_ylabel('what takes part',labelpad=3)
fig.savefig('S13_four_ways.png',dpi=300,facecolor='white')
