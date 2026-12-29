"""Space-frame check: suspension cases with inertia relief, roll-over / side / belt cases, torsional stiffness. 4130N or DOM: allowables below."""
import io, contextlib, sys
with contextlib.redirect_stdout(io.StringIO()):
    from loads import *
from beamfea import Frame
STIFF=Tube(30,10); 
ATT={}                                                           # hardpoint -> tube base name it is tabbed to
ATTF=dict(UF='fbs_up2',UR='fbs_up2',LF='fbs_low2',LR='fbs_low2',TI=None,RP='N:FBN',DC='damper_front')
ATTR=dict(UF='vert_r1',UR='mhbs_up2',LF='rail_r1',LR='rail_r2',TI='vert_r2',RP='mhbs_up2',DC='rbh_top')
def build(ext=()):
    fr=Frame(); P={k:np.array(v,float) for k,v in N.items()}
    att={}                                                       # tube -> list of (t, hardpoint node)
    pts={}
    def attach(name,p,tube):
        a,b=next((x[1],x[2]) for x in T if x[0]==tube); d=P[b]-P[a]; t=float(np.clip(np.dot(np.array(p)-P[a],d)/np.dot(d,d),.0,1.)); pts[name]=np.array(p,float); att.setdefault(tube,[]).append((t,name))
    stiff=[]
    for ax,hp,A_ in (('F',HPF,ATTF),('R',HPR,ATTR)):
        for sd in 'LR':
            for k,tb in A_.items():
                p=np.array(hp[k],float); p=p if sd=='L' else p*[-1,1,1]; nm=ax+k+sd
                if tb is None: pts[nm]=p; continue
                if tb.startswith('N:'): pts[nm]=p; stiff.append((nm,tb[2:]+sd)); continue
                attach(nm,p,tb if tb in [x[0] for x in T] else tb+'_'+sd)
    for nm,p,tb in ext: attach(nm,p,tb)
    for nm,q,tb in (('CTj',N['CT'],'front_hoop_3'),('CDj',N['CD'],'damper_front'),('PBj',None,None)):
        if tb: attach(nm,np.array(q)+[0,.6,0],tb); stiff.append((nm,nm[:2]))
    for a_,b_,t_ in (('PBL','PBR','fbs_low1'),('RKL','RKR','fbs_low2')):
        for q_,s_ in ((a_,'_L'),(b_,'_R')): attach(q_+'j',np.array(N[q_])+[.6*(1 if s_=='_L' else -1),0,.3],t_+s_); stiff.append((q_+'j',q_))
    # steering rack: plate between the two front floor cross tubes' nodes
    stiff += [('FTIL','RKL'),('FTIR','RKR'),('FTIL','FTIR')]
    stiff += [('FDCL','FDCR'),('RDCL','RDCR')]                    # one common plate carries both dampers' inner ends
    # motor plate (6061, 12.7 mm), two differential carriers, as stiff links
    stiff += [('mot1','mot2'),('mot2','mot3'),('mot1','mot3'),('dif1','dif3'),('dif2','dif4')]
    # masses on tubes
    for nm,p,tb in MASSPTS: attach(nm,p,tb)
    for n,p in P.items(): fr.node(n,p)
    for n,p in pts.items(): fr.node(n,p)
    for name,a,b,s,_ in T:
        L=sorted(att.get(name,[])); prev=a; ia=P[a]; ib=P[b]; i=0; done={}
        for t,h in L:
            key=round(t,3)
            if key in done: fr.add('stiff_'+h,done[key],h,STIFF); continue
            q=ia+(ib-ia)*t
            if t<.02: qn=a
            elif t>.98: qn=b
            else:
                qn=f'{name}@{key}'; fr.node(qn,q); fr.add(f'{name}#{i}',prev,qn,SIZE[s]); i+=1; prev=qn
            done[key]=qn
            if np.linalg.norm(pts[h]-fr.pos[fr.n[qn]])>1e-3: fr.add('stiff_'+h,qn,h,STIFF)
            else: fr.add('stiff_'+h,qn,h+'~',STIFF) if False else None
        fr.add(f'{name}#{i}',prev,b,SIZE[s])
    for a,b in stiff: fr.add('stiff_'+a+b,a,b,STIFF)
    return fr
