"""Cut list (csv + json) and full-size wrap-around notch templates (PDF, Letter) for every straight frame tube."""
import io,contextlib,csv,json
from frame_cad import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
M_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','manufacturing')
def bent(pts,r):
    p=[np.array(q,float) for q in pts]; out=[p[0]]
    for a,b,c in zip(p,p[1:],p[2:]):
        u,v=(a-b)/np.linalg.norm(a-b),(c-b)/np.linalg.norm(c-b); th=math.acos(np.clip(np.dot(u,v),-1,1)); t=r/math.tan(th/2); w=(u+v)/np.linalg.norm(u+v); o=b+w*r/math.sin(th/2); s,e=b+u*t,b+v*t
        for k in range(25):
            x=s+(e-s)*k/24; d=x-o; out.append(o+d/np.linalg.norm(d)*r)
    out.append(p[-1]); return np.array(out)
HO={'front_hoop':(bent(FH_PTS,CLR),SIZE['A'].od/2),'main_hoop':(bent(MH_PTS,CLRM),SIZE['M'].od/2)}
def tools(n,a,b):
    pa,pb=np.array(N[a]),np.array(N[b]); d=(pb-pa)/np.linalg.norm(pb-pa); T_=[]
    for h,(pl,r) in HO.items():
        if min(min(dseg(p,pl[i],pl[i+1]) for i in range(len(pl)-1)) for p in (pa,pb))<20: T_.append((h,pl,r))
    for m,qa,qb,od in segs():
        if m==n or (pri(m),m)>=(pri(n),n) or min(dseg(pa,qa,qb),dseg(pb,qa,qb))>=14 or abs(np.dot((qb-qa)/np.linalg.norm(qb-qa),d))>.995: continue
        T_.append((m,np.array([qa,qb]),od/2))
    return T_
def inside(P_,pl,r):
    h=np.zeros(len(P_),bool)
    for a,b in zip(pl,pl[1:]):
        d=b-a; t=np.clip((P_-a)@d/np.dot(d,d),0,1); h|=np.linalg.norm(P_-a-t[:,None]*d,axis=1)<r-1e-6
    return h
def profile(o,d,x,y,r,TL,L_,ext=0.):
    """axial position (from the node, along the tube) where the outer surface starts, for 180 angles"""
    ph=np.linspace(0,2*np.pi,181); ts=np.arange(min(90.,L_/2),-26,-.1); out=[]; who=set()
    for a in ph:
        P_=o+np.outer(ts,d)+r*(math.cos(a)*x+math.sin(a)*y); hit=ts<=ext
        for m,pl,rr in TL:
            q=inside(P_,pl,rr)
            if q.any() and ts[np.argmax(q)]>0: who.add(m)
            hit|=q
        out.append(ts[np.argmax(hit)])
    return ph,np.array(out),who
EXT={k:-12.7 for k in ('fbh_top','fbh_bot','rbh_top','rbh_low')}          # these run past the corner and get a welded cap
rows=[]; tm=[]; num=0; OFF={}
for n,a,b,s,rule in T:
    if n.startswith(('front_hoop','main_hoop')): continue
    num+=1; pa,pb=np.array(N[a]),np.array(N[b]); L_=np.linalg.norm(pb-pa); d=(pb-pa)/L_; x=perp(d); y=np.cross(d,x); r=SIZE[s].od/2; TL=tools(n,a,b)
    ph,za,wa=profile(pa,d,x,y,r,TL,L_,EXT.get(n,0.)); _,zb,wb=profile(pb,-d,x,y,r,TL,L_,EXT.get(n,0.))
    lo,hi=min(za),min(zb); cut=L_-lo-hi
    rows.append(dict(no=num,tube=n,size_in=SIZE_TXT[s],rule_size={'M':'A (oversize)','A':'A (oversize)'}.get(s,s),node_to_node_mm=round(L_,1),cut_length_mm=round(cut,1),notch_a=' + '.join(sorted(wa)) or ('square, capped' if n in EXT else 'butt'),notch_b=' + '.join(sorted(wb)) or ('square, capped' if n in EXT else 'butt'),end_a=a,end_b=b,rule=rule,mass_kg=round(cut*SIZE[s].A*7.85e-6,3)))
    OFF[(n,'A')],OFF[(n,'B')]=lo,hi
    for e,z,w,nd in (('A',za-lo,wa,a),('B',zb-hi,wb,b)): tm.append((num,n,e,nd,s,r,ph if e=='A' else ph,z,w))
