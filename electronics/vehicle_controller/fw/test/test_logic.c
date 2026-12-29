/* One test for each rule clause, on the PC: make test. 1 step = 1 ms. */
#include "../src/car_config.h"
#include "../src/can_proto.h"
#include "../src/needs_confirmation.h"
#include "../src/vcu_logic.h"
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int checks, failures;
static const char *current;
#define CHECK(c) do { checks++; if (!(c)) { failures++; printf("  FAIL %s, line %d: %s\n", current, __LINE__, #c); } } while (0)
#define NEAR(a, b, tol) CHECK(fabsf((float)(a) - (float)(b)) <= (tol))

static vcu_state_t s;
static vcu_in_t in;
static vcu_out_t out;

static void step(int ms) { while (ms-- > 0) vcu_step(&s, &in, &out); }
static void pedal1(float p) { in.apps_ratio[0] = APPS1_AT_0 + p * (APPS1_AT_100 - APPS1_AT_0); }
static void pedal2(float p) { in.apps_ratio[1] = APPS2_AT_0 + p * (APPS2_AT_100 - APPS2_AT_0); }
static void pedal(float p) { pedal1(p); pedal2(p); }
static float ratio_of_bar(float bar) { return BRAKE_RATIO_ZERO + bar / BRAKE_FULL_BAR * BRAKE_RATIO_SPAN; }
static void brake(float bar) { in.brake_ratio[0] = in.brake_ratio[1] = ratio_of_bar(bar); }

static void fresh(void)                      /* a healthy car, high voltage on, nothing pressed */
{
    vcu_init(&s);
    in = (vcu_in_t){ .apps_supply_v = { 5, 5 }, .brake_ref_v = 5, .bspd_ok = true, .imd_ok = true, .bms_line_ok = true, .sdc_closed = true,
                     .precharge_done = true, .hv_v = 88, .pack_v = 90, .pack_a = 0, .pack_limit_a = 500, .bms_discharge_ok = true, .water_c = { 20, 20 }, .confirmed = true };
    pedal(0);
    brake(0);
    step(50);
}
static void press_start(void) { in.start_button = true; step(50); in.start_button = false; step(50); }
static void ready(void) { fresh(); brake(30); step(BRAKE_START_HELD_MS + 1); press_start(); brake(0); step(5); }
static void drive(float p) { ready(); pedal(p); step(300); }

