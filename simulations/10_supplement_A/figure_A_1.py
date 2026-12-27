"""Figure A.1 of Supplement A. Edward F. Hillenaar, 2026.
A: outcome of the mean-field equations with exhaustion (T1=3, T2=30) for each strength of self-support b and fresh coupling k0 (grid.txt from grid.c).
B: least coherence against width of the loop for four forms of self-support.
C: thickness of successive turns: mean field, and populations of 2000 and 200 oscillators with noise (turns.c).
Illustrative; no neural or behavioural data. Needs Source Serif 4."""
import numpy as np, matplotlib, glob, os; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.colors import ListedColormap
for f in glob.glob(os.path.expanduser('~/.fonts/SourceSerif4*.ttf')): fm.fontManager.addfont(f)
INK='#1E2647'; GOLD='#8A6A2E'; LG='#D9C9A6'; PALE='#EEF0F5'; BLUE='#4A6FA5'; GR='#8C90A0'; W=5.43
plt.rcParams.update({'font.family':'Source Serif 4','font.size':8.5,'text.color':INK,'axes.edgecolor':INK,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'xtick.labelsize':7.5,'ytick.labelsize':7.5,'axes.labelsize':8.5,'axes.linewidth':.8,'xtick.major.size':2.5,'ytick.major.size':2.5})
fig=plt.figure(figsize=(W,5.1))
def ax_(p,h): a=fig.add_axes(p); a.spines[['top','right']].set_visible(False); a.set_title(h,loc='left',fontsize=8.5,weight='bold',pad=4); return a
a=ax_([.095,.52,.40,.42],'A   When there is a succession'); G=np.loadtxt('grid.txt').reshape(161,101,4); b,k=G[:,0,0],G[0,:,1]; c=(G[...,3]-G[...,2])>.02; hold=~c&(G[...,2]>np.sqrt(np.clip((b[:,None]-1)/(2*np.maximum(b[:,None],1e-9)),0,1)))&(b[:,None]>1)
a.contourf(b,k,c.T.astype(float),levels=[.5,1.5],colors=[LG]); a.axvspan(0,1,color=PALE,lw=0); a.axvline(1,color=INK,lw=.8,ls=(0,(2,2)))
a.text(.5,3,'impossible',rotation=90,ha='center',va='center',style='italic',fontsize=8); a.text(4.6,1.65,'succession',ha='center',style='italic',fontsize=8.5); a.text(4.5,3.9,'comes to rest:\none pattern, held',ha='center',va='center',style='italic',fontsize=8)
a.plot([5,1.5],[2.2,2.2],'o',color=GOLD,ms=4); a.set_xlim(0,8); a.set_ylim(1,5); a.set_xlabel('self-support b',labelpad=2); a.set_ylabel('fresh coupling')
a=ax_([.60,.52,.38,.42],'B   Leap and loop'); r=np.linspace(0,.9999,20001); bs=np.logspace(-2,3,300)
for n,s,cl,ls in(('square (A13)',lambda r:r**2,INK,'-'),('linear',lambda r:r,BLUE,'-'),('fourth power',lambda r:r**4,GOLD,'-'),('saturating',lambda r:r**2/(r**2+.1),GR,(0,(4,2)))):
    P=[]
    for q in bs:
        g=(1+q*s(r))*(1-r*r); i=g.argmax(); 
        if i>0: P.append((1-1/g[i],r[i]))
    P=np.array(P); a.plot(P[:,1],P[:,0],color=cl,ls=ls,lw=1.5,label=n)
a.set_xlim(0,.85); a.set_ylim(0,1); a.set_xlabel('least coherence of a held pattern',labelpad=2); a.set_ylabel('width of the loop',labelpad=2); a.legend(frameon=False,fontsize=7.5,loc='upper left',handlelength=1.8)
a=ax_([.095,.085,.885,.32],'C   Thickness of successive turns under constant conditions')
det=[15.426]+[29.744]*27; a.plot(range(1,29),det,'-',color=INK,lw=1.2,label='no noise, unlimited population')
for f,cl,l in(('o_5_2.2_0.02_2000_900_2.txt',BLUE,'2000 oscillators'),('o_5_2.2_0.02_200_900_2.txt',GOLD,'200 oscillators')):
    x=np.loadtxt(f)[:28]; a.plot(range(1,len(x)+1),x,'-o',color=cl,ms=3.5,mfc='white',lw=.8,label=l)
a.set_xlim(.3,28.7); a.set_ylim(0,42); a.set_xlabel('turn',labelpad=2); a.set_ylabel('time of return'); a.legend(frameon=False,fontsize=7.5,loc='lower right',ncol=3)
fig.savefig('figA_1_turns.png',dpi=300,facecolor='white')
