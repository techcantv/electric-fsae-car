import numpy as np, sys
from car import *; from wishbone import *
def report(hp, nm, trav=(-27,-14,0,14,27)):
    c=Corner(hp); rc,ic=c.rollcentre(); print(nm,'roll centre %.1f'%rc, 'IC',None if ic is None else np.round(ic,0)); d0=c.solve(0)['damper']
    for d in trav:
        c._last={}; r=c.solve(d); print('%4d camber %.2f toe %.3f damper %.1f (%.1f) rocker %.1f MR %.3f CPx %.1f'%(d,r['camber'],r['toe'],r['damper'],r['damper']-d0,r['rocker'],c.mr(d*.95),r['CP'][0]), 'kpi %.2f caster %.2f scrub %.1f trail %.1f'%(r['kpi'],r['caster'],r['scrub'],r['trail']) if d==0 else '')
    return c
def toe_opt(hp, key='TO', zs=np.arange(-14,15,2)):
    best=None
    for dz in zs:
        for dz2 in (0,):
            h=dict(hp); h[key]=(hp[key][0],hp[key][1],hp[key][2]+dz)
            c=Corner({k:v for k,v in h.items() if k not in('PO',)}); m=max(abs(c.solve(d)['toe']) for d in (-25,25))
            if best is None or m<best[0]: best=(m,h[key])
    return best
if __name__=='__main__':
    print(toe_opt(HPF)); print(toe_opt(HPR)); report(HPF,'FRONT'); report(HPR,'REAR')
    c=Corner(HPF)
    for r in (-38,-20,20,38): q=c.solve(0,rack=r); print('rack',r,'road wheel angle %.1f'%q['toe'],'camber %.2f'%q['camber'])
