/* The rules of the car as plain C: no hardware, no time source, no globals. vcu_step() is called once per millisecond.
 * test/test_logic.c runs it on a PC with one test for each rule clause. */
#ifndef VCU_LOGIC_H
#define VCU_LOGIC_H
#include <stdbool.h>
#include <stdint.h>

typedef enum { VCU_OFF = 0,      /* tractive system not active */
               VCU_ACTIVE,       /* high voltage on, waiting for brake + start button */
               VCU_READY         /* ready to drive: the motor answers the pedal */
} vcu_mode_t;

enum {                           /* fault bits: why there is no torque, or a warning */
    F_APPS1        = 1u << 0,    /* accelerator sensor 1 or its supply out of range, now */
    F_APPS2        = 1u << 1,
    F_APPS_DEV     = 1u << 2,    /* sensors differ by more than 10 %, now */
    F_APPS_TRIP    = 1u << 3,    /* T.4.2.5: more than 100 ms of the above; until plausible and pedal released */
    F_BSE          = 1u << 4,    /* brake sensor out of range, now */
    F_BSE_TRIP     = 1u << 5,    /* T.4.3.3 */
    F_BRAKE_PEDAL  = 1u << 6,    /* EV.4.7: brake and accelerator together; until the pedal is released */
    F_SDC          = 1u << 7,    /* shutdown circuit open */
    F_BSPD         = 1u << 8,
    F_IMD          = 1u << 9,
    F_BMS_LINE     = 1u << 10,
    F_INV_TIMEOUT  = 1u << 11,
    F_INV_FAULT    = 1u << 12,
    F_BMS_TIMEOUT  = 1u << 13,
    F_BMS_NO_DISCHARGE = 1u << 14,
    F_WATER_HOT    = 1u << 15,   /* warning only */
    F_CONFIG       = 1u << 16,   /* needs_confirmation.h not signed off: never any torque */
};
#define F_STOPS_TORQUE (F_APPS_TRIP | F_BSE_TRIP | F_BRAKE_PEDAL | F_SDC | F_BSPD | F_IMD | F_BMS_LINE | \
                        F_INV_TIMEOUT | F_INV_FAULT | F_BMS_TIMEOUT | F_BMS_NO_DISCHARGE | F_CONFIG)

typedef struct {
    float apps_ratio[2], apps_supply_v[2];     /* signal / supply, supply in V */
    float brake_ratio[2], brake_ref_v;         /* signal / reference, reference in V */
    bool start_button;                         /* pressed */
    bool bspd_ok, imd_ok, bms_line_ok, sdc_closed, precharge_done;
    float hv_v;                                /* voltage on the car side of the relays */
    uint32_t inv_age_ms, bms_age_ms;           /* since the last good message; UINT32_MAX = never */
    bool inv_fault;
    float motor_rpm;                           /* positive = forwards */
    float pack_v, pack_a;                      /* positive current = discharge */
    float pack_limit_a;                        /* discharge limit from the battery management */
    bool bms_discharge_ok;
    float water_c[2];                          /* NAN = sensor open or shorted */
    bool confirmed;                            /* needs_confirmation.h signed off */
} vcu_in_t;

typedef struct {
    vcu_mode_t mode;
    float torque_nm;                           /* 0 .. MOTOR_MAX_NM, never negative */
    bool bridge_on;                            /* motor controller may switch; false = power completely off */
    bool key_on, buzzer, brake_light, start_lamp, pump, fan;
    uint32_t faults;
    float pedal, pedal2, brake_bar[2], request_nm, limit_nm;   /* for display and log */
} vcu_out_t;

typedef struct {
    vcu_mode_t mode;
    uint32_t apps_ms, bse_ms, sdc_open_ms, sdc_closed_ms, brake_held_ms, button_ms, buzzer_ms, blink_ms;
    bool apps_trip, bse_trip, brake_pedal_trip, braking, ts_active, button, button_was, fan;
    float torque_nm, trim;
} vcu_state_t;

void vcu_init(vcu_state_t *s);
void vcu_step(vcu_state_t *s, const vcu_in_t *in, vcu_out_t *out);

/* pieces used by the tests and by the calibration console */
float vcu_pedal(int sensor, float ratio);      /* travel, 0 = released, 1 = floor; not clamped */
float vcu_brake_bar(float ratio);
float vcu_torque_limit(float rpm, float pack_v, float limit_a);
#endif
