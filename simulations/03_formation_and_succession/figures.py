"""Simulation S3, and schematic drawings. Edward F. Hillenaar, 2026.
Run simulation.py first. Needs Source Serif 4."""
import numpy as np, matplotlib, glob, os; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle
from matplotlib import font_manager as fm
for f in glob.glob(os.path.expanduser('~/.fonts/SourceSerif4*.ttf')): fm.fontManager.addfont(f)
plt.rcParams.update({'font.family':'Source Serif 4','font.size':9,'mathtext.fontset':'custom','mathtext.it':'Source Serif 4:italic','mathtext.rm':'Source Serif 4','text.color':'#1E2647','axes.edgecolor':'#1E2647'})
INK='#1E2647'; GOLD='#8A6A2E'; LG='#D9C9A6'; PALE='#EEF0F5'; IV='#F6F0E2'; BLUE='#4A6FA5'; GR='#8C90A0'; W=5.43
def arr(ax,a,b,c=INK,rad=0,lw=1.1,st='-|>',ms=8,z=6): ax.add_patch(FancyArrowPatch(a,b,connectionstyle=f'arc3,rad={rad}',arrowstyle=st,mutation_scale=ms,color=c,lw=lw,zorder=z,shrinkA=0,shrinkB=0))
def hump(a,b,h,y0=0,n=240,rise=.38):
    """one stroke: gathers, is held, is let go"""
    u=np.linspace(0,1,n); g=1/(1+np.exp(-(u-rise)/.055))*(1/(1+np.exp((u-.93)/.018))); g=(g-g[0])/(g.max()-g[0]); return a+u*(b-a),y0+h*np.clip(g,0,None)
# ---------------- 11.1
fig,ax=plt.subplots(figsize=(W,3.55)); fig.subplots_adjust(0,0,1,1); ax.set_xlim(0,11); ax.set_ylim(.55,7.65); ax.axis('off')
ax.text(.1,7.3,'stimuli',color=BLUE,fontsize=8.5,weight='bold',va='center')
for k in range(13): ax.add_patch(Rectangle((1.55+.52*k,7.0),.13,.6,fc=BLUE,ec='none'))
rng=np.random.default_rng(2); x=np.linspace(1.6,10.9,1400)
for q in range(8):
    f=rng.uniform(4,10); e=.09*np.clip((x-1.6)/.8,0,1); ax.plot(x,4.05+.095*q+e*np.sin(f*x+rng.uniform(0,6)),color=BLUE if q%2 else GOLD,lw=.6,alpha=.6)
ax.text(.1,4.4,'subliminal\nresonance',fontsize=8.5,weight='bold',va='center')
B=[3.35,4.35,5.75,6.8,8.45,9.4,10.75]; H=[.95,1.15,1.0,1.2,.95,1.1]
for i,(a,b) in enumerate(zip(B,B[1:])):
    X,Y=hump(a,b,H[i],4.95); ax.fill_between(X,4.95,Y,color=LG,lw=0,zorder=3); ax.plot(X,Y,color=INK,lw=1.2,zorder=4)
