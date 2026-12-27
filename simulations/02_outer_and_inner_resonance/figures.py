"""Simulation S2, and schematic drawings. Edward F. Hillenaar, 2026. Needs simulation.py and Source Serif 4."""
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Polygon, FancyBboxPatch, FancyArrowPatch
from matplotlib import font_manager as fm
import glob,os
for f in glob.glob(os.path.expanduser('~/.fonts/SourceSerif4*.ttf')): fm.fontManager.addfont(f)
plt.rcParams.update({'font.family':'Source Serif 4','font.size':9,'mathtext.fontset':'custom','mathtext.it':'Source Serif 4:italic','mathtext.rm':'Source Serif 4','text.color':'#1E2647','axes.edgecolor':'#1E2647'})
INK='#1E2647'; GOLD='#8A6A2E'; LG='#D9C9A6'; PALE='#EEF0F5'; BLUE='#4A6FA5'; GR='#8C90A0'
W=5.43   # inches = 13.8 cm
def arr(ax,a,b,c=INK,rad=0,lw=1.3,st='-|>',ls='-',z=5):
    ax.add_patch(FancyArrowPatch(a,b,connectionstyle=f'arc3,rad={rad}',arrowstyle=st,mutation_scale=10,color=c,lw=lw,ls=ls,zorder=z,shrinkA=0,shrinkB=0))
# ---------- 10.2 (cone)
fig,axs=plt.subplots(1,2,figsize=(W,3.75)); fig.subplots_adjust(0,0,1,1,.0,0)
for k,ax in enumerate(axs):
    ax.set_xlim(-2.75,2.75); ax.set_ylim(-1.75,5.85); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Polygon([(-2.35,-.75),(1.6,-.75),(2.35,.75),(-1.6,.75)],closed=True,fc=PALE,ec=INK,lw=.9))
    top=4.3; hw=1.65
    def sec(y,**kw): 
        w=hw*y/top; ax.add_patch(Ellipse((0,y),2*w,.36*w,**kw)); return w
    ax.add_patch(Polygon([(0,0),(-hw,top),(hw,top)],closed=True,fc='#F6F0E2',ec='none',zorder=1))
    ax.plot([-hw,0,hw],[top,0,top],color=INK,lw=1.2,zorder=3)
    sec(top,fc='#F6F0E2',ec=INK,lw=1.2,zorder=3)
    for y in (2.9,1.6): sec(y,fc='none',ec=INK,lw=.8,ls=(0,(4,2)),zorder=3)
    ax.plot(0,0,'o',color=INK,ms=4,zorder=6)
    ax.text(-2.7,5.6,['A   Bergson','B   Read by RTC'][k],fontsize=9.5,weight='bold',va='top')
ax=axs[0]
for x,y,s in ((-hw-.12,top,'A'),(hw+.12,top,'B'),(-1.24,2.9,"A′"),(1.24,2.9,"B′"),(-.76,1.6,"A″"),(.76,1.6,"B″")):
    ax.text(x,y,s,ha='right' if x<0 else 'left',va='center',style='italic')
ax.text(.16,-.12,'S',style='italic',va='top'); ax.text(1.75,.42,'P',style='italic',ha='center',va='center')
ax.text(0,top+.62,'the whole of the past',ha='center',fontsize=8)
ax.text(0,-.98,'the present: the body and\nits plane of action',ha='center',va='top',fontsize=8)
ax=axs[1]
# inner resonance: loops within the cone
t=np.linspace(0,2*np.pi,400)
for y,w in ((3.55,.98),(2.25,.58)):
    for q in range(3):
        r=1-.2*q; ax.plot(w*r*np.cos(t)*(1+.05*np.cos(9*t+q)),y+.2*w*r*np.sin(t)*(1+.05*np.cos(9*t+q))*1.6,color=GOLD,lw=.7,alpha=.85,zorder=4)
# outer resonance: waves on the plane arriving at S
for q in range(1,6):
    ax.add_patch(Ellipse((0,0),.62*q,.21*q,fc='none',ec=BLUE,lw=.9,alpha=1-.15*q,zorder=2))
