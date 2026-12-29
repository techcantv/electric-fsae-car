#include "vcu_logic.h"
#include "car_config.h"
#include <math.h>

static float clampf(float v, float lo, float hi) { return v < lo ? lo : v > hi ? hi : v; }
static float minf(float a, float b) { return a < b ? a : b; }
static float maxf(float a, float b) { return a > b ? a : b; }
static bool inside(float v, float lo, float hi) { return v >= lo && v <= hi; }   /* false for NAN */
static void count(uint32_t *ms, bool on) { *ms = !on ? 0 : *ms < 1000000u ? *ms + VCU_TICK_MS : *ms; }

void vcu_init(vcu_state_t *s)
{
    *s = (vcu_state_t){ .mode = VCU_OFF, .trim = 1.0f, .button = true, .button_was = true };   /* a button held at power-up does not count */
}

float vcu_pedal(int i, float ratio)
{
    return i == 0 ? (ratio - APPS1_AT_0) / (APPS1_AT_100 - APPS1_AT_0) : (ratio - APPS2_AT_0) / (APPS2_AT_100 - APPS2_AT_0);
}

float vcu_brake_bar(float ratio) { return (ratio - BRAKE_RATIO_ZERO) / BRAKE_RATIO_SPAN * BRAKE_FULL_BAR; }

/* The most torque the motor speed and the battery allow. Mechanical power = torque x speed; battery power = that / efficiency. */
float vcu_torque_limit(float rpm, float pack_v, float limit_a)
{
    if (isnan(rpm) || isnan(pack_v) || isnan(limit_a)) return 0.0f;
    float speed = clampf((MOTOR_MAX_RPM - rpm) / (MOTOR_MAX_RPM - MOTOR_TAPER_RPM), 0.0f, 1.0f) * MOTOR_MAX_NM;
    float amps = clampf(limit_a, 0.0f, PACK_MAX_A) * PACK_CURRENT_USE;
    float watts = minf(amps * maxf(pack_v, 0.0f), PACK_MAX_W);
    float rad_s = maxf(rpm, 300.0f) * 0.104719755f;
    float torque = minf(speed, watts * DRIVE_EFFICIENCY / rad_s);
    return torque > 0.0f ? minf(torque, MOTOR_MAX_NM) : 0.0f;
}

