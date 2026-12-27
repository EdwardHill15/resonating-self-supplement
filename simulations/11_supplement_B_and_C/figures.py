"""Figures of Supplements B and C. Edward F. Hillenaar, 2026. Schematic drawings, no data. Needs Source Serif 4."""
import matplotlib,glob,os; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch,Rectangle,Circle
for f in glob.glob(os.path.expanduser('~/.fonts/SourceSerif4*.ttf')): fm.fontManager.addfont(f)
INK='#1E2647'; GOLD='#8A6A2E'; LG='#D9C9A6'; PALE='#EEF0F5'; BLUE='#4A6FA5'; GR='#8C90A0'; W=5.43
plt.rcParams.update({'font.family':'Source Serif 4','font.size':8.5,'text.color':INK})
def box(a,x,y,w,h,fc,ec=INK,lw=.9,ls='-',z=1): a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=.12',fc=fc,ec=ec,lw=lw,ls=ls,zorder=z))
def arr(a,p,q,c=INK,ls='-',lw=1,st='-|>',z=5): a.annotate('',xy=q,xytext=p,arrowprops=dict(arrowstyle=st,color=c,lw=lw,ls=ls,shrinkA=0,shrinkB=0,mutation_scale=9),zorder=z)
S=lambda n:'S$_{\\mathrm{%s}}$'%n
# ---- B.1
fig=plt.figure(figsize=(W,3.05))
a=fig.add_axes([0,0,.5,1]); a.set_xlim(0,5.4); a.set_ylim(0,6.1); a.axis('off')
a.text(.1,5.75,'A   Extension without end',weight='bold')
box(a,.15,.35,5.0,4.75,'white',GR,.9,(0,(3,2))); box(a,.4,.6,4.3,3.75,PALE); box(a,.65,.85,3.6,2.35,LG); box(a,.9,1.1,2.9,.95,'white')
a.text(1.1,1.57,S(0),va='center',fontsize=10); a.text(.85,2.62,S(1),va='center',fontsize=10); a.text(.6,3.85,S(2),va='center',fontsize=10); a.text(.35,4.72,S(3)+' ...',va='center',fontsize=10)
a.text(1.5,2.62,'proves: '+S(0)+' is consistent',va='center',fontsize=8); a.text(1.25,3.85,'proves: '+S(1)+' is consistent',va='center',fontsize=8); a.text(1.25,4.72,'proves: '+S(2)+' is consistent',va='center',fontsize=8)
a.text(1.55,1.57,'silent about itself',va='center',style='italic',fontsize=8)
a=fig.add_axes([.5,0,.5,1]); a.set_xlim(0,5.4); a.set_ylim(0,6.1); a.axis('off')
a.text(.1,5.75,'B   Where the step outside leads',weight='bold')
for i,t in enumerate(['F','F\u2032','F\u2033']):
    x=.35+i*1.75; box(a,x,3.55,1.05,.95,LG if i==0 else PALE); a.text(x+.52,4.02,t,ha='center',va='center',fontsize=12)
    if i<2: arr(a,(x+1.08,4.02),(x+1.72,4.02))
arr(a,(4.93,4.02),(5.35,4.02),GR,lw=.8)
a.text(2.6,4.85,'from one form to another: this is proved',ha='center',fontsize=8)
arr(a,(.87,3.5),(.87,1.65),GOLD,(0,(3,2)))
a.text(1.1,2.6,'?',color=GOLD,fontsize=14,va='center'); a.text(1.45,2.6,'a different question,\nnot touched by the theorem',va='center',fontsize=8,color=GOLD,linespacing=1.3)
a.plot([.35,4.9],[1.5,1.5],color=GOLD,lw=1.1); a.text(2.6,1.05,'V, a ground that is not a form',ha='center',fontsize=8.5,style='italic')
fig.savefig('figB_1_outside.png',dpi=300); plt.close()
# ---- C.1
def cube(a,L,title,lab,dash=None):
    P=lambda x,y,z:(x*2.6+z*1.35,y*2.3+z*1.05); a.set_xlim(-1.55,5.0); a.set_ylim(-1.25,4.75); a.set_aspect('equal'); a.axis('off'); a.text(-1.5,4.45,title,weight='bold')
    for z in(1,0):
        q=[P(0,0,z),P(1,0,z),P(1,1,z),P(0,1,z),P(0,0,z)]; a.plot(*zip(*q),color=INK if z==0 else GR,lw=1.2 if z==0 else .8,zorder=2)
    for c in((0,0),(1,0),(1,1),(0,1)):
        k=c==dash; a.plot(*zip(P(*c,0),P(*c,1)),color=GOLD if k else INK,lw=1.7 if k else 1,ls=(0,(3,2)) if k else '-',zorder=3)
    for (x,y,z),n in L.items():
        p=P(x,y,z); a.add_patch(Circle(p,.27,fc='white' if z else LG,ec=INK,lw=.9,zorder=6)); a.text(*p,str(n),ha='center',va='center_baseline',fontsize=9.5,zorder=7)
    lab(a,P)
