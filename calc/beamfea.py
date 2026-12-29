"""3D Euler-Bernoulli beam frame solver (round tubes), N, mm, MPa. Node dof: ux uy uz rx ry rz.
Checked in test_solvers.py against closed-form cantilever, portal and torsion cases."""
import numpy as np, math

class Tube:
    def __init__(s, od, t):
        s.od, s.t = od, t; di = od - 2*t
        s.A = math.pi/4*(od**2-di**2); s.I = math.pi/64*(od**4-di**4); s.J = 2*s.I

class Frame:
    def __init__(s, E=205000., nu=.29, rho=7.85e-6):
        s.E, s.G, s.rho = E, E/2/(1+nu), rho
        s.n, s.pos, s.el = {}, [], []
    def node(s, name, p):
        if name not in s.n: s.n[name] = len(s.pos); s.pos.append(np.array(p, float))
        return s.n[name]
    def add(s, name, a, b, tube, rel=()):
        """rel: 'a'/'b' ends that are pinned (moments released)"""
        s.el.append((name, s.n[a], s.n[b], tube, tuple(rel)))
    def _k(s, e):
        _, a, b, t, rel = e
        d = s.pos[b]-s.pos[a]; L = np.linalg.norm(d); x = d/L
        r = np.array([0, 0, 1.]) if abs(x[2]) < .9 else np.array([1., 0, 0])
        y = np.cross(r, x); y /= np.linalg.norm(y); z = np.cross(x, y)
        R = np.vstack([x, y, z]); T = np.zeros((12, 12))
        for i in range(4): T[3*i:3*i+3, 3*i:3*i+3] = R
        E, G, A, I, J = s.E, s.G, t.A, t.I, t.J
        k = np.zeros((12, 12))
        def put(i, j, v): k[i, j] += v; (i != j) and k.__setitem__((j, i), k[j, i]+v)
        for i, v in ((0, E*A/L), (3, G*J/L)): put(i, i, v); put(i+6, i+6, v); put(i, i+6, -v)
        c = E*I/L**3
        for u, r_, sg in ((1, 5, 1), (2, 4, -1)):
            put(u, u, 12*c); put(u+6, u+6, 12*c); put(u, u+6, -12*c)
            put(u, r_, sg*6*c*L); put(u, r_+6, sg*6*c*L); put(u+6, r_, -sg*6*c*L); put(u+6, r_+6, -sg*6*c*L)
            put(r_, r_, 4*c*L*L); put(r_+6, r_+6, 4*c*L*L); put(r_, r_+6, 2*c*L*L)
        dof = [i for q, o in (('a', 4), ('b', 10)) if q in rel for i in (o, o+1)]
        if dof:                                            # condense released end moments
            f = [i for i in range(12) if i not in dof]
            kk = k[np.ix_(f, f)]-k[np.ix_(f, dof)]@np.linalg.solve(k[np.ix_(dof, dof)], k[np.ix_(dof, f)])
            k = np.zeros((12, 12)); k[np.ix_(f, f)] = kk
        return k, T, L
    def solve(s, loads, fix):
        """loads {node: [Fx,Fy,Fz,(Mx,My,Mz)]}, fix {node: 'xyz' or 'xyzrst' (r,s,t rotations)}; returns u, member list"""
        N = 6*len(s.pos); K = np.zeros((N, N)); F = np.zeros(N); ke = []
        for e in s.el:
            k, T, L = s._k(e); d = [6*e[1]+i for i in range(6)]+[6*e[2]+i for i in range(6)]
            K[np.ix_(d, d)] += T.T@k@T; ke.append((k, T, L, d))
        for n, f in loads.items(): F[6*s.n[n]:6*s.n[n]+len(f)] += f
        c = [6*s.n[n]+'xyzrst'.index(q) for n, v in fix.items() for q in v]
        fr = np.setdiff1d(np.arange(N), c)
        # free rotations with no stiffness (all members pinned there) get a tiny spring
        dg = np.diag(K).copy(); K[np.arange(N), np.arange(N)] += np.where(dg < 1e-6, 1., 0)
        u = np.zeros(N); u[fr] = np.linalg.solve(K[np.ix_(fr, fr)], F[fr])
        R = K@u-F; out = []
        for e, (k, T, L, d) in zip(s.el, ke):
            q = k@(T@u[d]); t = e[3]
            ax = q[6]                                       # tension +
            M = max(math.hypot(q[4], q[5]), math.hypot(q[10], q[11])); Tq = abs(q[3])
            sb = M*t.od/2/t.I; tau = Tq*t.od/2/t.J
            vm = math.sqrt((abs(ax)/t.A+sb)**2+3*tau**2)
            pcr = math.pi**2*s.E*t.I/L**2                   # pinned-pinned, conservative for welded ends
            out.append(dict(name=e[0], L=L, N=ax, M=M, T=Tq, vm=vm, buck=(-ax/pcr if ax < 0 else 0.)))
        return u, out, R
    def disp(s, u, n): return u[6*s.n[n]:6*s.n[n]+3]
    def mass(s): return sum(np.linalg.norm(s.pos[e[2]]-s.pos[e[1]])*e[3].A*s.rho for e in s.el)
