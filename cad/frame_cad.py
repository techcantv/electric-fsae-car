from pd import *; from car import *
import car
T = car.workshop_tubes()                 # the frame as it is cut, long straight runs in one piece
PRI = ['front_hoop','main_hoop','shoulder_bar','fbh_top','fbh_bot','fbh_side','sis_low','fbs_low','mhbs_low','rail_r','sis_up','mhbs_up','fbs_up','rbh_','belt','pack_','cross_','floor_f','rear_v2','mh_brace','fh_brace','sb_brace','vert_','fbs_vert','sis_diag','side_r_diag','rear_v1','fbs_diag','fbn','damper_front','floor_x','top_x','pedal_cross','rack_cross','col_post','col_strut']
def pri(n):
    for i, p in enumerate(PRI):
        if n.startswith(p): return i
    raise KeyError(n)
def hoop_path(pts): return [np.array(p, float) for p in pts]
def segs():
    """straight pieces used as notching tools: name, a, b, od"""
    S = []
    for n, a, b, s, _ in T:
        if n.startswith(('front_hoop', 'main_hoop')): continue
        pa, pb = np.array(N[a]), np.array(N[b]); e = (pb-pa)/np.linalg.norm(pb-pa)*(12.7 if n in ('fbh_top', 'fbh_bot', 'rbh_top', 'rbh_low') else 0)
        S.append((n, pa-e, pb+e, SIZE[s].od))
    return S
def dseg(p, a, b):
    d = b-a; t = np.clip(np.dot(p-a, d)/np.dot(d, d), 0, 1); return np.linalg.norm(p-a-d*t)
HC = '#2f3b46'; GAL = {'A': '#c8102e', 'M': '#c8102e', 'B': '#c8102e', 'C': '#c8102e'}
FC = '#c4122f'
RET = {'fbh_top': (-12.7, -12.7), 'fbh_bot': (-12.7, -12.7), 'rbh_top': (-12.7, -12.7), 'rbh_low': (-12.7, -12.7)}                                  # pull a tube end back where its notches would leave a loose sliver
TITLES = {}
CUTS = {}
def tube_part(n, a, b, s, rule):
    """one straight tube, notched by every tube of higher priority that passes through its end nodes"""
    pa, pb = np.array(N[a]), np.array(N[b]); d = (pb-pa)/np.linalg.norm(pb-pa); od, t = SIZE[s].od, SIZE[s].t; pn = pri(n)
    tools = []
    for h, pts, sz in (('front_hoop', FH_PTS, 'A'), ('main_hoop', MH_PTS, 'M')):
        r = CLR if sz == 'A' else CLRM
        if min(min(dseg(p, np.array(pts[i], float), np.array(pts[i+1], float)) for i in range(len(pts)-1)) for p in (pa, pb)) < 20:
            tools.append((h, 'cut(along: ['+', '.join(P(p) for p in ext(pts))+f'], d: {L(SIZE[sz].od+.3)}, bend: {L(r)})'))
    for m, qa, qb, od2 in segs():
        if m == n: continue
        pm = pri(m)
        if (pm, m) >= (pn, n): continue
        near = min(dseg(pa, qa, qb), dseg(pb, qa, qb)); 
        if near < 14:
            e = (qb-qa)/np.linalg.norm(qb-qa)
            if abs(np.dot(e, d)) > .995: continue                                   # colinear continuation: butt joint at the node
            tools.append((m, f'cut(along: [{P(qa-e*0.5)}, {P(qb+e*0.5)}], d: {L(od2+.3+.17*len(tools))})'))
    base = n[:-2] if n[-2:] in ('_L', '_R') else n; ra, rb = RET.get(base, (1., 1.))
    return pa+d*ra, pb-d*rb, tools, od, t
def ext(pts):
    p = [np.array(q, float) for q in pts]; return p
