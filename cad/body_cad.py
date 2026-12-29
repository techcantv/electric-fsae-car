from susp_cad import *
BODY='#f2f3f4'; ORG='#ff7a00'; RED='#c4122f'; PLA='#e9e9e6'
def solo(fn,title,body,mat,col,made='',des=None): part(fn,title,body,mat,col,made,f'designation "{des}"' if des else ''); use(fn,fn)
def box(n,x0,x1,y0,y1,z0,z1,r=0): return f'sketch {n}_plan on xy({L(z0)}) {{ o = rect({L(x1-x0)}, {L(y1-y0)}, center: [{L((x0+x1)/2)}, {L((y0+y1)/2)}]'+(f', corner: {L(r)}' if r else '')+f') }}\n{n} = extrude({n}_plan, {L(z1-z0)})'
def cyl(n,p,q,d,wall=None): return f'{n} = tube(along: [{P(p)}, {P(q)}], d: {L(d)}'+(f', wall: {L(wall)}' if wall else '')+')'
def cope(n,tn,ex=.2):
    a,b,r=tubeaxis(tn); return f'cope_{n} = cut(along: [{P(a)}, {P(b)}], d: {L(2*r+ex)})'
RGB='"glass fibre and epoxy" (density: 1750 kg/m3)'
def hollowcyl(n,x0,x1,yz,d): return cyl(n,(x0,yz[0],yz[1]),(x1,yz[0],yz[1]),d)
DY=YFB+440.                                  # front end moved with the bulkhead
def crash():
    y=-YFB+12.7
    zs=(170.,225.,280.,335.)
    solo('ai_plate','Anti-intrusion plate',f'''// bolted, not welded: the 2027 sheet forbids welding it to round tubes
sketch p on xz({L(y+1.6)}) {{ o = rect(400 mm, 310 mm, center: [0, 280 mm], corner: 12.7 mm) }}
plate = extrude(p, 1.6 mm, down: true)
bolt_holes = hole(xz({L(y+20)}), at: [{', '.join(f'[{L(s*187.3)}, {L(z)}]' for s in (1,-1) for z in zs)}], d: 8.2 mm, depth: 40 mm)''',ST,'#aeb4ba',['made by laser'],'4130 sheet 0.063 in, eight 5/16 bolts through welded sleeves')
    solo('attenuator','Impact attenuator',f'''sketch base on xz({L(y+1.6)}) {{ o = rect(355.6 mm, 304.8 mm, center: [0, 280 mm]) }}
sketch front on xz({L(y+255.6)}) {{ o = rect(203 mm, 102 mm, center: [0, 280 mm]) }}
foam = loft([base, front])''','"Impaxx 700 foam" (density: 45 kg/m3)','#5aa0d6','bought','Standard foam impact attenuator FSAE-IA-12')
    part('ai_bolt','Bulkhead bolt 5/16','''sketch h on xy(0) { o = ngon(6, across: 12.7 mm) }
head = extrude(h, 5 mm)
sketch s on xy { o = circle(d: 7.94 mm) }
shank = extrude(s, 38 mm, down: true)
sketch n on xy(-27 mm) { o = ngon(6, across: 12.7 mm) }
nut = extrude(n, 7 mm, down: true)'''.replace('xy(0)','xy'),'"alloy steel" (density: 7850 kg/m3)','#b9b08a','bought','designation "AN5 bolt, 27 mm grip, MS21042-5 lock nut"')
    k=0
    for s in (1,-1):
        for z in zs: k+=1; use(f'ai_bolt_{k}','ai_bolt',at=(s*187.3,-(y+1.6),z),z=(0,-1,0),x=(1,0,0))
