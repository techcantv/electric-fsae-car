"""Do the tests notice mistakes? Each line below plants one mistake in the logic; the tests must fail every time. make mutants"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "src")
M = [("vcu_logic.c", "", ""),  # the good code first: it must pass
    # file, text, planted mistake
    ("vcu_logic.c", "s->apps_ms > IMPLAUSIBLE_LIMIT_MS", "s->apps_ms > IMPLAUSIBLE_LIMIT_MS + 1"),
    ("vcu_logic.c", "s->apps_ms > IMPLAUSIBLE_LIMIT_MS", "s->apps_ms >= IMPLAUSIBLE_LIMIT_MS"),
    ("vcu_logic.c", "s->bse_ms > IMPLAUSIBLE_LIMIT_MS", "s->bse_ms > IMPLAUSIBLE_LIMIT_MS + 1"),
    ("vcu_logic.c", "s->bse_ms > IMPLAUSIBLE_LIMIT_MS", "s->bse_ms >= IMPLAUSIBLE_LIMIT_MS"),
    ("vcu_logic.c", "else if (released) s->apps_trip = false;", "else s->apps_trip = false;"),
    ("vcu_logic.c", "s->braking && most > PEDAL_CUT", "s->braking && least > PEDAL_CUT"),
    ("vcu_logic.c", "float brake = maxf(bar[0], bar[1]);", "float brake = minf(bar[0], bar[1]);"),
    ("vcu_logic.c", "else if (released) s->brake_pedal_trip = false;", "else if (released || !s->braking) s->brake_pedal_trip = false;"),
    ("vcu_logic.c", "else if (released) s->brake_pedal_trip = false;", "else if (released && !s->braking) s->brake_pedal_trip = false;"),
    ("vcu_logic.c", "clampf(minf(p[0], p[1]), 0.0f, 1.0f)", "clampf(maxf(p[0], p[1]), 0.0f, 1.0f)"),
    ("vcu_logic.c", "s->button && !s->button_was", "s->button"),
    ("vcu_logic.c", "&& s->brake_held_ms >= BRAKE_START_HELD_MS", ""),
    ("vcu_logic.c", "F_BSE)) && released;", "F_BSE));"),
    ("vcu_logic.c", "if (!s->ts_active) s->mode = VCU_OFF;", "if (!s->ts_active && s->mode != VCU_READY) s->mode = VCU_OFF;"),
    ("vcu_logic.c", "in->precharge_done && ", ""),
    ("vcu_logic.c", "in->bspd_ok && in->imd_ok", "in->imd_ok"),
    ("vcu_logic.c", "if (!in->confirmed) f |= F_CONFIG;", ""),
    ("vcu_logic.c", "in->inv_age_ms > INVERTER_TIMEOUT_MS", "in->inv_age_ms > INVERTER_TIMEOUT_MS + 1"),
    ("vcu_logic.c", "in->bms_age_ms <= BMS_TIMEOUT_MS", "in->bms_age_ms <= BMS_TIMEOUT_MS + 1"),
    ("vcu_logic.c", "drive ? minf(request, limit) : 0.0f", "drive ? request : 0.0f"),
    ("vcu_logic.c", "(MOTOR_MAX_RPM - rpm)", "(MOTOR_MAX_RPM + 100 - rpm)"),
    ("vcu_logic.c", "out->bridge_on = drive;", "out->bridge_on = s->mode == VCU_READY;"),
    ("car_config.h", "#define APPS_MAX_DEVIATION   0.10f", "#define APPS_MAX_DEVIATION   0.11f"),
    ("car_config.h", "#define PEDAL_CUT            0.25f", "#define PEDAL_CUT            0.27f"),
    ("car_config.h", "#define PEDAL_RELEASE        0.05f", "#define PEDAL_RELEASE        0.06f"),
    ("car_config.h", "#define APPS2_HIGH    0.960f", "#define APPS2_HIGH    0.990f"),
    ("car_config.h", "#define APPS1_HIGH    0.500f", "#define APPS1_HIGH    1.100f"),
    ("can_proto.c", "return (uint8_t)sum == m->d[7];", "return true;"),
    ("can_proto.c", "if (!enable) return 0x0006u;", ""),
    ("can_proto.c", "torque_nm > 0.0f ? torque_nm", "1 ? torque_nm"),
]
missed = 0
with tempfile.TemporaryDirectory() as tmp:
    for name, a, b in M:
        for f in os.listdir(SRC):
            if f.endswith((".c", ".h")) and f.startswith(("vcu_logic", "can_proto", "car_config", "needs")):
                text = open(os.path.join(SRC, f)).read()
                if f == name:
                    assert not a or text.count(a) == 1, (name, a, text.count(a))
                    text = text.replace(a, b) if a else text
                os.makedirs(os.path.join(tmp, "src"), exist_ok=True)
                open(os.path.join(tmp, "src", f), "w").write(text)
        os.makedirs(os.path.join(tmp, "test"), exist_ok=True)
        open(os.path.join(tmp, "test", "t.c"), "w").write(open(os.path.join(HERE, "test_logic.c")).read())
        exe = os.path.join(tmp, "t")
        subprocess.run(["gcc", "-std=c11", "-O1", "-w", "-o", exe, os.path.join(tmp, "test", "t.c"), os.path.join(tmp, "src", "vcu_logic.c"),
                        os.path.join(tmp, "src", "can_proto.c"), "-lm"], check=True)
        r = subprocess.run([exe], capture_output=True, text=True)
        found = sorted({line.split()[1].rstrip(",") for line in r.stdout.splitlines() if line.startswith("FAIL")})
        if not a:
            if r.returncode:
                raise SystemExit("the good code fails its own tests: " + ", ".join(found))
            continue
        missed += not found
        print(("caught by " + ", ".join(found)) if found else "MISSED", "<-", b or f"without {a!r}")
print(f"{len(M) - 1} planted mistakes, {missed} missed")
sys.exit(missed != 0)
