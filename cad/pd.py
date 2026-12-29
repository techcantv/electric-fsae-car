"""Small helpers that write Partdown 3 files. Parts are drawn in the car's own axes unless place= is used, so right-hand parts are mirror images."""
import numpy as np, os, math, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','calc'))
OUT = os.environ.get('CAD_OUT')
FILES = {}; ASM = []; USES = {}
f = lambda v: ('%.3f' % (v+0.0)).rstrip('0').rstrip('.') if abs(v) > 5e-4 else '0'
L = lambda v: '0' if abs(v) < 5e-4 else f(v)+' mm'
P = lambda p: '['+', '.join(L(x) for x in p)+']'
V = lambda p: '['+', '.join(('%.6f' % x).rstrip('0').rstrip('.') if abs(x) > 1e-7 else '0' for x in p)+']'
KG = dict(tyre=5.0, wheel=4.2, controller=6.2, bms=2.2, radiator=2.6, head_restraint=.8, lv_box=1.4, lv_battery=3.5, status_lights=.3, hub_front=.9, hub_rear=1.4, disc=.51, caliper=.42, motor=24., differential=2.6, contactor=.38, pedal_box=3.3, rack=.9, rack_bar=.5, damper=.394, radiator_=1, steering_wheel=.9, half_shaft=1.63, msd=.7, spring_f=.25)   # makers' figures, or EST where none is published
def part(fn, title, body, material, color, made='', extra=''):
    t = ['partdown 3', f'part "{title}" {{', f'  material {material if material.startswith(chr(34)) else chr(34)+material+chr(34)}', f'  color "{color}"']
    for m in ([made] if isinstance(made, str) else made):
        if m: t.append('  '+m)
    if fn in KG: t.append(f'  mass {KG[fn]*1000:.0f} g')
    if extra: t.append('  '+extra)
    t += ['  '+x for x in body.strip('\n').split('\n')]
    if 'frame o ' not in body: t.append('  frame o = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])')
    t.append('}'); FILES[fn+'.part'] = '\n'.join(t)+'\n'
OVER = {}
def addframe(fn, name, o, z, x):
    k = fn+'.part'; t = FILES[k].rstrip(); assert t.endswith('}'); FILES[k] = t[:-1]+f'  frame {name} = place(origin: {P(o)}, z: {V(np.array(z,float)/np.linalg.norm(z))}, x: {V(np.array(x,float)/np.linalg.norm(x))})\n}}\n'
def use(name, fn, mirror=False, at=None, z=(0, 0, 1), x=(1, 0, 0), group=None, joint=None):
    """place an instance: in car axes by default, or with its origin frame at a point"""
    ASM.append(f'  use {name} = part("{fn}.part"'+(', mirror: yz' if mirror else '')+')')
    USES[name] = fn
    if name in OVER: ASM.append('  '+OVER[name]); return
    if joint: ASM.append('  '+joint); return
    if at is None: ASM.append(f'  joint j_{name} = fixed({"world_m" if mirror else "world"}, {name}.o, same_way: true)')
    else:
        ASM.append(f'  frame at_{name} = place(origin: {P(at)}, z: {V(np.array(z, float)/np.linalg.norm(z))}, x: {V(np.array(x, float)/np.linalg.norm(x))})')
        ASM.append(f'  joint j_{name} = fixed(at_{name}, {name}.o, same_way: true)')
def both(name, fn): use(name+'_l', fn); use(name+'_r', fn, mirror=True)
def write(title):
    d = OUT; os.makedirs(d, exist_ok=True)
    for fn in os.listdir(d):
        if fn.endswith('.part.txt'): os.remove(os.path.join(d, fn))
    for k, v in FILES.items(): open(os.path.join(d, k+'.txt'), 'w').write(v)
    open(os.path.join(d, 'main.asm.txt'), 'w').write('partdown 3\nassembly "%s" {\n' % title+'  frame world_m = place(origin: [0, 0, 0], z: [0, 0, 1], x: [-1, 0, 0])\n'+'\n'.join(ASM)+'\n}\n')
def perp(d):
    d = np.array(d, float)/np.linalg.norm(d); r = np.array([1., 0, 0]) if abs(d[0]) < .8 else np.array([0, 0, 1.]); x = r-d*np.dot(r, d); return x/np.linalg.norm(x)