def pedals():
    zt=N['PBL'][2]+12.7+.3; z=zt+4.8; yp=PERCY['hip'][0]-915; yb=(yp+38,yp-12.8); xs=(-88.,.9,64.4)   # maker drawing 6057, mirrored so that the throttle is on the right
    X=[-x for x in xs]
    solo('pedal_plate','Pedal mounting plate',box('plate',-150,150,-397,-155,zt,zt+4.8,8)+f'''
// two bolts into tabs on each cross tube
slots = hole(plate.top, at: [[-120 mm, {L(N['PBL'][1])}], [120 mm, {L(N['PBL'][1])}], [-120 mm, -170 mm], [120 mm, -170 mm]], d: 8.4 mm)
// the six 5/16 bolts of the pedal box
pedal_bolts = hole(plate.top, at: [{', '.join(f'[{L(a)}, {L(b)}]' for a in X for b in yb)}], d: 8.4 mm)
sketch lb_plan on plate.top {{ o = rect(150 mm, 46 mm, center: [0, -238 mm], corner: 10 mm) }}
window = cut(lb_plan)''',AL6,ALU,['made by laser','or made by waterjet'],'6061 plate 4.8 mm')
    pv=(yp-65,z+56); b=[box('base',-85,108,yp-97,yp+57,z,z+12,6),box('front_web',-85,108,yp-97,yp-85,z,z+56,4),box('rear_web',-60,100,yp+45,yp+57,z,z+52,4)]
    for n,x,w in (('brake',42,66),('throttle',-63.7,40.6)):
        b+=[f'sketch {n}_arm_plan on yz({L(x-6)}) {{ o = stroke([[{L(pv[0])}, {L(pv[1])}], [{L(yp-50)}, {L(z+140)}], [{L(yp-26)}, {L(z+222)}]], width: 20 mm) + circle(d: 34 mm, center: [{L(pv[0])}, {L(pv[1])}]) }}',f'{n}_arm = extrude({n}_arm_plan, 12 mm)',
            f'sketch {n}_pad_plan on xz({L(-yp)}) {{ o = rect({L(w)}, 94 mm, center: [{L(x)}, {L(z+203)}], corner: 8 mm) }}',f'{n}_pad = extrude({n}_pad_plan, 8 mm, down: true)',box(f'{n}_foot',x-8,x+8,yp-30,yp-6,z+176,z+230,3),
            f'sketch {n}_cheek_plan on yz({L(x-16)}) {{ o = polygon([[{L(yp-96)}, {L(z+10)}], [{L(yp-40)}, {L(z+10)}], [{L(pv[0]+14)}, {L(pv[1]+10)}], [{L(pv[0]-14)}, {L(pv[1]+10)}]], corner: 4 mm) }}',f'{n}_cheek = extrude({n}_cheek_plan, 32 mm)']
    b+=[cyl('mc_a',(18,yp+50,z+34),(18,yp+138,z+34),27),cyl('mc_b',(66,yp+50,z+34),(66,yp+138,z+34),27),box('sensor',-112,-84,yp-90,yp-62,z,z+34,4)]
    b+=[f'mount_bolts = hole(xy({L(z+80)}), at: [{", ".join(f"[{L(a)}, {L(c)}]" for a in X for c in yb)}], d: 8.4 mm, depth: 200 mm)']
    solo('pedal_box','Pedal box','\n'.join(b),AL6,DARK,'bought','Tilton 72-618 with 72-794 linkage, pads in the lowest position, 76-625 and 76-750 cylinders')
    # two independent return springs and a stop for the accelerator
    x=-63.7; q=lambda s:f'coil_{s}'
    sp=[]
    for i,dx in enumerate((-26,26)):
        a=np.array([x+dx,yp-34,z+168]); c=np.array([x+dx,yp+62,z+26]); d=u_(c-a); ln=np.linalg.norm(c-a)
        sp+=([cyl('horn',(x-28,yp-34,z+168),(x+28,yp-34,z+168),6)] if i==0 else [])+[f'spring_{i} = tube(along: helix(d: 9 mm, pitch: 3 mm, turns: 26, about: place(origin: {P(a+d*30)}, z: {V(d)}, x: {V(perp(d))})), d: 1.4 mm)',f'hook_{i}a = tube(along: [{P(a)}, {P(a+d*31+perp(d)*4.5)}], d: 1.4 mm)',f'hook_{i}b = tube(along: [{P(a+d*107+perp(d)*4.5)}, {P(c)}], d: 1.4 mm)']
    solo('throttle_springs','Two throttle return springs','\n'.join(sp),'"spring steel" (density: 7850 kg/m3)','#1f4e9e','bought','Two extension springs, each strong enough alone, on two separate anchors')
    solo('throttle_stop','Throttle anchors and stop',box('tab_a',x-34,x-28,yp+58,yp+66,zt+4.8,z+32)+'\n'+box('tab_b',x+28,x+34,yp+58,yp+66,zt+4.8,z+32)+'\n'+box('foot',x-36,x+36,yp+58,yp+80,zt+4.8,zt+8)+'\n'+box('stop',x-7,x+7,yp-108,yp-99,zt+4.8,z+96)+'\n'+box('stop_foot',x-22,x+22,yp-114,yp-99,N['PBL'][2]+13.0+4.8,zt+8),ST,STEEL,'made by laser then bend then weld as "Laser cut 4130, 3.2 mm"')
    solo('reservoirs','Brake fluid reservoirs',cyl('a',(108,200,612),(108,200,668),42)+'\n'+cyl('b',(154,200,612),(154,200,668),42)+'\n'+box('foot',86,176,180,212,602,613,3)+'\n'+f'''strap = extrude(strap_plan, 3 mm)'''.replace('strap = extrude(strap_plan, 3 mm)',''),'"polypropylene" (density: 900 kg/m3)','#dfe3dc','bought','Tilton 72-577 reservoir, clamped to the front hoop')
    # footwell: side sheets inside the tubes and a cover over the rack
    for s,n in ((1,'l'),(-1,'r')):
        x0,x1=(176.2,177.2) if s>0 else (-177.2,-176.2)
        solo('foot_panel_'+n,'Footwell side sheet',f'''sketch p on yz({L(x0)}) {{
  o = polygon([[-331 mm, 128 mm], [104 mm, 128 mm], [104 mm, 352 mm], [-331 mm, 368 mm]], corner: 2 mm)
  outline = o - circle(d: 43 mm, center: [-62 mm, 185 mm])
}}
sheet = extrude(p, 1 mm)
sketch pf on yz({L(s*174.2-(.0 if s>0 else 0)-(1 if s>0 else 0))}) {{ o = polygon([[{L(YFB+14)}, 151 mm], [-329 mm, 151 mm], [-329 mm, 368 mm], [{L(YFB+14)}, 372 mm]], corner: 2 mm) }}
front_sheet = extrude(pf, 1 mm)
sketch jn on xy(152 mm) {{ o = rect(4 mm, 4 mm, center: [{L(s*175.2)}, -330 mm]) }}
join = extrude(jn, 214 mm)
{cope('a','floor_f1')}
{cope('b','rack_cross')}
{cope('c','pedal_cross')}
{cope('d','floor_f2')}
{cope('e','floor_x1')}
{cope('f','floor_x2')}''',AL6,'#cfd4d8','made by laser as "6061, 1.0 mm"')
def steering():
    y,z=FHL['TI'][1],FHL['TI'][2]; oy,oz=y+18,z-18          # pinion axis 25.4 mm behind and below the rack axis (maker's drawing)
    solo('rack','Steering rack housing',f'''{cyl('body',(-146,y,z),(146,y,z),36)}
{cyl('housing',(-44,y,z),(44,y,z),46)}
{cyl('pinion_case',(0,oy-10,oz-10),(0,oy+16,oz+16),40)}
{cyl('pinion',(0,oy,oz),(0,oy+27,oz+27),16)}
bore = cut(along: [[-160 mm, {L(y)}, {L(z)}], [160 mm, {L(y)}, {L(z)}]], d: 22.6 mm)''',AL6,DARK,'bought','KAZ Technologies steering rack ETG-0215 with clevises')
    solo('rack_bar','Rack bar with clevises and stops',f'''{cyl('bar',(-193,y,z),(193,y,z),22.2)}
sketch ends on xz({L(-(y+9))}) {{ e = rect(34 mm, 20 mm, center: [207 mm, {L(z)}], corner: 4 mm) + rect(34 mm, 20 mm, center: [-207 mm, {L(z)}], corner: 4 mm) }}
clevis = extrude(ends, 18 mm)
// stop collars: 28 mm of travel each way, before a wheel can reach an arm
{cyl('stop_l',(174,y,z),(190,y,z),36)}
{cyl('stop_r',(-190,y,z),(-174,y,z),36)}
sketch slot_plan on xy({L(z+6)}) {{ s = rect(30 mm, 40 mm, center: [213.5 mm, {L(y)}]) + rect(30 mm, 40 mm, center: [-213.5 mm, {L(y)}]) }}
slot = cut(slot_plan, depth: 12 mm)
pins = hole(xy({L(z+20)}), at: [[213.5 mm, {L(y)}], [-213.5 mm, {L(y)}]], d: 6.5 mm, depth: 40 mm)
frame slide = place(origin: [0, {L(y)}, {L(z)}], z: [1, 0, 0], x: [0, 1, 0])
frame tie_l = place(origin: {P(FHL['TI'])}, z: [0, 0, 1], x: [1, 0, 0])
frame tie_r = place(origin: {P(FHL['TI']*[-1,1,1])}, z: [0, 0, 1], x: [-1, 0, 0])''',ST,'#b9bec4','bought','')
    n=u_([0,1,1]); t=u_([0,-1,1]); o=np.array([0,y,z])-n*25.4      # mounting face of the clamps, 45 degrees
    body=[]
    for i,xc in enumerate((114.3,-114.3)):
        body+=[f'frame face{i} = place(origin: {P(o+[xc,0,0]-n*4.8)}, z: {V(n)}, x: [1, 0, 0])',f'sketch plate{i}_plan on face{i} {{ p = rect(40 mm, 78 mm, corner: 6 mm) - circle(d: 6.6 mm, center: [0, 23.8 mm]) - circle(d: 6.6 mm, center: [0, -23.8 mm]) }}',f'plate{i} = extrude(plate{i}_plan, 4.8 mm)',
               f'sketch web{i}_plan on yz({L(xc-2.4)}) {{ w = polygon([[{L((o+t*24-n*4)[1])}, {L((o+t*24-n*4)[2])}], [{L((o-t*30-n*4)[1])}, {L((o-t*30-n*4)[2])}], [{L(y+3)}, 137 mm], [{L(y-12)}, 137 mm]]) }}',f'web{i} = extrude(web{i}_plan, 4.8 mm)']
        body+=[f'sketch clamp{i}_plan on yz({L(xc-6.3)}) {{ c = circle(d: 50 mm, center: [{L(y)}, {L(z)}]) + polygon([[{L((o+t*32)[1])}, {L((o+t*32)[2])}], [{L((o-t*32)[1])}, {L((o-t*32)[2])}], [{L((o-t*32+n*26)[1])}, {L((o-t*32+n*26)[2])}], [{L((o+t*32+n*26)[1])}, {L((o+t*32+n*26)[2])}]]) - circle(d: 36.4 mm, center: [{L(y)}, {L(z)}]) }}'] if False else []
    solo('rack_mount','Rack mounting brackets','// two 45 degree faces for the maker\'s clamps, 228.6 mm apart, bolts 47.6 mm apart\n'+'\n'.join(body)+f'\nclear = cut(along: [[-160 mm, {L(y)}, {L(z)}], [160 mm, {L(y)}, {L(z)}]], d: 37 mm)\n{cope("t","rack_cross")}\n{cope("u","floor_x2")}',ST,STEEL,'made by laser then weld as "Laser cut 4130, 4.8 mm"')
    cl=[]
    for i,xc in enumerate((114.3,-114.3)):
        cl+=[f'frame cf{i} = place(origin: {P(o+[xc,0,0])}, z: {V(n)}, x: [1, 0, 0])',f'sketch foot{i} on cf{i} {{ p = rect(12.7 mm, 60 mm, corner: 5 mm) }}',f'block{i} = extrude(foot{i}, 26 mm)',f'ring{i} = tube(along: [[{L(xc-6.35)}, {L(y)}, {L(z)}], [{L(xc+6.35)}, {L(y)}, {L(z)}]], d: 48 mm)']
    solo('rack_clamps','Rack clamps','\n'.join(cl)+f'\nbore = cut(along: [[-160 mm, {L(y)}, {L(z)}], [160 mm, {L(y)}, {L(z)}]], d: 36.2 mm)\n'+cope('t','rack_cross',.6),AL6,'#8f7f22','bought','Two clamps, supplied with the KAZ rack')
    p0=np.array([0,oy+38,oz+38.]); d1=u_(J1-p0); d2=u_(WH-J1)
    solo('column','Steering column',f'''{cyl('lower',p0+d1*20,J1-d1*22,19.05,1.65)}
{cyl('upper',J1+d2*22,WH-d2*46,19.05,1.65)}
{cyl('joint_a',p0-d1*8,p0+d1*24,30)}
{cyl('joint_b',J1-d1*26,J1-d1*4,30)}
{cyl('joint_c',J1+d2*4,J1+d2*26,30)}
sketch cross_plan on yz(-9 mm) {{ c = circle(d: 22 mm, center: [{L(J1[1])}, {L(J1[2])}]) }}
spider = extrude(cross_plan, 18 mm)
{cyl('quick_release',WH-d2*52,WH-d2*12,46)}''',ST,'#59616a','made by saw then weld','4130 tube 3/4 x 0.065 in, two KAZ U-joints, Pegasus 3400-104 quick release')
    a,b=J1+d2*31,J1+d2*150; g=lambda q:f'[{L(q[1])}, {L(q[2])}]'
    solo('column_sleeve','Column sleeve with two bearings',f'''// welded to the centre post: the two bearings stand 110 mm apart
{cyl('sleeve',a,b,34.9,2.4)}
{cyl('bearing_low',a,a+d2*12,33)}
{cyl('bearing_high',b-d2*12,b,33)}
// gusset between the post and the sleeve
sketch g on yz(-2.4 mm) {{ w = polygon([[238 mm, 560 mm], [238 mm, {L(a[2]+14)}], {g(b-d2*14+u_(np.array([0,-d2[2],d2[1]]))*14)}]) }}
gusset = extrude(g, 4.8 mm)
bore = cut(along: [{P(a-d2*10)}, {P(b+d2*10)}], d: 19.3 mm)
cope_a = cut(along: [{P(N["CT"])}, {P(np.array(N["CB"])-[0,0,0])}], d: 25.6 mm)
cope_b = cut(along: [{P(N["CD"])}, {P(N["CB"])}], d: 25.6 mm)''',ST,RED,'made by saw then laser then weld','4130 tube 1.375 x 0.095 in, two 3/4 in flanged bearings')
    n_=np.array([0,d2[1],d2[2]]); up=np.array([0,-d2[2],d2[1]]); w=WH
    solo('steering_wheel','Steering wheel',f'''frame wheel_at = place(origin: {P(w)}, z: {V(n_)}, x: [1, 0, 0])
// closed oval rim
rim = tube(along: spline([{', '.join(P(w+np.array([1,0,0])*125*math.copysign(abs(math.cos(a_))**.8,math.cos(a_))+up*112*math.copysign(abs(math.sin(a_))**.8,math.sin(a_))) for a_ in np.linspace(0,2*math.pi,17)[:-1])}, {P(w+np.array([125,0,0]))}]), d: 27 mm)
sketch plate_plan on wheel_at {{ p = round(rect(236 mm, 46 mm, corner: 10 mm) + rect(110 mm, 120 mm, corner: 14 mm), 8 mm) }}
plate = extrude(plate_plan, 5 mm, down: true)
bolts = hole(wheel_at, at: ring(center: [0, 0], d: 70 mm, count: 6), d: 6 mm)
color rim "#1d1f22"''',AL6,'#33373c','bought','OMP Formula Quadro OD0-1972, 6 x 70 mm')
    # removable cover over the rack and the lower joint
    solo('rack_cover','Rack and joint cover',f'''// solid sheet over the moving rack, clevises and lower joint, four quarter-turn screws
sketch s on yz(-175.5 mm) {{ o = stroke([[-122 mm, 151 mm], [-119 mm, 213 mm], [-22 mm, 213 mm], [22 mm, 151 mm]], width: 1 mm) }}
sheet = extrude(s, 351 mm)
column_slot = cut(along: [{P(p0-d1*45)}, {P(J1)}], d: 48 mm)''',AL6,'#aeb6bd','made by laser then bend as "6061, 1.0 mm"')
J1=np.array([0,205.,428.]); WH=np.array([0,400.,542.])
def belts():
    a,b,r=tubeaxis('belt'); y,z=a[1],a[2]; body=[]
    # welded inserts with 7/16-20 thread; lap eyes 400 mm apart, crotch eyes 220 mm apart, one belt to an eye
    pts=[(200,'lap'),(-200,'lap'),(110,'crotch'),(-110,'crotch')]
    part('belt_eye','Belt eyebolt with insert','''// threaded insert welded through the tube at both ends
sketch i on xy(-13 mm) { o = circle(d: 19 mm) }
insert = extrude(i, 29 mm)
sketch c on xy(16 mm) { o = circle(d: 22 mm) }
collar = extrude(c, 5 mm)
sketch e on xz { o = circle(d: 38 mm, center: [0, 37 mm]) - circle(d: 23 mm, center: [0, 37 mm]) }
eye = extrude(e, 9.5 mm, both: true)''','"alloy steel" (density: 7850 kg/m3)','#b9b08a','bought','designation "7/16-20 one piece harness eyebolt and weld-in insert, 15 kN each"')
    for i,(x,k) in enumerate(pts):
        d=u_([0,-.35,.94]) if k=='lap' else u_([0,-.5,.87]); use(f'belt_eye_{i+1}','belt_eye',at=(x,y,z),z=d,x=(1,0,0) if k=='lap' else (1,0,0))
