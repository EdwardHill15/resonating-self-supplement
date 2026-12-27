"""Simulations S6, S7 and S8, and schematic drawings. Edward F. Hillenaar, 2026.
Run simulation.py first. Needs Source Serif 4."""
import numpy as np, matplotlib, glob, os; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.colors import LinearSegmentedColormap,ListedColormap
for f in glob.glob(os.path.expanduser('~/.fonts/SourceSerif4*.ttf')): fm.fontManager.addfont(f)
INK='#1E2647'; GOLD='#8A6A2E'; LG='#D9C9A6'; PALE='#EEF0F5'; BLUE='#4A6FA5'; GR='#8C90A0'; W=5.43
plt.rcParams.update({'font.family':'Source Serif 4','font.size':8.5,'text.color':INK,'axes.edgecolor':INK,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'xtick.labelsize':7.5,'ytick.labelsize':7.5,'axes.linewidth':.8,'xtick.major.size':2.5,'ytick.major.size':2.5})
d=np.load('co.npz')
def head(ax,s): ax.set_title(s,loc='left',fontsize=8.5,weight='bold',pad=4)
# ---- 14.1
fig=plt.figure(figsize=(W,2.15)); cm=LinearSegmentedColormap.from_list('n',['white',LG,GOLD,INK])
for i,(k,h) in enumerate(zip('ABC',('A   Kept','B   Fed','C   Turning'))):
    ax=fig.add_axes([.075+.285*i,.205,.25,.25*W/2.15]); im=ax.imshow(d[k],vmin=0,vmax=1,cmap=cm,origin='lower',extent=(.5,20.5,.5,20.5)); head(ax,h)
    ax.set_xticks([1,10,20]); ax.set_yticks([1,10,20] if i==0 else []); ax.set_xlabel(['period','moment','turn'][i],labelpad=1)
    if i==0: ax.set_ylabel('period',labelpad=0)
    if i==1: ax.annotate('supply\nstops',(13.2,3.6),(8.2,3.6),ha='center',va='center',color='white',fontsize=7.5,arrowprops=dict(arrowstyle='-|>',color='white',lw=.8,mutation_scale=7))
c=fig.add_axes([.925,.205,.016,.25*W/2.15]); b=fig.colorbar(im,cax=c); b.set_ticks([0,.5,1]); b.outline.set_linewidth(.6); c.set_title('alike',fontsize=7.5,pad=4)
fig.savefig('S06_lasting.png',dpi=300,facecolor='white')
# ---- 14.2
fig=plt.figure(figsize=(W,3.75)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,100); ax.set_ylim(0,69); ax.axis('off')
col={'t':GOLD,'b':BLUE,'f':GR}; fc={'t':LG,'b':'#C9D6E8'}
ax.text(1,65.5,'Patterns that keep themselves',weight='bold'); ax.text(1,40.3,'Patterns that turn',weight='bold')
for y,k,n in((60.5,'f','a fossil, not yet found'),(55,'t','a table'),(49.5,'b','a bell')):
    ax.plot([25,98],[y,y],color=col[k],lw=4,solid_capstyle='butt'); ax.text(23.5,y,n,ha='right',va='center',color=col[k] if k!='f' else '#6B7080',weight='bold',fontsize=8)
Y={'one person':31,'another':20,'a third':9}; Yt={'t':55,'b':49.5}
def blob(x,w,y,k):
    u=np.linspace(0,1,160); g=1/(1+np.exp(-(u-.22)*30))*1/(1+np.exp((u-.93)*70)); g*=1-.15*u; h=6
    c=col.get(k,INK); ax.fill_between(x+w*u,y,y+h*g,color=fc.get(k,'white'),lw=0,zorder=3); ax.plot(x+w*u,y+h*g,color=c,lw=1.3,zorder=4,ls='-' if k!='d' else (0,(2,1.4))); ax.plot([x,x+w],[y,y],color=c,lw=.7,zorder=4)
rows={'one person':[(26,9,'t'),(36,11,'b'),(48,9,'t'),(58,12,'t'),(71,9,'b'),(81,14,'t')],
      'another':[(25,12,'b'),(38,8,'b'),(47,11,'t'),(59,9,'t'),(69,13,'b'),(83,10,'t')],
      'a third':[(27,13,'d'),(41,10,'d'),(52,12,'d'),(65,10,'d'),(76,8,'b'),(85,11,'t')]}
for n,y in Y.items():
    ax.text(23.5,y+2,n,ha='right',va='center',fontsize=8,weight='bold')
    for i,(x,w,k) in enumerate(rows[n]):
        blob(x,w,y,k)
        if k in Yt: ax.plot([x+w*.45]*2,[y+6.3,Yt[k]],color=col[k],lw=.7,alpha=.55,zorder=1)
        if i<len(rows[n])-1: ax.annotate('',(rows[n][i+1][0]+.6,y-1.4),(x+w-.6,y-1.4),arrowprops=dict(arrowstyle='-|>',color=INK,lw=.8,mutation_scale=6,shrinkA=0,shrinkB=0,connectionstyle='arc3,rad=.45'))
