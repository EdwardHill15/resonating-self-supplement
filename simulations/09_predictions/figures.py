"""Simulations S14 to S17, and schematic drawings. Edward F. Hillenaar, 2026.
Run simulation.py first. Needs Source Serif 4."""
import numpy as np, matplotlib, glob, os; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch
for f in glob.glob(os.path.expanduser('~/.fonts/SourceSerif4*.ttf')): fm.fontManager.addfont(f)
INK='#1E2647'; GOLD='#8A6A2E'; LG='#D9C9A6'; BLUE='#4A6FA5'; LB='#C9D6E8'; GR='#8C90A0'; W=5.43
plt.rcParams.update({'font.family':'Source Serif 4','font.size':8.5,'text.color':INK,'axes.edgecolor':INK,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'xtick.labelsize':7.5,'ytick.labelsize':7.5,'axes.linewidth':.8,'xtick.major.size':2.5,'ytick.major.size':2.5})
d=np.load('pred.npz')
def head(ax,s): ax.set_title(s,loc='left',fontsize=8.5,weight='bold',pad=4)
def off(ax): ax.spines[['top','right']].set_visible(False)
g=np.random.default_rng(3)
# ---- 17.1 same averages, different worlds
fig=plt.figure(figsize=(W,3.9)); S=d['S']
for i,(k,h,c) in enumerate(((None,'A   The averages',INK),('C','B   Graded, no leap',BLUE),('B','C   All or none',GR),('A','D   A leap, then degrees',GOLD))):
    ax=fig.add_axes([.085+.485*(i%2),.61-.485*(i//2),.42,.33]); off(ax); head(ax,h); ax.set_xlim(.48,1.62); ax.set_ylim(-.12,1.12); ax.set_yticks([0,.5,1])
    if k is None:
        for q,c2,ls,lw in (('C',BLUE,'-',3.6),('B',GR,'-',2),('A',GOLD,(0,(3,2)),1.2)): ax.plot(S,d[q].mean(1),color=c2,ls=ls,lw=lw)
        ax.text(1.02,.18,'three lines,\none on top of\nthe other',fontsize=8,va='center')
    else:
        X=d[k]
        for s,x in zip(S,X): ax.scatter(s+.032*(g.random(110)-.5)*2,x[:110],s=2.2,color=c,lw=0,alpha=.75)
    if i%2==0: ax.set_ylabel('coherence',labelpad=2)
    else: ax.set_yticklabels([])
    if i>1: ax.set_xlabel('strength of the drive',labelpad=2)
    else: ax.set_xticklabels([])
fig.savefig('S14_worlds.png',dpi=300,facecolor='white')
# ---- 17.2 hysteresis
fig=plt.figure(figsize=(W,2.35)); K=d['K']
ax=fig.add_axes([.085,.19,.40,.685]); off(ax); head(ax,'A   Appearing and disappearing')
ax.plot(K,d['up2'],color=INK,lw=1.5); ax.plot(K,d['down2'],color=GOLD,lw=1.5); ax.set_xlim(.75,1.25); ax.set_ylim(0,.9); ax.set_yticks([0,.4,.8]); ax.set_xticks([.8,1,1.2]); ax.set_xlabel('strength of the drive',labelpad=2); ax.set_ylabel('coherence',labelpad=2)
ax.text(1.07,.22,'rising',color=INK,fontsize=8); ax.text(.765,.66,'falling',color=GOLD,fontsize=8)
ax.annotate('',(1.045,.44),(1.045,.2),arrowprops=dict(arrowstyle='-|>',color=INK,lw=1,mutation_scale=8)); ax.annotate('',(.862,.18),(.862,.44),arrowprops=dict(arrowstyle='-|>',color=GOLD,lw=1,mutation_scale=8))
ax=fig.add_axes([.60,.19,.37,.685]); off(ax); head(ax,'B   Two measurements, one curve'); x=d['least']; y=1-d['fold']; ax.plot(x,y,color=INK,lw=1.6); ax.set_xlim(0,.75); ax.set_ylim(0,1); ax.set_xticks([0,.25,.5,.75]); ax.set_yticks([0,.5,1]); ax.set_xlabel('least coherence of a held pattern',labelpad=2); ax.set_ylabel('width of the loop',labelpad=2)
for b in (2,5): 
    xx=np.sqrt((b-1)/(2*b)); yy=1-4*b/(b+1)**2; ax.scatter([xx],[yy],s=26,color=GOLD,zorder=5)
    ax.text(xx-.03,yy+(.03 if b==5 else .05),'as in panel A' if b==2 else 'as in Figure 9.2',ha='right',fontsize=8)
fig.savefig('S15_hysteresis.png',dpi=300,facecolor='white')
# ---- 17.3 thickness
fig=plt.figure(figsize=(W,2.3)); ks=d['ks']; ax=fig.add_axes([.085,.195,.50,.77]); off(ax)
for T,c,n,dx in ((d['T0'],INK,'from disorder',0),(d['T1'],GOLD,'after a percept that resembles it',0)):
    m,a,b_=np.percentile(T,[50,25,75],axis=1); lo,hi=np.percentile(T,[5,95],axis=1); ax.fill_between(ks,lo,hi,color=c,alpha=.13,lw=0); ax.fill_between(ks,a,b_,color=c,alpha=.28,lw=0); ax.plot(ks,m,color=c,lw=1.6)
ax.set_xlim(1.05,2.6); ax.set_ylim(0,42); ax.set_xlabel('strength of the drive (multiples of the critical value)',labelpad=2); ax.set_ylabel('time to form',labelpad=2); ax.text(1.5,17,'from disorder',fontsize=8); ax.annotate('',(1.3,10.5),(1.49,16.8),arrowprops=dict(arrowstyle='-',color=INK,lw=.6)); ax.text(1.75,9,'after a pattern that\nresembles it',fontsize=8,color=GOLD,va='center'); ax.annotate('',(1.52,2.1),(1.74,8),arrowprops=dict(arrowstyle='-',color=GOLD,lw=.6))
for i,(j,h) in enumerate(((1,'near the threshold'),(5,'well above it'))):
    ax=fig.add_axes([.66,.645-.45*i,.325,.265]); ax.spines[['top','right','left']].set_visible(False); ax.set_yticks([]); ax.hist(d['T0'][j],bins=np.linspace(0,60,61),color=INK if i==0 else BLUE,lw=0); ax.set_xlim(0,60); ax.set_title(h,loc='left',fontsize=8,pad=2)
    if i: ax.set_xlabel('time to form',labelpad=1)
    else: ax.set_xticklabels([])
fig.savefig('S16_forming.png',dpi=300,facecolor='white')
# ---- 17.4 sleep
fig=plt.figure(figsize=(W,2.4)); N=d['N']; P=d['P']; ax=fig.add_axes([.085,.185,.72,.775]); off(ax)
for p,c,n in zip(P,(GR,BLUE,INK,GOLD),('60','65','70','80')):
    sm=np.convolve(np.pad(p,(6,6),'edge'),np.ones(13)/13,'valid'); ax.plot(N,p,color=c,lw=.6,alpha=.45); ax.plot(N,sm,color=c,lw=1.6)
for x,y,n,c in ((206,.80,'right in 60%',"#6B7080"),(112,.84,'65%',BLUE),(57,.835,'70%',INK),(13,.985,'80%',GOLD)): ax.text(x,y,n,fontsize=8,color=c,va='center')
ax.axvline(54,color=INK,lw=.8,ls=(0,(2,2))); ax.text(58,.06,'the test of 2020: 54 awakenings',fontsize=8); ax.set_xlim(10,300); ax.set_ylim(0,1.03); ax.set_yticks([0,.5,1]); ax.set_xlabel('number of awakenings',labelpad=2); ax.set_ylabel('chance that the test succeeds',labelpad=2)
fig.savefig('S17_sleep.png',dpi=300,facecolor='white')
# ---- 17.5 what falls
fig=plt.figure(figsize=(W,3.75)); ax=fig.add_axes([0,0,1,1]); ax.axis('off'); ax.set_xlim(0,100); ax.set_ylim(0,69)
def box(x,y,w,h,t,fc,ec=INK,col=INK,fs=8.2): 
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=1.1',fc=fc,ec=ec,lw=.9)); ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,color=col,linespacing=1.25)
ax.text(1,66.2,'If this is found ...',weight='bold',fontsize=8.8); ax.text(58,66.2,'... this has to be given up',weight='bold',fontsize=8.8)
F=[('How an image is held makes\nno difference',0),('No relation to a loop where thoughts\nare one\'s own',1),('Phase has no part in perceiving',2),('Experience fades without a leap;\nno holding on',3),('Percepts lasting as a clock would have it',3),('A complete turn, not experienced;\nexperience without a turn',4)]
C=[('the clinical account','Chapter 11'),('what makes an experience mine','Chapter 11'),('phase as the relation that is held','Chapter 9'),('the percept as a completed unit','Chapter 9, axiom II'),('the identity','Chapter 10')]
yF=[55.5,46,36.5,27,17.5,8]; yC=[55.5,46,36.5,22.25,8]
for y,(t,k) in zip(yF,F):
    box(1,y,44,7.6,t,'white'); ax.annotate('',(57.4,yC[k]+3.8),(45.6,y+3.8),arrowprops=dict(arrowstyle='-|>',color=GOLD,lw=1.1,mutation_scale=9,shrinkA=0,shrinkB=0))
sh=['#F6F1E6','#EFE6D2',LG,'#C6B283',GOLD]
for y,(t,s),c in zip(yC,C,sh): box(58,y,41,7.6,t+'\n'+s,c,col='white' if c==GOLD else INK,fs=7.9)
ax.text(78.5,3.4,'The neutral ground is argued for, not predicted.',ha='center',fontsize=7.6,style='italic'); 
fig.savefig('schematic_falls.png',dpi=300,facecolor='white')