def cockpit():
    pts='[300 mm, 150 mm], spline([[400 mm, 118 mm], [500 mm, 101 mm], [590 mm, 97.5 mm], [655 mm, 124 mm], [700 mm, 192 mm], [800 mm, 365 mm], [915 mm, 566 mm], [935 mm, 606 mm]])'
    bol=f'path({pts}, line([905 mm, 600 mm]), spline([[820 mm, 520 mm], [700 mm, 330 mm], [590 mm, 240 mm], [450 mm, 205 mm], [300 mm, 165 mm]]))'
    solo('seat','Seat',f'''// side line of the seat, 30 degrees reclined
sketch line on yz(-190 mm) {{ s = stroke({pts}, width: 4 mm) }}
shell = extrude(line, 380 mm)
sketch side_plan on yz(-194 mm) {{ b = {bol} }}
bolster_r = extrude(side_plan, 4 mm)
sketch side_plan2 on yz(190 mm) {{ b = {bol} }}
bolster_l = extrude(side_plan2, 4 mm)
// openings with rolled edges for the lap and crotch belts and their eyes
sketch belt_open on xy(60 mm) {{ s = rect(74 mm, 96 mm, center: [186 mm, 622 mm], corner: 12 mm) + rect(74 mm, 96 mm, center: [-186 mm, 622 mm], corner: 12 mm) + rect(58 mm, 84 mm, center: [110 mm, 622 mm], corner: 12 mm) + rect(58 mm, 84 mm, center: [-110 mm, 622 mm], corner: 12 mm) }}
belt_openings = cut(belt_open, depth: 130 mm)'''.replace('belt_openings = cut(belt_open, depth: 130 mm)','belt_openings = cut(belt_open)').replace('on xy(60 mm)','on xy(170 mm)').replace('cut(belt_open)','cut(belt_open, depth: 90 mm)'),RGB,'#23262a','made by layup as "Glass fibre shell with poured foam insert"')
    # firewall: one step over the battery, full width between the side panels, then up behind the main hoop
    wl=[(750,64.5),(752.5,238),(795,349.5),(1171.5,349.5)]; q=', '.join(f'[{a} mm, {b} mm]' for a,b in wl)
    cps='\n'.join([cope(f'c{i}',t,.6) for i,t in enumerate(('sis_up_b','sis_diag3','sis_low_c','sis_low_b','sis_diag2'))]+[f'cope_m{i} = cut(along: [{P(tubeaxis(t)[0]*[-1,1,1])}, {P(tubeaxis(t)[1]*[-1,1,1])}], d: 26 mm)' for i,t in enumerate(('sis_up_b','sis_diag3','sis_low_c','sis_low_b','sis_diag2'))])
    solo('firewall','Firewall',f'''// folded sheet: in front of the battery and over it, out to both side panels
sketch side on yz(-318 mm) {{ s = stroke([{q}], width: 1.02 mm) }}
sheet = extrude(side, 636 mm)
sketch plan on xy(400 mm) {{ o = polygon([[-299 mm, 740 mm], [299 mm, 740 mm], [313 mm, 1172 mm], [-313 mm, 1172 mm]]) }}
trim = cut(plan, outside: true)
// sealed slots for the two upper battery mounts
sketch slots on xy(360 mm) {{ s = rect(48 mm, 74 mm, center: [290 mm, 840 mm]) + rect(48 mm, 74 mm, center: [-290 mm, 840 mm]) }}
mount_slots = cut(slots, depth: 20 mm)
// upright part behind the main hoop, up to the height of the helmet's lower edge + 100 mm
sketch up on xz(-1171 mm) {{ o = polygon([[-312 mm, 345 mm], [312 mm, 345 mm], [262 mm, 836 mm], [-262 mm, 836 mm]], corner: 6 mm) }}
wall = extrude(up, 1.02 mm)
{cps}
{cope('s1','sb_brace',.8)}
cope_s2 = cut(along: [{P(tubeaxis('sb_brace')[0]*[-1,1,1])}, {P(tubeaxis('sb_brace')[1]*[-1,1,1])}], d: 26.2 mm)
{cope('u1','mhbs_up1',.8)}
{cope('v1','side_r_diag',.8)}
cope_v2 = cut(along: [{P(tubeaxis('side_r_diag')[0]*[-1,1,1])}, {P(tubeaxis('side_r_diag')[1]*[-1,1,1])}], d: 26.2 mm)
cope_u2 = cut(along: [{P(tubeaxis('mhbs_up1')[0]*[-1,1,1])}, {P(tubeaxis('mhbs_up1')[1]*[-1,1,1])}], d: 26.2 mm)
cope_mh = cut(along: [{", ".join(P(p) for p in MH_PTS)}], d: {L(M.od+.6)}, bend: {L(CLRM)})''',AL6,'#cfd4d8','made by laser then bend as "6061 or 5052, 1.0 mm, overlapped, sealed with grommets, grounded"')
    solo('floor_pan','Floor panels',f'''sketch f1 on xy(122.6 mm) {{ p = polygon([[-174 mm, {L(YFB)}], [174 mm, {L(YFB)}], [183 mm, 104 mm], [-183 mm, 104 mm]]) }}
front = extrude(f1, 1.6 mm)
sketch f2 on xy(61.4 mm) {{ p = polygon([[-250 mm, 238 mm], [250 mm, 238 mm], [296 mm, 751 mm], [-296 mm, 751 mm]]) }}
rear = extrude(f2, 1.6 mm)
sketch ramp_plan on yz(-183 mm) {{ s = polygon([[103 mm, 122.6 mm], [103 mm, 124.2 mm], [107 mm, 122.4 mm], [214 mm, 63 mm], [240 mm, 63 mm], [240 mm, 61.4 mm], [212 mm, 61.4 mm]]) }}
ramp = extrude(ramp_plan, 366 mm)''',AL6,'#cfd4d8',['made by laser then bend'],'6061 sheet 1.6 mm')
    hd=(926+150+6)
    solo('head_restraint','Head restraint',f'''sketch pad_plan on xz({L(-(hd+50))}) {{ p = rect(152 mm, 284 mm, center: [0, 890 mm], corner: 14 mm) }}
pad = extrude(pad_plan, 50 mm)
sketch plate_plan on xz({L(-(hd+53.2))}) {{ p = rect(160 mm, 292 mm, center: [0, 890 mm], corner: 10 mm) }}
plate = extrude(plate_plan, 3 mm)
color pad "#2d2f33"''',AL6,ALU,['made by laser'],'Plate 3 mm, pad SFI 45.2 foam, 50 mm')
    tb=[]
    for i,zz in enumerate((790.,1000.)):
        xw=on(MH_PTS[0],MH_PTS[1],zz)[0]; tb+=[cyl(f'bar{i}',(-xw+17,YMH,zz),(xw-17,YMH,zz),19.05,1.24)]
    solo('head_bars','Head restraint bars','\n'.join(tb),ST,RED,'made by saw then weld','4130 tube 3/4 x 0.049 in')
    solo('hoop_pad_f','Front hoop padding',f'''pad = tube(along: [[-120 mm, 230 mm, 707 mm], [90 mm, 230 mm, 707 mm]], d: 52 mm)
bore = cut(along: [[-130 mm, 230 mm, 707 mm], [130 mm, 230 mm, 707 mm]], d: 25.6 mm)
post_hole = cut(along: [[0, 230 mm, 660 mm], [0, 230 mm, 707 mm]], d: 26 mm)
sketch under on xy(700 mm) {{ s = rect(260 mm, 60 mm, center: [0, 230 mm]) }}
open_side = cut(under, depth: 40 mm)''','"SFI 45.1 foam" (density: 60 kg/m3)','#202226','bought','Kartek BSR1000P roll bar padding')
    solo('dash','Dash panel','''sketch p on xz(-262 mm) { o = rect(150 mm, 92 mm, center: [0, 636 mm], corner: 10 mm) }
panel = extrude(p, 6 mm)
sketch s on panel.back { o = rect(106 mm, 58 mm, center: [0, 642 mm], corner: 3 mm) }
screen = extrude(s, 1.5 mm)
sketch l on panel.back { o = circle(d: 8 mm, center: [-62 mm, 602 mm]) + circle(d: 8 mm, center: [-45 mm, 602 mm]) }
lamps = extrude(l, 4 mm)
sketch b on panel.back { o = circle(d: 18 mm, center: [48 mm, 603 mm]) }
start = extrude(b, 9 mm)
color screen "#2e6f9e"
color lamps "#ff2a1f"
color start "#27a34a"''',AL6,'#25282c',['made by laser'],'Panel with 4.3 in serial display, BMS and IMD lamps, start button')
    for n,c,ax in (('stop_cockpit',(-172,262,560),(0,1,0)),('stop_left',(294,1192,700),(1,0,0)),('stop_right',(-300,1192,724),(-1,0,0))):
        l=Loc(c,ax,[0,0,1]); 
        if n=='stop_cockpit': part('stop_button','Emergency stop button','''sketch b on xy { o = circle(d: 30 mm) }
barrel = extrude(b, 16 mm)
sketch m on xy(16 mm) { o = circle(d: 40 mm) }
mushroom = extrude(m, 11 mm)
round_off = fillet(edges(mushroom.end, mushroom.sides), 4 mm)
sketch y on xy(0.2 mm) { o = circle(d: 62 mm) }
plate = extrude(y, 1.5 mm)
color plate "#1f55b5"''','"ABS"','#d4121b','bought','designation "Omron A22EM 40 mm push-lock, turn-reset"')
        use(n,'stop_button',**l.kw())
    solo('stop_bracket','Cockpit stop bracket','''sketch p on xz(-259.5 mm) { o = rect(66 mm, 66 mm, center: [-172 mm, 560 mm], corner: 8 mm) + polygon([[-262 mm, 440 mm], [-235 mm, 440 mm], [-150 mm, 560 mm], [-200 mm, 580 mm]]) }
plate = extrude(p, 2.5 mm, down: true)''',AL6,ALU,['made by laser'])
def battery():
    x,y0,y1,z0,z1=PACK['x'],PACK['y0'],PACK['y1'],PACK['z0'],PACK['z1']; w=3.2; b=[]; yr=y1-67.5; ym=962.7; cx=93.
    b+=['// welded 5052 box: floor, four walls, and an inner wall round every module up to the lid',box('floor',-x,x,y0,y1,z0,z0+w)]
    for n,a in (('wall_l',(x-w,x,y0,y1)),('wall_r',(-x,-x+w,y0,y1)),('wall_f',(-x,x,y0,y0+w)),('wall_b',(-x,x,y1-w,y1)),('inner_l',(cx,cx+2.3,y0,yr)),('inner_r',(-cx-2.3,-cx,y0,yr)),('inner_mid',(-x,x,ym,ym+2.3)),('inner_bms',(-x,x,yr,yr+2.3))): b.append(box(n,*a,z0,z1-w))
    b+=['// slots for the maintenance links, closed by the plugs themselves']+[f'sketch slot{i}_plan on xy({L(z1-w)}) {{ s = rect({L(sx)}, {L(sy)}, center: [{L(px)}, {L(py)}]) }}\nslot{i} = cut(slot{i}_plan, depth: 47 mm)' for i,(px,py,sx,sy) in enumerate(((180,ym+1.1,46,8),(-180,ym+1.1,46,8),(cx+1.1,1045,8,46),(-cx-1.1,1045,8,46),(cx+1.1,850,8,46),(-cx-1.1,850,8,46)))]
    b+=['// one relief vent for every module, into the closed side space that opens to the rear']+[f'vent_{n} = hole(yz({L(s*(x+20) if s>0 else 0)}), at: [[{L(py)}, 292 mm]], d: 40 mm, depth: 60 mm)' if s>0 else f'frame vf_{n} = place(origin: [{L(-x-20)}, {L(py)}, 292 mm], z: [-1, 0, 0])\nvent_{n} = hole(vf_{n}, at: [0, 0], d: 40 mm, depth: 60 mm)' for n,s,py in (('a',1,900),('b',1,1050),('c',-1,900),('d',-1,1050))]
    b+=[f'outlets = hole(xz({L(-y1-20)}), at: [[165 mm, 250 mm], [232 mm, 250 mm]], d: 36 mm, depth: 60 mm)' .replace(f'xz({L(-y1-20)})',f'xz({L(-(y1-20))})')]
    zf,zr=N['PFL'][2],N['PRL'][2]; b+=['// eight lugs of 8 mm 6061, welded on both sides']
    for s in (1,-1):
        q='l' if s>0 else 'r'; xa=228. if s>0 else -236.
        for n,yw,zc,sg in (('f',y0,zf,-1),('r',y1,zr,1)): b.append(f'sketch lug_{n}{q}_plan on yz({L(xa)}) {{ g = polygon([[{L(yw-sg*2)}, {L(zc+22)}], [{L(yw+sg*27)}, {L(zc+26)}], [{L(yw+sg*27)}, {L(zc+70)}], [{L(yw-sg*2)}, {L(zc+74)}]]) - circle(d: 8.4 mm, center: [{L(yw+sg*15)}, {L(zc+36)}]) - circle(d: 8.4 mm, center: [{L(yw+sg*15)}, {L(zc+60)}]) }}\nlug_{n}{q} = extrude(lug_{n}{q}_plan, 8 mm)')
        b.append(f'frame um_{q} = place(origin: [{L(s*290)}, 0, 0], z: [{s}, 0, 0], x: [0, {s}, 0])\numount_{q} = hole(um_{q}, at: [{", ".join(f"[{L(s*y_)}, 300 mm]" for y_ in (822,858,1160,1176))}], d: 8.4 mm, depth: 60 mm)')
    solo('battery_box','Battery container','\n'.join(b),'"5052-H32"','#aeb6bd',['made by laser then bend then weld as "5052 aluminium, 3.2 mm, TIG welded"'])
    solo('battery_lid','Battery lid',box('lid',-x,x,y0,y1,z1-w,z1,6)+f'''
sketch label_plan on lid.top {{ t = polygon([[-60 mm, 945 mm], [60 mm, 945 mm], [0, 1049 mm]], corner: 6 mm) }}
label = extrude(label_plan, 0.4 mm)
sketch bolt_plan on label.end {{ z = polygon([[8 mm, 1023 mm], [-14 mm, 983 mm], [-2 mm, 983 mm], [-8 mm, 957 mm], [14 mm, 995 mm], [3 mm, 995 mm]]) }}
mark = extrude(bolt_plan, 0.2 mm)
color label "#f7c600"
color mark "#111111"''','"5052-H32"','#aeb6bd',['made by laser'],'Bolted lid, M5 with all-metal lock nuts')
    # module: 12 bricks 1s7p, 162 x 23 x 78 mm (EST size), two layers of six
    br=lambda z:' + '.join(f'rect(160 mm, 22.6 mm, center: [0, {f(-60+24*i)} mm], corner: 3 mm)' for i in range(6))
    m=['// two layers of six bricks, each 7 cells in parallel, insulating plates between and above, held down by four M6 rods',box('base',-81,81,-73,73,0,3,3),f'sketch low_plan on xy(3 mm) {{ b = {br(0)} }}','bricks_low = extrude(low_plan, 76 mm)',box('mid_plate',-81,81,-73,73,79,83,3),f'sketch up_plan on xy(83 mm) {{ b = {br(0)} }}','bricks_up = extrude(up_plan, 76 mm)',
       'sketch bus_plan on xy(159 mm) { b = '+' + '.join(f'rect(148 mm, 12 mm, center: [0, {f(-60+24*i)} mm], corner: 2 mm)' for i in range(6))+' }','busbars = extrude(bus_plan, 3 mm)',box('clamp',-81,81,-73,73,164,170,3),
       'sketch win on xy(170 mm) { w = rect(110 mm, 40 mm, corner: 8 mm) }','rods_plan_note = 1','sketch rods_plan on xy { r = circle(d: 6 mm, center: [-76 mm, -69 mm]) + circle(d: 6 mm, center: [76 mm, -69 mm]) + circle(d: 6 mm, center: [-76 mm, 69 mm]) + circle(d: 6 mm, center: [76 mm, 69 mm]) }','rods = extrude(rods_plan, 176 mm)',
       'color busbars "#c77b3a"','color bricks_low "#3b7a57"','color bricks_up "#3b7a57"','color base "#e8e2c8"','color mid_plate "#e8e2c8"','color clamp "#e8e2c8"']
    m=[q for q in m if q not in ('rods_plan_note = 1','sketch win on xy(170 mm) { w = rect(110 mm, 40 mm, corner: 8 mm) }')]
    part('module','Battery module 6s14p','\n'.join(m),'"cells" (density: 1950 kg/m3)','#9aa2aa','bought','designation "12 x Enepaq 1s7p P45B brick, 25.2 V max, 5.7 MJ, FR4 plates, four M6 hold-down rods into the box floor"')
    k=0
    for sx in (1,-1):
        for yy in (y0+w+76.6,ym+2.3+76.6): k+=1; use(f'module_{k}','module',at=(sx*181.,yy,z0+w+.5))
    g='''sketch b on xy { o = rect(62 mm, 80 mm, corner: 6 mm) }
base = extrude(b, 6 mm)
sketch c on xy(6 mm) { o = circle(d: 58 mm) }
can = extrude(c, 56 mm)
sketch t on xy(62 mm) { o = circle(d: 16 mm, center: [0, 18 mm]) + circle(d: 16 mm, center: [0, -18 mm]) }
studs = extrude(t, 12 mm)
color studs "#c77b3a"'''
    part('contactor','Isolation relay',g,'"relay" (density: 1900 kg/m3)','#26292d','bought','designation "GIGAVAC GV200 with normally closed auxiliary contact"')
    use('relay_plus','contactor',at=(46,885,z0+w)); use('relay_minus','contactor',at=(-46,885,z0+w))
    solo('pack_fuse','Pack fuse',cyl('body',(-40,1010,150),(40,1010,150),38)+'\n'+box('tab_a',-62,-38,998,1022,148,152)+'\n'+box('tab_b',38,62,998,1022,148,152)+'\n'+box('rest',-30,30,995,1025,z0+w,134),'"ceramic" (density: 2300 kg/m3)','#e4e0d2','bought','Eaton Bussmann FWA-300B')
    solo('current_sensors','Current sensors',box('s1',-60,-10,1060,1084,z0+w,z0+w+62,4)+'\n'+box('s2',10,60,1060,1084,z0+w,z0+w+62,4)+'\nbar_hole = cut(along: [[-35 mm, 1040 mm, 135 mm], [-35 mm, 1100 mm, 135 mm]], d: 24 mm)\nbar_hole2 = cut(along: [[35 mm, 1040 mm, 135 mm], [35 mm, 1100 mm, 135 mm]], d: 24 mm)','"ABS"','#2b3a4a','bought','Orion current sensor and LEM DHAB S/124')
    solo('resistors','Precharge and discharge resistors',box('r1',-80,-40,1052,1104,190,214,3)+'\n'+box('r2',40,80,1052,1104,190,214,3)+'\n'+box('plate',-88,88,1048,1108,186,190,3),AL6,'#b08d3a','bought','47 ohm 100 W precharge and 330 ohm 100 W discharge resistor, TE HSC100, on an insulated plate')
    solo('maint_plugs','Maintenance links','\n'.join([box(f'p{i}',px-sx/2,px+sx/2,py-sy/2,py+sy/2,z0+w+176,z1-w-4,5) for i,(px,py,sx,sy) in enumerate(((180,ym+1.1,38,70),(-180,ym+1.1,38,70),(0,1045,238,38)))]),'"PA12"',ORG,'bought','Three keyed 70 mm2 links with Amphenol SurLok Plus 10.3 mm plugs SLPPC70, 300 A, pulled by hand')
    solo('bms','Battery management system',box('case',-262,132,y1-61.5,y1-5,z0+w+4,z0+w+175,4)+'\n'+box('plugs',-240,96,y1-58,y1-12,z0+w+174,z0+w+190,3),AL6,'#2a2d31','bought','Orion BMS 2, 96-cell -S version, with thermistor expansion module')
    solo('hv_outlets','Battery outlets',f'''{cyl('a',(165,y1-24,250),(165,y1+10,250),34)}
{cyl('b',(232,y1-24,250),(232,y1+10,250),34)}
{box('fa',143,187,y1,y1+3,228,272)}
{box('fb',210,254,y1,y1+3,228,272)}
// right-angle plugs: the stiff cable leaves straight up
{box('pa',147,183,y1+10,y1+36,230,282,6)}
{box('pb',214,250,y1+10,y1+36,230,282,6)}''','"PA12"',ORG,'bought','Two Amphenol SurLok Plus 10.3 mm receptacles SLPIRCTPSR0 and right-angle plugs SLPPC70BSO0, 300 A, each with an interlock switch')
    solo('tractive_board','Tractive board',box('pcb',-60,60,822,922,225,226.6)+'\n'+box('parts',-40,0,835,867,226.6,241)+'\n'+box('parts2',15,50,870,910,226.6,237)+'\ncolor parts "#22252a"\ncolor parts2 "#e8a13a"','"FR4" (density: 1850 kg/m3)','#1c6b3f','bought','Tractive board, own design, rev A')
    solo('imd','Insulation monitor',box('case',-60,55,928,958,225,285,3),'"ABS"','#d9dde0','bought','Bender IR155-3204')
    # eight mounts, one at each corner of the box: a lug welded to the box between two steel plates welded to the frame, two M8 bolts in double shear
    mb=[]; zf,zr=N['PFL'][2],N['PRL'][2]; poly=lambda pts:'polygon(['+', '.join(f'[{L(p)}, {L(q)}]' for p,q in pts)+'], corner: 3 mm)'
    for s in (1,-1):
        q='l' if s>0 else 'r'
        for i,xg in enumerate((222.8,236.4)):
            x_=s*xg if s>0 else -xg-4.8
            for n,ty,zc,sg in (('f',YPF,zf,-1),('r',YPR,zr,1)):
                yw=y0 if sg<0 else y1; pts=[(ty+sg*8,zc+4),(ty-sg*13,zc+9),(yw+sg*3,zc+26),(yw+sg*3,zc+74),(ty+sg*1,zc+74),(ty+sg*8,zc+44)]
                mb.append(f'sketch {n}{q}{i}_plan on yz({L(x_)}) {{ g = {poly(pts)} - circle(d: 8.4 mm, center: [{L(yw+sg*15)}, {L(zc+36)}]) - circle(d: 8.4 mm, center: [{L(yw+sg*15)}, {L(zc+60)}]) }}\n{n}{q}{i} = extrude({n}{q}{i}_plan, 4.8 mm)')
        # upper corners: a plate flat on the wall, two M8 bolts through the wall into a backing plate above the module (reached with the lid off), so that nothing sticks out when the box is lowered
        xi,xo=s*270.,s*(nearest(A3((300,835,365)),'sis_up_a')[0]); p0_,p1_=sorted((xi,xi+s*6.35)); pad=lambda n,ya,yb,za,zb,h:f'sketch {n}_plan on yz({L(p0_)}) {{ g = rect({L(yb-ya)}, {L(zb-za)}, center: [{L((ya+yb)/2)}, {L((za+zb)/2)}], corner: 4 mm) - circle(d: 8.4 mm, center: [{L(h[0])}, {L(h[2])}]) - circle(d: 8.4 mm, center: [{L(h[1])}, {L(h[2])}]) }}\n{n} = extrude({n}_plan, 6.35 mm)'
        mb.append(pad('u'+q,810,870,284,350,(822,858,300)))
        for i,gy in enumerate((810,837.5,865)): mb.append(f'sketch u{q}g{i}_plan on xz({L(-gy-5)}) {{ g = polygon([[{L(xi+s*4)}, 312 mm], [{L(xi+s*4)}, 350 mm], [{L(xo-s*8)}, 362 mm], [{L(xo+s*6)}, 352 mm], [{L(xi+s*9)}, 312 mm]]) }}\nu{q}g{i} = extrude(u{q}g{i}_plan, 5 mm)')
        hx=on(MH_PTS[0],MH_PTS[1],300)[0]; mb.append(pad('h'+q,1128,1184,278,338,(1160,1176,300)))
        for i,zg in enumerate((284,326)): mb.append(f'sketch hf{q}{i}_plan on xy({L(zg)}) {{ g = polygon([[{L(xi+s*3)}, 1130 mm], [{L(xi+s*3)}, 1180 mm], [{L(hx+s*0 if s>0 else -hx)}, 1160 mm], [{L(s*hx)}, 1130 mm]]) }}\nhf{q}{i} = extrude(hf{q}{i}_plan, 6 mm)')
    ct=[cope('pf','pack_front'),cope('pr','pack_rear'),cope('x6','floor_x6')]
    for t in ('sis_up_a','sis_up_b','sis_diag2','sis_diag3','sis_low_c','mhbs_low1','side_r_diag'): ct+=[cope(t,t),f'cope_{t}_m = cut(along: [{P(tubeaxis(t)[0]*[-1,1,1])}, {P(tubeaxis(t)[1]*[-1,1,1])}], d: 25.7 mm)']
    ct.append(f'cope_mh = cut(along: [{", ".join(P(p) for p in MH_PTS)}], d: {L(M.od+.3)}, bend: {L(CLRM)})')
    solo('battery_mounts','Battery mounts','\n'.join(mb+ct),ST,STEEL,'made by laser then weld as "4130, laser cut, welded to the frame; M8 class 10.9 bolts, two at each corner"')
