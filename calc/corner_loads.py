"""Forces on the uprights for the two worst cases of each axle, in the left upright's axes (N, N mm). Writes corner_loads.json"""
import io,contextlib,json
with contextlib.redirect_stdout(io.StringIO()):
    from loads import *
out={}
for ax in 'FR':
    co=f if ax=='F' else r
    for cn in CASES:
        for k in CASES[cn]:
            if k[0]!=ax: continue
            L=links(cn,k); q=L['r']; F=CASES[cn][k]; F=F if k[1]=='L' else mir(F)
            u=lambda a,b:(b-a)/norm(b-a)
            UB=L['UF']*u(q['UB'],co.h['UF'])+L['UR']*u(q['UB'],co.h['UR']); TIE=L['TIE']*u(q['TO'],q['TI']); LB=-(F+UB+TIE)
            out[f'{ax} {cn} {k}']=dict(tyre=F.tolist(),upper=UB.tolist(),lower=LB.tolist(),tie=TIE.tolist(),brake_Nm=(F[1]*RL/1000 if F[1]>0 else 0.))
json.dump(out,open('corner_loads.json','w'),indent=1)
for ax in 'FR':
    s=sorted(((max(norm(v['upper']),norm(v['lower'])),k) for k,v in out.items() if k[0]==ax),reverse=True)[:3]
    for m_,k in s: print(round(m_),k,{a:np.round(b).tolist() if a!='brake_Nm' else round(b) for a,b in out[k].items()})
