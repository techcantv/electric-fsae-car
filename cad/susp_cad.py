from pd import *; from car import *
from wishbone import Corner
ST='"4130 steel" (density: 7850 kg/m3, modulus: 205 GPa, yield: 435 MPa)'; AL7='"7075-T6"'; AL6='"6061-T6"'
STEEL='#8d949b'; ALU='#c3c8cd'; DARK='#2b2e33'; BLK='#1d1f22'; GOLD='#c9a227'; BLUE='#1f4e9e'; ARMC='#22262b'
u_=lambda v: np.array(v,float)/np.linalg.norm(v)
A3=lambda v: np.array(v,float)
FHL={k:A3(v) for k,v in HPF.items()}; RHL={k:A3(v) for k,v in HPR.items()}
def tubeaxis(n): t=next(x for x in T if x[0] in (n,n+'_L')); return A3(N[t[1]]),A3(N[t[2]]),SIZE[t[3]].od/2
def nearest(p,n):
    a,b,r=tubeaxis(n); d=b-a; s=np.clip(np.dot(p-a,d)/np.dot(d,d),0,1); return a+d*s
class Loc:
    """local frame: o origin, z axis, x axis"""
    def __init__(s,o,z,x): s.o=A3(o); s.z=u_(z); x=A3(x)-s.z*np.dot(x,s.z); s.x=u_(x); s.y=np.cross(s.z,s.x)
    def to(s,p): d=A3(p)-s.o; return np.array([np.dot(d,s.x),np.dot(d,s.y),np.dot(d,s.z)])
    def kw(s): return dict(at=s.o,z=s.z,x=s.x)
def mirkw(l):  # the same part mirrored to the right side: mirrored origin frame
    m=np.array([-1,1,1]); return dict(at=l.o*m,z=l.z*m,x=l.x*m)
def pair_at(name,fn,l,mirror=True):
    use(name+'_l',fn,**l.kw()); use(name+'_r',fn,mirror=True,**mirkw(l))
ALLT=[(n.lower(),A3(N[a]),A3(N[b]),SIZE[q].od) for n,a,b,q,_ in T if not n.startswith(('front_hoop','main_hoop'))]
ALLT+=[(n[:-1]+('r' if n[-1]=='l' else 'l') if n[-2:] in('_l','_r') else n+'_m',a*[-1,1,1],b*[-1,1,1],d) for n,a,b,d in ALLT if n.startswith('floor_x') or n=='rbh_diag']
ALLT=[(n if not (n.endswith('_l') or n.endswith('_r')) else n[:-1]+n[-1],a,b,d) for n,a,b,d in ALLT]
# ---------- bought joints ----------
def hardware():
    part('rod_end_516','Rod end 5/16','''ball_pocket_plan_note = 1
'''.replace('ball_pocket_plan_note = 1\n','')+'''sketch eye on xy(-4.3 mm) { ring = circle(d: 22.2 mm) + slot(from: [0, 0], to: [22 mm, 0], width: 11 mm) }
head = extrude(eye, 8.6 mm)
sketch shank_plan on yz(16 mm) { rod = circle(d: 7.94 mm) }
shank = extrude(shank_plan, 31.6 mm)
sketch ball_half on xz { b = path([7.9 mm, -5.55 mm], arc([7.9 mm, 5.55 mm], through: [9.7 mm, 0]), line([3.97 mm, 5.55 mm]), line([3.97 mm, -5.55 mm])) }
ball = revolve(ball_half, axis: y)
bore = hole(xy(20 mm), at: [0, 0], d: 7.94 mm)
sketch nut_plan on yz(24 mm) { hex = ngon(6, across: 12.7 mm) }
jam_nut = extrude(nut_plan, 5 mm)
''',ST,'#9aa1a8','bought','designation "Aurora AB-AMT-5 rod end, 5/16-24, with AN315-5 jam nut"')
    for ln in (22,26,32):
        part(f'bolt_{ln}',f'Bolt AN5 x {ln}',f'''sketch hexh on xy({ln/2+2:.1f} mm) {{ h = ngon(6, across: 12.7 mm) }}
head = extrude(hexh, 5 mm)
sketch wash on xy({ln/2:.1f} mm) {{ w = circle(d: 15 mm) }}
washer = extrude(wash, 2 mm)
sketch rod on xy(-{ln/2+9:.1f} mm) {{ s = circle(d: 7.94 mm) }}
shank = extrude(rod, {ln+10:.1f} mm)
sketch nutp on xy(-{ln/2:.1f} mm) {{ n = ngon(6, across: 12.7 mm) }}
nut = extrude(nutp, 7 mm, down: true)''','"alloy steel" (density: 7850 kg/m3)','#b9b08a','bought','designation "AN5 bolt, %d mm grip class, MS21042-5 all-metal lock nut"'%ln)
def tabs(name,p,leg,tube,gap=14.4,th=3.2,w=26,bolt=None,ln=None,hd=8):
    """two laser-cut plates around a rod end; bolt axis square to the link"""
    b=bolt if bolt is not None else u_(np.cross([0,0,1.],leg)); l=Loc(p,b,-A3(leg)); a0,b0,r=tubeaxis(tube); a_,b_=l.to(a0),l.to(b0); body=[]
    for i,o in enumerate((-(gap/2+th/2),gap/2+th/2)):
        dz=b_[2]-a_[2]
        if abs(dz)>1e-6 and 0<=(o-a_[2])/dz<=1: q=a_+(b_-a_)*((o-a_[2])/dz)
        else: q=l.to(nearest(p,tube))
        near=l.to(nearest(p,tube)); 
        if np.linalg.norm(q[:2]-near[:2])>30: q=near
        body+=[f'// plate {i+1} of the double-shear bracket',f'sketch plate{i}_plan on xy({L(o-th/2)}) {{ outline = circle(d: {L(w)}) + stroke([[0, 0], [{L(q[0])}, {L(q[1])}]], width: {L(w)}) }}',f'plate{i} = extrude(plate{i}_plan, {L(th)})']
    for tn,qa,qb,td in ALLT:
        if tn in (tube,tube+'_l'): continue
        mid=(A3(p)+nearest(p,tube))/2; dd=qb-qa; t=np.clip(np.dot(mid-qa,dd)/np.dot(dd,dd),0,1)
        if np.linalg.norm(qa+dd*t-mid)<62: e=dd/np.linalg.norm(dd)*(14 if 'rbh_' in tn else 1); body+=[f'// clears {tn}',f'cope_{tn} = cut(along: [{P(l.to(qa-e))}, {P(l.to(qb+e))}], d: {L(td+.55)})']
    body+=['// the bolt passes through both plates',f'bolt_hole = hole(xy(40 mm), at: [0, 0], d: {hd} mm)','// fits the frame tube',f'cope = cut(along: [{P(a_)}, {P(b_)}], d: {L(2*r+.2)})']
    part('tab_'+name,'Bracket '+name.replace('_',' '),'\n'.join(body),ST,STEEL,'made by laser then weld as "Laser cut 4130, 3.2 mm"'); pair_at('tab_'+name,'tab_'+name,l)
    if ln: pair_at('b_'+name,f'bolt_{ln}',l)
    return b
