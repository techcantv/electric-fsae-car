"""Whole-car numbers: mass, balance, springs, brakes, gearing, speed. Prints and writes vehicle.json"""
from car import *; from wishbone import *; import json
O={}
m0,c0=cg(MASS); m,c=cg(MASS+DRIVER); O['mass_empty']=m0; O['mass']=m; O['cg']=c.tolist(); O['cg_empty']=c0.tolist()
rear=c[1]/WB; O['rear_frac']=rear
print('empty %.1f kg, with driver %.1f kg, CG y %.0f z %.0f x %.1f, front/rear %.1f/%.1f %%'%(m0,m,c[1],c[2],c[0],100-100*rear,100*rear))
tilt=math.degrees(math.atan(min(TF,TR)/2/c[2])); O['tilt']=tilt; print('static tip angle %.1f deg (must be > 60)'%tilt)
f,r=Corner(HPF),Corner(HPR); g=9.81; uns_f,uns_r=16.3,19.2
MRf,MRr=f.mr(),r.mr(); O['mr']=[MRf,MRr]; kt=135.
for nm,W,mr,un in (('front',m*(1-rear)/2,MRf,uns_f),('rear',m*rear/2,MRr,uns_r)):
    for lb in (150,175,200,225,250,300,350):
        ks=lb*.17513; kw=ks*mr**2; kr=kw*kt/(kw+kt); ms=W-un; fr=math.sqrt(kr*1000/ms)/2/math.pi
        print(nm,lb,'lb/in wheel rate %.1f N/mm ride %.2f Hz, static wheel compression from free %.0f mm'%(kw,fr,ms*g/kw))
