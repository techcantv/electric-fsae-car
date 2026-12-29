"""Double-wishbone corner: rigid-link kinematics. Axes: x outboard (+ = this side), y rearward, z up, mm.
Hardpoints: UF UR LF LR (inner front/rear), UB LB (ball joints), TI TO (tie rod inner/outer), WC (wheel centre), CP (contact patch),
PO (push/pull rod outer, fixed to 'arm' U or L), PI (rod on rocker), RP + RA (rocker pivot, axis), DR (damper on rocker), DC (damper on chassis)."""
import numpy as np
from numpy.linalg import norm

def fsolve(f, x, tol=1e-10):
    x = np.array(x, float)
    for _ in range(60):
        r = f(x)
        if norm(r) < tol: return x
        J = np.empty((len(r), len(x)))
        for i in range(len(x)):
            h = np.zeros(len(x)); h[i] = 1e-5; J[:, i] = (f(x+h)-f(x-h))/2e-5
        x = x-np.linalg.solve(J, r)
    raise RuntimeError('no kinematic solution (links cannot reach)')

def rot(axis, a, v):
    k = axis/norm(axis); return v*np.cos(a)+np.cross(k, v)*np.sin(a)+k*np.dot(k, v)*(1-np.cos(a))

class Corner:
    def __init__(s, hp, arm='L'):
        s.h = {k: np.array(v, float) for k, v in hp.items()}; s.arm = arm; s._last = {}
    def body(s, P0, P1, v):
        """move v rigidly with triads P0 -> P1"""
        def tri(P):
            a = P[1]-P[0]; a = a/norm(a); b = P[2]-P[0]; b = b-a*np.dot(a, b); b = b/norm(b); return np.array([a, b, np.cross(a, b)]).T
        return P1[0]+tri(P1)@tri(P0).T@(v-P0[0])
    def solve(s, dz, rack=0., guess=None):
        """dz: wheel-centre vertical travel relative to the chassis (bump +); rack: tie-rod inner shift in x"""
        h = s.h; TI = h['TI']+np.array([rack, 0, 0])
        d = lambda a, b: norm(h[a]-h[b])
        L = [d('UB', 'UF'), d('UB', 'UR'), d('LB', 'LF'), d('LB', 'LR'), d('UB', 'LB'), d('TO', 'UB'), d('TO', 'LB'), d('TO', 'TI')]
        P0 = [h['UB'], h['LB'], h['TO']]
        def f(q):
            U, B, T = q[:3], q[3:6], q[6:]
            wc = s.body(P0, [U, B, T], h['WC'])
            return np.array([norm(U-h['UF'])-L[0], norm(U-h['UR'])-L[1], norm(B-h['LF'])-L[2], norm(B-h['LR'])-L[3], norm(U-B)-L[4],
                             norm(T-U)-L[5], norm(T-B)-L[6], norm(T-TI)-L[7], wc[2]-h['WC'][2]-dz])
        g = np.concatenate(P0) if guess is None else guess
        n = max(1, int(abs(dz)/8)+int(abs(rack)/8)); full, fr = dz, rack
        if guess is None:
            for i in range(1, n):
                dz = full*i/n; TI = h['TI']+np.array([fr*i/n, 0, 0]); g = fsolve(f, g)
        dz = full; TI = h['TI']+np.array([fr, 0, 0]); q = fsolve(f, g)
        P1 = [q[:3], q[3:6], q[6:]]
        r = dict(UB=q[:3], LB=q[3:6], TO=q[6:], TI=TI, q=q, P0=P0, P1=P1)
        r['WC'] = s.body(P0, P1, h['WC']); ax = s.body(P0, P1, h['WC']+np.array([1., 0, 0]))-r['WC']   # static spin axis = x at ride height (static camber/toe are set on top)
        r['camber'] = np.degrees(np.arctan2(ax[2], ax[0]))*-1.0*-1.0; r['toe'] = np.degrees(np.arctan2(ax[1], ax[0]))
        r['camber'] = -np.degrees(np.arcsin(ax[2]))                     # negative = top leaning in
        n_ = np.array([0, 0, -1.])-ax*np.dot([0, 0, -1.], ax); n_ /= norm(n_)
        r['CP'] = r['WC']+n_*norm(h['WC']-h['CP']); r['axis'] = ax
        k = r['UB']-r['LB']; r['kpi'] = np.degrees(np.arctan2(-k[0], k[2])); r['caster'] = np.degrees(np.arctan2(k[1], k[2]))
        g_ = r['LB']+k*(r['CP'][2]-r['LB'][2])/k[2]; r['scrub'] = r['CP'][0]-g_[0]; r['trail'] = r['CP'][1]-g_[1]
        if 'PO' in h:
            A = ('UF', 'UR', 'UB') if s.arm == 'U' else ('LF', 'LR', 'LB')
            po = s.body([h[a] for a in A], [h[A[0]], h[A[1]], r[A[2]]], h['PO'])
            LR = d('PO', 'PI'); ax_ = h['RA']
            pos = lambda p, a: h['RP']+rot(ax_, a, h[p]-h['RP'])
            a0 = s._last.get('a', 0.)
            a = fsolve(lambda t: np.array([norm(pos('PI', t[0])-po)-LR]), [0.] if abs(full) < 12 else [a0])[0]; s._last['a'] = a
            r.update(PO=po, PI=pos('PI', a), DR=pos('DR', a), rocker=np.degrees(a)); r['damper'] = norm(pos('DR', a)-h['DC'])
        return r
    def mr(s, dz=0.):
        """motion ratio damper/wheel (instantaneous)"""
        s._last = {}; a = s.solve(dz-.5)['damper']; b = s.solve(dz+.5)['damper']; return abs(b-a)
    def rollcentre(s, half_track=None):
        """front-view instant-centre roll centre height for the static position"""
        r = s.solve(0.); h = s.h
        def lineat(F, R, B, y):   # intersection of the arm plane with the plane y = wheel centre: direction in xz
            n = np.cross(h[R]-h[F], r[B]-h[F]); return n
        y = h['WC'][1]; e = np.array([0, 1., 0])
        def ln(F, R, B):
            n = np.cross(h[R]-h[F], r[B]-h[F]); return n, np.dot(n, h[F])
        n1, c1 = ln('UF', 'UR', 'UB'); n2, c2 = ln('LF', 'LR', 'LB')
        A = np.array([n1, n2, e]); 
        if abs(np.linalg.det(A)) < 1e-6*norm(n1)*norm(n2): return 0., None
        ic = np.linalg.solve(A, [c1, c2, y]); cp = r['CP']
        return cp[2]+(ic[2]-cp[2])*(0-cp[0])/(ic[0]-cp[0])-0., ic
    def link_forces(s, F_cp, M_wc=(0, 0, 0), dz=0.):
        """static equilibrium of the upright + axle: force at the contact patch (and moment). Returns axial force in each link (tension +) incl. rod.
        Rod reaction on its own arm is carried by the arm: solved with the rod attached at PO on the arm by a 3-body balance."""
        r = s.solve(dz); h = s.h; arm = s.arm
        u = lambda a, b: (b-a)/norm(b-a)
        # unknowns: 4 arm legs, tie rod, rod force; arm carrying the rod: treated as a rigid body pinned on its inner axis -> transfer
        F = np.array(F_cp, float); M = np.array(M_wc, float)+np.cross(r['CP']-r['WC'], F)
        N, O = ('U', 'L') if arm == 'L' else ('L', 'U')      # N = arm without the rod, O = with
        nb, ob = r[N+'B'], r[O+'B']
        A = np.zeros((6, 6)); w = r['WC']
        cols = [u(nb, h[N+'F']), u(nb, h[N+'R'])]
        for i, c in enumerate(cols): A[:3, i] = c; A[3:, i] = np.cross(nb-w, c)
        c = u(r['TO'], r['TI']); A[:3, 2] = c; A[3:, 2] = np.cross(r['TO']-w, c)
        for i in range(3): A[i, 3+i] = 1; e = np.zeros(3); e[i] = 1; A[3:, 3+i] = np.cross(ob-w, e)
        x = np.linalg.solve(A, -np.concatenate([F, M])); Rb = -x[3:]      # force of the upright on the rod arm at its ball joint
        out = {N+'F': x[0], N+'R': x[1], 'TIE': x[2], O+'B_xyz': Rb}
        po, pi = r['PO'], r['PI']; ax = u(h[O+'F'], h[O+'R'])
        rd = u(po, pi); lever = lambda p, f: np.dot(np.cross(p-h[O+'F'], f), ax)
        rod = -lever(ob, Rb)/lever(po, rd); out['ROD'] = rod
        # inner reactions of the rod arm (forces of the chassis on the arm), axial part free: split by moments about each joint
        tot = Rb+rod*rd; mF = np.cross(ob-h[O+'F'], Rb)+np.cross(po-h[O+'F'], rod*rd)
        Lx = norm(h[O+'R']-h[O+'F']); axial = np.dot(tot, ax)
        perpR = np.cross(ax, mF)/Lx*-1.0
        RR = -(np.cross(mF, ax)/Lx); RR = RR-ax*np.dot(RR, ax)
        out[O+'R_xyz'] = RR-ax*axial/2; out[O+'F_xyz'] = -tot-out[O+'R_xyz']
        # check the balance
        chk = np.cross(h[O+'R']-h[O+'F'], out[O+'R_xyz'])+mF; assert norm(chk-ax*np.dot(chk, ax)) < 1e-3*max(1, norm(mF)), chk
        ra = h['RA']/norm(h['RA']); fr = -rod*rd                                # rod on rocker (tension pulls PI towards PO)
        dd = u(r['DR'], h['DC']); out['DAMPER'] = -np.dot(np.cross(r['PI']-h['RP'], fr), ra)/np.dot(np.cross(r['DR']-h['RP'], dd), ra)
        out['RP_xyz'] = -(fr+out['DAMPER']*dd); out['r'] = r
        return out
