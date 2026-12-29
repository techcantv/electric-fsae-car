"""Single source of the car's geometry. mm, kg, N. x = driver's left, y = rearward (front axle 0), z = up from the ground at ride height.
Every other script (kinematics, frame FEA, CAD, cut list, rule checks, drawings) reads this file."""
import numpy as np, math
from beamfea import Tube
IN = 25.4
# A: front hoop and belt tube, 1.0 x 0.120 (the 0.095 wall is on back order and passes the rule area by only 0.8 %); M: main hoop and shoulder bar, 1.25 x 0.095
A, B, C, M = Tube(IN, .120*IN), Tube(IN, .065*IN), Tube(IN, .049*IN), Tube(1.25*IN, .095*IN)
SIZE = dict(A=A, B=B, C=C, M=M); SIZE_TXT = dict(A='1.000 x 0.120', B='1.000 x 0.065', C='1.000 x 0.049', M='1.250 x 0.095'); CLRM = 4.41*IN
WB, TF, TR = 1600., 1200., 1180.
RL = 260.                                   # loaded tyre radius (EST: 21.0 in OD, 6.5 mm deflection)
ZL = 78.                                    # lower side tube centre -> 65.3 mm ground clearance under the tube
ZU = 365.                                   # upper side tube centre at both hoops
YFB, YF1, YF2, YFH, YMH = -485., -170., 110., 230., 1146.
YR1, YRM, YR2 = 1460., 1600., 1810.
ZFL, ZRL = 137., 100.                       # raised lower rails, front and rear
CLR = 3.25*IN
# ---- hoops (centreline corner points, bend radius CLR) ----
FH_PTS = [(240, YFH, ZL), (288, YFH, ZU), (205, YFH, 707), (-205, YFH, 707), (-288, YFH, ZU), (-240, YFH, ZL)]
MH_PTS = [(320, YMH, ZL), (232, YMH, 1230), (-232, YMH, 1230), (-320, YMH, ZL)]
def on(p, q, z):
    p, q = np.array(p, float), np.array(q, float); return tuple(p+(q-p)*(z-p[2])/(q[2]-p[2]))
def lerp(p, q, y):
    p, q = np.array(p, float), np.array(q, float); return tuple(p+(q-p)*(y-p[1])/(q[1]-p[1]))
ZBR = 1105.                                 # main hoop brace joint (below the bend, <= 160 below the hoop top)
ZSB = 640.                                  # shoulder harness bar
ZFB = 640.                                  # front hoop brace joint (tangent of the top bend is above it)
N = {}
def node(n, p): N[n+'L'] = tuple(map(float, p)); N[n+'R'] = (-float(p[0]), float(p[1]), float(p[2]))
# front bulkhead: outside 400 x 310
node('BT', (187.3, YFB, 422.3)); node('BB', (187.3, YFB, ZFL+.7)); node('BU', (187.3, YFB, 385.))
node('F2B', (198, YF2, ZFL)); node('F1B', lerp(N['BBL'], N['F2BL'], YF1))
node('F2T', (234, YF2, 369)); node('F1T', lerp(N['BUL'], N['F2TL'], YF1))
node('FHB', FH_PTS[0]); node('FHU', FH_PTS[1]); node('FHT', (201, YFH, 680)); node('FHC', (FH_PTS[2][0]-60, YFH, 707))
node('MHB', MH_PTS[0]); node('MHU', on(MH_PTS[0], MH_PTS[1], ZU)); node('SB', on(MH_PTS[0], MH_PTS[1], ZSB)); node('MHBR', on(MH_PTS[0], MH_PTS[1], ZBR)); node('MHC', (150, YMH, 1230))
node('FBN', lerp(N['FHTL'], N['BTL'], 0.))   # node on the front hoop brace above the front axle: rockers and damper cross tube
YLB, YPF, YPR = 640., 765., 1227.             # belt cross tube, pack front and rear cross tubes
node('LB', lerp(N['FHBL'], N['MHBL'], YLB)); node('PF', lerp(N['FHBL'], N['MHBL'], YPF))
node('R1B', (222, YR1, ZRL)); node('RMB', (222, YRM, ZRL)); node('R2B', (222, YR2, ZRL))
node('R1T', (256, YR1, 400)); node('R2T', (240, YR2, 360))
node('PR', lerp(N['MHBL'], N['R1BL'], YPR)); node('SU', lerp(N['FHUL'], N['MHUL'], 835.))
node('PB', lerp(N['BBL'], N['F1BL'], -380.)); node('RK', lerp(N['F1BL'], N['F2BL'], -62.))
N['CT'] = (0., YFH, 707.); N['CB'] = (0., YFH, 466.); N['CD'] = (0., N['FBNL'][1], N['FBNL'][2])    # steering column post on the centreline
# ---- tubes: name, node a, node b, size, rule ----
T = []
def tube(n, a, b, s, rule='', sides=True):
    if sides: T.append((n+'_L', a+'L', b+'L', s, rule)); T.append((n+'_R', a+'R', b+'R', s, rule))
    else: T.append((n, a, b, s, rule))
