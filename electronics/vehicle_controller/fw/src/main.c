/* Board V. The control runs in the 1 ms tick; log, display and console run in the main loop and may be late without harm. */
#include "car_config.h"
#include "hw.h"
#include "needs_confirmation.h"
#include "sdlog.h"
#include "vcu_logic.h"
#include <math.h>
#include <stdio.h>
#include <string.h>

void usb_init(void);
void usb_task(void);
int usb_get(void);
void usb_put(const char *s);

static vcu_state_t state;
static vcu_in_t in;
static vcu_out_t out;
static adc_t adc;
static inv_t inv;
static bms_t bms;
static float v12, pack_hv, wheel_kmh[4], load_a[6];              /* pump, fan, brake light, buzzer, spare 1, spare 2 */
static uint32_t sdc_bits, adc_errors, worst_us;
static volatile uint32_t main_alive;

#define DIVIDER 0.6f                                     /* 150k / (100k + 150k) */

static float ntc_c(uint16_t raw)
{
    if (raw < 40 || raw > 4000) return NAN;              /* short or open */
    float r = 1000.0f * (float)raw / (4095.0f - (float)raw);
    return 1.0f / (1.0f / 298.15f + logf(r / CFG_NTC_R25) / CFG_NTC_BETA) - 273.15f;
}

static void read_inputs(void)
{
    hw_adc_read(&adc);
    if (!adc.ok) adc_errors++;
    float vdda = hw_vdda(&adc), lsb = vdda / 4095.0f;
    bool good = adc.ok && vdda > 3.1f && vdda < 3.5f;    /* else every analog input counts as a broken wire */
    in.apps_supply_v[0] = good ? adc.a1[A1_APPS1_VS] * lsb / DIVIDER : 0.0f;
    in.apps_supply_v[1] = good ? adc.a2[A2_APPS2_VS] * lsb / DIVIDER : 0.0f;
    in.apps_ratio[0] = (float)adc.a1[A1_APPS1] / (float)(adc.a1[A1_APPS1_VS] | 1);
    in.apps_ratio[1] = (float)adc.a2[A2_APPS2] / (float)(adc.a2[A2_APPS2_VS] | 1);
    in.brake_ref_v = good ? adc.a1[A1_BPREF] * lsb / DIVIDER : 0.0f;
    in.brake_ratio[0] = (float)adc.a1[A1_BP1] / (float)(adc.a1[A1_BPREF] | 1);
    in.brake_ratio[1] = (float)adc.a1[A1_BP2] / (float)(adc.a1[A1_BPREF] | 1);
    in.hv_v = good ? adc.a1[A1_HV] * lsb / DIVIDER * CFG_HV_VOLTS_PER_VOLT : 0.0f;
    pack_hv = good ? adc.a1[A1_PACK] * lsb / DIVIDER * CFG_HV_VOLTS_PER_VOLT : 0.0f;       /* log only: battery side of the relays */
    in.water_c[0] = good ? ntc_c(adc.a2[A2_NTC1]) : NAN;
    in.water_c[1] = good ? ntc_c(adc.a2[A2_NTC2]) : NAN;
    v12 = adc.a2[A2_V12] * lsb * (122.0f / 22.0f);

    in.start_button = !pin_get(START_IN);
    in.bspd_ok = pin_get(BSPD_IN);
    in.imd_ok = pin_get(IMD_IN);
    in.bms_line_ok = pin_get(BMS_IN);
    in.sdc_closed = pin_get(SDC5_IN);
    in.precharge_done = CFG_USE_T_STATUS ? pin_get(TSTAT_IN) : true;
    in.confirmed = VCU_CONFIRMED;
    sdc_bits = pin_get(SDC1_IN) | pin_get(SDC2_IN) << 1 | pin_get(SDC3_IN) << 2 | pin_get(SDC4_IN) << 3 | pin_get(SDC5_IN) << 4 |
               pin_get(BSPD_IN) << 5 | pin_get(IMD_IN) << 6 | pin_get(BMS_IN) << 7 | pin_get(RESET_IN) << 8 | pin_get(TSTAT_IN) << 9 | pin_get(TRUN_IN) << 10;

    /* switches' load currents, one of two channels per 100 ms */
    static bool sel;
    if (hw_tick % 100 == 99) {
        float ma = lsb;                                  /* 1 k: 1 V = 1 mA */
        load_a[0] = adc.a2[A2_IS_PUMP] * ma * 20.0f;     /* BTS7004-1EPP: ratio 20000 */
        load_a[1] = adc.a1[A1_IS_FAN] * ma * 20.0f;
        load_a[sel ? 3 : 2] = adc.a1[A1_IS_BB] * ma * 1.8f;       /* BTS7040-2EPA: ratio 1800 */
        load_a[sel ? 5 : 4] = adc.a2[A2_IS_SP] * ma * 1.8f;
        sel = !sel;
        pin_set(SNS_SEL, sel);
    }
    for (int k = 0; k < 4; k++) wheel_kmh[k] = hw_wheel_hz(k) / CFG_WHEEL_TEETH * WHEEL_ROLL_M * 3.6f;
}

