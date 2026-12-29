import numpy as np, math
from beamfea import *; from wishbone import *
t = Tube(25.4, 2.4)
f = Frame(); f.node('a', (0,0,0)); f.node('b', (300,400,0)); f.add('m','a','b',t)
u,m,R = f.solve({'b':[0,0,-1000]},{'a':'xyzrst'}); d = 1000*500**3/3/f.E/t.I
assert abs(-f.disp(u,'b')[2]/d-1)<1e-6 and abs(m[0]['M']-5e5)<1; assert abs(R[2]-1000)<1e-3
u,m,R = f.solve({'b':[0,0,0,600.,800.,0]},{'a':'xyzrst'}); assert abs(m[0]['T']-1000)<1e-3; assert abs(np.dot(u[9:12],[.6,.8,0])/(1000*500/f.G/t.J)-1)<1e-6
# fixed portal frame, side load at the beam: textbook M at the base = P h/2 (3k+1)/(6k+1), k = Ib h/(Ic L)
f=Frame()
for n,p in dict(a=(0,0,0),b=(0,0,1000),c=(800,0,1000),d=(800,0,0)).items(): f.node(n,p)
big=Tube(25.4,2.4); big.A*=1e4
for n,a,b in (('1','a','b'),('2','b','c'),('3','c','d')): f.add(n,a,b,big)
u,m,R=f.solve({'b':[1000,0,0]},{'a':'xyzrst','d':'xyzrst'}); k=1000/800; M=1000*1000/2*(3*k+1)/(6*k+1); assert abs(m[0]['M']/M-1)<2e-3,(m[0]['M'],M)
# pinned truss: 45 degree bracket
f=Frame()
for n,p in dict(a=(0,0,0),b=(0,0,500),c=(500,0,0)).items(): f.node(n,p)
f.add('h','a','c',t,'ab'); f.add('g','b','c',t,'ab'); u,m,R=f.solve({'c':[0,0,-1000]},{'a':'xyzrst','b':'xyzrst'})
assert abs(m[1]['N']-1000*math.sqrt(2))<1 and abs(m[0]['N']+1000)<1
# wishbone: parallel equal arms keep camber; forces balance on the chassis
h=dict(UF=(200,-100,300),UR=(200,100,300),LF=(200,-100,150),LR=(200,100,150),UB=(500,0,300),LB=(500,0,150),TI=(200,60,200),TO=(500,60,200),WC=(560,0,230),CP=(560,0,0),
 PO=(450,0,160),PI=(210,0,420),RP=(170,0,420),RA=(0,1,0),DR=(170,0,470),DC=(20,0,470))
c=Corner(h); r=c.solve(25.); assert abs(r['camber'])<1e-6 and abs(r['toe'])<1e-6 and abs(r['WC'][2]-255)<1e-6
L=c.link_forces((800,-300,1500)); u_=lambda a,b:(np.array(b,float)-a)/norm(np.array(b,float)-a); r=L['r']
# total force of links on chassis must equal the contact patch force (rod/damper/rocker loads go through the rocker pivot and damper mount)
S=np.zeros(3)
for k_,b in (('UF','UB'),('UR','UB')): S+= -L[k_]*u_(h[k_],r[b])*-1
S+=L['TIE']*u_(h['TI'],r['TO'])
S+=-L['LF_xyz']-L['LR_xyz']; S+=-L['RP_xyz']+ -L['DAMPER']*u_(r['DR'],h['DC'])*1.0
assert norm(S-np.array([800,-300,1500]))<1e-3,(S)
# virtual work: rod/damper force x motion ratio = wheel load for pure vertical
L=c.link_forces((0,0,1000)); print('damper',L['DAMPER'],'mr',c.mr()); assert abs(abs(L['DAMPER'])*c.mr()/1000-1)<.02
print('all solver checks pass')