ax.text(0,top+.62,'inner resonance prevails: dream',ha='center',fontsize=8,color=GOLD)
ax.text(0,-.98,'outer resonance prevails:\nalert perception',ha='center',va='top',fontsize=8,color=BLUE)
arr(ax,(2.05,3.95),(2.05,1.2),INK,st='<|-|>',lw=1)
ax.text(2.2,2.6,'coupling to surroundings, $a$',rotation=90,ha='left',va='center',fontsize=7)
ax.text(2.2,4.02,'weak',ha='center',va='bottom',fontsize=7.5); ax.text(2.2,1.1,'strong',ha='center',va='top',fontsize=7.5)
fig.savefig('schematic_cone.png',dpi=300,facecolor='white')
# ---------- 10.1 (model)
rng=np.random.default_rng(4)
fig,ax=plt.subplots(figsize=(W,5.0)); fig.subplots_adjust(0,0,1,1); ax.set_xlim(0,11); ax.set_ylim(0,10.1); ax.axis('off')
x=np.linspace(0,11,1200)
ax.add_patch(plt.Rectangle((.15,.15),10.7,1.75,fc=PALE,ec='none'))
for q in range(8):
    f=rng.uniform(1.4,4.2); y0=.38+.17*q
    m=(x>.2)&(x<10.8); ax.plot(x[m],y0+.07*np.sin(f*x[m]+rng.uniform(0,6)),color=BLUE,lw=.6,alpha=.45)
ax.text(.4,1.62,'V',fontsize=13,style='italic',weight='bold',va='center'); ax.text(.85,1.62,'the neutral field: becoming, not experienced',va='center',fontsize=8.5,bbox=dict(fc=PALE,ec='none',pad=1))
# one mediator
ax.add_patch(FancyBboxPatch((2.35,2.55),6.3,5.35,boxstyle='round,pad=0,rounding_size=.55',fc='#FCFAF4',ec=INK,lw=1.2))
ax.text(5.5,2.3,'one mediating process with two poles',ha='center',va='center',fontsize=8,style='italic')
thr=5.15
xx=np.linspace(2.6,8.4,1500)
hum=sum(h*np.exp(-((xx-c)/s)**2) for c,s,h in ((3.55,.5,2.0),(5.05,.56,2.45),(6.65,.46,2.15)))
base=4.62+hum-.12*np.cos(3*xx)*np.exp(-hum)
ax.fill_between(xx,thr,base,where=base>thr,color=LG,lw=0,zorder=3); ax.plot(xx,base,color=INK,lw=1.4,zorder=4)
ax.plot([2.55,8.45],[thr,thr],color=GOLD,ls=(0,(5,3)),lw=1.1,zorder=4)
ax.text(8.38,thr+.1,'threshold',color=GOLD,fontsize=7,ha='right',va='bottom',zorder=6)
for c,s in ((3.55,r'$P_{n-1}$'),(5.05,r'$P_{n}$'),(6.65,r'$P_{n+1}$')): ax.text(c,5.62,s,ha='center',va='center',fontsize=9,zorder=6)
# subliminal resonances
for q in range(11):
    f=rng.uniform(3,8); col=BLUE if q%2 else GOLD; m=(xx>2.75)&(xx<8.25)
    env=.10+.05*np.sin(.9*xx+q)
    ax.plot(xx[m],3.05+.125*q+env[m]*np.sin(f*xx[m]+rng.uniform(0,6)),color=col,lw=.75,alpha=.75,zorder=2)