def rodend(name,p,b,toward):
    d=u_(A3(toward)-A3(p)); b=u_(A3(b)-d*np.dot(b,d)); pair_at('re_'+name,'rod_end_516',Loc(p,b,d))
def link(name,p,q,s0=34.,s1=34.,title=None):
    d=u_(A3(q)-p); a=A3(p)+d*s0; b=A3(q)-d*s1
    part(name,title or name,f'''// 4130 tube with threaded weld-in ends
rod = tube(along: [{P(a)}, {P(b)}], d: 15.875 mm, wall: 1.47 mm)
end_a = tube(along: [{P(a-d*3)}, {P(a+d*16)}], d: 13.6 mm, wall: 2.6 mm)
end_b = tube(along: [{P(b-d*16)}, {P(b+d*3)}], d: 13.6 mm, wall: 2.6 mm)''',ST,ARMC,'made by saw then weld as "Welded tube link"','designation "4130 tube 5/8 x 0.058 in"'); both(name,name)
def arm(name,h,B,F_,R_,po=None):
    b=h[B]; body=['// outer cup for the 3/8 in spherical bearing',f'frame cup_seat = place(origin: {P(b-[0,0,8.7])}, z: [0, 0, 1], x: [1, 0, 0])','sketch cup_plan on cup_seat { ring = circle(d: 30.2 mm) }','cup = extrude(cup_plan, 17.4 mm)']
    for k,s in (('front',F_),('rear',R_)):
        p=h[s]; d=u_(b-p); a=p+d*34; e=b-d*9
        body+=[f'// {k} leg, 5/8 x 0.058 in 4130 tube with a threaded end',f'leg_{k} = tube(along: [{P(a)}, {P(e)}], d: 15.875 mm, wall: 1.47 mm)',f'bung_{k} = tube(along: [{P(a-d*3)}, {P(a+d*16)}], d: 13.6 mm, wall: 2.6 mm)']
    pf=b+(h[F_]-b)*.17; pr=b+(h[R_]-b)*.17
    body+=['// web between the legs at the outer end',f'web = skin([[{P(pf)}, {P(pr)}], [{P(b+(h[F_]-b)*.03)}, {P(b+(h[R_]-b)*.03)}]], thick: 3 mm, side: both)'] if False else []
    if po is not None:
        rod=u_(h['PI']-po); bx=u_(np.cross([0,0,1.],rod)); w0=u_([rod[0],rod[1],0]); 
        for i,o in enumerate((-9.0,9.0)):
            c=po+bx*o; lo=lambda s,z: (c+w0*s)*[1,1,0]+[0,0,z]
            zb=lambda s: b[2]+(h[F_][2]-b[2])*(np.linalg.norm((c+w0*s-b)[:2])/np.linalg.norm((h[F_]-b)[:2]))
            fr=f'ear{i}_at'; o0=c-bx*2.0
            body+=[f'// ear {i+1} for the pushrod',f'frame {fr} = place(origin: {P(o0)}, z: {V(bx)}, x: {V(w0)})']
            yy=np.cross(bx,w0); sg=1 if yy[2]>0 else -1
            body+=[f'sketch ear{i}_plan on {fr} {{ e = polygon([[-13 mm, {L(sg*(b[2]-po[2]))}], [34 mm, {L(sg*(b[2]-po[2]))}], [11 mm, {L(sg*9)}], [-11 mm, {L(sg*9)}]], corner: 5 mm) }}',f'ear{i} = extrude(ear{i}_plan, 4 mm)']
        e=lambda s_,o_: (po+bx*o_+w0*s_)
        q=[b+(h[F_]-b)*.03,b+(h[F_]-b)*.2,e(36,-11),e(36,11),b+(h[R_]-b)*.2,b+(h[R_]-b)*.03,e(-11,11)]
        q=sorted(q,key=lambda v:math.atan2(v[1]-(po[1]+b[1])/2,v[0]-(po[0]+w0[0]*14)))
        body+=['// web plate under the ears, welded to both legs: it carries the pushrod load into the arm',f'sketch web_plan on xy({L(b[2]-3)}) {{ w = polygon([{", ".join(f"[{L(v[0])}, {L(v[1])}]" for v in q)}]) }}','web = extrude(web_plan, 5 mm)']
        body+=[f'frame rod_bolt = place(origin: {P(po+bx*30)}, z: {V(bx)}, x: {V(w0)})','rod_hole = hole(rod_bolt, at: [0, 0], d: 8 mm)']
        l=Loc(po,bx,rod); pair_at('b_'+name+'_rod','bolt_26',l); rodend(name+'_rod',po,bx,h['PI'])
    body+=[f'bore = cut(along: [{P(b-[0,0,12])}, {P(b+[0,0,12])}], d: 20.64 mm)']
    part(name,name.replace('_',' ').capitalize(),'\n'.join(body),ST,ARMC,'made by saw then weld then machine as "Jig welded, cup reamed after welding"','designation "4130 tube 5/8 x 0.058 in, cup 1825-150-0812"'); both(name,name)
    use_sph(name,b)