def cross(n, a, s, rule=''): tube(n, a+'L', a+'R', s, rule, False)
cross('fbh_top', 'BT', 'B', 'F.3.2.1 front bulkhead'); cross('fbh_bot', 'BB', 'B', 'front bulkhead')
tube('fbh_side_low', 'BB', 'BU', 'B', 'front bulkhead'); tube('fbh_side_up', 'BU', 'BT', 'B', 'front bulkhead')
tube('fbs_low1', 'BB', 'F1B', 'B', 'bulkhead support lower'); tube('fbs_low2', 'F1B', 'F2B', 'B', 'bulkhead support lower'); tube('fbs_low3', 'F2B', 'FHB', 'B', 'bulkhead support lower')
tube('fbs_up1', 'BU', 'F1T', 'C', 'bulkhead support upper'); tube('fbs_up2', 'F1T', 'F2T', 'C', 'bulkhead support upper'); tube('fbs_up3', 'F2T', 'FHU', 'C', 'bulkhead support upper')
tube('fbs_diag1', 'BU', 'F1B', 'C', 'bulkhead support diagonal'); tube('fbs_vert1', 'F1B', 'F1T', 'C', 'node'); tube('fbs_diag2', 'F1T', 'F2B', 'C', 'bulkhead support diagonal')
tube('fbs_vert2', 'F2B', 'F2T', 'C', 'node'); tube('fbs_diag3', 'F2T', 'FHB', 'C', 'bulkhead support diagonal')
cross('pedal_cross', 'PB', 'C', 'pedal box mount'); cross('rack_cross', 'RK', 'C', 'steering rack mount')
tube('col_post', 'CT', 'CB', 'C', 'steering column support', False); tube('col_strut', 'CD', 'CB', 'C', 'steering column support', False)
cross('floor_f1', 'F1B', 'C', 'front pickup node'); cross('floor_f2', 'F2B', 'C', 'front pickup node')
tube('floor_x1', 'PBR', 'F1BL', 'C', 'floor triangulation', False); tube('floor_x2', 'RKR', 'F2BL', 'C', 'floor triangulation', False)
tube('fh_brace_a', 'FHT', 'FBN', 'B', 'F.6.3 front hoop brace'); tube('fh_brace_b', 'FBN', 'BT', 'B', 'front hoop brace')
cross('damper_front', 'FBN', 'C', 'damper cross tube')
tube('fbn_v', 'FBN', 'F2T', 'C', 'rocker node support'); tube('fbn_w', 'FBN', 'F1T', 'C', 'rocker node support')
tube('sis_low_a', 'FHB', 'LB', 'A', 'F.6.4 side impact lower'); tube('sis_low_b', 'LB', 'PF', 'A', 'side impact lower'); tube('sis_low_c', 'PF', 'MHB', 'A', 'side impact lower')
tube('sis_up_a', 'FHU', 'SU', 'A', 'side impact upper'); tube('sis_up_b', 'SU', 'MHU', 'A', 'side impact upper'); tube('sis_diag1', 'FHU', 'LB', 'B', 'side impact diagonal'); tube('sis_diag2', 'LB', 'SU', 'B', 'side impact diagonal, carries the belt tube'); tube('sis_diag3', 'SU', 'MHB', 'B', 'side impact diagonal, battery mount node')
cross('floor_fh', 'FHB', 'B', 'front hoop base'); cross('belt', 'LB', 'A', 'lap and sub belt tube (Size A, ahead of the 2028 proposal)'); cross('pack_front', 'PF', 'B', 'battery mount')
tube('floor_x3', 'FHBR', 'LBL', 'C', 'floor triangulation', False)
cross('shoulder_bar', 'SB', 'M', 'F.6.5 shoulder harness bar')
tube('sb_brace', 'SB', 'R1T', 'C', 'shoulder bar bracing')
tube('mh_brace', 'MHBR', 'R2T', 'B', 'F.5.9 main hoop brace')
tube('mhbs_up1', 'MHU', 'R1T', 'B', 'brace support upper, battery side protection'); tube('mhbs_up2', 'R1T', 'R2T', 'A', 'brace support upper')
tube('mhbs_low1', 'MHB', 'PR', 'B', 'brace support lower'); tube('mhbs_low2', 'PR', 'R1B', 'B', 'brace support lower')
tube('rail_r1', 'R1B', 'RMB', 'B', 'rear lower rail'); tube('rail_r2', 'RMB', 'R2B', 'B', 'rear lower rail')
tube('side_r_diag', 'MHU', 'R1B', 'B', 'side protection diagonal'); tube('vert_r1', 'R1B', 'R1T', 'C', 'node')
tube('rear_v1', 'R1T', 'RMB', 'C', 'brace support triangulation'); tube('rear_v2', 'RMB', 'R2T', 'C', 'brace support triangulation'); tube('vert_r2', 'R2B', 'R2T', 'C', 'F.11.3 rear bulkhead')
cross('pack_rear', 'PR', 'B', 'battery mount'); cross('cross_r1b', 'R1B', 'B', 'motor and differential mount'); cross('cross_r1t', 'R1T', 'B', 'motor and differential mount')
cross('cross_rmb', 'RMB', 'B', 'differential mount'); cross('rbh_low', 'R2B', 'C', 'rear bulkhead'); cross('rbh_top', 'R2T', 'B', 'rear bulkhead, damper mount')
tube('rbh_diag', 'R2BR', 'R2TL', 'C', 'rear bulkhead diagonal', False)
tube('floor_x5', 'R1BR', 'RMBL', 'C', 'floor triangulation', False); tube('floor_x4', 'RMBL', 'R2BR', 'C', 'floor triangulation', False); tube('floor_x6', 'PRR', 'R1BL', 'C', 'floor triangulation', False)
# hoops as chains of straight pieces through their nodes (bends are drawn in CAD, FEA uses the corner line)
def chain(n, names, s, rule):
    for i, (a, b) in enumerate(zip(names, names[1:])): T.append((f'{n}_{i}', a, b, s, rule))
