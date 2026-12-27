"""Simulation S5, and schematic drawings. Edward F. Hillenaar, 2026.
Run simulation.py first. Needs Source Serif 4."""
import numpy as np, matplotlib, glob, os; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch
for f in glob.glob(os.path.expanduser('~/.fonts/SourceSerif4*.ttf')): fm.fontManager.addfont(f)
INK='#1E2647'; GOLD='#8A6A2E'; LG='#D9C9A6'; PALE='#EEF0F5'; BLUE='#4A6FA5'; GR='#8C90A0'; W=5.43
plt.rcParams.update({'font.family':'Source Serif 4','font.size':8.5,'text.color':INK,'axes.edgecolor':INK,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'xtick.labelsize':7.5,'ytick.labelsize':7.5,'axes.linewidth':.8,'xtick.major.size':2.5,'ytick.major.size':2.5})
def head(ax,s): ax.set_title(s,loc='left',fontsize=8.5,weight='bold',pad=4)
def arrow(ax,a,b,**k): ax.annotate('',b,a,arrowprops=dict(arrowstyle='-|>',color=k.pop('color',INK),lw=k.pop('lw',1.1),mutation_scale=9,shrinkA=0,shrinkB=0,**k))
# ---------------- 13.2
fig=plt.figure(figsize=(W,3.55)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,100); ax.set_ylim(0,65.4); ax.axis('off')
def stroke(x0,w,y,h,c,fc):
    u=np.linspace(0,1,200); g=np.clip(1/(1+np.exp(-(u-.30)*28)),0,1)*np.clip(1/(1+np.exp((u-.93)*70)),0,1); g=g*(1-.18*u); ax.fill_between(x0+w*u,y,y+h*g,color=fc,lw=0); ax.plot(x0+w*u,y+h*g,color=c,lw=1.5)
ax.text(3,61,'In experience',weight='bold'); ax.text(3,31.3,'As described',weight='bold')
for x,t,c,fc in((8,'a phrase of music is heard',GOLD,LG),(66,'a trace on a screen is seen',BLUE,'#C9D6E8')):
    stroke(x,26,41,13,c,fc); ax.text(x+13,56.3,t,ha='center',style='italic')
    ax.add_patch(FancyBboxPatch((x,16.6),26,11,boxstyle='round,pad=.2,rounding_size=1.2',fc='white',ec=c,lw=1.1)); ax.text(x+13,22.1,'one turn of\ncoupled rhythms',ha='center',va='center',fontsize=8)
    for d in(-.7,.7): ax.plot([x+13+d]*2,[30.2,38.4],color=c,lw=1.3)
    ax.text(x+15.4,34.3,'is',va='center',weight='bold',color=c)
arrow(ax,(36.5,22.1),(64,22.1)); ax.text(50.2,24.2,'electrodes, amplifier,\nscreen, eye',ha='center',va='bottom',fontsize=8); ax.text(50.2,19.9,'causes, and takes time',ha='center',va='top',fontsize=8,style='italic')
ax.plot([38,62],[47.5,47.5],color=GR,lw=1.1,ls=(0,(3,2.5))); ax.text(50,49,'two percepts,\ncorrelated',ha='center',va='bottom',fontsize=8)
arrow(ax,(6,8.2),(95,8.2),color=GR,lw=.9); ax.text(95,4.6,'clock time',ha='right',fontsize=8,color='#6B7080')
for x in(8,34,66,92): ax.plot([x,x],[7.3,9.1],color=GR,lw=.9)
fig.savefig('book_fig_10_1_autocerebroscope.png',dpi=300,facecolor='white')
# ---------------- 13.1
rows=[('It sets in; either it is there or it is not','A change of regime at a critical coupling','f'),
('It takes time, and never a fixed time','Forming and holding take time and vary','f'),
('It ends and gives way to the next','Release, once a pattern supports itself','f'),
('It bears on what is experienced next','The next turn starts from what is left','f'),
('It is one','Coherence is a property of the whole','f'),
('Many things are held together in it','Phase relations that differ and are kept','c'),
('It is more or less clear','More or less coherence above the threshold','c'),
('It is lost in dissolution and in uniformity','Articulation fails in both directions','c'),
('It is like some others and unlike the rest','Patterns lie nearer or farther apart','c'),
('It is mine','Nothing in a single turn','o'),
('It is like this','Its place among others, and not its quality','o')]
fig=plt.figure(figsize=(W,4.25)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,100); ax.set_ylim(0,len(rows)+2.0); ax.axis('off'); top=len(rows)+.62
ax.text(1,top+.45,'An experience',weight='bold'); ax.text(47,top+.45,'A turn of coupled rhythms',weight='bold'); ax.text(99,top+.45,'Status',weight='bold',ha='right'); ax.plot([0,100],[top+.12]*2,color=INK,lw=1)
C={'f':('follows',GOLD),'c':('fits',BLUE),'o':('open','#8A3B3B')}; y=top-.45
for i,(a,b,s) in enumerate(rows):
    if i and rows[i-1][2]!=s: ax.plot([0,100],[y+.5]*2,color=GR,lw=.6)
    ax.text(1,y,a,va='center',fontsize=8.2); ax.text(47,y,b,va='center',fontsize=8.2); ax.text(99,y,C[s][0],va='center',ha='right',color=C[s][1],weight='bold',fontsize=8.2); y-=1.02
ax.plot([0,100],[y+.5]*2,color=INK,lw=1)
fig.savefig('schematic_ledger.png',dpi=300,facecolor='white')
# ---------------- 13.3
d=np.load('qual.npz'); fig=plt.figure(figsize=(W,4.75))
for i,(k,h) in enumerate((('even','A   Evenly spaced inputs'),('uneven','B   Unevenly spaced inputs'))):
    ax=fig.add_axes([.02+.5*i,.44,.46,.50]); ax.set_aspect('equal'); ax.axis('off'); X=d[k+'_X']; X=X/np.abs(X).max()
    ax.plot(*np.r_[X,X[:1]].T,color=GR,lw=.8,zorder=1); ax.scatter(*X.T,s=165,c='white',ec=[GOLD,BLUE][i],lw=1.4,zorder=2)
    for n,(x,y) in enumerate(X,1): ax.text(x,y-.012,str(n),ha='center',va='center',fontsize=8,zorder=3)
    ax.set_xlim(-1.2,1.2); ax.set_ylim(-1.15,1.15); head(ax,h)
ax=fig.add_axes([.1,.1,.87,.24]); ax.spines[['top','right']].set_visible(False); k=np.arange(13)
ax.plot(k,np.r_[d['even_sh'],d['even_sh'][:1]],'-o',color=GOLD,ms=4,mfc='white',lw=1.5); ax.plot(k,np.r_[d['uneven_sh'],d['uneven_sh'][:1]],'-o',color=BLUE,ms=4,mfc='white',lw=1.5)
ax.set_xlim(-.2,12.2); ax.set_ylim(0,.75); ax.set_xticks(k); ax.set_xticklabels([str(i) for i in range(12)]+['0']); ax.set_yticks([0,.3,.6]); ax.set_ylabel('mismatch'); ax.set_xlabel('every pattern exchanged for the one so many places further on',labelpad=2); head(ax,'C   Can an exchange of all the patterns be noticed in the map?')
ax.text(6,.11,'map A',color=GOLD,weight='bold',ha='center'); ax.text(6,float(d['uneven_sh'][6])-.12,'map B',color=BLUE,weight='bold',ha='center')
fig.savefig('S05_map.png',dpi=300,facecolor='white')