def use_sph(n,b): pair_at('sph_'+n,'sph_38',Loc(b,[0,0,1],[1,0,0]))
def uprights():
    part('sph_38','Spherical bearing 3/8','''sketch half on xz { r = polygon([[4.76 mm, -5.15 mm], [7.4 mm, -5.15 mm], [10.2 mm, -3.95 mm], [10.2 mm, 3.95 mm], [7.4 mm, 5.15 mm], [4.76 mm, 5.15 mm]]) }
bearing = revolve(half, axis: y)
sketch sp on xz { s = polygon([[4.76 mm, 5.15 mm], [7.2 mm, 5.15 mm], [7.2 mm, 11.9 mm], [4.76 mm, 11.9 mm]]) + polygon([[4.76 mm, -5.15 mm], [7.2 mm, -5.15 mm], [7.2 mm, -11.9 mm], [4.76 mm, -11.9 mm]]) }
spacers = revolve(sp, axis: y)''',ST,'#9aa1a8','bought','designation "Aurora 3071-6 spherical bearing, 2 spacers 3/8 x 6.7 mm"')
    for nm,h,cx,bore,cone,ringd,t0,cy in (('front',FHL,TF/2-15.6,58.738,52.0,86,26,1),('rear',RHL,TR/2-17.0,94.458,86.0,122,30,-1)):
        x0=cx-t0/2; yc=h['WC'][1]; ub,lb,to=h['UB'],h['LB'],h['TO']; webx=(x0+t0+ (11 if nm=='front' else 9)); fx=(TF/2 if nm=='front' else TR/2)+36-43.3+(0 if nm=='front' else .7)
        s=cy; body=f'''// main plate: bearing ring, spine to both ball joints, steering or toe arm
sketch plate_plan on yz({L(x0)}) {{
  ring = circle(d: {ringd} mm, center: [{L(yc)}, 260 mm])
  spine = stroke([[{L(lb[1])}, {L(lb[2]-6)}], [{L(yc)}, 260 mm], [{L(ub[1])}, {L(ub[2]+6)}]], width: 56 mm)
  arm = stroke([[{L(yc)}, 245 mm], [{L(to[1])}, {L(to[2])}]], width: 30 mm)
  outline = round(ring + spine + arm, 8 mm)
}}
plate = extrude(plate_plan, {t0} mm)
// lightening pockets, both sides of the spine
sketch pocket_plan on yz({L(x0)}) {{ p = repeat(slot(from: [-9 mm, 0], to: [9 mm, 0], width: 14 mm), at: [[{L((yc+ub[1])/2)}, {L(260+ringd/2+18)}], [{L((yc+lb[1])/2)}, {L(260-ringd/2-18)}]]) }}
pocket = cut(pocket_plan, depth: {L(-1)})
// caliper lug, flush with the pad face the caliper needs
sketch lug_plan on yz({L(fx-13)}) {{ l = polygon([[{L(yc+s*30)}, 292 mm], [{L(yc+s*30)}, 228 mm], [{L(yc+s*95)}, 217 mm], [{L(yc+s*95)}, 303 mm]], corner: 8 mm) }}
lug = extrude(lug_plan, 13 mm)
'''
        body=body.replace(f'pocket = cut(pocket_plan, depth: {L(-1)})',f'pocket = extrude(pocket_plan, 1 mm)') 
        i=body.index('// lightening'); j=body.index('// caliper lug'); body=body[:i]+body[j:]
        for k,b in (('low',lb),('up',ub)):
            body+=f'''// {k} ball joint fork: two bosses and an outer web
sketch {k}_boss_plan on xy({L(b[2]-22)}) {{
  b = circle(d: 30 mm, center: [{L(b[0])}, {L(b[1])}]) + rect({L(webx-b[0])}, 40 mm, center: [{L((webx+b[0])/2)}, {L(b[1])}], corner: 3 mm)
}}
{k}_boss = extrude({k}_boss_plan, 44 mm)
sketch {k}_slot_plan on xy({L(b[2]+12)}) {{ s = circle(d: 35 mm, center: [{L(b[0])}, {L(b[1])}]) + rect(60 mm, 90 mm, center: [{L(b[0]-30)}, {L(b[1])}]) }}
{k}_slot = cut({k}_slot_plan, depth: 24 mm)
{k}_bolt = hole(xy({L(b[2]+40)}), at: [[{L(b[0])}, {L(b[1])}]], d: 9.6 mm, depth: 80 mm)
'''
        body+=f'''// windows in the spine so that the ball joint nuts can be fitted
sketch window_plan on yz({L(x0)}) {{ w = rect(27 mm, 30 mm, center: [{L(lb[1])}, {L(lb[2]+22+15)}], corner: 5 mm) + rect(27 mm, 30 mm, center: [{L(ub[1])}, {L(ub[2]-22-15)}], corner: 5 mm) }}
windows = cut(window_plan)
'''
        body+=f'''// fork for the {"steering" if nm=="front" else "toe"} rod end
sketch to_plan on xy({L(to[2]-16)}) {{ t = circle(d: 28 mm, center: [{L(to[0])}, {L(to[1])}]) + stroke([[{L(to[0])}, {L(to[1])}], [{L(to[0]+ (4 if nm=='front' else 1))}, {L(to[1]+(34 if to[1]<yc else -34))}]], width: 28 mm) }}
to_boss = extrude(to_plan, 32 mm)
sketch spot_plan on xy({L(to[2]+36)}) {{ t = circle(d: 24 mm, center: [{L(to[0])}, {L(to[1])}]) }}
spot_top = cut(spot_plan, depth: 20 mm)
sketch spot2_plan on xy({L(to[2]-16)}) {{ t = circle(d: 24 mm, center: [{L(to[0])}, {L(to[1])}]) }}
spot_low = cut(spot2_plan, depth: 20 mm)
sketch to_slot_plan on xy({L(to[2]+6.6)}) {{ s = circle(d: 30 mm, center: [{L(to[0])}, {L(to[1])}]) + rect(60 mm, 34 mm, center: [{L(to[0]-30)}, {L(to[1])}]) }}
to_slot = cut(to_slot_plan, depth: 13.2 mm)
to_bolt = hole(xy({L(to[2]+40)}), at: [[{L(to[0])}, {L(to[1])}]], d: 8 mm, depth: 80 mm)
// seats of the two bearing cups with the 3 mm rib between them
sketch rib_plan on yz({L(x0)}) {{ c = circle(d: {cone} mm, center: [{L(yc)}, 260 mm]) }}
rib_bore = cut(rib_plan, depth: {L(-t0)})
'''.replace(f'rib_bore = cut(rib_plan, depth: {L(-t0)})','rib_bore = cut(rib_plan)')
        cd=(t0-3)/2
        body+=f'''sketch cup_in_plan on yz({L(x0+cd)}) {{ c = circle(d: {bore} mm, center: [{L(yc)}, 260 mm]) }}
cup_in = cut(cup_in_plan, depth: {L(cd+5)})
sketch cup_out_plan on yz({L(x0+t0+14)}) {{ c = circle(d: {bore} mm, center: [{L(yc)}, 260 mm]) }}
cup_out = cut(cup_out_plan, depth: {L(cd+14)})
caliper_holes = hole(yz({L(fx+10)}), at: [[{L(yc+s*83.3)}, 228.25 mm], [{L(yc+s*83.3)}, 291.75 mm]], d: 8.4 mm, depth: 40 mm)'''
        part('upright_'+nm,nm.capitalize()+' upright',body,AL7,ALU,['made by machine','or made by machine, material "6061-T6"']); both('upright_'+nm,'upright_'+nm)
        for k,b,zz in (('low',lb,-1),('up',ub,1)): pair_at(f'bb_{nm}_{k}','bolt_38l',Loc(b,[0,0,zz],[1,0,0]))
        pair_at(f'bt_{nm}','bolt_32',Loc(to,[0,0,1],[1,0,0])); rodend('to_'+nm,to,[0,0,1.],h['TI'])
    part('bolt_38l','Bolt AN6 x 50','''sketch hexh on xy(24 mm) { h = ngon(6, across: 14.3 mm) }
head = extrude(hexh, 6 mm)
sketch wash on xy(22 mm) { w = circle(d: 17 mm) }
washer = extrude(wash, 2 mm)
sketch rod on xy(-33 mm) { s = circle(d: 9.5 mm) }
shank = extrude(rod, 57 mm)
sketch nutp on xy(-31 mm) { n = ngon(6, across: 14.3 mm) }
nut = extrude(nutp, 9 mm)''','"alloy steel" (density: 7850 kg/m3)','#b9b08a','bought','designation "AN6 bolt, 44 mm grip, MS21042-6 all-metal lock nut"')
def rocker(ax,h):
    ra=u_(h['RA']); l=Loc(h['RP'],ra,[1,0,0]); pi,dr=l.to(h['PI']),l.to(h['DR'])
    part('rocker_'+ax,'Rocker '+ax,f'''// two arms joined by the pivot hub; needle bearings press into the hub
sketch arm_a_plan on xy(6.6 mm) {{ a = round(stroke([[0, 0], [{L(pi[0])}, {L(pi[1])}]], width: 20 mm) + stroke([[0, 0], [{L(dr[0])}, {L(dr[1])}]], width: 20 mm) + stroke([[{L(pi[0])}, {L(pi[1])}], [{L(dr[0])}, {L(dr[1])}]], width: 12 mm) + circle(d: 34 mm) + circle(d: 22 mm, center: [{L(pi[0])}, {L(pi[1])}]) + circle(d: 22 mm, center: [{L(dr[0])}, {L(dr[1])}]), 3 mm) }}
arm_a = extrude(arm_a_plan, 6 mm)
sketch arm_b_plan on xy(-12.6 mm) {{ a = round(stroke([[0, 0], [{L(pi[0])}, {L(pi[1])}]], width: 20 mm) + stroke([[0, 0], [{L(dr[0])}, {L(dr[1])}]], width: 20 mm) + stroke([[{L(pi[0])}, {L(pi[1])}], [{L(dr[0])}, {L(dr[1])}]], width: 12 mm) + circle(d: 34 mm) + circle(d: 22 mm, center: [{L(pi[0])}, {L(pi[1])}]) + circle(d: 22 mm, center: [{L(dr[0])}, {L(dr[1])}]), 3 mm) }}
arm_b = extrude(arm_b_plan, 6 mm)
sketch hub_plan on xy(-14 mm) {{ h = circle(d: 30 mm) }}
hub = extrude(hub_plan, 28 mm)
pivot_bore = hole(xy(30 mm), at: [0, 0], d: 21 mm)
rod_bolt = hole(xy(30 mm), at: [[{L(pi[0])}, {L(pi[1])}], [{L(dr[0])}, {L(dr[1])}]], d: 8 mm)''',AL7,'#b7bcc2',['made by machine','or made by machine, material "6061-T6"'])
    pair_at('rocker_'+ax,'rocker_'+ax,l); pair_at(f'pin_{ax}','pivot_pin',l)
    pair_at(f'b_{ax}_pi','bolt_26',Loc(h['PI'],ra,[1,0,0])); pair_at(f'b_{ax}_dr','bolt_26',Loc(h['DR'],ra,[1,0,0]))
    bx=u_(np.cross([0,0,1.],h['PO']-h['PI'])); rodend(ax+'_pi',h['PI'],ra if ax=='front' else bx,h['PO'])
    dl=Loc(h['DR'],ra if ax=='front' else -ra,h['DC']-h['DR']); pair_at('damper_'+ax,'damper',dl); pair_at(f'b_{ax}_dc','bolt_26',Loc(h['DC'],ra,[1,0,0]))