def drive():
    my,mz=MOT; dy,dz=DIF; f0=XMF; tp=6.35
    solo('motor','Motor',f'''{hollowcyl('body',f0-172,f0,(my,mz),256)}
{hollowcyl('boss',f0,f0+3.2,(my,mz),114.3)}
{hollowcyl('shaft',f0,f0+42.6,(my,mz),22.23)}
sketch block on yz({L(f0-120)}) {{ b = rect(60 mm, 98 mm, center: [{L(my+105)}, {L(mz)}], corner: 5 mm) }}
coolant_block = extrude(block, 96 mm)
face_holes = hole(body.right, at: ring(center: [{L(my)}, {L(mz)}], d: 149.2 mm, count: 4), thread: "5/16-18", depth: 19 mm)''','"motor" (density: 2650 kg/m3)','#30343a','bought','Motenergy ME1616')
    # feet: where a plate leg ends on a tube, a welded tab with two M8 bolts
    feet=[]
    def foot(n,x0,x1,tube,xref,to):
        t0=nearest(A3((xref,to[0],to[1])),tube); d=u_([0,to[0]-t0[1],to[1]-t0[2]]); p=np.array([0,-d[2],d[1]]); c=lambda a,b_:f'[{L((t0+d*a+p*b_)[1])}, {L((t0+d*a+p*b_)[2])}]'
        feet.append(f'sketch {n}_plan on yz({L(x0)}) {{ o = polygon([{c(0,-24)}, {c(46,-24)}, {c(46,24)}, {c(0,24)}]) - circle(d: 8.4 mm, center: {c(31,-13)}) - circle(d: 8.4 mm, center: {c(31,13)}) }}\n{n} = extrude({n}_plan, {L(x1-x0)})')
        return [c(31,-13),c(31,13)],c
    H={}; legs={}
    for n,tb,to in (('m1','pack_rear',MOT),('m2','cross_r1b',MOT),('m3','cross_r1t',MOT)): H[n],legs[n]=foot(n,f0-6.35,f0,tb,f0,to)
    for n,tb in (('dl1','cross_rmb'),('dl2','cross_r1t')): H[n],legs[n]=foot(n,CARR[0]+8,CARR[0]+14.35,tb,CARR[0],DIF)
    for n,tb in (('dr1','cross_rmb'),('dr2','cross_r1t')): H[n],legs[n]=foot(n,CARR[1]-14.35,CARR[1]-8,tb,CARR[1],DIF)
    solo('drive_tabs','Motor and differential tabs','// laser cut tabs welded to the frame tubes, two M8 bolts in each\n'+'\n'.join(feet)+'\n'+'\n'.join(cope(t,t) for t in ('pack_rear','cross_r1b','cross_r1t','cross_rmb','floor_x5','floor_x6','floor_x4')),ST,STEEL,'made by laser then weld as "Laser cut 4130, 6.35 mm"')
    end=lambda n:legs[n](16,0)
    solo('motor_plate','Motor plate',f'''// steel plate: carries the motor and is thin enough to leave the chain guard its full width; the slots set the chain tension
sketch p on yz({L(f0)}) {{
  ring = circle(d: 196 mm, center: [{L(my)}, {L(mz)}])
  legs = stroke([{end('m1')}, [{L(my)}, {L(mz)}], {end('m3')}], width: 50 mm) + stroke([[{L(my)}, {L(mz)}], {end('m2')}], width: 50 mm)
  outline = round(ring + legs, 12 mm)
}}
plate = extrude(p, {L(tp)})
sketch slots_plan on yz({L(f0)}) {{ s = slot(from: [{L(my-7)}, {L(mz+74.6)}], to: [{L(my+7)}, {L(mz+74.6)}], width: 8.4 mm) + slot(from: [{L(my-7)}, {L(mz-74.6)}], to: [{L(my+7)}, {L(mz-74.6)}], width: 8.4 mm) + slot(from: [{L(my-81.6)}, {L(mz)}], to: [{L(my-67.6)}, {L(mz)}], width: 8.4 mm) + slot(from: [{L(my+67.6)}, {L(mz)}], to: [{L(my+81.6)}, {L(mz)}], width: 8.4 mm) + slot(from: [{L(my-7)}, {L(mz)}], to: [{L(my+7)}, {L(mz)}], width: 114.5 mm) }}
slots = cut(slots_plan)
bolts = hole(plate.right, at: [{', '.join(H['m1']+H['m2']+H['m3'])}], d: 8.4 mm)''',ST,'#aeb4ba',['made by laser','or made by waterjet'],'4130 plate 6.35 mm (1/4 in)')
    r1,r2=71.3/2,273.0/2; cd=math.hypot(dy-my,dz-mz); al=math.atan2(dz-mz,dy-my); be=math.asin((r2-r1)/cd)
    solo('sprocket_front','Motor sprocket',f'''sketch s on yz({L(XCH-4.3)}) {{ o = move(gear(14, module: {f(71.3/14)} mm), by: [{L(my)}, {L(mz)}]) - circle(d: 22.3 mm, center: [{L(my)}, {L(mz)}]) }}
teeth = extrude(s, 8.6 mm)
sketch h on yz({L(XCH-22)}) {{ o = circle(d: 48 mm, center: [{L(my)}, {L(mz)}]) - circle(d: 22.3 mm, center: [{L(my)}, {L(mz)}]) }}
hub = extrude(h, 18 mm)''','"1045 steel" (density: 7850 kg/m3)','#7f868d','bought','ANSI 50 sprocket 50BS14, 7/8 in bore, 3/16 in key')
    solo('sprocket_rear','Rear sprocket',f'''sketch s on yz({L(XCH-3.6)}) {{ o = move(gear(54, module: {f(273/54)} mm) - circle(d: 104 mm) - spin(circle(d: 34 mm, center: [92 mm, 0]), count: 9) - spin(circle(d: 9.6 mm, center: [60 mm, 0]), count: 6), by: [{L(dy)}, {L(dz)}]) }}
plate = extrude(s, 7.2 mm)''',AL7,GOLD,'bought','530 sprocket, 54 teeth, aluminium, drilled to suit the differential flange')
    n=lambda s,r,c: (c[0]+r*math.cos(al+s*(math.pi/2+be)),c[1]+r*math.sin(al+s*(math.pi/2+be)))
    a1,a2=n(1,r1,(my,mz)),n(1,r2,(dy,dz)); b1,b2=n(-1,r1,(my,mz)),n(-1,r2,(dy,dz)); pt_=lambda q:f'[{L(q[0])}, {L(q[1])}]'
    fr=(my-r1*math.cos(al),mz-r1*math.sin(al)); bk=(dy+r2*math.cos(al),dz+r2*math.sin(al))
    loop=f'path({pt_(a1)}, line({pt_(a2)}), arc({pt_(b2)}, through: {pt_(bk)}), line({pt_(b1)}), arc({pt_(a1)}, through: {pt_(fr)}))'
    solo('chain','Drive chain',f'''// 5/8 in pitch, shown as its outer and inner plates
sketch outer on yz({L(XCH-8.6)}) {{ c = {loop}
  o = offset(c, 7.4 mm) - offset(c, -7.4 mm) }}
plate_a = extrude(outer, 3.6 mm)
sketch outer2 on yz({L(XCH+5)}) {{ c = {loop}
  o = offset(c, 7.4 mm) - offset(c, -7.4 mm) }}
plate_b = extrude(outer2, 3.6 mm)
sketch core on yz({L(XCH-6)}) {{ c = {loop}
  o = offset(c, 0.6 mm) - offset(c, -0.6 mm) }}
rollers = extrude(core, 12 mm)''','"alloy steel" (density: 5000 kg/m3)','#8b7d52','bought','530 chain without O-rings, 20.5 mm wide at most, 68 links, cut to length')
    gw=30.6
    guard=f'''c = {loop}
  low = rect(700 mm, 200 mm, center: [{L((my+dy)/2)}, {L(dz-r2-100)}])'''
    solo('chain_guard','Chain guard',f'''// 4130, 62 mm wide and centred on the chain (3 x 20.5 mm), all the way round to the lowest point of both sprockets
sketch g on yz({L(XCH-gw)}) {{ {guard}
  o = offset(c, 21.2 mm) - offset(c, 18 mm) - low }}
band = extrude(g, {L(2*gw)})
// four ears with 6 mm bolts: two to the motor plate, two to the rear bulkhead tube
sketch ears_plan on yz({L(XCH-gw)}) {{ e = polygon([[{L(my-62)}, {L(mz+30)}], [{L(my-40)}, {L(mz+52)}], [{L(my-66)}, {L(mz+62)}], [{L(my-84)}, {L(mz+42)}]]) + polygon([[{L(my-62)}, {L(mz-30)}], [{L(my-40)}, {L(mz-52)}], [{L(my-66)}, {L(mz-62)}], [{L(my-84)}, {L(mz-42)}]]) }}
ears = extrude(ears_plan, 3.2 mm)
sketch rear_ear on yz({L(XCH-10)}) {{ e = polygon([[{L(dy+110)}, {L(dz+108)}], [{L(dy+122)}, {L(dz+90)}], [{L(YR2)}, 352 mm], [{L(YR2)}, 372 mm]]) }}
rear_ear = extrude(rear_ear, 20 mm)
{cope('b','cross_r1b',1.5)}
{cope('c','cross_r1t',1.5)}
{cope('d','rbh_top',.4)}'''.replace('sketch rear_ear on','sketch rear_ear_plan on').replace('extrude(rear_ear,','extrude(rear_ear_plan,'),ST,'#4a5057',['made by laser then bend then weld as "4130, 3.2 mm (0.125 in)"'])
    solo('finger_guards','Finger guards',f'''// side covers over both sprockets, 8 mm holes at most
sketch l on yz({L(XCH+gw-1.7)}) {{ {guard}
  o = offset(c, 17.9 mm) - circle(d: 126 mm, center: [{L(dy)}, {L(dz)}]) - low }}
left_side = extrude(l, 1.6 mm)
sketch q on yz({L(XCH-gw-1.8)}) {{ {guard}
  o = offset(c, 21 mm) - circle(d: 116 mm, center: [{L(dy)}, {L(dz)}]) - circle(d: 400 mm, center: [{L(my)}, {L(mz)}]) - low }}
right_side = extrude(q, 1.6 mm)
{cope('b','cross_r1b',1.5)}
{cope('c','cross_r1t',1.5)}''',AL6,'#2f353b','made by laser as "6061, 1.6 mm, bolted to the chain guard"')
    solo('differential','Limited slip differential',f'''{hollowcyl('end_a',CARR[1]-29.5,CARR[0]+29.5,(dy,dz),50)}
{hollowcyl('case',CARR[1]+10,CARR[0]-10,(dy,dz),102)}
sketch fl on yz({L(XCH+3.6)}) {{ o = circle(d: 146 mm, center: [{L(dy)}, {L(dz)}]) }}
flange = extrude(fl, 8 mm)
{hollowcyl('boss',XCH+11.6,CARR[0]-9,(dy,dz),84)}
bore = cut(along: [[{L(CARR[1]-40)}, {L(dy)}, {L(dz)}], [{L(CARR[0]+40)}, {L(dy)}, {L(dz)}]], d: 35 mm)''','"differential" (density: 2300 kg/m3)','#9aa2aa','bought','Drexler Formula Student V2 adjustable, DSD-100-100-00712')
    for n_,xc,k in (('left',CARR[0],'dl'),('right',CARR[1],'dr')):
        solo('carrier_'+n_,'Differential carrier '+n_,f'''sketch p on yz({L(xc-8)}) {{
  ring = circle(d: 112 mm, center: [{L(dy)}, {L(dz)}])
  legs = stroke([{end(k+'1')}, [{L(dy)}, {L(dz)}], {end(k+'2')}], width: 50 mm)
  outline = round(ring + legs, 10 mm)
}}
plate = extrude(p, 16 mm)
bearing_seat = cut(along: [[{L(xc-20)}, {L(dy)}, {L(dz)}], [{L(xc+20)}, {L(dy)}, {L(dz)}]], d: 80 mm)
bolts = hole(plate.right, at: [{', '.join(H[k+'1']+H[k+'2'])}], d: 8.4 mm)''',AL7,ALU,['made by machine','or made by waterjet then machine'],'7075-T6 plate 16 mm. Machine only after measuring the real differential')
        solo('diff_bearing_'+n_,'Differential bearing '+n_,f'''sketch r on yz({L(xc-8)}) {{ o = circle(d: 80 mm, center: [{L(dy)}, {L(dz)}]) - circle(d: 50 mm, center: [{L(dy)}, {L(dz)}]) }}
ring = extrude(r, 16 mm)''','"bearing steel" (density: 5500 kg/m3)','#b5bac0','bought','6010-2RS bearing 50 x 80 x 16')
    for n_,c,e0,hs,sf in (('l',JNT[0],CARR[0]+29.7,1,'2020-1900, D4825'),('r',-JNT[1],-CARR[1]+29.7,-1,'2020-2108, D4630')):
        hub=np.array([TR/2+36-77,YRM,260.]); inn=np.array([c,dy,dz]); d=u_(hub-inn)
        part('half_shaft_'+n_,'Half shaft with joints',f'''{cyl('shaft',inn-d*8,hub+d*4,20.3)}
{cyl('inner_cup',(e0,dy,dz),(c+25,dy,dz),64)}
{cyl('boot_in',(c+25,dy,dz),tuple(inn+d*72),40)}
{cyl('boot_out',tuple(hub-d*52),tuple(hub-d*18),44)}
bore = cut(along: [{P(hub-d*17.5)}, {P(hub+d*40)}], d: 100 mm)''','"4340 steel" (density: 5200 kg/m3)','#5b626a','bought',f'designation "RCV axle {sf} housing, 2 tripods D4672-TA, boots, cut to length"')
        use('half_shaft_'+n_,'half_shaft_'+n_,mirror=hs<0)
    solo('shelf','Electronics shelf',box('sheet',-240,240,1196,1446,408,411.2,10)+f'''
// opening for the motor's three phase leads
sketch w on sheet.top {{ o = rect(40 mm, 180 mm, center: [{L(f0-131)}, 1349 mm], corner: 10 mm) + rect(24 mm, 70 mm, center: [22 mm, 1430 mm]) }}
window = cut(w)
// four feet on the upper rails
{box('foot_a',-240,-222,1206,1236,372,408)}
{box('foot_b',222,240,1206,1236,372,408)}
{box('foot_c',-240,-222,1400,1430,398,408)}
{box('foot_d',222,240,1400,1430,398,408)}
{cope('t1','mhbs_up1')}
cope_t2 = cut(along: [{P(tubeaxis("mhbs_up1")[0]*[-1,1,1])}, {P(tubeaxis("mhbs_up1")[1]*[-1,1,1])}], d: 25.7 mm)
{cope('sb1','sb_brace')}
cope_sb2 = cut(along: [{P(tubeaxis("sb_brace")[0]*[-1,1,1])}, {P(tubeaxis("sb_brace")[1]*[-1,1,1])}], d: 25.7 mm)''','"5052-H32"',ALU,['made by laser then bend'],'5052 sheet 3.2 mm with feet bolted to tabs on the upper rails')
    solo('controller','Motor controller',box('plate',-68,237,1198,1368,411.2,426,4)+'\n'+box('case',-68,237,1198,1368,426,497,8)+'\n'+'sketch t on case.top { o = '+' + '.join(f'circle(d: 20 mm, center: [{18+33*i} mm, 1346 mm])' for i in range(5))+' }\nstuds = extrude(t, 14 mm)\ncolor studs "#c77b3a"',AL6,'#23262a','bought','Sevcon Gen4 Size 6 634A85203 on a liquid cold plate')
    solo('terminal_cover','Terminal cover','// closed insulating box over the five live studs, cables enter through glands at the top\n'+box('outer',-4,172,1300,1367,497.2,566,6)+'\nhollow = shell(open: outer.bottom, wall: 3 mm)\nglands = hole(outer.top, at: [[51 mm, 1344 mm], [117 mm, 1346 mm]], d: 20 mm)\nsketch pg_plan on yz(2 mm) { g = circle(d: 14 mm, center: [1312.5 mm, 546 mm]) + circle(d: 14 mm, center: [1327.8 mm, 546 mm]) + circle(d: 14 mm, center: [1343.2 mm, 546 mm]) }\nphase_glands = cut(pg_plan, depth: 10 mm)','"PC-ABS V-0" (density: 1180 kg/m3)',ORG,'made by print(process: "SLS")','Flame rated plastic, with gland seals, IP65')
    solo('lv_battery','12 V battery',box('case',-222,-135,1200,1334,411.2,556,5)+'\n'+box('terms',-215,-199,1206,1326,556,563),'"AGM battery" (density: 2300 kg/m3)','#1e2023','bought','YTX14 size AGM, 12 V 12 Ah')
    solo('lv_box','Low voltage box',box('case',-65,68,1379,1447,426,560,6)+'\n'+box('feet_a',-60,-46,1384,1442,411.2,426)+'\n'+box('feet_b',50,64,1384,1442,411.2,426)+'\n'+box('conn',-50,54,1386,1440,560,570,3),'"5052-H32"','#d2d7db',['made by laser then bend'],'One box for the shutdown board and the vehicle controller, both 120 x 100 mm, standing back to back')
    solo('radiator','Radiator and fan',box('core',-130,130,1462,1500,448,688,4)+f'''
sketch fan_plan on xz(-1500 mm) {{ r = circle(d: 220 mm, center: [0, 568 mm]) - circle(d: 200 mm, center: [0, 568 mm]) }}
shroud = extrude(fan_plan, 22 mm, down: true)
sketch blades on xz(-1510 mm) {{ b = move(spin(slot(from: [20 mm, 0], to: [96 mm, 14 mm], width: 26 mm), count: 7) + circle(d: 60 mm), by: [0, 568 mm]) }}
fan = extrude(blades, 6 mm, down: true)
sketch tanks on xy(688 mm) {{ t = rect(264 mm, 42 mm, center: [0, 1481 mm], corner: 4 mm) }}
tank = extrude(tanks, 22 mm)
{box('leg_a',-130,-119,1462,1500,406,448)}
{box('leg_b',119,130,1462,1500,406,448)}
{cope('t','cross_r1t')}''',AL6,'#3a3f45','bought','Radiator with fan from the drive kit, plain water')
    solo('catch_can','Coolant catch can',cyl('can',(-205,1470,452),(-205,1470,602),76)+'\n'+box('strap',-214,-196,1440,1476,430,452)+'\n'+cope('t','cross_r1t'),AL6,ALU,'bought','Catch can 0.9 L or more, vent hose to the bottom of the frame')
    solo('msd','High voltage disconnect',box('foot',158,214,1452,1500,408,440,3)+'\n'+box('base',146,226,1466,1500,440,510,6)+'\n'+box('plug',152,220,1500,1530,450,502,6)+'\n'+f'handle = tube(along: [[160 mm, 1520 mm, 476 mm], [160 mm, 1556 mm, 476 mm], [212 mm, 1556 mm, 476 mm], [212 mm, 1520 mm, 476 mm]], d: 11 mm, bend: 9 mm)\ncolor base "#2a2d31"\ncolor foot "#8d949b"\n'+cope('t','cross_r1t'),'"PA12"',ORG,'bought','Amphenol MSDXLF000F base with MSDXLM000 plug')