def emit(base, q, w, tools, od, t, s, rule, a, b, pair):
    body = [f'// {rule}', f'pipe = tube(along: [{P(q)}, {P(w)}], d: {L(od)}, wall: {L(t)})']
    for i, (m, c) in enumerate(tools): body += [f'// notch to fit {m}', f'notch_{i} = {c}']
    if base == 'fbh_side':                                   # welded sleeves for the bolts of the anti-intrusion plate
        zs = (170., 225., 280., 335.); m = lambda i: f'[{L(187.3)}, {L(zs[i])}]'
        body += ['// welded sleeves 1/2 x 0.083 in for the bulkhead bolts'] + [f'sleeve_{i} = tube(along: [[{L(187.3)}, {L(YFB-12.6)}, {L(zs[i])}], [{L(187.3)}, {L(YFB+12.6)}, {L(zs[i])}]], d: 12.7 mm)' for i in range(4)] + [f'bolt_holes = hole(xz({L(-YFB+30)}), at: [{m(0)}, {m(1)}, {m(2)}, {m(3)}], d: 8.2 mm, depth: 60 mm)']
    if base == 'belt':                                       # through holes for the four welded harness inserts
        y_, z_ = N['LBL'][1], N['LBL'][2]
        for i, (x_, dv) in enumerate(((200, (0, -.35, .94)), (-200, (0, -.35, .94)), (110, (0, -.5, .87)), (-110, (0, -.5, .87)))):
            dv = np.array(dv)/np.linalg.norm(dv); c0 = np.array([x_, y_, z_]); body += [f'insert_{i} = cut(along: [{P(c0-dv*30)}, {P(c0+dv*30)}], d: 19.1 mm)']
    ln = float(np.linalg.norm(np.array(N[a])-N[b])); CUTS[base] = (s, ln, rule, pair, [m for m, _ in tools], a, b)
    part('t_'+base, 'Tube '+base.replace('_', ' '), '\n'.join(body), '"4130 steel" (density: 7850 kg/m3, modulus: 205 GPa, yield: 435 MPa)', FC, 'made by saw then machine then weld as "Notched and TIG welded"', f'designation "4130N round {SIZE_TXT[s]} in"')
    if pair: both('t_'+base, 't_'+base)
    else: use('t_'+base, 't_'+base)
def frame():
    mir = {}
    for n, a, b, s, rule in T:
        if n.startswith(('front_hoop', 'main_hoop')): continue
        if n.endswith('_R') and any(x[0] == n[:-2]+'_L' for x in T): continue
        q, w, tools, od, t = tube_part(n, a, b, s, rule)
        base = n[:-2] if n.endswith('_L') else n
        if n.endswith('_L'):
            rr = next(x for x in T if x[0] == base+'_R'); q2, w2, tools2, _, _ = tube_part(*rr)
            sw = lambda m: m[:-1]+('R' if m[-1] == 'L' else 'L') if m[-2:] in ('_L', '_R') else m
            asym = {x[0] for x in T if x[1][:-1] != x[2][:-1] and not x[0].endswith(('_L', '_R')) and 'hoop' not in x[0]}
            if {sw(m) for m, _ in tools2} != {m for m, _ in tools} or any(m in asym for m, _ in tools+tools2): emit(base+'_l', q, w, tools, od, t, s, rule, a, b, False); emit(base+'_r', q2, w2, tools2, od, t, s, rule, rr[1], rr[2], False); continue
        emit(base, q, w, tools, od, t, s, rule, a, b, n.endswith('_L')); continue
    for h, pts, sz, r in (('front_hoop', FH_PTS, 'A', CLR), ('main_hoop', MH_PTS, 'M', CLRM)):
        body = f'pipe = tube(along: [{", ".join(P(p) for p in pts)}], d: {L(SIZE[sz].od)}, wall: {L(SIZE[sz].t)}, bend: {L(r)})'
        part('t_'+h, 'Main roll hoop' if h == 'main_hoop' else 'Front roll hoop', body, '"4130 steel" (density: 7850 kg/m3, modulus: 205 GPa, yield: 435 MPa)', FC, 'made by bend then weld as "Mandrel bent"', f'designation "4130N round {SIZE_TXT[sz]} in"'); use('t_'+h, 't_'+h)
if __name__ == '__main__':
    frame(); write('Frame')