def dampers():
    part('pivot_pin','Rocker pivot','''sketch s on xy(-14.4 mm) { c = circle(d: 15 mm) }
sleeve = extrude(s, 28.8 mm)
sketch b on xy(-29 mm) { c = circle(d: 9.5 mm) }
bolt = extrude(b, 50 mm)
sketch h on xy(19.3 mm) { c = ngon(6, across: 14.3 mm) }
head = extrude(h, 6 mm)
sketch n on xy(-19.3 mm) { c = ngon(6, across: 14.3 mm) }
nut = extrude(n, 8 mm, down: true)''','"alloy steel" (density: 7850 kg/m3)','#b9b08a','bought','designation "Hardened 15 mm sleeve, AN6 bolt, 2 Nadella bearings Pegasus 3080-15mm + washers"')
    part('damper','Damper with spring','''param length = 176 mm in 143..200 mm "Eye to eye"
// body, shaft, eyes
sketch eye_a on xy(-6.35 mm) { e = circle(d: 20 mm) + rect(14 mm, 12 mm, center: [10 mm, 0]) }
eye_a = extrude(eye_a, 12.7 mm)
sketch eye_b on xy(-6.35 mm) { e = circle(d: 20 mm, center: [length, 0]) + rect(14 mm, 12 mm, center: [length - 10 mm, 0]) }
eye_b = extrude(eye_b, 12.7 mm)
sketch shaft_plan on yz(14 mm) { s = circle(d: 10 mm) }
shaft = extrude(shaft_plan, length - 60 mm)
sketch perch_plan on yz(16 mm) { s = circle(d: 48 mm) - circle(d: 9 mm) }
perch_a = extrude(perch_plan, 5 mm)
sketch body_plan on yz(length - 96 mm) { s = circle(d: 34 mm) }
body = extrude(body_plan, 80 mm)
sketch collar_plan on yz(length - 40 mm) { s = circle(d: 49.5 mm) }
collar = extrude(collar_plan, 9 mm)
sketch res_plan on yz(length - 32 mm) { s = circle(d: 32 mm, center: [0, -40 mm]) + rect(22 mm, 40 mm, center: [0, -20 mm]) }
bridge = extrude(res_plan, 16 mm)
sketch can_plan on yz(length - 100 mm) { s = circle(d: 30 mm, center: [0, -44 mm]) }
reservoir = extrude(can_plan, 80 mm)
bores = hole(xy(20 mm), at: [[0, 0], [length, 0]], d: 8 mm)
color perch_a "#c9a227"
color collar "#c9a227"
color reservoir "#c9a227"'''.replace('sketch eye_a on','sketch eye_a_plan on').replace('extrude(eye_a, ','extrude(eye_a_plan, ').replace('sketch eye_b on','sketch eye_b_plan on').replace('extrude(eye_b, ','extrude(eye_b_plan, '),AL6,DARK,'bought','designation "Ohlins TTX25 MkII FSAE, 200 mm open, 57 mm stroke"')
    part('spring_f','Spring','''coil = tube(along: helix(d: 44 mm, pitch: 17 mm, turns: 6.15, about: place(origin: [25 mm, 0, 0], z: [1, 0, 0], x: [0, 1, 0])), d: 6 mm)''','"spring steel" (density: 7850 kg/m3)',BLUE,'bought','designation "Hyperco FSAE spring, 200 lb/in front, 250 lb/in rear"')
    for ax,h in (('front',FHL),('rear',RHL)): pair_at('spring_'+ax,'spring_f',Loc(h['DR'],u_(h['RA']),h['DC']-h['DR']))