hp=[]
for h,(pl,r) in HO.items():
    L_=np.linalg.norm(np.diff(pl,axis=0),axis=1).sum(); s='A' if h=='front_hoop' else 'M'; rows.append(dict(no=len(rows)+1,tube=h,size_in=SIZE_TXT[s],rule_size='A (oversize)',node_to_node_mm=round(L_,1),cut_length_mm=round(L_,1),notch_a='square',notch_b='square',end_a='',end_b='',rule='bent, see drawing',mass_kg=round(L_*SIZE[s].A*7.85e-6,3)))
with open(M_+'/cut_list.csv','w',newline='') as f_:
    w=csv.DictWriter(f_,rows[0].keys()); w.writeheader(); w.writerows(rows)
json.dump(rows,open(M_+'/cut_list.json','w'),indent=1)
tot={}
for r in rows: tot.setdefault(r['size_in'],[0,0]); tot[r['size_in']][0]+=r['cut_length_mm']/1000; tot[r['size_in']][1]+=1
for k,v in tot.items(): print(k,'%.2f m (%.1f ft), %d pieces, longest %.0f mm'%(v[0],v[0]/.3048,v[1],max(r['cut_length_mm'] for r in rows if r['size_in']==k)))
# independent check: put the template line back on the tube in 3D and measure its distance to the neighbours' surfaces
bad=0
for no,n,e,nd,s,r,ph,z,w in tm:
    t=next(q for q in T if q[0]==n); pa,pb=np.array(N[t[1]]),np.array(N[t[2]]); d=(pb-pa)/np.linalg.norm(pb-pa); C_=2*math.pi*r
    # read the printed drawing: horizontal X from the left edge, height below the top; stand the tube with this end up, look from outside, X runs to the right
    U=ph/(2*np.pi)*C_; Xp=(C_-U if e=='A' else U); x0=perp(d); up=-d if e=='A' else d; right=np.cross(-x0,up)   # viewer looks along -x0 at the scribed line
    zr=z+(min(x[7].min() for x in tm if x[1]==n and x[2]==e)*0); lo=[q for q in rows if q['tube']==n][0]
    node=pa if e=='A' else pb; TL=tools(n,t[1],t[2]); off=OFF[(n,e)]
    for X_,z_ in list(zip(Xp,z))[::9]:
        a=X_/r; P0=node-up*(z_+off)+r*(math.cos(a)*x0+math.sin(a)*right); 
        if not TL or z_+off<=.15 : continue
        m=min(abs(min(dseg(P0,pl[i],pl[i+1]) for i in range(len(pl)-1))-rr) for _,pl,rr in TL); bad+= m>.35
print('template points off the neighbouring tube by more than 0.35 mm:',bad)
if __name__=='__main__':
    with PdfPages(M_+'/templates/notch_templates_full_size_letter.pdf') as pdf:
        per=8; W,H=215.9,279.4
        real=[t for t in tm if t[7].max()-t[7].min()>.4]
        for p in range(0,len(real),per):
            fig=plt.figure(figsize=(W/25.4,H/25.4)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis('off')
            ax.text(12,H-9,'Frame tube notch templates, FULL SIZE. Print at 100 %, check the 100 mm bar, cut out, wrap round the tube, print outside, 0° on a line scribed along the tube.',fontsize=7.5); ax.plot([150,150+0],[H-14,H-14]); ax.plot([12,112],[H-13,H-13],'k',lw=1.2); ax.plot([12,12],[H-15,H-11],'k',lw=1); ax.plot([112,112],[H-15,H-11],'k',lw=1); ax.text(114,H-14.2,'100 mm',fontsize=7)
            for k,(no,n,e,nd,s,r,ph,z,w) in enumerate(real[p:p+per]):
                cx=12+(k%2)*102; cy=H-78-(k//2)*62; C_=2*math.pi*r; U=ph/(2*np.pi)*C_; X=cx+(C_-U if e=='A' else U); Z=cy+16-z; ax.plot(X,Z,'k',lw=.9); ax.plot([cx,cx,cx+C_,cx+C_],[Z[np.argmin(X)],cy-14,cy-14,Z[np.argmax(X)]],'k',lw=.6)
                for q in range(5): ax.plot([cx+q*C_/4]*2,[cy-14,cy-10],'k',lw=.4); ax.text(cx+q*C_/4,cy-17.5,f'{(360-q*90) if e=="A" else q*90}°',fontsize=5,ha='center')
                ax.text(cx+2,cy-8.5,f'No {no}  {n}  end {e}',fontsize=7,weight='bold'); ax.text(cx+2,cy-12.3,f'{SIZE_TXT[s]} in, keep this side. 0° on the scribed line',fontsize=5.2)
            pdf.savefig(fig); plt.close(fig)
    print(len(tm),'ends,',len(real),'templates')