MASSPTS=[('mot1',(27,YPR,140),'pack_rear'),('mot2',(27,YR1,170),'cross_r1b'),('mot3',(27,YR1,360),'cross_r1t'),
 ('dif1',(CARR[0],YRM,190),'cross_rmb'),('dif2',(CARR[1],YRM,190),'cross_rmb'),('dif3',(CARR[0],YR1+20,370),'cross_r1t'),('dif4',(CARR[1],YR1+20,370),'cross_r1t'),
 ('pk1',(232,YPF+26,116),'pack_front'),('pk2',(-232,YPF+26,116),'pack_front'),('pk3',(232,YPR-26,126),'pack_rear'),('pk4',(-232,YPR-26,126),'pack_rear'),
 ('pk5',(272,834,318),'sis_up_a_L'),('pk6',(-272,834,318),'sis_up_a_R'),('pk7',(272,1146,296),'main_hoop_0'),('pk8',(-272,1146,296),'main_hoop_8'),
 ('drv1',(200,YLB,100),'belt'),('drv2',(-200,YLB,100),'belt')]
# where each lumped mass hangs: node list with shares
PK=['pk%d'%i for i in range(1,9)]
HANG={'motor ME1616':['mot1','mot2','mot3'],'motor plate, sprocket, chain, guard':['mot1','mot2','mot3'],'differential + rear sprocket + carriers':['dif1','dif2','dif3','dif4'],
 'battery pack complete':PK,'driver 80 kg':['drv1','drv2','drv1','drv2','FHBL','FHBR'],'controller Gen4 Size 6 + plate':['R1TL','R1TR','MHUL','MHUR'],
 'impact attenuator + plate':['BTL','BTR','BBL','BBR'],'pedal box + cylinders + pads':['F1BL','F1BR','BBL','BBR'],'rack + column + wheel':['F1BL','F1BR','FHCL','FHCR'],
 'seat, foam, belts, head restraint':['drv1','drv2','SBL','SBR'],'front dampers + springs':['FBNL','FBNR'],'rear dampers + springs':['R2TL','R2TR']}
UNS=('wheels','hub','arms','half shafts')
def suspension_loads(cn):
    ld={}
    def add(n,F): ld[n]=ld.get(n,np.zeros(6))+np.concatenate([F,np.zeros(3)])
    for k in CASES[cn]:
        L=links(cn,k); ax,sd=k; r_=L['r']; hp=(f if ax=='F' else r).h; s=np.array([1,1,1]) if sd=='L' else np.array([-1,1,1])
        u=lambda a,b:(b-a)/norm(b-a)
        add(ax+'UF'+sd, L['UF']*u(hp['UF'],r_['UB'])*s); add(ax+'UR'+sd, L['UR']*u(hp['UR'],r_['UB'])*s)
        add(ax+'TI'+sd, L['TIE']*u(hp['TI'],r_['TO'])*s)
        add(ax+'LF'+sd,-L['LF_xyz']*s); add(ax+'LR'+sd,-L['LR_xyz']*s); add(ax+'RP'+sd,-L['RP_xyz']*s); add(ax+'DC'+sd,-L['DAMPER']*u(r_['DR'],hp['DC'])*s)
        if CASES[cn][k][1]<0 and ax=='R' and 'backwards' not in cn: pass
    return ld
