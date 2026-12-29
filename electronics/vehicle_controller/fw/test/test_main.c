/* The whole tick of main.c on the PC, from converter counts and CAN frames to pins and CAN frames: make test.
 * Catches mistakes between the hardware and the rule logic: wrong channel, wrong pin level, late messages. */
#define VCU_CONFIRMED 1
#define main firmware_main
#include "../src/main.c"
#undef main
#include <stdlib.h>

GPIO_TypeDef mock_port[5];
mock_dwt_t mock_dwt;
mock_tick_t mock_tick;
volatile uint32_t hw_tick;
static adc_t given;
static can_msg_t sent[64];
static int nsent, checks, failures;
static bool silent_inverter, silent_bms;
static uint32_t sent_at, kicks, cancels, pending;
static float throttle, wheel;

#define CHECK(c) do { checks++; if (!(c)) { failures++; printf("  FAIL line %d: %s\n", __LINE__, #c); } } while (0)

static const float VDDA = 3.3f;
static uint16_t cnt(float volts_at_pin) { return (uint16_t)lroundf(volts_at_pin / VDDA * 4095); }
static uint16_t cin(float volts_at_connector) { return cnt(volts_at_connector * 0.6f); }
static void feed(pin_t p, bool v) { if (v) p.port->IDR |= 1u << p.bit; else p.port->IDR &= ~(1u << p.bit); }

/* ---- the chip */
void hw_init(void) { }
void hw_adc_read(adc_t *a) { *a = given; }
float hw_vdda(const adc_t *a) { return a->a1[A1_VREFINT] ? 3.0f * 1655 / a->a1[A1_VREFINT] : 0; }
bool hw_can_send(int bus, const can_msg_t *m) { if (bus == 1 && nsent < 64) { sent[nsent++] = *m; sent_at = hw_tick; } return true; }
bool hw_can_pending(int bus) { (void)bus; return pending; }
void hw_can_cancel(int bus) { (void)bus; cancels++; }
void hw_can_service(int bus) { (void)bus; }
uint32_t hw_can_errors(int bus) { (void)bus; return 0; }
float hw_wheel_hz(int k) { (void)k; return wheel; }
void hw_throttle_v(float v) { throttle = v; }
void hw_display_put(const char *s) { (void)s; }
int hw_display_get(void) { return -1; }
void hw_led_bar(const uint32_t *g, int n) { (void)g; (void)n; }
void hw_watchdog_start(void) { }
void hw_watchdog_kick(void) { kicks++; }
uint32_t hw_reset_cause(void) { return 0; }
uint32_t hw_ms(void) { return hw_tick; }
void usb_init(void) { }
void usb_task(void) { }
int usb_get(void) { return -1; }
void usb_put(const char *s) { (void)s; }
void sdlog_task(const char *h) { (void)h; }
void sdlog_line(const char *s) { (void)s; }
bool sdlog_running(void) { return false; }

static can_msg_t bms_frame(uint32_t id, const uint8_t *d)
{
    can_msg_t m = { .id = id, .len = 8 };
    uint32_t sum = id + 8;
    for (int k = 0; k < 7; k++) { m.d[k] = d[k]; sum += d[k]; }
    m.d[7] = (uint8_t)sum;
    return m;
}
static int given0, given1;
bool hw_can_receive(int bus, can_msg_t *m)                       /* the other units: BMS each 48 ms, motor controller each 10 ms */
{
    if (bus == 0 && !silent_bms && hw_tick % 48 < 2 && !given0) {
        given0 = 1;
        *m = hw_tick % 48 ? bms_frame(CFG_BMS_ID_LIMITS, (uint8_t[]){ 0x01, 0x2C, 0, 0, 30, 25, 0 })        /* 300 A */
                          : bms_frame(CFG_BMS_ID_MAIN, (uint8_t[]){ 0, 100, 0x03, 0x84, 180, 1, 0 });       /* 10 A, 90 V, 90 % */
        return true;
    }
    if (bus == 1 && !silent_inverter && hw_tick % 10 == 3 && !given1) {
        given1 = 1;
        *m = (can_msg_t){ .id = CFG_INV_TPDO1, .len = 8, .d = { 0x27, 0x06, 0xE8, 0x03, 0, 0, 0, 0 } };     /* enabled, 1000 rpm */
        return true;
    }
    return false;
}

static void run(int ms)
{
    while (ms-- > 0) {
        given0 = given1 = nsent = 0;
        for (int k = 0; k < 5; k++) mock_port[k].BSRR = 0;
        main_alive = hw_tick;
        SysTick_Handler();
    }
}
static void pedal_v(float v1, float v2) { given.a1[A1_APPS1] = cin(v1); given.a2[A2_APPS2] = cin(v2); }
static void pedal(float p) { pedal_v(0.35f + 1.8f * p, 4.65f - 1.8f * p); }
static void brake(float bar) { given.a1[A1_BP1] = given.a1[A1_BP2] = cin(0.5f + bar * 4 / 206.8f); }
static const can_msg_t *torque_frame(void) { for (int k = 0; k < nsent; k++) if (sent[k].id == CFG_INV_RPDO1) return &sent[k]; return 0; }
static int torque_raw(void) { const can_msg_t *m = torque_frame(); return m ? (int16_t)(m->d[2] | m->d[3] << 8) : -1; }

