"""Stress tests of the uprights, saved with the model. Loads from calc/corner_loads.json"""
import json,os,sys
from susp_cad import *
C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','calc/corner_loads.json')))
N_=lambda v:[f'{x:.0f} N' if abs(x)>=.5 else 0 for x in v]
def test(fn,title,ax,key,h,cx,bore,t0):
    c=C[key]; yc=h['WC'][1]; s=1 if ax=='front' else -1; q=lambda v:[f'{x:.3f} mm' for x in v]; x0=cx-t0/2; cd=(t0-3)/2
    fx=(TF/2 if ax=='front' else TR/2)+36-43.3+(0 if ax=='front' else .7)
    fr=[]
    for n,b,F in (('Upper joint',h['UB'],c['upper']),('Lower joint',h['LB'],c['lower'])):
        for z,m in ((17,'top'),(-17,'bottom')): fr.append(dict(name=f'{n} {m}',faces=[q([b[0]+4.7,b[1],b[2]+z])],force=N_([v/2 for v in F]),supports=False))
    for z,m in ((11,'top'),(-11,'bottom')): fr.append(dict(name=f'Tie rod {m}',faces=[q([h['TO'][0]+3.95,h['TO'][1],h['TO'][2]+z])],force=N_([v/2 for v in c['tie']]),supports=False))
    if c['brake_Nm']:
        F=c['brake_Nm']/.1016; dy=F*.0183/.0635
        for z,sg in ((291.75,-1),(228.25,1)): fr.append(dict(name='Caliper bolt '+('top' if z>260 else 'low'),faces=[q([fx-6,yc+s*83.3+4.15,z])],force=N_([0,sg*dy*s,F/2*s]),supports=False))
    cl=[dict(name='Bearing outside',faces=[q([x0+t0-cd/2,yc,260+bore/2])]),dict(name='Bearing inside',faces=[q([x0+cd/2,yc,260+bore/2])])]
    json.dump(dict(title=title,format='5.0',target=2,down=[0,0,-1],body='upright_'+ax+'_l',clamps=cl,forces=fr,inputs=[]),open(os.path.join(OUT,fn+'.test.txt'),'w'),indent=1)
test('front_upright','Front upright','front','F corner 1.2 + brake 1.2 g FL',FHL,TF/2-15.6,58.738,26)
test('rear_upright','Rear upright','rear','R cornering 1.7 g RL',RHL,TR/2-17.0,94.458,30)