static void read_networks(void)
{
    can_msg_t m;
    can_age(&inv, &bms, VCU_TICK_MS);
    for (int n = 0; n < 32 && hw_can_receive(0, &m); n++) can_rx_battery(&bms, &m);
    for (int n = 0; n < 32 && hw_can_receive(1, &m); n++) can_rx_inverter(&inv, &m);
    in.bms_age_ms = bms.age_main_ms > bms.age_limits_ms ? bms.age_main_ms : bms.age_limits_ms;
    in.pack_v = bms.volts;
    in.pack_a = bms.amps;
    in.pack_limit_a = bms.limit_a;
    in.bms_discharge_ok = bms.flags & CFG_BMS_FLAG_DISCHARGE;
#if CFG_TORQUE_BY_CAN
    in.inv_age_ms = inv.age_ms;
    in.inv_fault = can_inverter_fault(&inv);
    in.motor_rpm = inv.rpm;
#else                                                    /* no messages from the motor controller: its own limits must hold the speed */
    in.inv_age_ms = 0;
    in.inv_fault = false;
    in.motor_rpm = 0.0f;
#endif
}

static void write_outputs(void)
{
    static bool was_on;
    pin_set(KEY_EN, out.key_on);
    pin_set(BUZZ_EN, out.buzzer);
    pin_set(BRK_MCU, out.brake_light);                   /* adds to the hardware, cannot take away */
    pin_set(START_LED, out.start_lamp);
    pin_set(PUMP_EN, out.pump);
    pin_set(FAN_EN, out.fan);
    pin_set(LED_R2D, out.mode == VCU_READY);
    pin_set(LED_FAULT, out.faults & F_STOPS_TORQUE);
    pin_set(LED_CAN1, in.bms_age_ms <= BMS_TIMEOUT_MS);
    pin_set(LED_CAN2, inv.age_ms <= INVERTER_TIMEOUT_MS);

#if CFG_TORQUE_BY_CAN
    uint32_t t = hw_tick;
    bool off_now = was_on && !out.bridge_on;             /* power off goes out in the same millisecond, not at the next slot */
    if (t % 10 == 0 || off_now) {
        if (hw_can_pending(1)) hw_can_cancel(1);
        can_msg_t m = can_tx_torque(can_controlword(inv.statusword, out.bridge_on), out.bridge_on ? out.torque_nm : 0.0f, (uint32_t)MOTOR_MAX_RPM);
        hw_can_send(1, &m);
    }
    if (t % 10 == 2) { can_msg_t m = can_tx_sync(); hw_can_send(1, &m); }
    if (t % 50 == 5) { can_msg_t m = can_tx_heartbeat(); hw_can_send(1, &m); }
    if (t % 1000 == 7 && inv.age_ms > INVERTER_TIMEOUT_MS) { can_msg_t m = can_tx_nmt_start(); hw_can_send(1, &m); }
    hw_throttle_v(0.0f);
#else
    hw_throttle_v(out.bridge_on ? CFG_THR_AT_0_V + (CFG_THR_AT_100_V - CFG_THR_AT_0_V) * out.torque_nm / MOTOR_MAX_NM : 0.0f);
#endif
    was_on = out.bridge_on;
}

void SysTick_Handler(void)
{
    uint32_t t0 = DWT->CYCCNT;
    hw_tick++;
    read_inputs();
    read_networks();
    vcu_step(&state, &in, &out);
    write_outputs();
    if (hw_tick % 100 == 50) { hw_can_service(0); hw_can_service(1); }
    if (hw_tick - main_alive < 3000) hw_watchdog_kick(); /* control and main loop must both be alive */
    uint32_t us = (DWT->CYCCNT - t0) / 160u;
    if (us > worst_us) worst_us = us;
}

