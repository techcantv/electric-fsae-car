"""Workshop drawings (PDF, one page a part) from the STEP files: three views to scale and a table of the features that must be right."""
import sys,os,math; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','calc'))
import io,contextlib
from build123d import *
from car import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.backends.backend_pdf import PdfPages
M_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','manufacturing'); F_=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
HF,HR=HPF,HPR
def upright(ax):
    h=HF if ax=='front' else HR; cx=(TF/2-15.6) if ax=='front' else (TR/2-17); t=26 if ax=='front' else 30; bore=58.738 if ax=='front' else 94.458; s=1 if ax=='front' else -1; x0=cx-t/2; yc=h['WC'][1]; fx=(TF/2 if ax=='front' else TR/2)+36-43.3+(0 if ax=='front' else .7)
    r=lambda p:'(%s, %s, %s)'%tuple(F_(a) for a in (p[0]-x0,p[1]-yc,p[2]-260))
    return [('Zero point','inboard face of the main plate, on the wheel axis; x outboard, y rearward, z up',''),
     ('A  Two cup seats',f'dia {bore}, one from each side, up to a 3.00 rib','fit from the Timken table for the cup in aluminium (interference); both seats coaxial within 0.02'),
     ('B  Rib','3.00 wide, bore '+('52' if ax=='front' else '86'),'faces square to the axis and parallel within 0.02'),
     ('C  Lower ball joint',f'bolt hole 9.53 H8 at {r(h["LB"])}, axis z','fork gap 24.0 +0.1/0, faces +-12 from the point'),
     ('D  Upper ball joint',f'bolt hole 9.53 H8 at {r(h["UB"])}, axis z','same fork'),
     ('E  '+('Steering arm' if ax=='front' else 'Toe link'),f'bolt hole 7.94 H8 at {r(h["TO"])}, axis z','fork gap 13.2 +0.1/0'),
     ('F  Caliper face',f'x = {F_(fx-x0)} from the zero face, square to the axis','within 0.05; bolt holes 8.4, 63.5 apart, on a line 83.3 '+('behind' if s>0 else 'ahead of')+' the axis'),
     ('Corners','every inside corner radius 3 or more, no tool marks across the spine','the strength check assumes this'),
     ('Material','7075-T6 plate or bar with certificate. 2 left as drawn, 2'.replace('2 left as drawn, 2','1 as drawn (left), 1')+' mirrored (right)','deburr, dye check before assembly')]
D=[('upright_front','Front upright',upright('front'),(0,1,0)),('upright_rear','Rear upright',upright('rear'),(0,1,0)),
 ('spacer','Wheel spacer, 4 off',[('Thickness','10.00','+-0.05, faces parallel within 0.02'),('Outside spigot','56.0 dia x 5, to fit the wheel bore','measure the real wheel, 0.05 clearance'),('Inside bore','50.80 for 2 front, 49.96 for 2 rear, to fit the hub pilot','measure the real hub, 0.03 clearance'),('Stud holes','4 x 10.0 on 100.0','position 0.1'),('Material','6061-T6 or 7075-T6','')],None),
 ('rocker_front','Front rocker, 1 left + 1 right',[('Pivot bore','21 mm housing bore for the needle bearing','fit from the Nadella sheet'),('Pushrod and damper holes','8.0 (5/16 bolt), positions from the STEP','+-0.05, parallel to the bore within 0.05'),('Slot between the arms','13.2 wide','+0.1/0'),('Material','7075-T6','')],None),
 ('rocker_rear','Rear rocker, 1 left + 1 right',[('Pivot bore','21 mm housing bore for the needle bearing','fit from the Nadella sheet'),('Pushrod and damper holes','8.0 (5/16 bolt), positions from the STEP','+-0.05, parallel to the bore within 0.05'),('Slot between the arms','13.2 wide','+0.1/0'),('Material','7075-T6','')],None),
 ('motor_plate','Motor plate',[('Motor register','114.5 wide slot, 14 mm travel','the motor boss is 114.30 / 114.25'),('Bolt slots','4 x 8.4 for 5/16-18 on a 149.2 circle','bolts enter the motor at most 19 mm'),('Thickness','12.7','6061-T6 plate'),('Tube notches','fit the welded saddles on the three frame tubes','trim to the real frame')],None),
 ('carrier_left','Differential carrier, left',[('HOLD','do not machine before the real differential is measured','bearing distance, shoulder and flange positions'),('Bearing seat','80 dia for 6010-2RS','fit K7, 16 deep'),('Axis','straight line through both carriers within 0.05 when bolted in the car','line-bore or shim'),('Material','7075-T6 plate 16','')],None),
 ('carrier_right','Differential carrier, right',[('HOLD','do not machine before the real differential is measured','bearing distance, shoulder and flange positions'),('Bearing seat','80 dia for 6010-2RS','fit K7, 16 deep'),('Material','7075-T6 plate 16','')],None)]