def hv_cables():
    gx=XMF-131
    runs={'hv_plus':([(232,1209,284),(232,1208,320),(231,1190,392),(229,1186,430),(228,1190,500),(230,1230,585),(228,1330,622),(212,1428,575),(193,1456,502)],15),
          'hv_minus':([(165,1209,284),(165,1208,320),(160,1190,392),(156,1186,430),(148,1190,500),(110,1222,600),(60,1300,648),(51,1343,615),(51,1346,580),(51,1346,522)],15),
          'hv_link':([(172,1457,497),(172,1432,575),(150,1396,622),(120,1356,616),(117,1346,585),(117,1346,520)],15),
          'phase_a':([(gx,1282,362),(gx,1285,440),(-92,1295,530),(-24,1312,546),(70,1314,549),(132,1328,545),(150,1346,522)],12),
          'phase_b':([(gx,1349,378),(gx,1347,450),(-90,1336,532),(-24,1328,546),(40,1328,546),(74,1336,540),(84,1346,522)],12),
          'phase_c':([(gx,1416,362),(gx,1410,440),(-90,1376,530),(-24,1343,546),(0,1343,544),(12,1345,535),(18,1346,522)],12)}
    for n,(q,d) in runs.items():
        q=[A3(v) for v in q]; print('cable',n,'about %.0f mm'%sum(np.linalg.norm(a-b) for a,b in zip(q,q[1:]))) 
        solo(n,'High voltage cable '+n.replace('_',' '),f"cable = tube(along: spline([{', '.join(P(p) for p in q)}]), d: {d} mm)",'"cable" (density: 3500 kg/m3)',ORG,'bought','Orange shielded cable, '+('70 mm2' if d==15 else 'motor lead 2 AWG in orange conduit'))
    solo('cable_clips','Cable clips',box('bar',146,244,1173.2,1176.2,420,440)+'\n'+cyl('clip_a',(229,1186,424),(229,1186,436),22)+'\n'+cyl('clip_b',(156,1186,424),(156,1186,436),22)+'\nbore_a = cut(along: [[229 mm, 1186 mm, 415 mm], [229 mm, 1186 mm, 445 mm]], d: 16.4 mm)\nbore_b = cut(along: [[156 mm, 1186 mm, 415 mm], [156 mm, 1186 mm, 445 mm]], d: 16.4 mm)','"PA12"','#2a2d31','bought','Rubber lined clips, one every 150 mm, and edge trim where a cable passes a sheet')
