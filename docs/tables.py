"""Numbers for the build book, taken from the calculations so the text can never disagree with them. Writes data.json"""
import sys,os,json,math,io,contextlib
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','calc')); os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','calc'))
with contextlib.redirect_stdout(io.StringIO()):
    from loads import *
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); L=lambda p: json.load(open(R+'/'+p))
bom=L('bom/bom.json'); cut=L('manufacturing/cut_list.json'); fr=L('calc/frame.json'); pf=L('calc/perf.json'); cm=L('calc/cadmass.json'); ru=L('calc/rules_check.json')
nodes=[[k[:-1],*[round(v,1) for v in N[k]]] for k in N if k.endswith('L')]+[[k,*[round(v,1) for v in N[k]]] for k in N if not k.endswith(('L','R')) or k in('CT','CB','CD')]
hp=[[a+' '+n,*[round(float(v),1) for v in h[k]]] for a,h in (('Front',HPF),('Rear',HPR)) for k,n in (('UF','upper arm, front pivot'),('UR','upper arm, rear pivot'),('LF','lower arm, front pivot'),('LR','lower arm, rear pivot'),('TI','tie rod or toe link, inner'),('RP','rocker pivot'),('DC','damper, inner end'),('UB','upper ball joint'),('LB','lower ball joint'),('TO','tie rod or toe link, outer'),('PO','pushrod, lower end'))]
def travel(co):
    out=[]
    for d in (-27,-14,0,14,27): co._last={}; q=co.solve(d); out.append([d,round(float(q['camber']),2),round(float(q['toe']),3),round(float(q['damper']),1),round(co.mr(d*.95),3)])
    return out
ln=lambda a,b:round(float(norm(np.array(a)-np.array(b))),1)
links=[['Front pushrod',ln(HPF['PO'],HPF['PI'])],['Front tie rod',ln(HPF['TI'],HPF['TO'])],['Rear pushrod',ln(HPR['PO'],HPR['PI'])],['Rear toe link',ln(HPR['TI'],HPR['TO'])]]+[[f'{a} {"upper" if B=="UB" else "lower"} arm, {n} leg',ln(h[p],h[B])] for a,h in (('Front',HPF),('Rear',HPR)) for p,B,n in (('UF','UB','front'),('UR','UB','rear'),('LF','LB','front'),('LR','LB','rear'))]
stat=[{'case':k,'mpa':round(v[0]),'buck':round(v[1],2),'defl':(round(v[2],1) if len(v)>2 else None)} for k,v in fr.items() if isinstance(v,list)]
g={}; 
for b in bom: g[b['group']]=g.get(b['group'],0)+b['cad']
size={}
for c_ in cut: s=size.setdefault(c_['size_in'],[0,0]); s[0]+=c_['cut_length_mm']/1000; s[1]+=1
d=dict(nodes=nodes,hp=hp,front_travel=travel(f),rear_travel=travel(r),links=links,rc=[round(float(f.rollcentre()[0])),round(float(r.rollcentre()[0]))],stat=stat,torsion=round(fr['torsion']),frame_kg=round(FRAME_KG,1),perf=pf,mass=cm,rules=[dict(x,value=str(x['value'])) for x in ru],
 groups=[[k,round(v)] for k,v in g.items()],total=round(sum(g.values())),taxed=round(sum(g.values())*1.15),bom=bom,cut=cut,sizes=[[k,round(v[0],2),v[1]] for k,v in size.items()],est_share=round(100*sum(b['cad'] for b in bom if b['status'] in 'EQ')/sum(g.values())),wb=WB,tf=TF,tr=TR,details=L('calc/details.json'))
json.dump(d,open(R+'/docs/data.json','w'),indent=0,default=float); print('ok',len(nodes),'nodes',len(cut),'tubes')
