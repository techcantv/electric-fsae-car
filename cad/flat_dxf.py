"""Flat outlines (DXF, mm) of every sheet part, from the STEP files. A solid counts as flat if volume = face area x thickness."""
import sys,os,glob,json
from build123d import *
import ezdxf
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','manufacturing'); rep=[]
def out(face,fn):
    pl=Plane(face.center(),z_dir=face.normal_at()); f=pl.to_local_coords(face)
    ex=ExportDXF(unit=Unit.MM); ex.add_layer('CUT'); ex.add_shape(f.edges(),layer='CUT'); ex.write(fn); b=f.bounding_box(); return round(b.size.X,1),round(b.size.Y,1)
for p in sys.argv[1:]:
    s=import_step(f'{M}/step/{p}.step'); k=0
    for i,so in enumerate(s.solids()):
        pf=[f for f in so.faces() if f.geom_type==GeomType.PLANE]
        if not pf: continue
        f=max(pf,key=lambda f:f.area); t=so.volume/f.area
        op=[g for g in pf if abs(g.normal_at().dot(f.normal_at())+1)<1e-4]; d=min((abs((g.center()-f.center()).dot(f.normal_at())) for g in op if abs(g.area-f.area)/f.area<.25),default=0)
        if d and abs(t-d)/d<.12 and f.area>120: k+=1; sz=out(f,f'{M}/dxf/{p}_{k}.dxf'); rep.append(dict(part=p,n=k,thickness=round(d,2),size=sz,ratio=round(t/d,3)))
        else: rep.append(dict(part=p,n=0,thickness=None,size=None,note='not flat or has extra features: use the STEP'))
json.dump(rep,open(f'{M}/dxf/report_{sys.argv[1]}.json','w'),indent=1); [print(r) for r in rep]