def rear_and_lights():
    y=YR2+44; 
    solo('jack_bar','Jacking bar',f'''{cyl('bar',(-155,y,100),(155,y,100),25.4,1.65)}
sketch a on yz(-150 mm) {{ o = slot(from: [{L(YR2)}, 100 mm], to: [{L(y)}, 100 mm], width: 30 mm) }}
arm_a = extrude(a, 4.8 mm)
sketch b on yz(145.2 mm) {{ o = slot(from: [{L(YR2)}, 100 mm], to: [{L(y)}, 100 mm], width: 30 mm) }}
arm_b = extrude(b, 4.8 mm)
hollow = cut(along: [[-160 mm, {L(y)}, 100 mm], [160 mm, {L(y)}, 100 mm]], d: 22 mm)
{cope('t','rbh_low')}
{cope('u','rbh_diag')}''',ST,ORG,'made by saw then weld','4130 tube 1.000 x 0.065 in, painted orange')
    z=MH_PTS[1][2]-M.od/2
    solo('status_lights','Status and ready-to-move lights',f'''sketch bar_plan on xz(-1158 mm) {{ o = rect(150 mm, 96 mm, center: [0, {L(z-50)}], corner: 6 mm) }}
plate = extrude(bar_plan, 24 mm)
sketch hook on xz(-1158 mm) {{ o = rect(60 mm, 12 mm, center: [0, {L(z-1)}]) }}
hook = extrude(hook_plan, 24 mm)
sketch gf on plate.front {{ o = circle(d: 26 mm, center: [-45 mm, {L(z-28)}]) }}
green = extrude(gf, 7 mm)
sketch rf on plate.front {{ o = circle(d: 26 mm, center: [45 mm, {L(z-28)}]) }}
red = extrude(rf, 7 mm)
sketch af on plate.front {{ o = slot(from: [-26 mm, {L(z-74)}], to: [26 mm, {L(z-74)}], width: 28 mm) }}
amber_front = extrude(af, 9 mm)
sketch ab on plate.back {{ o = slot(from: [-26 mm, {L(z-74)}], to: [26 mm, {L(z-74)}], width: 28 mm) }}
amber_rear = extrude(ab, 9 mm)
color green "#1fbf4a"
color red "#e0202a"
color amber_front "#ffae00"
color amber_rear "#ffae00"'''.replace('sketch hook on','sketch hook_plan on')+f'\ncope_mh = cut(along: [{", ".join(P(p) for p in MH_PTS)}], d: {L(M.od+.3)}, bend: {L(CLRM)})',AL6,'#202327',['made by laser'],'Green and red status lamps, two amber marker lamps')
    solo('brake_light','Brake light',f'''sketch p on xz({L(-(YR2+34))}) {{ o = rect(170 mm, 40 mm, center: [0, 340 mm], corner: 5 mm) }}
plate = extrude(p, 6 mm)
sketch l on plate.back {{ o = rect(156 mm, 26 mm, center: [0, 340 mm], corner: 3 mm) }}
lens = extrude(l, 6 mm)
{box('stem',-15,15,YR2+4,YR2+30,345,356)}
{cope('t','rbh_top')}
color lens "#ff1a1a"''',AL6,'#17181a','bought','Red LED bar on black, 156 x 26 mm lit')
    solo('switch_panel','Master switch panel',f'''sketch p on yz(-299.6 mm) {{ o = polygon([[1166 mm, 560 mm], [1256 mm, 560 mm], [1256 mm, 764 mm], [1166 mm, 764 mm]], corner: 10 mm) }}
plate = extrude(p, 3 mm)
sketch a on plate.left {{ o = circle(d: 54 mm, center: [-1212 mm, 652 mm]) }}
lv_disc = extrude(a, 1.5 mm)
sketch b on plate.left {{ o = circle(d: 54 mm, center: [-1212 mm, 592 mm]) }}
ts_disc = extrude(b, 1.5 mm)
sketch k on yz(-300 mm) {{ o = rect(44 mm, 9 mm, center: [1212 mm, 652 mm], corner: 3 mm) + rect(44 mm, 9 mm, center: [1212 mm, 592 mm], corner: 3 mm) }}
keys = extrude(k, 24 mm, down: true)
color lv_disc "#e0202a"
color ts_disc "#ff7a00"
color keys "#d4121b"''',AL6,ALU,['made by laser'],'Two Hella 002843011 master switches, HV+ HV- GND test jacks')
    solo('stop_plate_l','Left stop bracket','''sketch p on yz(290.8 mm) { o = rect(70 mm, 74 mm, center: [1197 mm, 700 mm], corner: 8 mm) }
plate = extrude(p, 3 mm)
sketch t on xy(698 mm) { o = rect(30 mm, 13 mm, center: [278 mm, 1162.5 mm]) }
tab = extrude(t, 5 mm)'''+f'\ncope_mh = cut(along: [{", ".join(P(p) for p in MH_PTS)}], d: {L(M.od+.3)}, bend: {L(CLRM)})',AL6,ALU,['made by laser'])
def arch(y,w,zb,zt,n=11,p=3.0,wb=None):
    out=[]
    for i in range(n):
        a=math.pi*i/(n-1); c,s=math.cos(a),math.sin(a); e=2/p
        out.append((-(w)*math.copysign(abs(c)**e,c), y, zb+(zt-zb)*abs(s)**e))
    return out