def wheels():
    prof='[[-92 mm, 158 mm], [-89 mm, 172 mm], [-84 mm, 172 mm], [-82 mm, 163 mm], [82 mm, 163 mm], [84 mm, 172 mm], [89 mm, 172 mm], [92 mm, 158 mm]]'
    part('wheel','Wheel 13 x 7','''// rim barrel, bored for the caliper
sketch barrel on xy { r = polygon([[-88 mm, 162 mm], [-88 mm, 174 mm], [-84 mm, 174 mm], [-80 mm, 165 mm], [80 mm, 165 mm], [84 mm, 174 mm], [88 mm, 174 mm], [88 mm, 160 mm], [59 mm, 156 mm], [59 mm, 150 mm], [46 mm, 150 mm], [46 mm, 159 mm], [40 mm, 159 mm], [40 mm, 161 mm]]) }
rim = revolve(barrel, axis: x)
// centre with four spokes
sketch centre_plan on yz(46 mm) {
  disc = circle(d: 306 mm)
  window = polygon([[34 mm, 86 mm], [86 mm, 34 mm], [122 mm, 48 mm], [48 mm, 122 mm]], corner: 10 mm)
  outline = disc - spin(window, count: 4) - circle(d: 56 mm)
}
centre = extrude(centre_plan, 13 mm)
sketch boss_plan on yz(46 mm) { b = circle(d: 150 mm) - circle(d: 56 mm) }
boss = extrude(boss_plan, 18 mm)
lug_holes = hole(boss.right, at: ring(center: [0, 0], d: 100 mm, count: 4, start: 45 deg), d: 12.7 mm, countersink_d: 20 mm, countersink_angle: 60 deg)
rim_bolts = hole(centre.right, at: ring(center: [0, 0], d: 276 mm, count: 15), d: 7 mm)''',AL6,'#d9dcdf','bought','designation "Keizer 13 in Slepen, 4x100, 1 in outer + 6 in BC inner half"')
    part('tyre','Slick tyre','''// drawn at the loaded radius of 260 mm
sketch section on xy { s = path([-79 mm, 166 mm], line([79 mm, 166 mm]), line([79 mm, 177 mm]), spline([[92 mm, 184 mm], [101 mm, 208 mm], [97 mm, 240 mm], [89 mm, 255 mm]]), arc([80 mm, 260 mm], through: [86 mm, 258.4 mm]), line([-80 mm, 260 mm]), arc([-89 mm, 255 mm], through: [-86 mm, 258.4 mm]), spline([[-97 mm, 240 mm], [-101 mm, 208 mm], [-92 mm, 184 mm], [-79 mm, 177 mm]])) - polygon([[-69 mm, 160 mm], [69 mm, 160 mm], [69 mm, 182 mm], [90 mm, 205 mm], [84 mm, 246 mm], [-84 mm, 246 mm], [-90 mm, 205 mm], [-69 mm, 182 mm]], corner: 6 mm) }
carcass = revolve(section, axis: x)''','"rubber" (density: 1150 kg/m3)','#26282b','bought','designation "Hoosier 43164, 20.5x7.0-13, R20 compound"')
    part('spacer','Wheel spacer','''sketch p on yz(36 mm) { d = circle(d: 150 mm) - circle(d: bore) }
param dummy: count = 1'''.replace("\nparam dummy: count = 1",'').replace('sketch p on','param bore = 50.8 mm in 49..51 mm "Hub pilot bore"\nsketch p on')+'''
disc = extrude(p, 10 mm)
sketch s on yz(46 mm) { d = circle(d: 56 mm) - circle(d: bore) }
spigot = extrude(s, 5 mm)
studs = hole(yz(60 mm), at: ring(center: [0, 0], d: 100 mm, count: 4, start: 45 deg), d: 10 mm)''',AL6,ALU,['made by turn then drill','or made by machine'])
    for nm,jr,jin,end,pil,gear in (('front',15.875,-31.82,-44.5,25.4,0),('rear',31.75,-37.7,-54.5,24.98,1)):
        sh=36-(35.44 if nm=='front' else 32.39)
        inner = '[%s, 9 mm], [47.4 mm, 9 mm]'%L(end) if not gear else '[%s, 28.9 mm], [-2 mm, 28.9 mm], [2 mm, 12 mm], [47.4 mm, 12 mm]'%L(end)
        part('hub_'+nm,nm.capitalize()+' hub',f'''sketch half on xy {{ h = polygon([{inner}, [47.4 mm, {L(pil)}], [36 mm, {L(pil)}], [36 mm, 58.67 mm], [27.74 mm, 58.67 mm], [27.74 mm, 38 mm], [18 mm, 34 mm], [{L(sh)}, 34 mm], [{L(sh)}, {L(jr)}], [{L(end)}, {L(jr)}]]) }}
hub = revolve(half, axis: x)
sketch web_plan on yz(27.74 mm) {{ w = spin(circle(d: 22 mm, center: [58.7 mm, 0]), count: 4) }}
sketch studs_plan on yz(28 mm) {{ s = spin(circle(d: 9.5 mm, center: [35.355 mm, 35.355 mm]), count: 4) }}
studs = extrude(studs_plan, 47 mm)
sketch nuts_plan on yz(60 mm) {{ s = spin(ngon(6, across: 17 mm) , count: 1) }}'''.split('\nsketch web_plan')[0]+f'''
sketch studs_plan on yz(28 mm) {{ s = spin(circle(d: 9.5 mm, center: [35.355 mm, 35.355 mm]), count: 4) }}
studs = extrude(studs_plan, 49 mm)
sketch ears_plan on yz(6.3 mm) {{ e = spin(slot(from: [20 mm, 0], to: [43.5 mm, 0], width: 15 mm), count: 6) - circle(d: 66 mm) }}
ears = extrude(ears_plan, 5 mm)
sketch lock_nut_plan on yz({L(jin-9)}) {{ n = circle(r: {L(jr+7)}) - circle(r: {L(jr-.5)}) }}
lock_nut = extrude(lock_nut_plan, 8.5 mm)''','"4340 steel" (density: 7850 kg/m3)','#6d747b','bought',f'designation "RCV {"FW9HA front" if not gear else "RT9WHA rear"} hub kit with bearings, 9 in disc and studs"')
    part('lug_nut','Wheel nut','''sketch n on yz(59 mm) { h = ngon(6, across: 17 mm) - circle(d: 9.6 mm) }
nut = extrude(n, 15 mm)''','"alloy steel" (density: 7850 kg/m3)',GOLD,'bought','designation "3/8-24 lug nut, 60 deg seat"') if False else None
    for nm,bo,od,w,cn,sp in (('front',31.75,58.738,14.684,-15.6,17.7),('rear',63.5,94.458,19.05,-17.0,20.0)):
        cw=dict(front=10.716,rear=15.083)[nm]
        q=lambda s:f'[[{L(cn+s*1.5)}, {L(od/2)}], [{L(cn+s*(1.5+cw))}, {L(od/2)}], [{L(cn+s*(1.5+w))}, {L(bo/2+ (od-bo)/2*.62)}], [{L(cn+s*(1.5+w))}, {L(bo/2)}], [{L(cn+s*3.2)}, {L(bo/2)}], [{L(cn+s*1.5)}, {L(bo/2+(od-bo)/2*.45)}]]'
        part('bearing_'+nm,nm.capitalize()+' wheel bearings',f'''sketch half on xy {{ a = polygon({q(1)}) }}
outer_row = revolve(half, axis: x)
sketch half2 on xy {{ b = polygon({q(-1)}) }}
inner_row = revolve(half2, axis: x)''','"bearing steel" (density: 7850 kg/m3)','#b5bac0','bought','designation "%s"'%('2 x Timken 08125 / 08231, in the hub kit' if nm=='front' else '2 x Timken L610549 / L610510, in the hub kit'))
    part('disc','Brake disc 9 in','''sketch d on yz(11.55 mm) {
  outer = circle(d: 228.6 mm) - circle(d: 104 mm)
  windows = spin(polygon([[60 mm, -12 mm], [60 mm, 14 mm], [84 mm, 26 mm], [84 mm, -8 mm]], corner: 5 mm), count: 12)
  outline = outer - windows - spin(circle(d: 6 mm, center: [97 mm, 10 mm]), count: 18) - spin(circle(d: 6 mm, center: [106 mm, 20 mm]), count: 18)
}
disc = extrude(d, 4.57 mm)
sketch lugs on yz(11.55 mm) { l = spin(slot(from: [46 mm, 0], to: [58 mm, 0], width: 16 mm), count: 6) - spin(circle(d: 10.8 mm, center: [43.5 mm, 0]), count: 6) }
lugs = extrude(lugs, 4.57 mm)'''.replace('sketch lugs on','sketch lugs_plan on').replace('extrude(lugs,','extrude(lugs_plan,'),'"410 stainless" (density: 7750 kg/m3)','#9fa5ab','bought','designation "RCV D5107 9 in floating disc, in the hub kit"')
    cap='''// two halves around the disc, drawn at +Y
sketch side on yz(-22.9 mm) { c = polygon([[68 mm, -46 mm], [84 mm, -54 mm], [118 mm, -54 mm], [138 mm, -30 mm], [138 mm, 30 mm], [118 mm, 54 mm], [84 mm, 54 mm], [68 mm, 46 mm]], corner: 8 mm) }
body = extrude(side, 66.8 mm)
sketch gap_plan on yz(8.5 mm) { g = polygon([[60 mm, -70 mm], [119 mm, -70 mm], [119 mm, 70 mm], [60 mm, 70 mm]]) }
disc_gap = extrude_cut
sketch ear on yz(-7.3 mm) { e = slot(from: [83.3 mm, -31.75 mm], to: [83.3 mm, 31.75 mm], width: 16 mm) }
'''
    part('caliper','Brake caliper','''// two halves around the disc, drawn at +Y
sketch side on yz(-22.9 mm) { c = polygon([[69 mm, -40 mm], [84 mm, -46 mm], [118 mm, -46 mm], [136 mm, -28 mm], [136 mm, 28 mm], [118 mm, 46 mm], [84 mm, 46 mm], [69 mm, 40 mm]], corner: 7 mm) }
body = extrude(side, 66.8 mm)
// slot for the disc and the pads
sketch gap_plan on yz(21 mm) { g = rect(80 mm, 120 mm, center: [80 mm, 0]) }
disc_gap = cut(gap_plan, depth: 14.5 mm)
// recess where the mounting lug of the upright sits
sketch seat_plan on yz(-6.5 mm) { g = rect(62 mm, 94 mm, center: [69 mm, 0]) }
seat = cut(seat_plan, depth: 30 mm)
sketch piston_plan on yz(43.9 mm) { p = circle(d: 34 mm, center: [101 mm, 0]) }
piston_boss = extrude(piston_plan, 0.8 mm)
sketch relief_plan on yz(60 mm) { g = rect(24 mm, 120 mm, center: [70 mm, 0]) }
spoke_relief = cut(relief_plan, depth: 38 mm)
bolts = hole(yz(60 mm), at: [[83.3 mm, -31.75 mm], [83.3 mm, 31.75 mm]], d: 8.1 mm, depth: 90 mm)''',AL6,'#b3131f','bought','designation "Wilwood PS-1, 120-8373/8374 front, 120-5453/5456 rear"')
    part('pads','Brake pads','''sketch p on yz(16.2 mm) { p = rect(25.4 mm, 60 mm, center: [101.6 mm, 0], corner: 3 mm) }
outer_pad = extrude(p, 4.5 mm)
sketch q on yz(6.8 mm) { p = rect(25.4 mm, 60 mm, center: [101.6 mm, 0], corner: 3 mm) }
inner_pad = extrude(q, 4.5 mm)''','"friction material" (density: 2600 kg/m3)','#5a4636','bought','designation "Wilwood 150-4091K"')
    for ax,wc,nm in (('f',FHL['WC'],'front'),('r',RHL['WC'],'rear')):
        l=Loc(wc,[0,0,1],[1,0,0]); lc=l if ax=='f' else Loc(wc,[0,0,-1],[1,0,0])
        for p,fn,ll in (('wheel','wheel',l),('tyre','tyre',l),('hub','hub_'+nm,l),('bearing','bearing_'+nm,l),('disc','disc',l),('spacer','spacer',l),('caliper','caliper',lc),('pads','pads',lc)): pair_at(f'{p}_{ax}',fn,ll)