void vcu_step(vcu_state_t *s, const vcu_in_t *in, vcu_out_t *out)
{
    uint32_t f = 0;

    /* ---- accelerator, T.4.2 ---- */
    static const float lo[2] = { APPS1_LOW, APPS2_LOW }, hi[2] = { APPS1_HIGH, APPS2_HIGH };
    float p[2];
    for (int i = 0; i < 2; i++) {
        bool ok = inside(in->apps_supply_v[i], SENSOR_SUPPLY_MIN_V, SENSOR_SUPPLY_MAX_V) && inside(in->apps_ratio[i], lo[i], hi[i]);
        p[i] = ok ? vcu_pedal(i, in->apps_ratio[i]) : 0.0f;
        if (!ok) f |= i ? F_APPS2 : F_APPS1;
    }
    if (!(fabsf(p[0] - p[1]) <= APPS_MAX_DEVIATION) && !(f & (F_APPS1 | F_APPS2))) f |= F_APPS_DEV;
    bool implausible = f & (F_APPS1 | F_APPS2 | F_APPS_DEV);
    float least = clampf(minf(p[0], p[1]), 0.0f, 1.0f), most = clampf(maxf(p[0], p[1]), 0.0f, 1.0f);
    /* a sensor that fails high must not hide a released pedal, nor a failed low one a pressed pedal: only good sensors release */
    bool released = !implausible && most < PEDAL_RELEASE;
    count(&s->apps_ms, implausible);
    if (s->apps_ms > IMPLAUSIBLE_LIMIT_MS) s->apps_trip = true;
    else if (released) s->apps_trip = false;

    /* ---- brake sensors, T.4.3 ---- */
    bool ref_ok = inside(in->brake_ref_v, SENSOR_SUPPLY_MIN_V, SENSOR_SUPPLY_MAX_V);
    float bar[2];
    for (int i = 0; i < 2; i++) {
        bool ok = ref_ok && inside(in->brake_ratio[i], BRAKE_RATIO_LOW, BRAKE_RATIO_HIGH);
        bar[i] = ok ? vcu_brake_bar(in->brake_ratio[i]) : 0.0f;
        if (!ok) f |= F_BSE;
    }
    float brake = maxf(bar[0], bar[1]);
    count(&s->bse_ms, f & F_BSE);
    if (s->bse_ms > IMPLAUSIBLE_LIMIT_MS) s->bse_trip = true;
    else if (!(f & F_BSE) && released) s->bse_trip = false;
    s->braking = brake > (s->braking ? BRAKE_OFF_BAR : BRAKE_ON_BAR);

    /* ---- EV.4.7: brake and accelerator together: off at once, until the pedal is released, with or without brake ---- */
    if (s->braking && most > PEDAL_CUT) s->brake_pedal_trip = true;
    else if (released) s->brake_pedal_trip = false;

    /* ---- shutdown circuit and high voltage, EV.10.4 ---- */
    bool pack_known = in->bms_age_ms <= BMS_TIMEOUT_MS;
    bool closed = in->sdc_closed && in->precharge_done && in->bspd_ok && in->imd_ok && in->bms_line_ok &&
                  in->hv_v >= (s->ts_active ? TS_INACTIVE_V : TS_ACTIVE_V) &&
                  (s->ts_active || !pack_known || in->hv_v >= TS_MIN_OF_PACK * in->pack_v);
    count(&s->sdc_open_ms, !closed);
    count(&s->sdc_closed_ms, closed);
    if (s->ts_active && s->sdc_open_ms >= SDC_DEBOUNCE_MS) s->ts_active = false;
    if (!s->ts_active && s->sdc_closed_ms >= SDC_DEBOUNCE_MS) s->ts_active = true;
    if (!in->bspd_ok) f |= F_BSPD;
    if (!in->imd_ok) f |= F_IMD;
    if (!in->bms_line_ok) f |= F_BMS_LINE;
    if (!closed) f |= F_SDC;

    /* ---- networks ---- */
    if (in->inv_age_ms > INVERTER_TIMEOUT_MS) f |= F_INV_TIMEOUT;
    if (in->inv_fault) f |= F_INV_FAULT;
    if (!pack_known) f |= F_BMS_TIMEOUT;
    else if (!in->bms_discharge_ok) f |= F_BMS_NO_DISCHARGE;
    if (!in->confirmed) f |= F_CONFIG;
    if (s->apps_trip) f |= F_APPS_TRIP;
    if (s->bse_trip) f |= F_BSE_TRIP;
    if (s->brake_pedal_trip) f |= F_BRAKE_PEDAL;

    /* ---- ready to drive, EV.10.6: high voltage on AND brake pressed and held AND the driver presses the button ---- */
    count(&s->brake_held_ms, !(f & F_BSE) && brake >= BRAKE_START_BAR);
    if (in->start_button != s->button) { s->button_ms += VCU_TICK_MS; if (s->button_ms >= BUTTON_DEBOUNCE_MS) { s->button = in->start_button; s->button_ms = 0; } }
    else s->button_ms = 0;
    bool pressed = s->button && !s->button_was;                          /* the press, not the level: a stuck button starts nothing */
    s->button_was = s->button;
    bool can_start = s->ts_active && !(f & (F_STOPS_TORQUE | F_APPS1 | F_APPS2 | F_APPS_DEV | F_BSE)) && released;
    if (!s->ts_active) s->mode = VCU_OFF;                                /* after any shutdown the sequence starts again */
    else if (s->mode == VCU_OFF) s->mode = VCU_ACTIVE;
    else if (s->mode == VCU_READY && (f & (F_INV_TIMEOUT | F_INV_FAULT | F_BMS_TIMEOUT | F_BMS_NO_DISCHARGE))) s->mode = VCU_ACTIVE;
    else if (s->mode == VCU_ACTIVE && can_start && pressed && s->brake_held_ms >= BRAKE_START_HELD_MS) {
        s->mode = VCU_READY;
        s->buzzer_ms = BUZZER_MS;
    }
    out->buzzer = s->buzzer_ms > 0;                                      /* EV.10.7: once, without a break, even if the car leaves ready */
    if (s->buzzer_ms) s->buzzer_ms -= VCU_TICK_MS;

    /* ---- torque: the driver's request, then only reductions, EV.3.1.3 ---- */
    float request = clampf((least - PEDAL_DEADBAND) / (1.0f - 2.0f * PEDAL_DEADBAND), 0.0f, 1.0f) * MOTOR_MAX_NM;
    float limit_a = minf(in->pack_limit_a, PACK_MAX_A) * PACK_CURRENT_USE;
    s->trim = clampf(s->trim + (in->pack_a > limit_a ? -CURRENT_TRIM_DOWN : CURRENT_TRIM_UP), 0.0f, 1.0f);
    float limit = vcu_torque_limit(in->motor_rpm, in->pack_v, in->pack_limit_a) * s->trim;
    bool drive = s->mode == VCU_READY && !(f & F_STOPS_TORQUE);
    float torque = drive ? minf(request, limit) : 0.0f;
    s->torque_nm = minf(torque, s->torque_nm + TORQUE_RISE_NM_S * 0.001f * VCU_TICK_MS);
    if (!(s->torque_nm > 0.0f)) s->torque_nm = 0.0f;                     /* never negative: no reverse (EV.3.1.1), no regeneration (EV.3.3.3) */

    /* ---- outputs ---- */
    float hottest = -1000.0f;
    bool water_known = true;
    for (int i = 0; i < 2; i++) { if (isnan(in->water_c[i])) water_known = false; else hottest = maxf(hottest, in->water_c[i]); }
    if (!water_known || hottest > FAN_ON_C) s->fan = true; else if (hottest < FAN_OFF_C) s->fan = false;
    if (hottest > WATER_HOT_C) f |= F_WATER_HOT;
    s->blink_ms = (s->blink_ms + VCU_TICK_MS) % 1000u;
    out->mode = s->mode;
    out->torque_nm = s->torque_nm;
    out->bridge_on = drive;
    out->key_on = s->ts_active;
    out->brake_light = s->braking;
    out->start_lamp = s->mode == VCU_READY || (can_start && s->mode == VCU_ACTIVE && s->blink_ms < 500u);
    out->pump = s->ts_active;
    out->fan = s->ts_active && s->fan;
    out->faults = f;
    out->pedal = least;
    out->pedal2 = most;
    out->brake_bar[0] = bar[0];
    out->brake_bar[1] = bar[1];
    out->request_nm = request;
    out->limit_nm = limit;
}