def body():
    cur=[arch(-436+DY,214,392,472,p=3.6),arch(-300+DY*.6,224,394,572,p=3.6),arch(-150,236,396,680,p=3.6),arch(-20,244,398,734,p=3.6),arch(100,254,400,748,p=3.6),arch(214,270,402,756,p=3.6)]
    solo('hood','Hood',f'''cover = skin([{', '.join('['+', '.join(P(p) for p in c)+']' for c in cur)}], thick: 2 mm)
// openings for the rockers and pushrods
sketch side_cut on yz(-400 mm) {{ s = slot(from: [0, 600 mm], to: [0, 680 mm], width: 74 mm) }}
rocker_openings = cut(side_cut, both: true, depth: 1600 mm)''',RGB,BODY,'made by layup as "Glass fibre, three layers in a female mould"')
    nose=[(-460+DY,214,112,470,58),(-564+DY,196,122,430,60),(-684+DY,160,150,376,62),(-756+DY,112,186,330,60)]
    sk='\n'.join(f'sketch n{i} on xz({L(-y)}) {{ o = rect({L(2*w)}, {L(b-a)}, center: [0, {L((a+b)/2)}], corner: {L(r)}) }}' for i,(y,w,a,b,r) in enumerate(nose))
    ik='\n'.join(f'sketch m{i} on xz({L(-y-(0 if i else 2))}) {{ o = rect({L(2*w-5)}, {L(b-a-5)}, center: [0, {L((a+b)/2)}], corner: {L(r-2)}) }}' for i,(y,w,a,b,r) in enumerate([(nose[0][0],)+nose[0][1:]]+nose[1:3]+[(-752+DY,111,187,329,58)]))
    solo('nose','Nose cone',f'''{sk}
outside = loft([n0, n1, n2, n3])
front_edge = fillet(edges(outside.end, outside.sides), 40 mm)
{ik}
hollow = cut(loft: [m0, m1, m2, m3])''',RGB,BODY,'made by layup as "Glass fibre, two layers, meant to crush"')
    for s,n in ((1,'left'),(-1,'right')): pass
    a=lambda y,z,bul:(lerp(N['FHBL'],N['MHBL'],y)[0]*(1-(z-70)/295)+lerp(N['FHUL'],N['MHUL'],y)[0]*((z-70)/295)+19+bul,y,z)
    ys=[236,400,600,800,1000,1128]; zs=[66,130,210,290,384]
    bul=lambda y,z: 26*math.sin(math.pi*(y-236)/892)*math.sin(math.pi*(z-66)/318)
    part('side_panel','Side panel',f'''panel = skin([{', '.join('['+', '.join(P(a(y,z,bul(y,z))) for y in ys)+']' for z in zs)}], thick: 1.8 mm)''',RGB,BODY,'made by layup as "Glass fibre, two layers, quarter-turn fasteners"'); both('side_panel','side_panel')