def chain_loads(ld, wheel_force):
    """chain tension pulls motor back and differential forward; torque reactions close through the plates"""
    rs=273/2.; rm=71.3/2; Tq=wheel_force*RL; Fc=Tq/rs; d=np.array([0,1.,.09]); d/=norm(d)
    def add(n,F): ld[n]=ld.get(n,np.zeros(6))+np.concatenate([F,np.zeros(3)])
    xc,(ys,zs)=XCH,DIF
    def spread(names,F,at):
        P=np.array([pt(n) for n in names]); c_=P.mean(0); M=np.cross(at-c_,F); A_=np.zeros((6,3*len(names)))
        for i,p in enumerate(P):
            A_[:3,3*i:3*i+3]=np.eye(3); q=p-c_; A_[3:,3*i:3*i+3]=[[0,-q[2],q[1]],[q[2],0,-q[0]],[-q[1],q[0],0]]
        x=np.linalg.pinv(A_)@np.concatenate([F,M]); [add(n,x[3*i:3*i+3]) for i,n in enumerate(names)]
    spread(['mot1','mot2','mot3'],Fc*d,np.array([xc,MOT[0],MOT[1]+rm])); spread(['dif1','dif2','dif3','dif4'],-Fc*d,np.array([xc,ys,zs+rs]))
def pt(n): return dict((a,np.array(b,float)) for a,b,_ in MASSPTS).get(n, np.array(N[n],float) if n in N else None)
def relief(fr, ld):
    """balance the applied loads with the inertia of the hanging masses and tubes (rigid-body accelerations)"""
    M=[]                                                          # (node, kg)
    for it in MASS+DRIVER:
        if it[0]=='frame tubes' or any(it[0].startswith(x) or ' '+x in it[0].split(',')[0] for x in UNS): continue
        nd=HANG.get(it[0]) or ['FHUL','FHUR','MHUL','MHUR','MHBL','MHBR','FHBL','FHBR']
        M+=[(n,it[1]/len(nd)) for n in nd]
    for _,a,b,t,_ in fr.el:
        if t is STIFF: continue
        w=norm(fr.pos[a]-fr.pos[b])*t.A*7.85e-6/2; inv=fr.__dict__.setdefault('_inv',{v:k for k,v in fr.n.items()}); M+=[(inv[a],w),(inv[b],w)]
    p=lambda n:fr.pos[fr.n[n]]
    mt=sum(w for _,w in M); c_=sum(w*p(n) for n,w in M)/mt
    F=sum(v[:3] for v in ld.values()); Mo=sum(np.cross(p(n)-c_,v[:3])+v[3:] for n,v in ld.items())
    I=sum(w*(np.dot(p(n)-c_,p(n)-c_)*np.eye(3)-np.outer(p(n)-c_,p(n)-c_)) for n,w in M); a=F/mt; al=np.linalg.solve(I,Mo)
    for n,w in M: ld[n]=ld.get(n,np.zeros(6))+np.concatenate([-w*(a+np.cross(al,p(n)-c_)),np.zeros(3)])
    return a
FIXM={'MHBL':'xyz','MHBR':'yz','FHBL':'z'}
SY=305.; SYW=180.                                                 # FSAE values, any steel: yield, welded yield
def show(cn, m, u=None, top=6, tag=''):
    g_={}
    for e in m:
        if e['name'].startswith('stiff'): continue
        b=e['name'].split('#')[0]
        if b not in g_ or e['vm']>g_[b]['vm']: g_[b]=e
    w=sorted(g_.values(),key=lambda e:-e['vm'])[:top]; bk=max(e['buck'] for e in m if not e['name'].startswith('stiff'))
    print(f"{cn:34s} {tag} max {w[0]['vm']:.0f} MPa, worst buckling use {bk:.2f} | "+', '.join(f"{e['name'].split('#')[0]} {e['vm']:.0f}" for e in w)); return w[0]['vm'],bk
