"""Wheel load cases -> link forces (left and right), strength of arms, rods, rod ends. Tyre forces: grip 1.7 (strength case), 1.2 dynamic factor on every quasi-static case."""
from vehicle import *
DYN=1.2; mu=1.7; h=c[2]; W=m*g; RD=1-rear
def fz(ax, ay):
    """ax>0 accelerating, ay>0 turning so that load goes to the LEFT wheels; returns dict corner->Fz (lateral split by axle weight, roll stiffness 50/50)"""
    lf=W*RD-W*ax*h/WB; lr=W*rear+W*ax*h/WB; tf=W*ay*h*RD/(TF/1000)/1000; tr=W*ay*h*rear/(TR/1000)/1000
    d=dict(FL=lf/2+tf,FR=lf/2-tf,RL=lr/2+tr,RR=lr/2-tr); neg=sum(-v for v in d.values() if v<0)
    return {k:max(v,0.) for k,v in d.items()}
CASES={}
def case(n, ax, ay, dyn=DYN):
    z=fz(ax,ay); out={}
    tot={'F':z['FL']+z['FR'],'R':z['RL']+z['RR']}
    for k,v in z.items():
        fx=0
        if ax<0: fx=-ax*W*(v/sum(z.values()))                         # braking: ground pushes the tyre rearward (+y)
        elif ax>0 and k[0]=='R': fx=-ax*W*v/tot['R']                   # driving: forward (-y)
        lat=-ay*W*v/sum(z.values())                                    # load to the left = turning right: ground pushes the car to its right (-x)
        out[k]=np.array([lat,fx,v])*dyn
    CASES[n]=out
case('cornering 1.7 g',0,1.7); case('braking 1.6 g',-1.6,0); case('acceleration 0.6 g (motor peak)',.6,0); case('corner 1.2 + brake 1.2 g',-1.2,1.2); case('corner 1.4 + drive 0.5 g',.5,1.4)
st=fz(0,0); CASES['bump 3.5 g, all wheels']={k:np.array([0,0,3.5*v]) for k,v in st.items()}
CASES['kerb 3 g one front + 1 g back']={**{k:np.array([0,0,v]) for k,v in st.items()},'FL':np.array([0,1.0*st['FL'],3*st['FL']])}
CASES['kerb 3 g one rear + 1 g back']={**{k:np.array([0,0,v]) for k,v in st.items()},'RL':np.array([0,1.0*st['RL'],3*st['RL']])}
CASES['backwards into a stop 1 g']={k:np.array([0,-1.0*v,v])*DYN for k,v in st.items()}
def mir(F): return np.array([-F[0],F[1],F[2]])
def links(cn, k):
    """link forces for one corner in its own (left-handed) axes; drive torque is reacted by the half shaft (not the upright), brake torque by the upright"""
    F=CASES[cn][k]; F=F if k[1]=='L' else mir(F); co=f if k[0]=='F' else r
    M=np.zeros(3)
    if F[1]<0 and k[0]=='R' and 'backwards' not in cn: M=-np.cross([0,0,-RL],[0,F[1],0])       # drive torque does not load the upright
    return co.link_forces(F,M)
if __name__=='__main__':
    t58=Tube(15.875,1.473); Sy=460.                               # 4130N 5/8 x 0.058
    print('arm tube A %.1f mm2, I %.0f'%(t58.A,t58.I)); worst={}
    for cn in CASES:
        for k in CASES[cn]:
            L=links(cn,k); 
            for n,v in L.items():
                if n=='r': continue
                q=(k[0],n); mag=float(np.linalg.norm(v)) if np.ndim(v) else float(v)
                w=worst.setdefault(q,[0,0,'','']); 
                if mag>w[0]: w[0]=mag; w[2]=cn+' '+k
                if mag<w[1]: w[1]=mag; w[3]=cn+' '+k
    H={'F':f.h,'R':r.h}; ln=dict(UF=('UF','UB'),UR=('UR','UB'),TIE=('TI','TO'),ROD=('PO','PI'))
    for (ax,n),w in sorted(worst.items()):
        s=''
        if n in ln:
            l=norm(H[ax][ln[n][0]]-H[ax][ln[n][1]]); pc=math.pi**2*205000*t58.I/l**2; s=' L %.0f buckling SF %.1f stress SF %.1f rod end 34 kN SF %.1f'%(l,pc/max(1,-w[1]),Sy*t58.A/max(w[0],-w[1]),34000/max(w[0],-w[1]))
        print(ax,n,'max %.0f (%s) min %.0f (%s)'%(w[0],w[2],w[1],w[3]),s)
    json.dump({f'{a}_{b}':v for (a,b),v in worst.items()},open('links.json','w'),indent=1)
