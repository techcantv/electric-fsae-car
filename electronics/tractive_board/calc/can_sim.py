"""The CAN repeater (sheet Sevcon) gate by gate at 5 ns: can it lock up, and does every bit arrive in time?

    python3 calc/can_sim.py

Two buses. Each has one outside node that can pull it dominant (0). Transceivers are pure delays, tried at their shortest and longest:
TXD to bus and bus to RXD together 40 .. 250 ns (TJA1051T/3; ISO1042 lies inside). OR gates U151 8 or 20 ns, the way through D151 and U152 15 or 45 ns; hold-off R151 C151, R152 C152 0.46 .. 1.37 us. R176 C173 and R177 C174 (100 ns) delay what a
transceiver receives; the gate behind them switches at 1.35 or at 3.15 V.
"""
import collections
import itertools
import random
import sys

DT = 5e-9


class Delay:
    def __init__(s, t, v=1):
        s.q = collections.deque([v] * max(1, round(t / DT)))

    def __call__(s, v):
        s.q.append(v)
        return s.q.popleft()


def run(a_bits, b_bits, bit, loop, hold, seed=0, skew=0.0, gates=(15e-9, 15e-9), vth=2.5):
    """a_bits, b_bits: what the outside node of each bus sends, as (start, 0/1) by bit number. Returns the levels seen at each bus at the sample point."""
    half = loop / 2
    ta, ra, tb, rb = Delay(half), Delay(half), Delay(half), Delay(half)
    g = [Delay(gates[1]), Delay(gates[1]), Delay(gates[0]), Delay(gates[0])]
    txa = txb = 1
    va = vb = 5.0
    na = nb = 9e9                                       # time since TXA / TXB went high
    n = len(a_bits)
    seen_a, seen_b, glitch = [], [], 0.0
    lo_a = 0.0
    steps = round(bit / DT)
    for k in range(n * steps):
        i, t = k // steps, (k % steps) * DT
        ext_a = a_bits[i]
        ext_b = b_bits[max(0, (k - round(skew / DT)) // steps)] if k >= round(skew / DT) else 1
        busa, busb = min(ext_a, ta(txa)), min(ext_b, tb(txb))
        rxa, rxb = ra(busa), rb(busb)
        va += (5.0 * rxa - va) * DT / 100e-9; vb += (5.0 * rxb - vb) * DT / 100e-9
        rxa, rxb = int(va > vth), int(vb > vth)
        inh_a, inh_b = g[0](0 if nb > hold else 1), g[1](0 if na > hold else 1)
        txb, txa = g[2](1 if rxa or inh_b else 0), g[3](1 if rxb or inh_a else 0)
        na = 0 if txa == 0 else na + DT
        nb = 0 if txb == 0 else nb + DT
        if k % steps == round(0.8 * steps):             # sample point 80 %
            seen_a.append(busa); seen_b.append(busb)
        if k == n * steps - 1:
            stuck = (busa == 0 and ext_a == 1) or (busb == 0 and ext_b == 1)
    return seen_a, seen_b, stuck


bad, total = 0, 0
random.seed(3)
for rate in (250e3, 500e3):
    worst = []
    for loop, hold, gates, vth in itertools.product((40e-9, 250e-9), (464e-9, 1370e-9), ((8e-9, 45e-9), (20e-9, 15e-9)), (1.35, 3.15)):
        miss, stuck, n = 0, 0, 0
        for trial in range(8):
            bits = [random.randint(0, 1) for _ in range(40)] + [1] * 6
            for a, b in ((bits, [1] * 46), ([1] * 46, bits)):                               # one side talks
                sa, sb, st = run(a, b, 1 / rate, loop, hold, gates=gates, vth=vth)
                want = [min(x, y) for x, y in zip(a, b)]
                miss += sum(x != w or y != w for x, y, w in zip(sa, sb, want)); stuck += st; n += 46
        # both sides send at once (arbitration, acknowledge), the second one late by the way there
        for trial in range(8):
            a = [random.randint(0, 1) for _ in range(40)] + [1] * 6
            b = [random.randint(0, 1) for _ in range(40)] + [1] * 6
            sa, sb, st = run(a, b, 1 / rate, loop, hold, skew=loop + 130e-9, gates=gates, vth=vth)
            want = [min(x, y) for x, y in zip(a, b)]
            m = sum(x != w for x, w in zip(sa, want)) + sum(y != w for y, w in zip(sb, want))
            miss += m; stuck += st; n += 92
        worst.append((miss, stuck, n))
        total += 1
        ok = not stuck and not miss
        if rate == 250e3:
            bad += not ok
        print(f"  {'ok  ' if ok else 'FAIL' if rate == 250e3 else 'note'} {rate / 1e3:.0f} kbit/s, loop {loop * 1e9:.0f} ns, hold-off {hold * 1e9:.0f} ns, gates {gates[0] * 1e9:.0f}/{gates[1] * 1e9:.0f} ns, {vth} V: {miss} of {n} samples wrong, {stuck} lock-ups")
print(f"{total} corners, {bad} wrong at 250 kbit/s")
sys.exit(1 if bad else 0)
