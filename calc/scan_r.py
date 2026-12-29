from kin import *; import math
h=dict(HPR); h['LF']=(252,YR1+20,138); h['LR']=(252,YR2-60,138)
b=toe_opt(h,'TO',np.arange(-30,31,3)); print(b); h['TO']=b[1]
for r in (55,62):
  for a in range(0,100,12):
    h['PI']=(h['RP'][0]+r*math.cos(math.radians(a)),h['RP'][1],h['RP'][2]+r*math.sin(math.radians(a)))
    try:
        c=Corner(h); m=[]
        for d in (-26,0,26): c._last={}; m.append(c.mr(d*.99))
        print(r,a,np.round(h['PI'],0),np.round(m,3))
    except Exception as e: print(r,a,'fail')
report(h,'REAR')