static void healthy(void)
{
    memset(&given, 0, sizeof given);
    given.ok = true;
    given.a1[A1_VREFINT] = (uint16_t)lroundf(3.0f * 1655 / VDDA);
    given.a1[A1_APPS1_VS] = given.a2[A2_APPS2_VS] = given.a1[A1_BPREF] = cin(5.0f);
    given.a1[A1_HV] = given.a1[A1_PACK] = cin(88 / CFG_HV_VOLTS_PER_VOLT);
    given.a2[A2_NTC1] = given.a2[A2_NTC2] = cnt(VDDA * 0.67f);   /* 2.0 k: 25 C */
    given.a2[A2_V12] = cnt(12.6f * 22 / 122);
    pedal(0);
    brake(0);
    for (int k = 0; k < 5; k++) mock_port[k].IDR = 0;
    pin_t high[] = { BSPD_IN, IMD_IN, BMS_IN, SDC1_IN, SDC2_IN, SDC3_IN, SDC4_IN, SDC5_IN, TSTAT_IN, TRUN_IN, START_IN };
    for (unsigned k = 0; k < sizeof high / sizeof *high; k++) feed(high[k], true);
    silent_bms = silent_inverter = false;
    vcu_init(&state);
    can_init(&inv, &bms);
    run(300);
}
static void to_ready(void)
{
    healthy(); brake(30); run(300); feed(START_IN, false); run(60); feed(START_IN, true); run(60); brake(0); run(20);
}

int main(void)
{
    healthy();
    CHECK(fabsf(in.apps_ratio[0] - 0.07f) < 0.001f && fabsf(in.apps_ratio[1] - 0.93f) < 0.001f);
    CHECK(fabsf(in.apps_supply_v[0] - 5) < 0.02f && fabsf(in.apps_supply_v[1] - 5) < 0.02f && fabsf(in.brake_ref_v - 5) < 0.02f);
    CHECK(fabsf(in.hv_v - 88) < 0.5f); CHECK(fabsf(v12 - 12.6f) < 0.05f); CHECK(fabsf(in.water_c[0] - 25) < 2.0f);
    CHECK(fabsf(in.pack_v - 90) < 0.01f && fabsf(in.pack_limit_a - 300) < 0.01f && in.bms_discharge_ok); CHECK(in.motor_rpm == 1000);
    CHECK(out.mode == VCU_ACTIVE && out.faults == 0 && out.key_on && out.pump);

    to_ready();
    CHECK(out.mode == VCU_READY); CHECK(out.buzzer);
    pedal(0.5f); run(400);
    CHECK(out.torque_nm > 55 && out.torque_nm < 65);
    while (!torque_frame()) run(1);
    CHECK(abs(torque_raw() - (int)(out.torque_nm / CFG_INV_RATED_NM * 1000)) <= 1 && torque_frame()->d[0] == 0x0F);

    /* T.4.2.5 as the motor controller sees it: the frame that ends the power, counted from the fault, whatever the 10 ms slot */
    for (int phase = 0; phase < 10; phase++) {
        to_ready(); pedal(0.5f); run(400 + phase);
        pedal_v(0.35f + 1.8f * 0.5f, 4.65f - 1.8f * 0.65f);
        int ms = 0, last_power = 0, first_off = 0;
        while (ms < 130) { run(1); ms++; const can_msg_t *m = torque_frame(); if (m && m->d[0] == 0x0F) last_power = ms; if (m && m->d[0] == 0x06 && !first_off) first_off = ms; }
        CHECK(first_off == 101 && last_power <= 100);
        CHECK(torque_raw() <= 0);
    }
    /* EV.4.7: in the very millisecond the brake comes on */
    to_ready(); pedal(0.5f); run(403); brake(30); run(1); CHECK(torque_frame() && torque_frame()->d[0] == 0x06 && torque_raw() == 0);
    brake(0); run(200); CHECK(out.torque_nm == 0); pedal(0); run(2); pedal(0.5f); run(200); CHECK(out.torque_nm > 0);

    /* shutdown circuit opens */
    to_ready(); pedal(0.5f); run(404); feed(SDC5_IN, false); run(1); CHECK(torque_frame() && torque_frame()->d[0] == 0x06); run(20); CHECK(out.mode == VCU_OFF && !out.key_on);

    /* silence of the others */
    to_ready(); pedal(0.5f); run(400); silent_inverter = true; run(90); CHECK(out.torque_nm > 0); run(12); CHECK(out.torque_nm == 0);
    to_ready(); pedal(0.5f); run(400); silent_bms = true; run(200); CHECK(out.torque_nm > 0); run(100); CHECK(out.torque_nm == 0);

    /* the converter stops, or its reference is wrong: every sensor counts as broken */
    to_ready(); pedal(0.5f); run(400); given.ok = false; run(1); CHECK(out.torque_nm == 0); run(101); CHECK(out.faults & F_APPS_TRIP && out.faults & F_BSE_TRIP);
    to_ready(); pedal(0.5f); run(400); given.a1[A1_VREFINT] = 1000; run(1); CHECK(out.torque_nm == 0);

    /* each connector pulled: what the pull resistors make of it */
    to_ready(); pedal(0.8f); run(400); given.a1[A1_APPS1] = 0; run(1); CHECK(out.torque_nm == 0);
    to_ready(); pedal(0.8f); run(400); given.a2[A2_APPS2] = cin(5 * 0.982f); run(1); CHECK(out.torque_nm == 0);
    to_ready(); pedal(0.8f); run(400); given.a1[A1_BP1] = given.a1[A1_BP2] = given.a1[A1_BPREF] = 0; run(101); CHECK(out.torque_nm == 0 && out.faults & F_BSE_TRIP);

    /* no acknowledge on the bus: old frames are taken back before a new one is given */
    pending = 1; cancels = 0; run(20); CHECK(cancels >= 2); pending = 0;
    /* the main loop hangs: the watchdog is no longer fed */
    kicks = 0; for (int k = 0; k < 3100; k++) SysTick_Handler(); CHECK(kicks < 3000 + 1);
    CHECK(throttle == 0.0f);
    printf("whole tick: %d checks, %d failures\n", checks, failures);
    return failures != 0;
}