/* ------------------------------------------------------------------------------------------ main loop */
static const char *const fault_text[] = { "APPS1", "APPS2", "APPS DIFFER", "APPS STOP", "BRAKE SENSOR", "BRAKE SENSOR STOP", "BRAKE + PEDAL", "SHUTDOWN OPEN", "BSPD", "IMD", "BMS",
    "INVERTER SILENT", "INVERTER FAULT", "BMS SILENT", "BMS NO DISCHARGE", "WATER HOT", "CONFIG" };
static const char *first_fault(uint32_t f)
{
    static const uint8_t order[] = { 16, 8, 9, 10, 7, 3, 5, 6, 12, 11, 13, 14, 0, 1, 2, 4, 15 };
    for (unsigned k = 0; k < sizeof order; k++) if (f >> order[k] & 1) return fault_text[order[k]];
    return "";
}
static const char *const mode_text[] = { "HV OFF", "HV ON", "READY" };
static int i(float v) { return v != v ? -999 : (int)lroundf(v); }

typedef struct { uint32_t ms; vcu_in_t in; vcu_out_t out; inv_t inv; bms_t bms; uint32_t sdc; float v12, pack_hv, kmh[4], load[6]; } shot_t;
static void snapshot(shot_t *s)                          /* one consistent picture of what the tick works on */
{
    __disable_irq();
    *s = (shot_t){ hw_tick, in, out, inv, bms, sdc_bits, v12, pack_hv, { 0 }, { 0 } };
    memcpy(s->kmh, wheel_kmh, sizeof s->kmh);
    memcpy(s->load, load_a, sizeof s->load);
    __enable_irq();
}

static const char header[] = "ms,mode,faults,pedal1_permille,pedal2_permille,brake1_bar10,brake2_bar10,request_nm10,limit_nm10,torque_nm10,motor_nm10,rpm,inv_status,pack_v10,pack_a10,pack_limit_a,soc10,"
    "cell_min_mv,cell_max_mv,cell_c,hv_v10,pack_hv10,v12_mv,water1_c,water2_c,motor_c,heatsink_c,fl_kmh10,fr_kmh10,rl_kmh10,rr_kmh10,pump_a10,fan_a10,sdc\n";
static void log_line(const shot_t *s)
{
    char b[360];
    snprintf(b, sizeof b, "%lu,%d,%lx,%d,%d,%d,%d,%d,%d,%d,%d,%d,%x,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%lx\n", (unsigned long)s->ms, s->out.mode, (unsigned long)s->out.faults,
             i(1000 * vcu_pedal(0, s->in.apps_ratio[0])), i(1000 * vcu_pedal(1, s->in.apps_ratio[1])), i(10 * s->out.brake_bar[0]), i(10 * s->out.brake_bar[1]), i(10 * s->out.request_nm),
             i(10 * s->out.limit_nm), i(10 * s->out.torque_nm), i(10 * s->inv.torque_nm), i(s->inv.rpm), s->inv.statusword, i(10 * s->bms.volts), i(10 * s->bms.amps), i(s->bms.limit_a), i(10 * s->bms.soc),
             i(1000 * s->bms.cell_min_v), i(1000 * s->bms.cell_max_v), s->bms.temp_max_c, i(10 * s->in.hv_v), i(10 * s->pack_hv), i(1000 * s->v12), i(s->in.water_c[0]), i(s->in.water_c[1]), s->inv.motor_c, s->inv.heatsink_c,
             i(10 * s->kmh[0]), i(10 * s->kmh[1]), i(10 * s->kmh[2]), i(10 * s->kmh[3]), i(10 * s->load[0]), i(10 * s->load[1]), (unsigned long)s->sdc);
    sdlog_line(b);
}

static void show(const shot_t *s)
{
#if CFG_DISPLAY_NEXTION
    char b[64];
#define FIELD(n, ...) do { int k = snprintf(b, sizeof b - 5, "t%d.txt=\"", n); snprintf(b + k, sizeof b - 5 - (size_t)k, __VA_ARGS__); strcat(b, "\"\xFF\xFF\xFF"); hw_display_put(b); } while (0)
    float kmh = (s->kmh[0] + s->kmh[1]) / 2;             /* front wheels are not driven */
    FIELD(0, "%d", i(kmh));
    FIELD(1, "%d%%", i(s->bms.soc));
    FIELD(2, "%s", mode_text[s->out.mode]);
    FIELD(3, "%s", first_fault(s->out.faults));
    FIELD(4, "%d V  %d A", i(s->bms.volts), i(s->bms.amps));
    FIELD(5, "CELL %d C", s->bms.temp_max_c);
    FIELD(6, "MOTOR %d C  %d", s->inv.motor_c, i(s->inv.rpm));
    FIELD(7, "WATER %d C  12V %d.%d", i(fmaxf(s->in.water_c[0], s->in.water_c[1])), i(10 * s->v12) / 10, i(10 * s->v12) % 10);
#else
    (void)s;
#endif
    uint32_t bar[8];                                     /* power while driving, state of charge otherwise */
    bool charging = s->bms.charger_age_ms < 2000;
    float level = s->out.mode == VCU_READY && s->out.limit_nm > 1 ? s->out.torque_nm / MOTOR_MAX_NM : s->bms.soc / 100.0f;
    for (int k = 0; k < 8; k++) bar[k] = level * 8 > (float)k + 0.5f ? (charging ? 0x000020u : k < 5 ? 0x200000u : k < 7 ? 0x181800u : 0x002000u) : 0;
    if (s->out.faults & F_STOPS_TORQUE && s->out.mode != VCU_OFF) bar[0] = 0x002000u;
    hw_led_bar(bar, 8);
}