ax.text(.1,5.4,'percepts',fontsize=8.5,weight='bold',va='center')
for b in B: ax.plot([b,b],[4.0,4.95],color=INK,lw=.7,ls=(0,(2,2)),zorder=5)
arr(ax,(1.6,6.55),(3.95,6.55),BLUE,st='<|-|>'); ax.text(2.75,6.64,'delay',color=BLUE,ha='center',va='bottom',fontsize=8.5,style='italic'); ax.plot([1.6,1.6],[6.4,7.0],color=BLUE,lw=.7); ax.plot([3.95,3.95],[6.05,6.7],color=BLUE,lw=.7)
arr(ax,(6.8,3.72),(8.45,3.72),INK,st='<|-|>'); ax.text(7.62,3.6,'thickness',ha='center',va='top',fontsize=8.5,style='italic')
arr(ax,(3.35,3.72),(4.35,3.72),INK,st='<|-|>'); ax.text(3.85,3.6,'thickness',ha='center',va='top',fontsize=8.5,style='italic')
# the present: fading backwards
n=220; xs=np.linspace(4.0,10.75,n+1)
for i in range(n): ax.add_patch(Rectangle((xs[i],2.1),xs[i+1]-xs[i]+.01,.62,fc=GOLD,ec='none',alpha=.55*(i/n)**1.5,zorder=2))
ax.text(.1,2.41,'the present in which\na phrase is heard',ha='left',va='center',fontsize=8.5,weight='bold',color=GOLD,zorder=5); arr(ax,(10.6,2.41),(4.2,2.41),INK)
ax.plot([1.6,10.9],[1.35,1.35],color=GR,lw=1)
for k in range(47): ax.plot([1.6+.2*k]*2,[1.35,1.35+(.24 if k%5==0 else .13)],color=GR,lw=.8)
ax.text(.1,1.42,'clock',fontsize=8.5,weight='bold',va='center',color='#6B7080'); ax.text(6.25,1.05,'measures all of them, marks the limits of none',ha='center',va='top',fontsize=8,color='#6B7080',style='italic')
fig.savefig('schematic_quantities.png',dpi=300,facecolor='white')
# ---------------- 11.2
from simulation import form_theory,KC,DT,N
F=np.load('form.npz'); Ks,q=F['Ks'],F['q']
fig,axs=plt.subplots(3,1,figsize=(W,5.7),gridspec_kw={'height_ratios':[1.5,1,1]}); fig.subplots_adjust(.095,.075,.97,.965,hspace=.55)
a=axs[0]; kk=np.linspace(1.3,7.3,500)*KC
a.plot(kk/KC,1e3*form_theory(kk,.83/np.sqrt(N)),color=INK,lw=1.5); a.plot(kk/KC,1e3*form_theory(kk,.15),color=GOLD,lw=1.5,ls=(0,(5,2)))
a.errorbar(Ks/KC,q[:,1],yerr=[q[:,1]-q[:,0],q[:,2]-q[:,1]],fmt='o',color=INK,ms=3.5,lw=1,mfc='white')
a.axvline(1,color=GR,ls=':',lw=1); a.axvspan(.4,1,color=PALE,lw=0); a.text(.7,410,'no\npattern\nforms',ha='center',va='center',fontsize=8,style='italic')
a.plot([3.3,3.75],[640,640],color=INK,lw=1.5); a.text(3.85,640,'starting from disorder (circles: simulated)',fontsize=8,va='center'); a.plot([3.3,3.75],[550,550],color=GOLD,lw=1.5,ls=(0,(5,2))); a.text(3.85,550,'starting from an inherited coherence',fontsize=8,va='center')
a.set_xlim(.4,7.3); a.set_ylim(0,820); a.set_xlabel('strength of the coupling, in multiples of the critical value',fontsize=8,labelpad=2); a.set_ylabel('time to form (ms)',fontsize=8)
a.set_title('A   Formation takes time',loc='left',fontsize=8.5,weight='bold',pad=4)
for i,(ax,h) in enumerate(zip(axs[1:],('B   Strong coupling, quick exhaustion','C   Weaker coupling, slower exhaustion'))):
    D=np.load(f'run{i}.npz'); R,st=D['R'],D['st']; t0=st[(st[:,0]>=4)][0,0]; t=np.arange(len(R))*DT-t0; T1=1.6
    ax.set_xlim(0,T1*1e3); ax.set_ylim(0,1.3)
    for p,f,r in st:
        p,f,r=p-t0,f-t0,r-t0
        if r<=0 or p>=T1: continue
        m=(t>=p)&(t<=f); ax.fill_between(t[m]*1e3,0,R[m],color=PALE,lw=0); m=(t>=f)&(t<=r); ax.fill_between(t[m]*1e3,0,R[m],color=LG,lw=0)
        ax.plot([r*1e3]*2,[0,1.0],color=INK,lw=.7,ls=(0,(2,2)))
        if r<=T1: ax.annotate('',(p*1e3,1.09),(r*1e3,1.09),arrowprops=dict(arrowstyle='<|-|>',color=INK,lw=.7,mutation_scale=5,shrinkA=0,shrinkB=0)); ax.text((p+r)*500,1.12,f'{(r-p)*1e3:.0f}',ha='center',va='bottom',fontsize=7)
    m=(t>=0)&(t<=T1); ax.plot(t[m]*1e3,R[m],color=INK,lw=1); ax.set_yticks([0,.5,1]); ax.set_ylabel('coherence',fontsize=8); ax.set_title(h,loc='left',fontsize=8.5,weight='bold',pad=4)