chain('front_hoop', ['FHBL', 'FHUL', 'FHTL', 'FHCL', 'FHCR', 'FHTR', 'FHUR', 'FHBR'], 'A', 'F.3.2.1 front hoop')
chain('main_hoop', ['MHBL', 'MHUL', 'SBL', 'MHBRL', 'MHCL', 'MHCR', 'MHBRR', 'SBR', 'MHUR', 'MHBR'], 'M', 'F.3.2.1 main hoop')
# main hoop bottom nodes are named MHB; MHBR is both "MHB, right" and the prefix of the brace joint: brace joints are MHBRL / MHBRR
# straight runs that are ONE tube in the workshop although the calculation splits them at the nodes
RUNS = {'sis_up': ('sis_up_a', 'sis_up_b'), 'sis_low': ('sis_low_a', 'sis_low_c'), 'fh_brace': ('fh_brace_a', 'fh_brace_b'), 'mhbs_low': ('mhbs_low1', 'mhbs_low2'), 'rail_r': ('rail_r1', 'rail_r2'),
        'fbh_side': ('fbh_side_low', 'fbh_side_up'), 'fbs_low': ('fbs_low1', 'fbs_low2'), 'fbs_up': ('fbs_up1', 'fbs_up2')}
def workshop_tubes():
    out = []; D = {t[0]: t for t in T}
    for t in T:
        base, sd = (t[0][:-2], t[0][-2:]) if t[0][-2:] in ('_L', '_R') else (t[0], '')
        run = next((k for k in RUNS if base.startswith(k) and base not in ('fbs_low3', 'fbs_up3')), None)
        if run is None: out.append(t); continue
        if base != RUNS[run][0]: continue
        e = D[RUNS[run][1]+sd]; a, b = np.array(N[t[1]]), np.array(N[e[2]]); m = np.array(N[t[2]])
        assert np.linalg.norm(np.cross(m-a, b-a))/np.linalg.norm(b-a) < .6 and t[3] == e[3], (run, 'not straight or not one size')
        out.append((run+sd, t[1], e[2], t[3], t[4]))
    return out
# ---- suspension hardpoints, left side ----
HPF = dict(UF=(250, YF1+15, 346), UR=(262, YF2-12, 342), LF=(222, YF1+12, 138), LR=(225, YF2-12, 138), UB=(574, 10, 375), LB=(582, -10, 143),
           WC=(TF/2, 0, RL), CP=(TF/2, 0, 0), TI=(213.5, -62, 185), TO=(578, -80, 197),
           PO=(549, -4, 170), RP=(230, 0, 612), RA=(0, 1, 0), PI=(272, 0, 648), DR=(230, 0, 668), DC=(54, 0, 668))