fig=plt.figure(figsize=(W,2.95))
def la(a,P):
    a.text(1.3,-.62,'none       holds of them       all',ha='center',fontsize=7.6); a.text(-.45,2.3,'the\nOne',ha='right',va='center',fontsize=7.6); a.text(-.45,0,'the\nothers',ha='right',va='center',fontsize=7.6)
    a.text(1.3,-1.05,'front: the One is; back: the One is not',ha='center',fontsize=7.6,style='italic')
cube(fig.add_axes([0,0,.5,1]),{(0,1,0):1,(1,1,0):2,(0,0,0):5,(1,0,0):4,(0,1,1):7,(1,1,1):6,(0,0,1):9,(1,0,1):8},'A   By three questions',la,(0,1))
def lb(a,P):
    a.text(-.45,2.3,'reality\n(ousia)',ha='right',va='center',fontsize=7.6); a.text(-.45,0,'appear-\nance',ha='right',va='center',fontsize=7.6); a.plot([-1.3,4.75],[1.42,1.42],color=GR,lw=.8,ls=(0,(1,1.5)),zorder=1)
    a.text(1.3,-1.05,'front: affirmed; back: denied',ha='center',fontsize=7.6,style='italic'); a.text(3.1,3.98,'1 is not a corner',ha='center',fontsize=7.6,color=GR)
cube(fig.add_axes([.5,0,.5,1]),{(0,1,0):2,(1,1,0):3,(0,0,0):4,(1,0,0):5,(0,1,1):6,(1,1,1):7,(0,0,1):8,(1,0,1):9},'B   In the seminar of Grimes',lb,(1,1))
fig.savefig('figC_1_cubes.png',dpi=300); plt.close()
# ---- C.2
fig=plt.figure(figsize=(5.1,4.55)); a=fig.add_axes([0,0,1,1]); a.set_xlim(0,10.2); a.set_ylim(0,9.25); a.axis('off')
X=[2.6,3.65,5.15,6.2]; Y=[6.15,5.35,4.05,3.25]; R=['VMMF','MVFM','MFVM','FMMV']; lab=['The Good / God / One','Mind Experience','Mind Perception','World Reality']
for (x,y) in((2.2,4.98),(4.75,4.98),(2.2,2.88),(4.75,2.88)): a.add_patch(Rectangle((x,y),1.85,1.55,fc=PALE,ec=INK,lw=1.1,zorder=1))
for i,r in enumerate(R):
    for j,c in enumerate(r): a.text(X[j],Y[i],c,ha='center',va='center',fontsize=12,weight='bold' if c in'VF' else 'normal',color=INK if c!='V' else GOLD,zorder=6)
    a.text((X[0]+X[1])/2,Y[i],':',ha='center',va='center',fontsize=11,zorder=6); a.text((X[2]+X[3])/2,Y[i],':',ha='center',va='center',fontsize=11,zorder=6); a.text(4.4,Y[i],'::',ha='center',va='center',fontsize=11); a.text(6.95,Y[i],lab[i],va='center',fontsize=8)
for x in X: a.text(x,4.7,'::',ha='center',va='center',fontsize=11,zorder=6)
a.plot([.5,9.7],[4.7,4.7],color=GR,lw=.8,zorder=0)
arr(a,(3.88,5.17),(4.92,4.23),GOLD,st='<|-|>'); arr(a,(4.92,5.17),(3.88,4.23),GOLD,st='<|-|>')
arr(a,(1.1,4.85),(1.1,5.9)); arr(a,(1.1,4.55),(1.1,3.5)); a.text(1.1,6.05,'Interior',ha='center',fontsize=8); a.text(1.1,3.15,'Exterior',ha='center',fontsize=8)
for x,y,n,t,yn in((2.0,7.35,'I','Interior\nExperience',8.45),(4.6,7.35,'II','Interior\nPerception',8.45),(2.0,1.0,'IV','Exterior\nPerception',.62),(4.6,1.0,'III','Exterior\nExperience',.62)):
    a.add_patch(Rectangle((x,y),2.15,.85,fc='white',ec=INK,lw=.9)); a.text(x+1.07,y+.42,t,ha='center',va='center',fontsize=8,linespacing=1.2); a.text(x+1.07,yn,n,ha='center',fontsize=8.5,weight='bold')
arr(a,(4.4,6.75),(4.4,8.15)); arr(a,(4.4,2.7),(4.4,.95)); a.text(4.4,8.85,'Emanation, Transcendence',ha='center',fontsize=8,style='italic'); a.text(4.4,.18,'Creation, Differentiation',ha='center',fontsize=8,style='italic')
fig.savefig('figC_2_2020.png',dpi=300)
