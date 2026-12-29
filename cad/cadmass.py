"""Mass and centre of gravity from the built model (closed-mesh centroids), compared with calc/car.py"""
import json,base64,numpy as np,sys,collections,os,io,contextlib
d=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'built.json'))
def arr(s):
    b=base64.b64decode(s) if isinstance(s,str) else None
    return b
C={}
for k,s in d['shapes'].items():
    p=np.frombuffer(arr(s['positions']),dtype='<f4').reshape(-1,3).astype(float); key=next(x for x in ('indices','triangles','index') if x in s)
    t=np.frombuffer(arr(s[key]),dtype='<u4').reshape(-1,3); a,b,c=p[t[:,0]],p[t[:,1]],p[t[:,2]]; v=np.einsum('ij,ij->i',a,np.cross(b,c))/6; C[k]=((a+b+c)/4*v[:,None]).sum(0)/v.sum()
M=0; S=np.zeros(3); G=collections.Counter()
for b in d['bodies']:
    m=np.array(b['matrix'],float).reshape(4,4); m=m.T if abs(m[0,3])+abs(m[1,3])+abs(m[2,3])<1e-9 else m
    c=m[:3,:3]@C[b['shape']]+m[:3,3]; g=b['grams']/1000; M+=g; S+=g*c; G[b['file'][:-5]]+=g
cg=S/M; print('model: %.1f kg, CG x %.0f y %.0f z %.0f'%(M,*cg))
extra=[('wiring, connectors, fasteners, hoses, water, belts, paint',11.0,0,900,330),('pack busbars, plugs, precharge, liner',4.0,0,996,215)]
m2=M+sum(e[1] for e in extra); c2=(S+sum(e[1]*np.array(e[2:]) for e in extra))/m2; dr=80.; c3=(c2*m2+dr*np.array([0,640,390.]))/(m2+dr)
print('with undrawn parts (EST): %.1f kg, CG y %.0f z %.0f; with 80 kg driver %.1f kg, y %.0f z %.0f, front/rear %.1f/%.1f, tip angle %.1f'%(m2,*c2[1:],m2+dr,*c3[1:],100*(1-c3[1]/1600),100*c3[1]/1600,np.degrees(np.arctan(590/c3[2]))))
json.dump(dict(model_kg=M,car_kg=m2,car_cg=c2.tolist(),with_driver=m2+dr,cg=c3.tolist(),groups=dict(G)),open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','calc/cadmass.json'),'w'),indent=1)
