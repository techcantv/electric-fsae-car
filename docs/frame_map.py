"""Labelled frame drawings: tube numbers (as in cut_list.csv) and jig points, plus the two hoops with their bends."""
import sys,os,json,math,io,contextlib; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cad')); os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cad'))
from frame_cad import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.backends.backend_pdf import PdfPages
from templates import bent
M_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','manufacturing'); cl={c['tube']:c['no'] for c in json.load(open(M_+'/cut_list.json'))}
COL={'A':'#b5122b','M':'#1b252d','B':'#1f5fa8','C':'#7a8791'}
def view(ax,pick,ix,title,pts):
    for n,a,b,s,_ in T:
        if not pick(n,a,b): continue
        p,q=np.array(N[a]),np.array(N[b])
        if n.startswith(('front_hoop','main_hoop')): continue
        ax.plot([p[ix[0]],q[ix[0]]],[p[ix[1]],q[ix[1]]],color=COL[s],lw=2.2,solid_capstyle='round',zorder=1)
        if n in cl and np.hypot(p[ix[0]]-q[ix[0]],p[ix[1]]-q[ix[1]])>30:
            m=p*.42+q*.58; ax.text(m[ix[0]],m[ix[1]],str(cl[n]),fontsize=6.5,ha='center',va='center',color=COL[s],bbox=dict(boxstyle='circle,pad=.18',fc='white',ec=COL[s],lw=.7),zorder=3)
    for h,pl,sz in (('front_hoop',bent(FH_PTS,CLR),'A'),('main_hoop',bent(MH_PTS,CLRM),'M')):
        if ix==(1,2): pl=pl[:len(pl)//2]
        ax.plot(pl[:,ix[0]],pl[:,ix[1]],color=COL[sz],lw=3,zorder=1)
    for k in pts:
        p=N[k]; ax.plot(p[ix[0]],p[ix[1]],'o',ms=2.6,color='k',zorder=4); ax.annotate(k[:-1] if k[-1]=='L' else k,(p[ix[0]],p[ix[1]]),xytext=(3,4),textcoords='offset points',fontsize=6,weight='bold',zorder=5)
    ax.set_aspect('equal'); ax.set_title(title,fontsize=10,loc='left',weight='bold'); ax.tick_params(labelsize=6); ax.grid(lw=.3,color='#dfe5ea'); [ax.spines[q].set_visible(False) for q in ax.spines]
left=lambda n,a,b:n.endswith('_L') or n.startswith(('col_',))
LP=[k for k in N if k.endswith('L')]+['CB','CD']
fig,ax=plt.subplots(3,1,figsize=(10.5,13.2),gridspec_kw=dict(height_ratios=[1.25,.72,.72]))
view(ax[0],left,(1,2),'Left side, seen from the left. Front of the car is to the left. Right side tubes carry the next number.',LP)
low=lambda n,a,b: max(N[a][2],N[b][2])<180; up=lambda n,a,b: min(N[a][2],N[b][2])>300 and not n.startswith('col_')
view(ax[1],low,(1,0),'Floor level, seen from above',[k for k in LP if N[k][2]<180]); view(ax[2],up,(1,0),'Upper level, seen from above',[k for k in LP if N[k][2]>300 and not k.startswith('C')])
fig.text(.09,.955,'Red 1.000 x 0.120   black 1.250 x 0.095   blue 1.000 x 0.065   grey 1.000 x 0.049 in. Axes in mm: y from the front axle, x or z.',fontsize=8); fig.tight_layout(rect=(0,0,1,.95))
fig.savefig('../docs/pics/frame_map.png',dpi=170); fig.savefig(M_+'/drawings/frame_map.pdf'); plt.close(fig)
fig,ax=plt.subplots(1,2,figsize=(10.5,6.6))
for a,(h,pts,r,sz) in zip(ax,(('Front hoop',FH_PTS,CLR,'A'),('Main hoop',MH_PTS,CLRM,'M'))):
    pl=bent(pts,r); a.plot(pl[:,0],pl[:,2],color=COL[sz],lw=5,solid_capstyle='butt'); q=np.array(pts,float)
    for i,p in enumerate(q): a.plot(p[0],p[2],'k+',ms=7); a.annotate(f'({p[0]:.0f}, {p[2]:.0f})',(p[0],p[2]),xytext=(6 if p[0]>0 else -52,6 if p[2]>300 else -10),textcoords='offset points',fontsize=8)
    for i in range(1,len(q)-1):
        u,v=q[i-1]-q[i],q[i+1]-q[i]; ang=180-math.degrees(math.acos(np.dot(u,v)/np.linalg.norm(u)/np.linalg.norm(v))); a.annotate(f'bend {ang:.1f} deg',(q[i][0],q[i][2]),xytext=(-62 if q[i][0]>0 else 12,-20),textcoords='offset points',fontsize=8,color='#b5122b')
    L_=np.linalg.norm(np.diff(pl,axis=0),axis=1).sum(); a.set_title(f'{h}: {SIZE_TXT[sz]} in, centre line radius {r:.1f} mm ({r/25.4:.2f} in)\ncentre line length {L_:.0f} mm, flat (all in one plane)',fontsize=9,loc='left'); a.set_aspect('equal'); a.grid(lw=.3,color='#dfe5ea'); a.tick_params(labelsize=7); [a.spines[k].set_visible(False) for k in a.spines]
fig.text(.05,.02,'Crosses are the corners of the centre line, x and z in mm. Leave 100 mm extra at each foot, trim after a trial fit.',fontsize=8); fig.tight_layout(rect=(0,.04,1,1)); fig.savefig('../docs/pics/hoops.png',dpi=170); fig.savefig(M_+'/drawings/hoops.pdf')