ax.text(45.5,3.6,'dreaming',ha='center',style='italic',fontsize=8); ax.text(86,3.6,'awake',ha='center',style='italic',fontsize=8)
fig.savefig('schematic_thing_person.png',dpi=300,facecolor='white')
# ---- 14.3
fig=plt.figure(figsize=(W,3.1))
for i,(p,h) in enumerate((('f','A   Three strongly coupled places'),('b','B   Two of them joined'))):
    ax=fig.add_axes([.115+.475*i,.52,.40,.40]); x=d[p+'x']; ax.fill_between(x,0,d[p+'R'],color=LG,lw=0); ax.plot(x,d[p+'R'],color=GOLD,lw=1.4); ax.plot(x,d[p+'K']/d[p+'K'].max()*.95,color=INK,lw=.9,ls=(0,(3,2)))
    ax.set_xlim(0,1); ax.set_ylim(0,1.05); ax.set_xticks([.2,.5,.8]); ax.set_xticklabels(['1','2','3']); ax.set_yticks([0,.5,1]); ax.spines[['top','right']].set_visible(False); head(ax,h)
    if i==0: ax.set_ylabel('coherence')
    else: ax.set_yticklabels([])
    if i==0: ax.text(.35,.84,'coupling',fontsize=7.5,ha='center')
    ax=fig.add_axes([.115+.475*i,.13,.40,.25]); P=d[p+'p']; r=np.random.default_rng(1)
    for j in range(3): ax.scatter(P[:,j],2-j+r.uniform(-.16,.16,len(P)),s=16,fc='white',ec=BLUE,lw=1)
    ax.set_xlim(-.03,1.03); ax.set_ylim(-.5,2.5); ax.set_yticks([2,1,0]); ax.set_yticklabels(['1 and 2','2 and 3','1 and 3'] if i==0 else []); ax.spines[['top','right']].set_visible(False); ax.set_xticks([0,.5,1]); ax.set_xlabel('a relation of phase is kept',labelpad=1)
fig.savefig('S07_one_field.png',dpi=300,facecolor='white')
# ---- 14.4
fig=plt.figure(figsize=(W,4.3)); cols=[plt.get_cmap('twilight_shifted')(v) for v in np.linspace(.06,.94,12)]; cmap=ListedColormap(['white']+cols)
seq=d['seq']; L=len(d['wake0'])
for i,(nm,h) in enumerate((('wake','A   Both in the same surroundings, awake'),('sleep','B   Both in the same surroundings, asleep and dreaming'))):
    R=[np.repeat(seq,L//len(seq)),d[nm+'0'],d[nm+'1']]
    for j,(v,n) in enumerate(zip(R,('surroundings','one person','another'))):
        ax=fig.add_axes([.17,.955-.275*i-.068*j-.052,.81,.052]); ax.imshow(np.asarray(v)[None]+1,aspect='auto',cmap=cmap,vmin=0,vmax=12,interpolation='nearest'); ax.set_xticks([]); ax.set_yticks([0]); ax.set_yticklabels([n],fontsize=8); ax.tick_params(length=0)
        for s in ax.spines.values(): s.set_linewidth(.5)
        if j==0: head(ax,h)
ax=fig.add_axes([.095,.095,.37,.27]); ax.spines[['top','right']].set_visible(False); ag=d['ag']
for a,v in zip(d['al'],ag): ax.scatter([a]*5,v,s=9,fc='white',ec=GR,lw=.8,zorder=2)
ax.plot(d['al'],ag.mean(1),color=GOLD,lw=1.6); ax.axhline(1/12,color=INK,lw=.8,ls=(0,(3,2))); ax.text(3,.115,'chance',ha='right',fontsize=7.5)
ax.set_ylim(0,1.05); ax.set_yticks([0,.5,1]); ax.set_xlabel('strength of outer coupling',labelpad=1); ax.set_ylabel('same thing perceived'); head(ax,'C   Agreement')
ax=fig.add_axes([.61,.095,.37,.27]); ax.spines[['top','right']].set_visible(False); ax.plot([0,1],[0,1],color=GR,lw=.7); ax.scatter(d['S0'],d['S1'],s=13,fc=LG,ec=GOLD,lw=.9,zorder=3); ax.set_xlim(0,1);ax.set_ylim(0,1);ax.set_xticks([0,.5,1]);ax.set_yticks([0,.5,1]); ax.set_xlabel('likeness of two things for one',labelpad=1); ax.set_ylabel('for the other'); head(ax,'D   Relations')
fig.savefig('S08_shared.png',dpi=300,facecolor='white')
