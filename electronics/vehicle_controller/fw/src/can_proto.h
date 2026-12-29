/* CAN frames in and out, without hardware. Identifiers and scaling: needs_confirmation.h. Table for people: docs/can.md. */
#ifndef CAN_PROTO_H
#define CAN_PROTO_H
#include <stdbool.h>
#include <stdint.h>

typedef struct { uint32_t id; bool ext; uint8_t len; uint8_t d[8]; } can_msg_t;

typedef struct {                               /* motor controller */
    uint32_t age_ms, age2_ms;                  /* since TPDO1 / TPDO2 */
    uint16_t statusword;
    float rpm, torque_nm, volts, amps;
    int16_t heatsink_c, motor_c;
    uint16_t emcy;                             /* last emergency code, 0 = none */
} inv_t;

typedef struct {                               /* battery management and charger */
    uint32_t age_main_ms, age_limits_ms, charger_age_ms;
    float amps, volts, soc, limit_a, charge_limit_a, cell_min_v, cell_max_v;
    int8_t temp_max_c, temp_min_c;
    uint8_t flags;
    uint32_t bad_checksums;
    float charger_v, charger_a;
    uint8_t charger_state;
} bms_t;

void can_init(inv_t *i, bms_t *b);
void can_age(inv_t *i, bms_t *b, uint32_t ms);
bool can_rx_inverter(inv_t *i, const can_msg_t *m);     /* true = known and good */
bool can_rx_battery(bms_t *b, const can_msg_t *m);

/* CiA 402: the controlword that brings the drive one step closer to the state wanted (6040h from 6041h) */
uint16_t can_controlword(uint16_t statusword, bool enable);
bool can_inverter_fault(const inv_t *i);
bool can_inverter_enabled(const inv_t *i);
can_msg_t can_tx_torque(uint16_t controlword, float torque_nm, uint32_t max_rpm);
can_msg_t can_tx_heartbeat(void);
can_msg_t can_tx_nmt_start(void);
can_msg_t can_tx_sync(void);
#endif