def run(verbose=True):
    fr=build(); res={}
    for cn in CASES:
        ld=suspension_loads(cn)
        if 'drive' in cn or 'accel' in cn: chain_loads(ld, sum(-CASES[cn][k][1] for k in ('RL','RR')))
        a=relief(fr,ld); u,m_,R=fr.solve(ld,FIXM); rr=max(abs(R[6*fr.n[n]+i]) for n in FIXM for i in range(3)); assert rr<5,(cn,rr)
        res[cn]=show(cn,m_)
    HF={'MHBL':'xyz','MHBR':'xyz','FHBL':'xyz','FHBR':'xyz'}
    S={'roll-over main hoop 6/5/-9 kN':({'MHCL':[2500,3000,-4500],'MHCR':[2500,3000,-4500]},HF,'MHCL'),
       'roll-over front hoop 6/5/-9 kN':({'FHCL':[2500,3000,-4500],'FHCR':[2500,3000,-4500]},HF,'FHCL'),
       'front hoop load forward':({'FHCL':[0,-3000,-4500],'FHCR':[0,-3000,-4500]},HF,'FHCL'),
       'lap and crotch belts 13 kN, 59 deg':({'drv1':[0,-6500*.515,6500*.857],'drv2':[0,-6500*.515,6500*.857]},HF,'drv1'),
       'side impact 7 kN':({'LBL':[-3500,0,0],'PFL':[-3500,0,0]},HF,'LBL'),
       'shoulder belts 13 kN forward':({'SBL':[0,-6500,0],'SBR':[0,-6500,0]},HF,'SBL'),
       'battery 40 g rearward':({n:[0,45*40*9.81/8,0] for n in PK},HF,'pk3'),
       'battery 40 g sideways':({n:[45*40*9.81/8,0,0] for n in PK},HF,'pk3'),
       'battery 20 g down':({n:[0,0,-45*20*9.81/8] for n in PK},HF,'pk3'),
       'brake pedal 2000 N':({'PBL':[0,-1000,-925],'PBR':[0,-1000,-925],'F1BL':[0,0,925],'F1BR':[0,0,925]},HF,'PBL'),
       'steering wheel 400 N down':({'CB':[0,0,-600,-60000,0,0]},HF,'CB'),
       'jacking at rear bulkhead 1.5 g':({'R2BL':[0,0,1200],'R2BR':[0,0,1200]},HF,'R2BL')}
    for cn,(ld,fx,dn) in S.items():
        u,m_,R=fr.solve(ld,fx); d=norm(fr.disp(u,dn)); res[cn]=show(cn,m_,tag='defl %.1f mm'%d)+(d,)
    w=(0,'')
    for n in PK:                                                  # corner method: every single mount takes a quarter of the pack at 40 g, in any direction
        for d in ([1,0,0],[0,1,0],[0,0,1],[0,0,-1]):
            u,m_,R=fr.solve({n:[45*40*9.81/4*q for q in d]},HF); q=max((e['vm'],e['name']) for e in m_ if not e['name'].startswith('stiff')); w=max(w,(q[0],q[1],n,d))
    print('battery, one mount alone 4.4 kN, worst: %.0f MPa in %s (mount %s, %s)'%w); res['battery, one corner mount alone 4.4 kN']=(w[0],0.,0.)
    # torsional stiffness: rear pickups held, opposite vertical forces at the front rocker/lower pivots
    F0=1000.; ld={'F1BL':[0,0,F0],'F1BR':[0,0,-F0]}; fx={'R1BL':'xyz','R1BR':'xyz','R2BL':'xyz','R2BR':'xyz','R1TL':'xyz','R1TR':'xyz'}
    u,m_,R=fr.solve(ld,fx); dz=fr.disp(u,'F1BL')[2]-fr.disp(u,'F1BR')[2]; b=2*N['F1BL'][0]; K=F0*b/1000/math.degrees(dz/b); print('torsional stiffness front axle to rear axle: %.0f Nm/deg'%K); res['torsion']=K
    print('frame tube mass %.1f kg'%FRAME_KG); return fr,res
if __name__=='__main__':
    fr,res=run(); json.dump(res,open('frame.json','w'),indent=1)