def lines(edges):
    out=[]
    for e in edges:
        n=2 if e.geom_type==GeomType.LINE else 24; p=[e.position_at(i/(n-1)) for i in range(n)]; out.append(([q.X for q in p],[q.Y for q in p]))
    return out
def page(pdf,fn,title,tab):
    s=import_step(f'{M_}/step/{fn}.step'); c=s.bounding_box().center(); fig=plt.figure(figsize=(11,8.5)); sz=s.bounding_box().size
    V=[('Seen from outboard',(1,0,0),(0,0,1)),('Seen from the rear',(0,1,0),(0,0,1)),('Seen from above',(0,0,1),(0,1,0))]
    if fn.startswith('rocker'): V=[('Side',(0,0,1),(0,1,0)),('Edge',(1,0,0),(0,1,0)),('Edge',(0,1,0),(0,0,1))]
    P=[]
    for n,d,u in V:
        o=c+Vector(*d)*2000; v,h=s.project_to_viewport(o,u,c); P.append((n,lines(v),lines(h)))
    ext=[(max(max(a) for a,_ in v)-min(min(a) for a,_ in v),max(max(b) for _,b in v)-min(min(b) for _,b in v)) for _,v,_ in P]
    avail=(3.35*25.4,3.95*25.4); raw=min(min(avail[0]/w,avail[1]/h) for w,h in ext); sc=next(k for k in (2,1.5,1,.75,.5,.4,.3,.25,.2,.1) if k<=raw)
    for i,((n,v,h),(w,ht)) in enumerate(zip(P,ext)):
        ax=fig.add_axes([.035+i*.32,.385,.305,.47]); ax.axis('off'); W=.305*11*25.4/sc; H=.47*8.5*25.4/sc
        for a,b in h: ax.plot(a,b,color='#9aa7b1',lw=.4,ls=(0,(4,2)))
        for a,b in v: ax.plot(a,b,color='k',lw=.8)
        mx=(max(max(a) for a,_ in v)+min(min(a) for a,_ in v))/2; my=(max(max(b) for _,b in v)+min(min(b) for _,b in v))/2; ax.set_xlim(mx-W/2,mx+W/2); ax.set_ylim(my-H/2,my+H/2); ax.set_title(f'{n}\n{w:.1f} x {ht:.1f} mm overall',fontsize=8)
    fig.text(.04,.95,title,fontsize=15,weight='bold'); fig.text(.04,.925,f'{fn}.step is the master for every size not listed. mm, drawn {sc:g} : 1 on Letter. General tolerance +-0.1.',fontsize=8)
    y=.355
    import textwrap
    for a,b,k in tab:
        B_=textwrap.wrap(b,72) or ['']; K=textwrap.wrap(k,62) or ['']; fig.text(.04,y,a,fontsize=8,weight='bold'); 
        for j,q in enumerate(B_): fig.text(.19,y-j*.018,q,fontsize=8)
        for j,q in enumerate(K): fig.text(.60,y-j*.018,q,fontsize=8)
        y-=.018*max(len(B_),len(K))+.012
    fig.text(.04,.02,'Design only, not built or tested. Have a qualified person check the part before use.',fontsize=7,color='#555'); pdf.savefig(fig); plt.close(fig)
only=sys.argv[1:]
for fn,t,tab,_ in D:
    if only and fn not in only: continue
    with PdfPages(f'{M_}/drawings/{fn}.pdf') as pdf: page(pdf,fn,t,tab)