axs[-1].set_xlabel('clock time (ms)',fontsize=8,labelpad=2)
for ax in axs: ax.spines[['top','right']].set_visible(False); ax.tick_params(labelsize=7,length=2.5,color=INK,labelcolor=INK); ax.yaxis.label.set_color(INK); ax.xaxis.label.set_color(INK)
fig.savefig('S03_formation.png',dpi=300,facecolor='white')
# ---------------- 11.3
fig,ax=plt.subplots(figsize=(W,3.2)); fig.subplots_adjust(0,0,1,1); ax.set_xlim(0,11); ax.set_ylim(.3,6.7); ax.axis('off')
from matplotlib.patches import Ellipse, FancyBboxPatch
def perc(a,b,y0,y1,c): ax.add_patch(FancyBboxPatch((a,y0),b-a,y1-y0,boxstyle='round,pad=0,rounding_size=.32',fc=c,ec=INK,lw=1.1,zorder=3))
ys,yh=4.9,2.6; h=.9
S1=[(1.25,2.2),(2.45,3.35),(3.6,4.85)]; S2=[(7.35,8.3),(8.55,9.9)]; H1=[(1.25,1.8),(2.05,2.75),(3.0,3.6),(3.85,4.85)]; H2=[(7.35,7.95),(8.2,8.75),(9.0,9.9)]
for L,y,c in ((S1,ys,IV),(S2,ys,IV),(H1,yh,PALE),(H2,yh,PALE)):
    for a,b in L: perc(a,b,y,y+h,c)
    for (a,b),(d,e) in zip(L,L[1:]): arr(ax,(b,y+h/2),(d,y+h/2))
perc(5.35,6.85,yh,ys+h,'#E9DFC8'); ax.text(6.1,(yh+ys+h)/2,'the glass\nbreaks:\nseen and\nheard',ha='center',va='center',fontsize=8.5,zorder=5)
arr(ax,(4.85,ys+h/2),(5.35,ys+h/2)); arr(ax,(4.85,yh+h/2),(5.35,yh+h/2)); arr(ax,(6.85,ys+h/2),(7.35,ys+h/2)); arr(ax,(6.85,yh+h/2),(7.35,yh+h/2))
arr(ax,(9.9,ys+h/2),(10.6,ys+h/2)); arr(ax,(9.9,yh+h/2),(10.6,yh+h/2))
for (a,b),y in ((S1[1],ys),(H1[1],yh)): ax.add_patch(Ellipse(((a+b)/2,y+h/2),.36,.36,fc='none',ec=GOLD,lw=1.8,zorder=6))
ax.text(2.65,4.2,'not ordered with\nrespect to each other',ha='center',va='center',fontsize=8,color=GOLD,style='italic')
ax.text(.1,ys+h/2,'seeing',fontsize=8.5,weight='bold',va='center'); ax.text(.1,yh+h/2,'hearing',fontsize=8.5,weight='bold',va='center')
ax.text(3.05,6.3,'earlier',ha='center',fontsize=8.5,style='italic'); ax.text(8.6,6.3,'later',ha='center',fontsize=8.5,style='italic'); arr(ax,(3.7,6.38),(8.1,6.38),GR,lw=.9)
ax.plot([1.25,10.6],[1.35,1.35],color=GR,lw=1)
for k in range(48): ax.plot([1.25+.2*k]*2 if 1.25+.2*k<=10.6 else [10.6]*2,[1.35,1.35+(.24 if k%5==0 else .13)],color=GR,lw=.8)
ax.text(.1,1.42,'clock',fontsize=8.5,weight='bold',va='center',color='#6B7080'); ax.text(5.9,1.0,'dates every percept, and does not supply the order',ha='center',va='top',fontsize=8,color='#6B7080',style='italic')
fig.savefig('schematic_order.png',dpi=300,facecolor='white')