PHR = math.radians(16.)                    # rear rocker plane turned so that pushrod and damper stay inside the 14 deg of the rod ends
HPR = dict(UF=(284, YR1+20, 338), UR=(272, 1690, 338), LF=(252, YR1+20, 138), LR=(252, 1735, 138), UB=(562, YRM, 375), LB=(571, YRM, 143),
           WC=(TR/2, YRM, RL), CP=(TR/2, YRM, 0), TI=(252, YR2-24, 160), TO=(568, YRM+88, 169),
           PO=(539, YRM+27, 172), RP=(282, YR2-35, 402), RA=(math.sin(PHR), math.cos(PHR), 0), PI=(282+29*math.cos(PHR), YR2-35-29*math.sin(PHR), 449),
           DR=(282, YR2-35, 458), DC=(282-176*math.cos(PHR), YR2-35+176*math.sin(PHR), 458))
MOT = (1349., 245.); DIF = (1600., 275.); XCH = 61.; XMF = 24.   # motor axis, differential axis (y, z), chain plane x, motor face x
JNT = (155., -111.)                          # inner tripod centres: differential ends (+129, -86 EST) + 25 mm
CARR = (100., -56.)                           # differential carrier plates (centre x): from the Drexler drawing with an ESTIMATED flange-to-shoulder 25 mm: measure the part first
PACK = dict(x=270., y0=806., y1=1186., z0=95., z1=322.)   # container outside
PERCY = dict(hip=(585., 195.), rec=30., neck=20.)

# ---- masses: (name, kg, x, y, z, source) ; EST marks our estimate ----
MASS_ = None
_tm = [(float(np.linalg.norm(np.subtract(N[a], N[b])))*SIZE[s].A*7.85e-6, (np.array(N[a])+N[b])/2) for _, a, b, s, _ in T]
FRAME_KG = sum(m for m, _ in _tm); FRAME_CG = sum(m*c for m, c in _tm)/FRAME_KG
MASS = [
 ('frame tubes', FRAME_KG, *FRAME_CG, 'cut list'), ('frame tabs, plates, weld', 9.0, 0, 750, 260, 'EST'),
 ('impact attenuator + plate', 2.2, 0, -520, 280, 'foam 0.7 + 1.6 mm steel plate'), ('nose, body, floor', 12.0, 0, 250, 260, 'EST'), ('firewall', 2.6, 0, 800, 330, '1.0 mm aluminium'),
 ('pedal box + cylinders + pads', 3.6, 0, -300, 220, 'Tilton 2.2 kg + EST'), ('rack + column + wheel', 3.6, 0, 90, 290, 'KAZ 1.38 kg + EST'),
 ('seat, foam, belts, head restraint', 7.0, 0, 760, 420, 'EST'),
 ('front wheels + tyres', 2*(3.9+.3+5.0), 0, 0, 260, 'Keizer 8.6 lb, Hoosier 11 lb'), ('rear wheels + tyres', 2*(3.9+.3+5.0), 0, WB, 260, 'same'),
 ('front hub, disc, bearings, upright, caliper, spacer', 2*(.77+.6+.5+1.2+.55+.35), 0, 0, 260, 'RCV, Wilwood + CAD'), ('rear hub, disc, bearings, upright, caliper, spacer', 2*(1.18+.6+.95+1.5+.55+.35), 0, WB, 260, 'same'),
 ('front arms, rods, rockers', 2*1.7, 0, 0, 260, 'EST'), ('rear arms, rods, rockers', 2*1.8, 0, WB, 270, 'EST'),
 ('front dampers + springs', 2*.65, 0, 0, 668, 'Ohlins 394 g + spring'), ('rear dampers + springs', 2*.65, 0, 1750, 458, 'same'),
 ('motor ME1616', 24.0, -57, MOT[0], MOT[1], 'maker drawing sheet'), ('motor plate, sprocket, chain, guard', 5.5, 60, 1450, 260, 'EST'),
 ('differential + rear sprocket + carriers', 2.6+.9+2.2, 20, WB, 262, 'Drexler + EST'), ('half shafts, joints, tripods', 2*(.70+.60+.33), 0, WB, 262, 'RCV'),
 ('controller Gen4 Size 6 + plate', 6.2, 0, 1320, 440, 'Sevcon 4.6 kg'), ('battery pack complete', 45.0, 0, 996, 215, 'bricks 26 kg + box EST'),
 ('high voltage cable, MSD, plugs', 4.0, 0, 1230, 380, 'EST'), ('cooling: radiator, pump, water, hoses', 5.0, 0, 1480, 520, 'EST'),
 ('low voltage battery, wiring, boards, switches', 9.0, 0, 850, 350, 'AGM 3.5 kg + EST'),
]
DRIVER = [('driver 80 kg', 80.0, 0, 640, 390, 'FSAE template, CG EST')]
def cg(items):
    m = sum(i[1] for i in items); return m, np.array([sum(i[1]*i[k] for i in items)/m for k in (2, 3, 4)])