def centre_bracket(ax,h,tube):
    a,b,r=tubeaxis(tube); dc=h['DC']; ra=u_(h['RA']); body=[]; 
    if ax=='front':
        z1=dc[2]+12
        for i,y in enumerate((-9.3,9.3)): body+=[f'sketch p{i}_plan on xz({L(-(y+2.5))}) {{ o = polygon([[-68 mm, {L(z1)}], [68 mm, {L(z1)}], [68 mm, {L(dc[2]-12)}], [46 mm, {L(a[2]-6)}], [-46 mm, {L(a[2]-6)}], [-68 mm, {L(dc[2]-12)}]], corner: 8 mm) - circle(d: 40 mm, center: [0, {L((a[2]+z1)/2+4)}]) }}',f'p{i} = extrude(p{i}_plan, 5 mm)']
        body+=[f'frame bolt_l = place(origin: [{L(dc[0])}, {L(dc[1]+40)}, {L(dc[2])}], z: [0, 1, 0])',f'frame bolt_r = place(origin: [{L(-dc[0])}, {L(dc[1]+40)}, {L(dc[2])}], z: [0, 1, 0])','hole_l = hole(bolt_l, at: [0, 0], d: 8 mm)','hole_r = hole(bolt_r, at: [0, 0], d: 8 mm)',f'cope = cut(along: [{P(a)}, {P(b)}], d: {L(2*r+.2)})',f'cope_strut = cut(along: [{P(N["CD"])}, {P(N["CB"])}], d: 26 mm)']
    else:
        for i,o in enumerate((-9.3,9.3)):
            for s in (1,-1):
                m=np.array([s,1,1]); raa=ra*m; c=(dc*m)+raa*(o-2.5)*1.0; ux=u_(np.array([raa[1],-raa[0],0])); n='a' if s>0 else 'b'
                zz=np.cross(raa,ux); sg=1 if zz[2]>0 else -1; ty=(a[1]-dc[1]); rx=(ty/ux[1]) if abs(ux[1])>1e-6 else 0
                body+=[f'frame f{i}{n} = place(origin: {P(c)}, z: {V(raa)}, x: {V(ux)})',f'sketch p{i}{n}_plan on f{i}{n} {{ o = polygon([[-12 mm, {L(sg*11)}], [11 mm, {L(sg*11)}], [11 mm, {L(sg*(a[2]-dc[2]+8))}], [-30 mm, {L(sg*(a[2]-dc[2]+8))}]], corner: 6 mm) }}',f'p{i}{n} = extrude(p{i}{n}_plan, 5 mm)']
        body+=[f'// tie strip: the two dampers push against each other through it',f'sketch strip_plan on xz({L(-(dc[1]-14))}) {{ s = rect(230 mm, 30 mm, center: [0, {L(dc[2]-32)}]) }}','strip = extrude(strip_plan, 28 mm, down: true)' if False else 'strip = extrude(strip_plan, 5 mm)']
        body+=['// foot that joins both plates to the tube',f'sketch foot_plan on xy({L(a[2]+7)}) {{ s = rect(290 mm, 34 mm, center: [0, {L(dc[1]-1)}], corner: 5 mm) }}','foot = extrude(foot_plan, 5 mm)']
        for s,n in ((1,'a'),(-1,'b')):
            m=np.array([s,1,1]); raa=ra*m; body+=[f'frame bolt_{n} = place(origin: {P(dc*m+raa*30)}, z: {V(raa)})',f'hole_{n} = hole(bolt_{n}, at: [0, 0], d: 8 mm)']
        body+=[f'cope = cut(along: [{P(a)}, {P(b)}], d: {L(2*r+.2)})']
    part('damper_bracket_'+ax,'Damper centre bracket '+ax,'\n'.join(body),ST,STEEL,'made by laser then weld as "Laser cut 4130, 5 mm"'); use('damper_bracket_'+ax,'damper_bracket_'+ax)