/* ------------------------------------------------------------------------------------------ T.4.2 accelerator */
static void t_4_2_3_transfer_functions(void)
{   /* different slopes; above 10 % travel the two outputs differ by at least 10 % of full scale, also with +/-25 mV of the sensor maker */
    for (float p = 0.10f; p <= 1.0f; p += 0.01f) {
        float a = APPS1_AT_0 + p * (APPS1_AT_100 - APPS1_AT_0), b = APPS2_AT_0 + p * (APPS2_AT_100 - APPS2_AT_0);
        CHECK(fabsf(a - b) - 2 * 0.005f >= 0.10f);
    }
    CHECK((APPS1_AT_100 - APPS1_AT_0) * (APPS2_AT_100 - APPS2_AT_0) < 0);
}
static void t_4_2_3_open_wire_is_zero_travel(void)
{
    drive(0.8f); in.apps_ratio[0] = 0.0f; step(1); CHECK(out.pedal == 0 && out.torque_nm == 0);          /* pull-down */
    drive(0.8f); in.apps_ratio[1] = 0.982f; step(1); CHECK(out.pedal == 0 && out.torque_nm == 0);        /* pull-up, 4.7k into 250k */
}
static void t_4_2_4_ten_percent(void)
{   /* 9.9 % apart is allowed for ever, 10.1 % is not; in both directions */
    for (int side = 0; side < 2; side++) {
        drive(0.5f); if (side) pedal1(0.599f); else pedal2(0.599f); step(1000); CHECK(!(out.faults & (F_APPS_DEV | F_APPS_TRIP)) && out.torque_nm > 0);
        drive(0.5f); if (side) pedal1(0.601f); else pedal2(0.601f); step(1); CHECK(out.faults & F_APPS_DEV); step(200); CHECK(out.faults & F_APPS_TRIP);
    }
}
static void t_4_2_5_hundred_ms(void)
{   /* not at 100 ms, at once after it, completely */
    drive(0.5f); pedal2(0.65f);
    step(100); CHECK(!(out.faults & F_APPS_TRIP)); CHECK(out.torque_nm > 0 && out.bridge_on);
    step(1); CHECK(out.faults & F_APPS_TRIP); CHECK(out.torque_nm == 0 && !out.bridge_on);
    /* a disagreement of 100 ms that ends does not trip */
    drive(0.5f); pedal2(0.65f); step(100); pedal2(0.5f); step(500); CHECK(!(out.faults & F_APPS_TRIP) && out.torque_nm > 0);
}
static void t_4_2_5_no_restart_with_pedal_down(void)
{
    drive(0.5f); pedal2(0.65f); step(150); pedal(0.5f); step(1000); CHECK(out.torque_nm == 0);
    pedal(0.06f); step(50); CHECK(out.faults & F_APPS_TRIP);
    pedal(0.0f); step(1); CHECK(!(out.faults & F_APPS_TRIP)); pedal(0.5f); step(300); CHECK(out.torque_nm > 0);
}
static void t_4_2_7_unplug_each_sensor(void)
{   /* the inspector unplugs a connector: signal and supply are gone */
    for (int i = 0; i < 2; i++) {
        drive(0.8f); in.apps_ratio[i] = i ? 0.982f : 0.0f;
        step(1); CHECK(out.torque_nm == 0); step(100); CHECK((out.faults & F_APPS_TRIP) && !out.bridge_on);
    }
}
static void t_4_2_9_10_open_and_short(void)
{   /* every wire of each sensor open or shorted to 0 V or 5 V; also the two signals touching, and a supply out of range */
    struct { int i; float ratio, volts; } bad[] = { { 0, 0.0f, 5 }, { 0, 1.0f, 5 }, { 1, 0.0f, 5 }, { 1, 1.0f, 5 }, { 1, 0.982f, 5 }, { 0, 0.07f, 4.4f }, { 1, 0.93f, 5.6f }, { 0, 0, 0 }, { 1, 0, 0 }, { 0, NAN, 0 } };
    for (unsigned k = 0; k < sizeof bad / sizeof *bad; k++) {
        ready(); in.apps_ratio[bad[k].i] = bad[k].ratio; in.apps_supply_v[bad[k].i] = bad[k].volts;
        step(1); CHECK(out.faults & (F_APPS1 | F_APPS2)); step(99); CHECK(!(out.faults & F_APPS_TRIP)); step(1); CHECK(out.faults & F_APPS_TRIP);
    }
    for (float r = 0; r <= 1.0f; r += 0.001f) {          /* the two signals shorted together at any voltage */
        ready(); in.apps_ratio[0] = in.apps_ratio[1] = r; step(101); CHECK(out.faults & F_APPS_TRIP); CHECK(out.torque_nm == 0);
    }
}
/* ------------------------------------------------------------------------------------------ T.4.3 brake sensors */
static void t_4_3_3_brake_sensor_fault(void)
{
    struct { float r0, r1, ref; } bad[] = { { 0, 0.1f, 5 }, { 0.1f, 0, 5 }, { 1, 0.1f, 5 }, { 0.1f, 0.95f, 5 }, { 0.1f, 0.1f, 0 }, { 0, 0, 0 } };
    for (unsigned k = 0; k < sizeof bad / sizeof *bad; k++) {
        drive(0.5f); in.brake_ratio[0] = bad[k].r0; in.brake_ratio[1] = bad[k].r1; in.brake_ref_v = bad[k].ref;
        step(100); CHECK(out.torque_nm > 0 && !(out.faults & F_BSE_TRIP));
        step(1); CHECK((out.faults & F_BSE_TRIP) && out.torque_nm == 0 && !out.bridge_on);
    }
}
static void t_4_3_3_zero_error_is_no_fault(void)
{   /* the sensor's 2 % total error at zero pressure */
    drive(0.5f); brake(-4.1f); step(1000); CHECK(!(out.faults & F_BSE) && out.torque_nm > 0);
    drive(0.5f); brake(4.1f); step(1000); CHECK(!(out.faults & F_BRAKE_PEDAL) && !out.brake_light);
}
/* ------------------------------------------------------------------------------------------ EV.4.7 */
static void ev_4_7_1_limits(void)
{
    drive(0.24f); brake(30); step(1000); CHECK(!(out.faults & F_BRAKE_PEDAL) && out.torque_nm > 0);      /* 24 %: allowed */
    drive(0.26f); brake(30); step(1); CHECK((out.faults & F_BRAKE_PEDAL) && out.torque_nm == 0 && !out.bridge_on);   /* 26 %: off within 1 ms */
    drive(0.5f); in.brake_ratio[1] = ratio_of_bar(30); step(1); CHECK(out.faults & F_BRAKE_PEDAL);       /* either circuit */
    drive(0.23f); pedal2(0.26f); brake(30); step(1); CHECK(out.faults & F_BRAKE_PEDAL);                  /* either sensor */
}
static void ev_4_7_2_stays_until_five_percent(void)
{
    drive(0.5f); brake(30); step(10); brake(0); step(2000); CHECK(out.torque_nm == 0);                   /* brake released: still off */
    pedal(0.051f); step(100); CHECK(out.faults & F_BRAKE_PEDAL);
    pedal(0.049f); step(1); CHECK(!(out.faults & F_BRAKE_PEDAL)); pedal(0.5f); step(200); CHECK(out.torque_nm > 0);
    drive(0.5f); brake(30); step(10); pedal(0.0f); step(1); CHECK(!(out.faults & F_BRAKE_PEDAL));        /* with the brake still on */
    CHECK(out.mode == VCU_READY);
}
/* ------------------------------------------------------------------------------------------ EV.10 ready to drive */
static void ev_10_6_needs_all_three(void)
{
    fresh(); press_start(); CHECK(out.mode == VCU_ACTIVE);                                               /* button, no brake */
    fresh(); brake(30); step(1000); CHECK(out.mode == VCU_ACTIVE);                                       /* brake, no button */
    fresh(); in.sdc_closed = false; step(50); brake(30); step(300); press_start(); CHECK(out.mode == VCU_OFF);       /* no high voltage */
    fresh(); in.hv_v = 40; step(50); brake(30); step(300); press_start(); CHECK(out.mode == VCU_OFF);
    fresh(); brake(30); step(300); brake(0); step(5); press_start(); CHECK(out.mode == VCU_ACTIVE);      /* brake no longer held */
    fresh(); brake(30); step(300); press_start(); CHECK(out.mode == VCU_READY);
}
static void ev_10_6_no_motor_before_ready(void)
{
    fresh(); pedal(1); step(2000); CHECK(out.torque_nm == 0 && !out.bridge_on);
    brake(30); step(300); press_start(); CHECK(out.mode == VCU_ACTIVE && out.torque_nm == 0);            /* not with the accelerator pressed */
    fresh(); pedal(0.1f); brake(30); step(300); press_start(); CHECK(out.mode == VCU_ACTIVE);            /* not even 10 % */
}
static void ev_10_6_stuck_button(void)
{
    vcu_init(&s); fresh(); vcu_init(&s); in.start_button = true; brake(30); step(5000); CHECK(out.mode == VCU_ACTIVE);
    in.start_button = false; step(100); press_start(); CHECK(out.mode == VCU_READY);
}
static void ev_10_6_again_after_shutdown(void)
{
    drive(0.5f); in.sdc_closed = false; step(1); CHECK(out.torque_nm == 0 && !out.bridge_on);            /* no torque on the first ms */
    step(SDC_DEBOUNCE_MS); CHECK(out.mode == VCU_OFF && !out.key_on);
    in.sdc_closed = true; step(5000); CHECK(out.mode == VCU_ACTIVE && out.torque_nm == 0);
    pedal(0); step(10); pedal(0.5f); step(500); CHECK(out.torque_nm == 0);
    pedal(0); brake(30); step(300); press_start(); CHECK(out.mode == VCU_READY);
}
static void ev_10_6_each_device(void)
{
    bool *line[] = { &in.sdc_closed, &in.precharge_done, &in.bspd_ok, &in.imd_ok, &in.bms_line_ok };
    for (int k = 0; k < 5; k++) { drive(0.5f); *line[k] = false; step(1); CHECK(out.torque_nm == 0); step(20); CHECK(out.mode == VCU_OFF); }
    drive(0.5f); in.hv_v = 49; step(1); CHECK(out.torque_nm == 0); step(20); CHECK(out.mode == VCU_OFF);
}
static void ev_10_7_sound(void)
{
    fresh(); brake(30); step(300); in.start_button = true;
    int on = 0, breaks = 0; bool was = false, ended = false;
    for (int k = 0; k < 10000; k++) {
        if (k == 500) in.sdc_closed = false;                                                             /* also if the car leaves ready at once */
        step(1); if (out.buzzer) { on++; if (ended) breaks++; } if (was && !out.buzzer) ended = true; was = out.buzzer;
    }
    CHECK(on >= 1000 && on <= 3000); CHECK(on == BUZZER_MS); CHECK(breaks == 0);
    fresh(); step(5000); CHECK(!out.buzzer);
}
/* ------------------------------------------------------------------------------------------ EV.3 torque and power */
static float randf(void) { return (float)rand() / (float)RAND_MAX; }
static void ev_3_1_3_only_reduces(void)
{   /* 1500 starts, each followed by 200 random situations: never more than the driver asks with the lower sensor, never negative, never NAN */
    srand(1);
    int driving = 0;
    for (int k = 0; k < 1500; k++) {
        ready(); CHECK(out.mode == VCU_READY);
        float p = randf();
        for (int n = 0; n < 200; n++) {
            p = p + (randf() - 0.5f) * 0.1f; p = p < 0 ? 0 : p > 1 ? 1 : p;
            float q = p + (randf() - 0.5f) * 0.15f;
            pedal1(p); pedal2(q);
            in.motor_rpm = randf() * 7000 - 1500; in.pack_v = 60 + randf() * 45; in.pack_limit_a = randf() * 900 - 100; in.pack_a = randf() * 700 - 100;
            if (n % 50 == 49) brake(randf() * 40);
            step(1); driving += out.torque_nm > 1;
            CHECK(out.torque_nm >= 0 && out.torque_nm <= out.request_nm + 1e-3f && out.torque_nm <= MOTOR_MAX_NM);
            CHECK(out.request_nm <= fmaxf(0, fminf(p, q)) * MOTOR_MAX_NM + 6.01f);          /* pedal map: dead band of 5 % at each end */
        }
    }
    CHECK(driving > 50000);                                                                              /* the test did reach torque */
}
static void ev_3_1_1_no_reverse(void)
{
    drive(0.0f); CHECK(out.torque_nm == 0);
    for (float t = -200; t <= 200; t += 1) { can_msg_t m = can_tx_torque(0x0F, t, 4600); int16_t v = (int16_t)(m.d[2] | m.d[3] << 8); CHECK(v * CFG_INV_FORWARD_SIGN >= 0); }
    can_msg_t m = can_tx_torque(0x0F, NAN, 4600); CHECK(m.d[2] == 0 && m.d[3] == 0);
}
static void ev_3_3_3_no_regeneration(void)
{
    drive(1.0f);
    for (float rpm = 0; rpm < 6000; rpm += 10) { in.motor_rpm = rpm; pedal(rpm > 3000 ? 0.0f : 0.5f); step(2); CHECK(out.torque_nm >= 0); }
}
static void speed_limit(void)
{
    drive(1.0f); in.motor_rpm = 4600; step(1); CHECK(out.torque_nm == 0);
    drive(1.0f); in.motor_rpm = 4900; step(1); CHECK(out.torque_nm == 0);
    NEAR(vcu_torque_limit(4450, 100.8f, 5000), 60, 5);                                                   /* half way through the taper, or less by power */
    CHECK(vcu_torque_limit(4599, 100.8f, 500) < 1);
}
static void ev_3_3_1_power(void)
{   /* mechanical power / efficiency never above 80 kW nor above the battery's limit */
    for (float rpm = 0; rpm <= 5000; rpm += 25) for (float v = 60; v <= 100.8f; v += 5) for (float a = 0; a <= 1200; a += 50) {
        float w = vcu_torque_limit(rpm, v, a) * rpm * 0.10472f / DRIVE_EFFICIENCY;
        CHECK(w <= 80000 && w <= a * v + 1 && w <= PACK_MAX_A * v + 1);
    }
}
static void battery_limit(void)
{
    drive(1.0f); in.motor_rpm = 3000; in.pack_limit_a = 100; step(1);
    CHECK(out.torque_nm * 3000 * 0.10472f / DRIVE_EFFICIENCY <= 100 * in.pack_v);
    in.pack_limit_a = 0; step(1); CHECK(out.torque_nm == 0);
    drive(1.0f); in.motor_rpm = 2000; in.pack_a = 600; float before = out.torque_nm; step(60); CHECK(out.torque_nm < before * 0.6f);    /* measured current too high: cut back */
    in.bms_discharge_ok = false; step(1); CHECK(out.torque_nm == 0 && !out.bridge_on);
}
static void time_outs(void)
{
    drive(0.5f); in.inv_age_ms = INVERTER_TIMEOUT_MS; step(1); CHECK(out.torque_nm > 0);
    in.inv_age_ms = INVERTER_TIMEOUT_MS + 1; step(1); CHECK(out.torque_nm == 0 && !out.bridge_on && out.mode == VCU_ACTIVE);
    in.inv_age_ms = 0; step(1000); CHECK(out.torque_nm == 0);                                            /* needs brake + start again */
    drive(0.5f); in.bms_age_ms = BMS_TIMEOUT_MS; step(1); CHECK(out.torque_nm > 0);
    in.bms_age_ms = BMS_TIMEOUT_MS + 1; step(1); CHECK(out.torque_nm == 0 && !out.bridge_on && out.mode == VCU_ACTIVE);
    drive(0.5f); in.inv_fault = true; step(1); CHECK(out.torque_nm == 0);
    fresh(); in.inv_age_ms = in.bms_age_ms = UINT32_MAX; brake(30); step(300); press_start(); CHECK(out.mode != VCU_READY);            /* never heard */
}
static void ramp(void)
{
    ready(); pedal(1); step(1); CHECK(out.torque_nm <= 1.21f); step(200); NEAR(out.torque_nm, 120, 1);
    pedal(0); step(1); CHECK(out.torque_nm == 0);                                                        /* down without delay */
}
static void not_confirmed(void)
{
    fresh(); in.confirmed = false; brake(30); step(300); press_start(); CHECK(out.mode == VCU_ACTIVE && (out.faults & F_CONFIG));
}
static void lights_and_cooling(void)
{
    fresh(); brake(6.9f); step(5); CHECK(!out.brake_light); brake(7.1f); step(1); CHECK(out.brake_light); brake(5.1f); step(1); CHECK(out.brake_light); brake(4.9f); step(1); CHECK(!out.brake_light);
    fresh(); CHECK(out.pump && !out.fan); in.water_c[1] = 46; step(1); CHECK(out.fan); in.water_c[1] = 41; step(1); CHECK(out.fan); in.water_c[1] = 39; step(1); CHECK(!out.fan);
    in.water_c[0] = NAN; step(1); CHECK(out.fan);                                                        /* unknown temperature: cool */
}
/* ------------------------------------------------------------------------------------------ messages */
static void messages(void)
{
    inv_t i; bms_t b; can_init(&i, &b); CHECK(i.age_ms == UINT32_MAX && b.age_main_ms == UINT32_MAX);
    can_age(&i, &b, 5); CHECK(i.age_ms == UINT32_MAX);
    int32_t rpm = 3210 * CFG_INV_FORWARD_SIGN; int16_t tq = (int16_t)(500 * CFG_INV_FORWARD_SIGN);
    can_msg_t m = { .id = CFG_INV_TPDO1, .len = 8, .d = { 0x27, 0x06, (uint8_t)rpm, (uint8_t)(rpm >> 8), (uint8_t)(rpm >> 16), (uint8_t)(rpm >> 24), (uint8_t)tq, (uint8_t)(tq >> 8) } };
    CHECK(can_rx_inverter(&i, &m)); NEAR(i.rpm, 3210, 0.1f); NEAR(i.torque_nm, 0.5f * CFG_INV_RATED_NM, 0.01f); CHECK(can_inverter_enabled(&i) && !can_inverter_fault(&i));
    can_age(&i, &b, 7); CHECK(i.age_ms == 7); m.len = 7; CHECK(!can_rx_inverter(&i, &m)); CHECK(i.age_ms == 7); m.len = 8; m.ext = true; CHECK(!can_rx_inverter(&i, &m));
    i.statusword = 0x0008; CHECK(can_inverter_fault(&i));

    can_msg_t o = { .id = CFG_BMS_ID_MAIN, .len = 8, .d = { 0x04, 0xD2, 0x03, 0x84, 150, 0x01, 0, 0 } };    /* 123.4 A, 90.0 V, 75 % */
    uint32_t sum = o.id + 8; for (int k = 0; k < 7; k++) sum += o.d[k];
    o.d[7] = (uint8_t)(sum + 1); CHECK(can_rx_battery(&b, &o) == !CFG_BMS_CHECKSUM); if (CFG_BMS_CHECKSUM) CHECK(b.age_main_ms == UINT32_MAX && b.bad_checksums == 1);
    o.d[7] = (uint8_t)sum; CHECK(can_rx_battery(&b, &o)); NEAR(b.amps, 123.4f, 0.01f); NEAR(b.volts, 90, 0.01f); NEAR(b.soc, 75, 0.01f); CHECK(b.flags & CFG_BMS_FLAG_DISCHARGE); CHECK(b.age_main_ms == 0);
    can_msg_t c = { .id = 0x18EB2440, .ext = true, .len = 8, .d = { 0, 0, 0xE8, 0x03, 0xE4, 0x0C, 65, 0xFF } };      /* TSM2500: 100.0 V, 10.0 A */
    CHECK(can_rx_battery(&b, &c)); NEAR(b.charger_v, 100, 0.01f); NEAR(b.charger_a, 10, 0.01f);
}
static void drive_state_machine(void)
{   /* CiA 402: disabled -> ready -> switched on -> enabled; any stop goes straight to bridge off */
    CHECK(can_controlword(0x0040, true) == 0x06); CHECK(can_controlword(0x0021, true) == 0x07); CHECK(can_controlword(0x0023, true) == 0x0F); CHECK(can_controlword(0x0027, true) == 0x0F);
    for (int sw = 0; sw < 256; sw++) CHECK(can_controlword((uint16_t)sw, false) == 0x06);
    CHECK(can_controlword(0x0008, true) == 0x06);
    can_msg_t m = can_tx_torque(0x0F, 45, 4600); CHECK(m.id == CFG_INV_RPDO1 && m.len == 8 && m.d[0] == 0x0F); CHECK((m.d[4] | m.d[5] << 8) == 4600);
    int16_t v = (int16_t)(m.d[2] | m.d[3] << 8); CHECK(abs(v) == (int)(45 / CFG_INV_RATED_NM * 1000));
}

