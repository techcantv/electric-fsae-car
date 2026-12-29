"""Clearance between suspension links, tubes, shafts through travel (centreline distances minus radii)."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from vehicle import *
def segd(p1,q1,p2,q2):
    p1,q1,p2,q2=[np.array(v,float) for v in (p1,q1,p2,q2)]
    s=np.linspace(0,1,120)[:,None]; A=p1+(q1-p1)*s; B=p2+(q2-p2)*s; return np.min(np.linalg.norm(A[:,None]-B[None],axis=2))
def run():
    out=[]
    for ax,co in (('F',f),('R',r)):
        h=co.h
        for d in (-29,-12,0,12,33):
          for st in ((0,) if ax=='R' else (-28,0,28)):
            co._last={}; q=co.solve(d,rack=st)
            E=lambda a,b,s=0: (a+(b-a)/norm(b-a)*s,b)
            links={'UF':(h['UF'],q['UB'],7.94),'UR':(h['UR'],q['UB'],7.94),'LF':(h['LF'],q['LB'],7.94),'LR':(h['LR'],q['LB'],7.94),'TIE':(q['TI'],q['TO'],7.94),'ROD':(q['PO']+(q['PI']-q['PO'])*.12,q['PI'],7.94)}
            if ax=='R': links['SHAFT']=(np.array([JNT[0],*DIF]),q['WC']+q['axis']*-42,10.2); links['BOOT']=(q['WC']+q['axis']*-90,q['WC']+q['axis']*-42,36.)
            ks=list(links); pairs=[(a,b) for i,a in enumerate(ks) for b in ks[i+1:] if {a,b} not in ({'UF','UR'},{'LF','LR'},{'SHAFT','BOOT'})]
            for a,b in pairs:
                A,B=links[a],links[b]
                if 'ROD' in (a,b) and ('LF' in (a,b) or 'LR' in (a,b)): continue
                out.append((segd(A[0],A[1],B[0],B[1])-A[2]-B[2],ax,a,b,d,st))
            for t in T:
                for k,(p,w,rad) in links.items():
                    s=(w-p)/norm(w-p); p2=p+s*(34 if k not in('ROD','SHAFT','BOOT') else 0); w2=w-s*(25 if k=='ROD' else 0)
                    if abs(np.mean([N[t[1]][1],N[t[2]][1]])-h['WC'][1])>520: continue
                    out.append((segd(p2,w2,N[t[1]],N[t[2]])-rad-SIZE[t[3]].od/2,ax,k,t[0],d,st))
    out.sort(key=lambda x:x[0]); seen=set()
    for o in out:
        if o[1:4] in seen: continue
        seen.add(o[1:4]); print('%.1f mm'%o[0],*o[1:])
        if len(seen)>16: break
run()
