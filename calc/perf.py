"""Acceleration, top speed, range and brakes. Motor ME1616 + 550 A controller on the 24s14p pack. Everything is calculated, nothing is measured."""
import io,contextlib,json,math
with contextlib.redirect_stdout(io.StringIO()):
    from vehicle import *
M_=json.load(open('cadmass.json'))['with_driver']; h=json.load(open('cadmass.json'))['cg'][2]; yc=json.load(open('cadmass.json'))['cg'][1]
G=54/14; Rw=.258; KT=.22; KE=.026; RPH=.0027; RINT=.031; VOC=24*3.75; IMAX=550.; IBAT=500.; ETA=.95; CdA=1.1*.95; CRR=.018; NMAX=4600.; MU=1.45
Jeq=M_+(4*.45+.00911*G**2)/Rw**2
LPH=43e-6; POLES=5; FW=True; KT_=.22
def torque(n):
    """dq model of the surface-magnet motor: best torque at n rpm within phase current, voltage (space-vector, 95 %) and battery current.
    FW=True allows negative d current (field weakening), as the Sevcon does for this motor if the seller's file enables it"""
    we=POLES*n*2*math.pi/60; lam=KT_/3/POLES; best=(0.,0.,0.,VOC); I=IMAX
    if n>NMAX: return best
    for idf in ([k/24 for k in range(0,24)] if FW else [0.]):
        d=-idf*I
        for qf in (k/30 for k in range(30,0,-1)):
            q=math.sqrt(max(I*I-d*d,0))*qf; vd=RPH*d-we*LPH*q; vq=RPH*q+we*(lam+LPH*d); T_=3*POLES*lam*q
            if T_<=best[0]: break
            if T_>120.: continue
            p=T_*n*2*math.pi/60+3*RPH*(d*d+q*q)*1.4+.02*math.sqrt(d*d+q*q)*VOC*.35+60*n/3000; ib=p/VOC
            for _ in range(8): ib=p/max(40,VOC-RINT*ib)
            v=VOC-RINT*ib
            if ib<=IBAT and math.hypot(vd,vq)<=.95*v/math.sqrt(6): best=(T_,p,ib,v); break
    return best
_tab={}
def torque_(n):
    k=int(round(n/50))*50
    if (k,FW,KT_) not in _tab: _tab[(k,FW,KT_)]=torque(max(k,1))
    return _tab[(k,FW,KT_)]
def run(vend=None,dist=None):
    v=x=t=e=0.; dt=.002; tr=[]
    while t<60:
        n=v/Rw*G*60/2/math.pi
        if n>NMAX: Tm=0;p=0;ib=0
        else: Tm,p,ib,_=torque_(n)
        F=Tm*G*ETA/Rw; a=F/Jeq
        for _ in range(3): Nr=M_*9.81*yc/1600+M_*a*h/1600; Fg=min(F,MU*Nr); a=(Fg-.5*1.2*CdA*v*v-CRR*M_*9.81)/Jeq
        v+=max(a,0)*dt; x+=v*dt; t+=dt; e+=p*dt; tr.append((t,v,x,p,a))
        if (vend and v>=vend) or (dist and x>=dist) or (a<=.02): break
    return t,v,x,tr
R_={}
for nm,fw,kt in (('good case: field weakening on, Kt 0.22',True,.22),('high voltage constant (factory test 0.0239 V/rpm), field weakening on',True,.28),('worst case: high constant, no field weakening',False,.28)):
    FW,KT_=fw,kt; q={}
    t1,ve,_,tr=run(vend=100/3.6); q['0-100 km/h s']=round(t1,1) if ve>=100/3.6-.1 else 'not reached'; t2,v2,_,_=run(dist=75); q['75 m s']=round(t2,2); q['0-50 km/h s']=round(run(vend=50/3.6)[0],2); q['0-80 km/h s']=round(run(vend=80/3.6)[0],1)
    _,vm,_,tr=run(); q['top speed km/h']=round(vm*3.6); q['peak shaft kW']=round(max(torque_(n)[0]*n*2*math.pi/60 for n in range(300,4600,50))/1000,1); q['peak battery kW']=round(max(a[3] for a in tr)/1000,1)
    q['torque curve Nm']={n:round(torque_(n)[0]) for n in (500,1000,1500,2000,2500,3000,3500,4000,4500)}; R_[nm]=q
FW,KT_=True,.22
for p in (6,9,12): R_[f'driving time at {p} kW average, 85 % of the pack, min']=round(5.44*.85/p*60)
# brakes
A1,A2=math.pi/4*28.4**2*2,math.pi/4*25.4**2*2; mcF,mcR=math.pi/4*(15.875)**2,math.pi/4*19.05**2; re=101.6
for mu in (1.0,1.5):
    a=mu; Ff=M_*9.81*(1-yc/1600)+M_*a*9.81*h/1600; Fr=M_*9.81-Ff
    for mp in (.35,.45):
        pf=mu*Ff/2*RL/(2*mp*A1/2*re); pr=mu*max(Fr,0)/2*RL/(2*mp*A2/2*re); foot=(pf*mcF+pr*mcR)/5.8; R_[f'brakes grip {mu} pad {mp}']=dict(front_bar=round(pf*10,1),rear_bar=round(pr*10,1),foot_N=round(foot),front_share=round(pf*mcF/(pf*mcF+pr*mcR),2))
R_['2000 N on the pedal, front line bar']=2000*5.8*.6/mcF*10
R_['disc temperature rise one stop from 100 km/h, front, K']=.5*M_*(100/3.6)**2*.68/2/(.51*480)
for k,v in R_.items(): print(k,v if isinstance(v,dict) else round(v,2))
json.dump(R_,open('perf.json','w'),indent=1)
