"""Hand checks of joints and small parts. Loads from loads.py (1.2 dynamic factor, grip 1.7, 3.5 g bump included). Writes details.json"""
import io,contextlib,json,math
with contextlib.redirect_stdout(io.StringIO()):
    from loads import *
from beamfea import Frame
W=lambda ax,n:max(float(norm(links(c_,k)[n])) if np.ndim(links(c_,k)[n]) else abs(links(c_,k)[n]) for c_ in CASES for k in CASES[c_] if k[0]==ax)
out=[]
def row(what,load,stress,allow,note=''): out.append(dict(what=what,load=load,value=round(stress),limit=allow,sf=round(allow/stress,1),note=note))
AN5=math.pi/4*7.94**2; AN6=math.pi/4*9.53**2
p=max(W('F','LR_xyz'),W('F','LF_xyz'),W('R','LF_xyz'),W('R','LR_xyz')); row('AN5 bolt, inner arm pivot, double shear',f'{p/1000:.1f} kN',p/2/AN5,517,'shear strength of AN bolts, 75 ksi')
row('Bracket 3.2 mm, bearing of the bolt',f'{p/1000:.1f} kN',p/2/(7.94*3.2),1.5*435); row('Bracket weld, 2 x 24 mm each plate, 2.5 mm throat',f'{p/1000:.1f} kN',p/2/(2*24*2.5),0.6*300,'welded strength of the rules, 300 MPa')
b=max(W('F','LB_xyz'),W('R','LB_xyz')); row('AN6 bolt, lower ball joint, bending over the 24 mm fork',f'{b/1000:.1f} kN',b*24/4/(math.pi*9.53**3/32),660,'yield of AN bolts, about 96 ksi')
# lower arm as a small frame: legs, web, pushrod ears
t=Tube(15.875,1.473); worst=0
for ax,co,ck in (('F',f,CASES),('R',r,CASES)):
    h=co.h
    for cn in ck:
        for k in ck[cn]:
            if k[0]!=ax: continue
            L_=links(cn,k); fr=Frame(); q=lambda a,b_,s:h[a]+(h[b_]-h[a])*s
            for n,v in (('LF',h['LF']),('LR',h['LR']),('LB',h['LB']),('wf',q('LB','LF',.2)),('wr',q('LB','LR',.2)),('PO',h['PO'])): fr.node(n,v)
            big=Tube(24,6)
            for n,a,b_,tt in (('front leg','LF','wf',t),('rear leg','LR','wr',t),('fo','wf','LB',Tube(20,3)),('ro','wr','LB',Tube(20,3)),('web','wf','wr',big),('e1','PO','wf',big),('e2','PO','wr',big)): fr.add(n,a,b_,tt)
            u=(co.h['PI']-co.h['PO'])/norm(co.h['PI']-co.h['PO']); ld={'LB':L_['LB_xyz'],'PO':L_['ROD']*u}
            _,m_,_=fr.solve(ld,{'LF':'xyz','LR':'xyz'}); s_=max(e['vm'] for e in m_ if 'leg' in e['name']); 
            if s_>worst: worst,wc=s_,f'{cn} {k}'
row('Lower arm legs, pushrod bending included',wc,worst,435,'4130 normalised, away from the weld'); 
ro=max(W('F','ROD'),W('R','ROD')); row('Pushrod, rod end thread root',f'{ro/1000:.1f} kN',ro/ (math.pi/4*6.7**2),690)
Tq=120*54/14; Fc=Tq/.1365; row('Chain pull on the M8 bolts of one carrier tab (all on one)',f'{Fc/1000:.1f} kN',Fc/2/36.6,0.6*1000,'class 10.9')
row('Motor key 3/16 x 32 mm',f'120 Nm',120e3/11.1/(4.78*32),0.58*400); row('Half shaft, solid part equivalent, half the torque x 1.5',f'{Tq*.75:.0f} Nm',Tq*.75e3/(math.pi/16*(20.32**4-12.7**4)/20.32),0.58*1000,'4340 heat treated, EST')
row('Battery corner, two M8 bolts',f'4.4 kN',4414/2/36.6,0.6*1000); row('Upper battery plate 60 x 6.35, bending over 22 mm',f'4.4 kN',4414*22/(60*6.35**2/6),435)
row('Harness eye insert weld, 60 mm x 3 mm',f'15 kN',15000/(60*3),0.6*300 if False else 180,'rule load on one belt')
row('Brake pedal plate, 6 bolts M8, 2000 N at 203 mm',f'{2000*203/50.8/3/1000:.1f} kN each',2000*203/50.8/3/36.6,640)
for o in out: print(o)
json.dump(out,open('details.json','w'),indent=1)
