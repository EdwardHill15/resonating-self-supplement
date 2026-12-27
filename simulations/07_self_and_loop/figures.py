"""Simulations S9, S10 and S11, and schematic drawings. Edward F. Hillenaar, 2026.
Run simulation.py first. Needs Source Serif 4."""
import numpy as np, matplotlib, glob, os; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Ellipse,Polygon
for f in glob.glob(os.path.expanduser('~/.fonts/SourceSerif4*.ttf')): fm.fontManager.addfont(f)
INK='#1E2647'; GOLD='#8A6A2E'; LG='#D9C9A6'; BLUE='#4A6FA5'; LB='#C9D6E8'; GR='#8C90A0'; W=5.43
plt.rcParams.update({'font.family':'Source Serif 4','font.size':8.5,'text.color':INK,'axes.edgecolor':INK,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'xtick.labelsize':7.5,'ytick.labelsize':7.5,'axes.linewidth':.8,'xtick.major.size':2.5,'ytick.major.size':2.5})
d=np.load('self.npz')
def head(ax,s): ax.set_title(s,loc='left',fontsize=8.5,weight='bold',pad=4)
# ---- 15.3, likeness
H=2.15; fig=plt.figure(figsize=(W,H)); cm=LinearSegmentedColormap.from_list('n',['white',LG,GOLD,INK])
for i,(k,h) in enumerate((('P','A   Percepts'),('L','B   The self-loop'),('S','C   The resonating self'))):
    ax=fig.add_axes([.075+.285*i,.205,.25,.25*W/H]); M=np.ones((60,60)) if k=='L' else d[k]
    im=ax.imshow(M,vmin=0,vmax=1,cmap=cm,origin='lower',extent=(0,1,0,1)); head(ax,h)
    ax.set_xticks([.03,.97]); ax.set_xticklabels(['early','late']); ax.set_yticks([.03,.97] if i==0 else []); 
    if i==0: ax.set_yticklabels(['early','late'],rotation=90,va='center')
    ax.set_xlabel('course of a life',labelpad=1)
c=fig.add_axes([.925,.205,.016,.25*W/H]); b=fig.colorbar(im,cax=c); b.set_ticks([0,.5,1]); b.outline.set_linewidth(.6); c.set_title('alike',fontsize=7.5,pad=4)
fig.savefig('S10_lasting_self.png',dpi=300,facecolor='white')
# ---- 15.1 one round of the loop
fig=plt.figure(figsize=(W,3.0)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,100); ax.set_ylim(0,55.2); ax.axis('off')
def blob(x,w,y,c,fc,h=7,ls='-'):
    u=np.linspace(0,1,160); g=1/(1+np.exp(-(u-.22)*30))/(1+np.exp((u-.93)*70))*(1-.15*u)
    ax.fill_between(x+w*u,y,y+h*g,color=fc,lw=0,zorder=3); ax.plot(x+w*u,y+h*g,color=c,lw=1.3,zorder=4,ls=ls); ax.plot([x,x+w],[y,y],color=c,lw=.7,zorder=4); return x+w*.55
own=[1,1,0,1,1,0,1]; xs=20+np.arange(7)*11.2
ax.text(17,37,'percepts',ha='right',va='center',weight='bold'); ax.text(17,22,'self-loop',ha='right',va='center',weight='bold',color=GOLD); ax.text(17,7,'resonating self',ha='right',va='center',weight='bold',color=BLUE)
t=np.linspace(0,7*2*np.pi,1600); X=20+t/(2*np.pi)*11.2+3.1*np.sin(t); Y=22-3.6*np.cos(t)
ax.plot(X,Y,color=GOLD,lw=1.4,zorder=3)
for i,x in enumerate(xs):
    m=blob(x,9.4,34,GOLD if own[i] else GR,LG if own[i] else 'white',ls='-' if own[i] else (0,(2,1.4)))
    if own[i]:
        ax.annotate('',(m,26.3),(m,33.2),arrowprops=dict(arrowstyle='<|-|>',color=GOLD,lw=.9,mutation_scale=6)); ax.annotate('',(m,10.9+.35*i),(m,17.6),arrowprops=dict(arrowstyle='-|>',color=BLUE,lw=.9,mutation_scale=6))
u=np.linspace(20,98,200); th=1.6+2.6*(u-20)/78; wob=.7*np.sin((u-20)/9); ax.fill_between(u,7+wob-th,7+wob+th,color=LB,lw=0); ax.plot(u,7+wob+th,color=BLUE,lw=1.2); ax.plot(u,7+wob-th,color=BLUE,lw=1.2)
ax.text(59,45.5,'taken up: "mine"',ha='center',color=GOLD,fontsize=8); ax.text(47.8,50.6,'not taken up: experienced, and nobody\'s',ha='center',color='#6B7080',fontsize=8)
for q in(2,5): ax.plot([xs[q]+5,xs[q]+5],[42,49.5 if q==2 else 49.5],color=GR,lw=.7)
ax.plot([xs[2]+5,xs[5]+5],[49.5,49.5],color=GR,lw=.7)
for q in(3,4): ax.plot([xs[q]+5]*2,[42,44.2],color=GOLD,lw=.7)
ax.plot([xs[3]+5,xs[4]+5],[44.2,44.2],color=GOLD,lw=.7)
fig.savefig('book_fig_11_1_loop.png',dpi=300,facecolor='white')
# ---- 15.2
fig=plt.figure(figsize=(W,2.3)); G=d['G'];cs=d['cs']
for i,(h,c,fc) in enumerate((('A   Is there a percept?',INK,LB),('B   Is it held by the loop?',GOLD,LG))):
    ax=fig.add_axes([.105+.48*i,.19,.40,.67]); r=np.random.default_rng(1)
    for j,x in enumerate(cs): ax.scatter(x+r.uniform(-.018,.018,24),G[j,:,i],s=7,color=fc,lw=0)
    ax.plot(cs,G[:,:,i].mean(1),color=c,lw=1.5); ax.set_ylim(0,1.05); ax.set_xlim(-.05,1.25); ax.set_yticks([0,.5,1]); ax.set_xticks([0,.4,.8,1.2]); ax.spines[['top','right']].set_visible(False); head(ax,h)
    ax.set_xlabel('coupling between percept and loop',labelpad=1); ax.set_ylabel(['coherence of the percept','constancy of relative phase'][i],labelpad=1)