static void console(const shot_t *s)
{
    static bool stream;
    static uint32_t last;
    char b[400];
    int ch = usb_get();
    if (ch == 's') stream = !stream;
    if (ch == '?' || ch == 'h') usb_put("s = stream on/off, c = pedal and brake raw values for car_config.h, f = faults, i = health\r\n");
    if (ch == 'c') {
        snprintf(b, sizeof b, "ratios x 10000: apps1 %d  apps2 %d  brake1 %d  brake2 %d   supplies mV: apps1 %d apps2 %d brake %d\r\n", i(1e4f * s->in.apps_ratio[0]), i(1e4f * s->in.apps_ratio[1]),
                 i(1e4f * s->in.brake_ratio[0]), i(1e4f * s->in.brake_ratio[1]), i(1e3f * s->in.apps_supply_v[0]), i(1e3f * s->in.apps_supply_v[1]), i(1e3f * s->in.brake_ref_v));
        usb_put(b);
    }
    if (ch == 'f') { for (unsigned k = 0; k < sizeof fault_text / sizeof *fault_text; k++) if (s->out.faults >> k & 1) { usb_put(fault_text[k]); usb_put("\r\n"); } usb_put("--\r\n"); }
    if (ch == 'i') {
        snprintf(b, sizeof b, "confirmed %d  worst tick %lu us  adc errors %lu  can errors %lu %lu  bad checksums %lu  reset cause %02lx  card %d\r\n", VCU_CONFIRMED, (unsigned long)worst_us,
                 (unsigned long)adc_errors, (unsigned long)hw_can_errors(0), (unsigned long)hw_can_errors(1), (unsigned long)s->bms.bad_checksums, (unsigned long)hw_reset_cause(), sdlog_running());
        usb_put(b);
    }
    if (stream && s->ms - last >= 200) {
        last = s->ms;
        snprintf(b, sizeof b, "%s  pedal %d/%d  brake %d/%d bar  torque %d of %d Nm  rpm %d  pack %d V %d A max %d A  hv %d V  12V %d mV  sdc %03lx  %s\r\n", mode_text[s->out.mode], i(100 * s->out.pedal), i(100 * s->out.pedal2),
                 i(s->out.brake_bar[0]), i(s->out.brake_bar[1]), i(s->out.torque_nm), i(s->out.request_nm), i(s->inv.rpm), i(s->bms.volts), i(s->bms.amps), i(s->bms.limit_a), i(s->in.hv_v), i(1000 * s->v12),
                 (unsigned long)s->sdc, first_fault(s->out.faults));
        usb_put(b);
    }
}

int main(void)
{
    hw_init();                                           /* every output is off from here */
    vcu_init(&state);
    can_init(&inv, &bms);
    pin_set(SNS_EN, true);
    hw_watchdog_start();
    NVIC_SetPriority(SysTick_IRQn, 4);
    SysTick->LOAD = 160000u - 1;
    SysTick->VAL = 0;
    SysTick->CTRL = SysTick_CTRL_CLKSOURCE_Msk | SysTick_CTRL_TICKINT_Msk | SysTick_CTRL_ENABLE_Msk;
    usb_init();
    uint32_t t_log = 0, t_show = 0;
    static shot_t s;
    for (;;) {
        main_alive = hw_tick;
        usb_task();
        snapshot(&s);
        console(&s);
        sdlog_task(header);
        if (s.ms - t_log >= 10) { t_log = s.ms; log_line(&s); }
        if (s.ms - t_show >= 100) { t_show = s.ms; show(&s); pin_set(LED_HB, s.ms / 500 & 1); }
    }
}