ax.text(2.62,7.55,r'M$_P$',fontsize=12,weight='bold',va='center'); ax.text(3.32,7.55,'percepts, each of them an experience',fontsize=8,va='center')
ax.text(2.62,2.82,r'M$_E$',fontsize=12,weight='bold',va='center'); ax.text(3.32,2.82,'resonant access, mostly subliminal',fontsize=8,va='center',bbox=dict(fc='#FCFAF4',ec='none',pad=.6),zorder=6)
# F
ax.add_patch(plt.Rectangle((.15,8.65),10.7,1.25,fc='#F3EEE3',ec='none'))
ax.text(.4,9.27,'F',fontsize=13,style='italic',weight='bold',va='center'); ax.text(.85,9.27,'form: a tree, a face, a word; what is perceived and remembered as one thing',va='center',fontsize=8.5)
arr(ax,(5.5,7.95),(5.5,8.62)); 
# outer
arr(ax,(1.25,1.95),(2.3,3.6),BLUE,rad=-.35,lw=1.8)
ax.text(1.12,4.55,'outer\nresonance',ha='center',va='center',color=BLUE,fontsize=9,weight='bold'); ax.text(1.12,3.72,r'$E_n$, weighted'+'\n'+r'by coupling $a_n$',ha='center',va='center',color=BLUE,fontsize=7.5)
# inner
arr(ax,(8.7,6.3),(8.7,3.6),GOLD,rad=-.75,lw=1.8)
ax.text(10.02,6.55,'inner\nresonance',ha='center',va='center',color=GOLD,fontsize=9,weight='bold'); ax.text(9.83,2.75,r'$I_n$, from patterns'+'\nthat earlier percepts\nhave left available',ha='center',va='center',color=GOLD,fontsize=7.5)
fig.savefig('schematic_model.png',dpi=300,facecolor='white')
# ---------- 10.3
from simulation import run,percepts
dt=.02; T0,T1=5,45
P=[('A   Waking','outer and inner resonance both strong',2.4,1.8,1),('B   Dream','coupling to the surroundings weak, inner resonance strong',.15,1.8,1),('C   Dreamless sleep','both weak',.15,.5,1),('D   Inner resonance lost','coupling to the surroundings strong, nothing left available',2.4,0.,1)]
fig,axs=plt.subplots(4,1,figsize=(W,5.6),sharex=True); fig.subplots_adjust(.085,.075,.985,.965,hspace=.42)
N='1234'
for ax,(h,s,a,k,sd) in zip(axs,P):
    R,S=run(a,k,sd); i0,i1=int(T0/dt),int(T1/dt); tt=np.arange(len(R))*dt-T0
    m=R.max(1); w=np.ones(9)/9; m=np.convolve(m,w,'same')
    on=S>=0; ab=m>.5
    ax.fill_between(tt,.5,m,where=ab,color=LG,lw=0)
    if a<1: on=np.zeros_like(on)
    ax.fill_between(tt,.5,m,where=ab&~on,color=GOLD,lw=0,alpha=.75)
    ax.plot(tt,m,color=INK,lw=.9); ax.axhline(.5,color=GOLD,ls=(0,(5,3)),lw=.9)
    for e in range(12):
        x0=e*5+1-T0
        ax.add_patch(plt.Rectangle((x0,1.02),3,.13,fc=BLUE,ec='none',alpha=.85 if a>1 else .22,clip_on=True))
        if 0<=x0<T1-T0: ax.text(x0+1.5,1.082,N[[0,1,2,3,1,0,3,2,0,2,1,3][e]],color='white' if a>1 else INK,ha='center',va='center',fontsize=6.5)
    for b,c,j in percepts(R):
        b-=T0;c-=T0
        if c-b>1.0 and 0<(b+c)/2<T1-T0: ax.text((b+c)/2,.40,N[j],ha='center',va='center',fontsize=7,color=INK)
    ax.set_ylim(0,1.18); ax.set_xlim(0,T1-T0); ax.set_yticks([0,.5,1]); ax.tick_params(labelsize=7,length=2.5,color=INK,labelcolor=INK)
    ax.spines[['top','right']].set_visible(False); ax.text(0,1.24,h,weight='bold',fontsize=8.5,va='bottom'); ax.text(T1-T0,1.24,s,fontsize=7.5,ha='right',va='bottom',style='italic')
axs[-1].set_xlabel('time (arbitrary units)',fontsize=8); fig.text(.012,.52,'coherence of the strongest pattern',rotation=90,va='center',fontsize=8)
fig.savefig('S02_simulation.png',dpi=300,facecolor='white')