#define T(f) { #f, f }
int main(void)
{
    struct { const char *name; void (*run)(void); } tests[] = {
        T(t_4_2_3_transfer_functions), T(t_4_2_3_open_wire_is_zero_travel), T(t_4_2_4_ten_percent), T(t_4_2_5_hundred_ms), T(t_4_2_5_no_restart_with_pedal_down), T(t_4_2_7_unplug_each_sensor),
        T(t_4_2_9_10_open_and_short), T(t_4_3_3_brake_sensor_fault), T(t_4_3_3_zero_error_is_no_fault), T(ev_4_7_1_limits), T(ev_4_7_2_stays_until_five_percent), T(ev_10_6_needs_all_three),
        T(ev_10_6_no_motor_before_ready), T(ev_10_6_stuck_button), T(ev_10_6_again_after_shutdown), T(ev_10_6_each_device), T(ev_10_7_sound), T(ev_3_1_3_only_reduces), T(ev_3_1_1_no_reverse),
        T(ev_3_3_3_no_regeneration), T(speed_limit), T(ev_3_3_1_power), T(battery_limit), T(time_outs), T(ramp), T(not_confirmed), T(lights_and_cooling), T(messages), T(drive_state_machine),
    };
    for (unsigned k = 0; k < sizeof tests / sizeof *tests; k++) {
        int before = failures;
        current = tests[k].name;
        tests[k].run();
        printf("%s %s\n", failures == before ? "ok  " : "FAIL", current);
    }
    printf("%d tests, %d checks, %d failures\n", (int)(sizeof tests / sizeof *tests), checks, failures);
    return failures != 0;
}