fig.savefig('S09_mine.png',dpi=300,facecolor='white')
# ---- 15.4 cone over a life and three ways of losing
fig=plt.figure(figsize=(W,3.95)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,100); ax.set_ylim(0,72.7); ax.axis('off')
def cone(cx,y,w,h,c=GOLD,fc=LG,plane=True,lift=0,a=1.):
    ax.add_patch(Polygon([(cx,y+lift),(cx-w,y+lift+h),(cx+w,y+lift+h)],closed=True,fc=fc,ec=c,lw=1.1,alpha=a)); ax.add_patch(Ellipse((cx,y+lift+h),2*w,w*.42,fc='white',ec=c,lw=1.1,zorder=3)); ax.add_patch(Ellipse((cx,y+lift+h),2*w,w*.42,fc=fc,ec=c,lw=1.1,zorder=3,alpha=.55))
    if plane: ax.add_patch(Polygon([(cx-9,y-2.2),(cx+6,y-2.2),(cx+9,y+2.2),(cx-6,y+2.2)],closed=True,fc=LB,ec=BLUE,lw=.8,alpha=.8,zorder=0))
ax.text(1.5,69.3,'A   Growing: the cone in the course of a life',weight='bold')
for cx,w,h,n in((13,2.6,6,'a small child'),(36,5,12,'a child'),(61,7.6,17,'an adult'),(87,10,21.5,'late in life')):
    cone(cx,42.5,w,h); ax.text(cx,37.2,n,ha='center',fontsize=8)
for a,b in((18.5,28),(43.5,51),(71.5,76)): ax.annotate('',(b,46.5),(a,46.5),arrowprops=dict(arrowstyle='-|>',color=INK,lw=.8,mutation_scale=7))
ax.text(1.5,32.3,'B   Three ways of losing hold',weight='bold')
def ghost(cx,y,w,h): ax.plot([cx-w,cx,cx+w],[y+h,y,y+h],color=GR,lw=.8,ls=(0,(3,2))); ax.add_patch(Ellipse((cx,y+h),2*w,w*.42,fc='none',ec=GR,lw=.8,ls=(0,(3,2))))
ghost(18,8.5,9,18); cone(18,8.5,3.6,7.2); ax.text(18,2.3,'it narrows',ha='center',fontsize=8)
cx=50;y=8.5
ax.add_patch(Polygon([(cx,y),(cx-3.2,y+6.4),(cx+3.2,y+6.4)],closed=True,fc=LG,ec=GOLD,lw=1.1))
for dx,y0,h0,w0,w1 in((-2.6,y+8.6,4.2,3.6,5.5),(2.4,y+14.6,4.2,6,8)):
    ax.add_patch(Polygon([(cx+dx-w0,y0),(cx+dx-w1,y0+h0),(cx+dx+w1,y0+h0),(cx+dx+w0,y0)],closed=True,fc=LG,ec=GOLD,lw=1.1)); ax.add_patch(Ellipse((cx+dx,y0+h0),2*w1,w1*.36,fc='#EFE7D6',ec=GOLD,lw=1.1,zorder=3))
ax.add_patch(Polygon([(cx-9,y-2.2),(cx+6,y-2.2),(cx+9,y+2.2),(cx-6,y+2.2)],closed=True,fc=LB,ec=BLUE,lw=.8,alpha=.8,zorder=0)); ax.text(cx,2.3,'it comes apart',ha='center',fontsize=8)
cone(82,8.5,8,14.5,lift=5.2); ax.text(82,2.3,'it loses contact',ha='center',fontsize=8)
fig.savefig('schematic_cone.png',dpi=300,facecolor='white')
# ---- 15.5
B=d['B']; m,s=B.mean(0),B.std(0); fig=plt.figure(figsize=(W,2.35)); ax=fig.add_axes([.105,.20,.87,.70]); lab=['intact','habits left, nothing\ncarried over','nothing left\nfrom within']
for j,(c,fc,n) in enumerate(((GOLD,LG,'familiar surroundings'),(BLUE,LB,'strange surroundings'))):
    x=np.arange(3)+(j-.5)*.34; ax.bar(x,m[3*j:3*j+3],.31,color=fc,ec=c,lw=1.1,label=n); r=np.random.default_rng(2)
    for i in range(3): ax.scatter(x[i]+r.uniform(-.08,.08,len(B)),B[:,3*j+i],s=6,color=c,zorder=3,lw=0)
ax.axhline(0,color=INK,lw=.8); ax.set_xticks(range(3)); ax.set_xticklabels(lab,fontsize=8); ax.set_yticks([0,.5,1]); ax.set_ylabel('the person\'s own pattern',labelpad=1); ax.spines[['top','right','bottom']].set_visible(False); ax.tick_params(axis='x',length=0); ax.legend(frameon=False,fontsize=8,loc='upper right',handlelength=1.1)
fig.savefig('S11_supports.png',dpi=300,facecolor='white')