def suspension():
    hardware(); part_bolts=None
    for ax,h,tb in (('front',FHL,dict(UF='fbs_up2',UR='fbs_up2',LF='fbs_low2',LR='fbs_low2')),('rear',RHL,dict(UF='vert_r1',UR='mhbs_up2',LF='rail_r1',LR='rail_r2'))):
        for k,t in tb.items():
            leg=h[k[0]+'B']-h[k]; b=tabs(f'{ax}_{k.lower()}',h[k],leg,t,ln=22); rodend(f'{ax}_{k.lower()}',h[k],b,h[k[0]+'B'])
        arm(f'{ax}_upper_arm',h,'UB','UF','UR'); arm(f'{ax}_lower_arm',h,'LB','LF','LR',h['PO'])
        link(f'{ax}_pushrod',h['PO'],h['PI'],title=ax.capitalize()+' pushrod'); link(f'{ax}_{"tie" if ax=="front" else "toe"}_rod',h['TI'],h['TO'],title=ax.capitalize()+(' tie rod' if ax=='front' else ' toe link'))
        rocker(ax,h); rb=u_(h['RA'])
        tabs(f'{ax}_rocker',h['RP'],[1,0,0],'fh_brace_b' if ax=='front' else 'mhbs_up2',gap=28.8,th=4.8,w=32,bolt=rb,hd=9.6)
    b=tabs('rear_toe',RHL['TI'],RHL['TO']-RHL['TI'],'vert_r2',ln=22,bolt=np.array([0,0,1.])); rodend('rear_ti',RHL['TI'],[0,0,1.],RHL['TO'])
    rodend('front_ti',FHL['TI'],[0,0,1.],FHL['TO'])
    dampers(); uprights(); wheels(); centre_bracket('front',FHL,'damper_front'); centre_bracket('rear',RHL,'rbh_top')
if __name__=='__main__':
    from frame_cad import frame
    frame(); suspension(); write('Formula SAE car')