def joints_before():
    kp=u_(FHL['UB']-FHL['LB']); F=ASM.append
    for sd,m in (('l',1),('r',-1)):
        mm=np.array([m,1,1]); 
        F(f"  frame kingpin_{sd} = place(origin: {P(FHL['LB']*mm)}, z: {V(kp*mm)}, x: [0, 1, 0])")
        OVER['upright_front_'+sd]=f'joint knuckle_{sd} = revolute(kingpin_{sd}, upright_front_{sd}.kp, same_way: true, free: true, limit: -36..36 deg, at: 0 deg)'
        for n in ('caliper_f','pads_f','bearing_f','bt_front','bb_front_low','bb_front_up'): OVER[f'{n}_{sd}']=f'joint j_{n}_{sd} = fixed(upright_front_{sd}.s_{n}, {n}_{sd}.o, same_way: true)'
        OVER['hub_f_'+sd]=f'joint wheel_f{sd} = revolute(upright_front_{sd}.axle, hub_f_{sd}.spin, same_way: true)'
        OVER['front_tie_rod_'+sd]=f'joint tie_ball_{sd} = ball(rack_bar.tie_{sd}, front_tie_rod_{sd}.ti, free: true)' if False else f'joint tie_ball_{sd} = ball(rack_bar.tie_{sd}, front_tie_rod_{sd}.ti, same_way: true)'
        OVER['re_front_ti_'+sd]=f'joint j_re_front_ti_{sd} = fixed(front_tie_rod_{sd}.s_re_front_ti, re_front_ti_{sd}.o, same_way: true)'
        OVER['re_to_front_'+sd]=f'joint j_re_to_front_{sd} = fixed(front_tie_rod_{sd}.s_re_to_front, re_to_front_{sd}.o, same_way: true)'
        OVER['hub_r_'+sd]=(f'joint drive = revolute(upright_rear_l.axle, hub_r_l.spin, same_way: true)' if m>0 else 'joint wheel_rr = revolute(upright_rear_r.axle, hub_r_r.spin, same_way: true, follows: drive, ratio: -1)')
        for a in 'fr':
            for n in ('wheel','tyre','disc','spacer'): OVER[f'{n}_{a}_{sd}']=f'joint j_{n}_{a}_{sd} = fixed(hub_{a}_{sd}.o, {n}_{a}_{sd}.o, same_way: true)'
    OVER['steering_wheel']='joint steer = revolute(steer_axis, steering_wheel.spin, same_way: true, limit: -84..84 deg, at: 0 deg)'
    OVER['rack_bar']='joint rack_slide = prismatic(rack_axis, rack_bar.slide, same_way: true, follows: steer, per_turn: 119.6 mm)'
    OVER['sprocket_rear']='joint final_drive = revolute(diff_axis, sprocket_rear.spin, same_way: true, follows: drive, ratio: 1)'
    OVER['sprocket_front']='joint motor_turn = revolute(motor_axis, sprocket_front.spin, same_way: true, follows: drive, ratio: 3.857143)'
    F(f"  frame rack_axis = place(origin: {P([0,FHL['TI'][1],FHL['TI'][2]])}, z: [1, 0, 0], x: [0, 1, 0])")
    F(f'  frame diff_axis = place(origin: {P([0,*DIF])}, z: [1, 0, 0], x: [0, 1, 0])'); F(f'  frame motor_axis = place(origin: {P([0,*MOT])}, z: [1, 0, 0], x: [0, 1, 0])')
    j1=J1; w=WH; F(f'  frame steer_axis = place(origin: {P(w)}, z: {V(u_(w-j1))}, x: [1, 0, 0])')
def order():
    """hubs before what they carry, the rack bar before the tie rods, uprights before calipers"""
    U=[]; J=[]; F=[]
    for l in ASM: (U if l.startswith('  use ') else F if l.startswith('  frame ') else J).append(l)
    key=lambda l: (0 if 'steer =' in l or 'j_upright_rear' in l else 1 if 'rack_slide' in l or 'knuckle_' in l else 2 if '= revolute(upright' in l and 'follows' not in l else 3 if 'follows' in l else 4 if 'tie_ball' in l else 5)
    J.sort(key=key); ASM[:]=U+F+J
def joints_after():
    kp=u_(FHL['UB']-FHL['LB'])
    addframe('upright_front','kp',FHL['LB'],kp,[0,1,0]); addframe('upright_front','axle',FHL['WC'],[1,0,0],[0,1,0]); addframe('upright_rear','axle',RHL['WC'],[1,0,0],[0,1,0]); addframe('upright_front','to_ball',FHL['TO'],[0,0,1],[1,0,0])
    l=Loc(FHL['WC'],[0,0,1],[1,0,0])
    for n in ('caliper_f','pads_f','bearing_f'): addframe('upright_front','s_'+n,l.o,l.z,l.x)
    addframe('upright_front','s_bt_front',FHL['TO'],[0,0,1],[1,0,0]); addframe('upright_front','s_bb_front_low',FHL['LB'],[0,0,-1],[1,0,0]); addframe('upright_front','s_bb_front_up',FHL['UB'],[0,0,1],[1,0,0])
    for n in ('hub_front','hub_rear'): addframe(n,'spin',[0,0,0],[1,0,0],[0,1,0])
    d=u_(FHL['TO']-FHL['TI']); b=u_(np.array([0,0,1.])-d*d[2])
    addframe('front_tie_rod','ti',FHL['TI'],[0,0,1],[1,0,0]); addframe('front_tie_rod','to_',FHL['TO'],[0,0,1],[1,0,0]); addframe('front_tie_rod','s_re_front_ti',FHL['TI'],b,d); addframe('front_tie_rod','s_re_to_front',FHL['TO'],b,-d)
    j1=J1; w=WH; addframe('steering_wheel','spin',w,u_(w-j1),[1,0,0])
    addframe('sprocket_rear','spin',[0,*DIF],[1,0,0],[0,1,0]); addframe('sprocket_front','spin',[0,*MOT],[1,0,0],[0,1,0])
    order()
    for sd in 'lr': ASM.append(f'  close tie_end_{sd} = ball(front_tie_rod_{sd}.to_, upright_front_{sd}.to_ball, same_way: true)')
    ASM.append('  pose straight = [steer: 0 deg]'); ASM.append('  pose full_left = [steer: 84 deg]'); ASM.append('  pose full_right = [steer: -84 deg]')
def everything():
    crash(); pedals(); steering(); belts(); cockpit(); battery(); drive(); rear_and_lights(); hv_cables(); body()
if __name__=='__main__':
    from frame_cad import frame
    joints_before(); frame(); suspension(); everything(); joints_after(); write('Formula SAE car')
    print(len(FILES),'files',len(USES),'bodies')
