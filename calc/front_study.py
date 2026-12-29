"""Search front inner pickup heights/lengths and tie-rod for low bump steer, sensible roll centre and camber gain."""
import numpy as np
from wishbone import *
WC=(600,0,260)
def hp(uz,lz,ux,lx,tiz,tix=213.5,toz=None,ty=-62.):
    LB=np.array([586.,-10,143]); UB=np.array([574.,10,375])
    toz=tiz+30 if toz is None else toz
    return dict(UF=(ux,-130,uz),UR=(ux,150,uz),LF=(lx,-150,lz),LR=(lx,150,lz),UB=UB,LB=LB,WC=WC,CP=(600,0,0),
      TI=(tix,ty+0.,tiz),TO=(578.,ty-3,toz))
def ev(p,show=False):
    uz,lz,tiz,toz=p; ux,lx=250.,205.
    c=Corner(hp(uz,lz,ux,lx,tiz,toz=toz))
    try: rs={d:c.solve(d) for d in (-25,-12,0,12,25)}
    except Exception: return 1e6
    rc,_=c.rollcentre(); bs=max(abs(rs[d]['toe']) for d in rs); gain=(rs[25]['camber']-rs[-25]['camber'])/50
    if show: 
        print('p',np.round(p,1),'RC %.1f'%rc,'bump steer max %.3f deg'%bs,'camber gain %.4f deg/mm'%gain)
        for d in rs: print(d,{k:round(float(rs[d][k]),2) for k in ('camber','toe','kpi','caster','scrub','trail')},'CPx %.1f'%rs[d]['CP'][0])
    return (rc-35)**2/100+(bs*40)**2+((gain+.028)*400)**2
best=None
from itertools import product
for uz,lz in product(np.arange(290,361,10),np.arange(100,146,5)):
    for tiz in (150,165,180):
        for toz in np.arange(tiz-10,tiz+45,5):
            s=ev((uz,lz,tiz,toz))
            if best is None or s<best[0]: best=(s,(uz,lz,tiz,toz))
print(best); ev(best[1],True)
