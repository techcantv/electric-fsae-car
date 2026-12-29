#include "can_proto.h"
#include "needs_confirmation.h"

#define NEVER UINT32_MAX

static uint16_t u16le(const uint8_t *p) { return (uint16_t)(p[0] | p[1] << 8); }                      /* CANopen: low byte first */
static uint16_t u16be(const uint8_t *p) { return (uint16_t)(p[0] << 8 | p[1]); }                      /* Orion: set to big endian */
static uint32_t older(uint32_t age, uint32_t ms) { return age > NEVER - ms ? NEVER : age + ms; }

void can_init(inv_t *i, bms_t *b)
{
    *i = (inv_t){ .age_ms = NEVER, .age2_ms = NEVER };
    *b = (bms_t){ .age_main_ms = NEVER, .age_limits_ms = NEVER, .charger_age_ms = NEVER };
}

void can_age(inv_t *i, bms_t *b, uint32_t ms)
{
    i->age_ms = older(i->age_ms, ms);
    i->age2_ms = older(i->age2_ms, ms);
    b->age_main_ms = older(b->age_main_ms, ms);
    b->age_limits_ms = older(b->age_limits_ms, ms);
    b->charger_age_ms = older(b->charger_age_ms, ms);
}

bool can_rx_inverter(inv_t *i, const can_msg_t *m)
{
    if (m->ext) return false;
    if (m->id == CFG_INV_TPDO1 && m->len == 8) {
        i->statusword = u16le(m->d);
        i->rpm = (float)(CFG_INV_FORWARD_SIGN * (int32_t)((uint32_t)u16le(m->d + 2) | (uint32_t)u16le(m->d + 4) << 16));
        i->torque_nm = (float)(CFG_INV_FORWARD_SIGN * (int16_t)u16le(m->d + 6)) * 0.001f * CFG_INV_RATED_NM;
        i->age_ms = 0;
        return true;
    }
    if (m->id == CFG_INV_TPDO2 && m->len == 8) {
        i->volts = (float)(int16_t)u16le(m->d) * CFG_INV_VOLT_LSB;
        i->amps = (float)(int16_t)u16le(m->d + 2) * CFG_INV_AMP_LSB;
        i->heatsink_c = (int16_t)u16le(m->d + 4);
        i->motor_c = (int16_t)u16le(m->d + 6);
        i->age2_ms = 0;
        return true;
    }
    if (m->id == 0x080u + CFG_INV_NODE && m->len == 8) {        /* emergency message; COB-ID confirmed by the Gen4 manual */
        i->emcy = u16le(m->d);
        return true;
    }
    return false;
}

static bool checksum_ok(const can_msg_t *m)
{
#if CFG_BMS_CHECKSUM
    uint32_t sum = m->id + m->len;
    for (int k = 0; k < 7; k++) sum += m->d[k];
    return (uint8_t)sum == m->d[7];
#else
    (void)m;
    return true;
#endif
}

bool can_rx_battery(bms_t *b, const can_msg_t *m)
{
    if (m->ext) {
        if (m->id == 0x18EB2440u && m->len == 8) {              /* TSM2500 charger, protocol 2.2: low byte first, current offset -3200 */
            b->charger_state = m->d[0];
            b->charger_v = u16le(m->d + 2) * 0.1f;
            b->charger_a = ((float)u16le(m->d + 4) - 3200.0f) * 0.1f;
            b->charger_age_ms = 0;
            return true;
        }
        return false;
    }
    if (m->len != 8) return false;
    if (m->id != CFG_BMS_ID_MAIN && m->id != CFG_BMS_ID_LIMITS && m->id != CFG_BMS_ID_CELLS) return false;
    if (!checksum_ok(m)) { b->bad_checksums++; return false; }  /* a garbled message counts as no message */
    if (m->id == CFG_BMS_ID_MAIN) {
        b->amps = (float)(int16_t)u16be(m->d) * CFG_BMS_AMP_LSB;
        b->volts = u16be(m->d + 2) * CFG_BMS_VOLT_LSB;
        b->soc = m->d[4] * 0.5f;
        b->flags = m->d[5];
        b->age_main_ms = 0;
    } else if (m->id == CFG_BMS_ID_LIMITS) {
        b->limit_a = u16be(m->d);
        b->charge_limit_a = u16be(m->d + 2);
        b->temp_max_c = (int8_t)m->d[4];
        b->temp_min_c = (int8_t)m->d[5];
        b->age_limits_ms = 0;
    } else {
        b->cell_min_v = u16be(m->d) * CFG_BMS_CELL_LSB;
        b->cell_max_v = u16be(m->d + 2) * CFG_BMS_CELL_LSB;
    }
    return true;
}

/* CiA 402 state machine */
bool can_inverter_fault(const inv_t *i) { return (i->statusword & 0x4Fu) == 0x08u || (i->statusword & 0x4Fu) == 0x0Fu; }
bool can_inverter_enabled(const inv_t *i) { return (i->statusword & 0x6Fu) == 0x27u; }

uint16_t can_controlword(uint16_t sw, bool enable)
{
    if (!enable) return 0x0006u;                                /* shut down: bridge off, motor free */
    if ((sw & 0x6Fu) == 0x21u) return 0x0007u;                  /* ready to switch on -> switch on */
    if ((sw & 0x6Fu) == 0x23u) return 0x000Fu;                  /* switched on -> enable operation */
    if ((sw & 0x6Fu) == 0x27u) return 0x000Fu;                  /* stays enabled */
    return 0x0006u;                                             /* anything else, faults included: a fault is never reset from here */
}

static void put16(uint8_t *p, uint16_t v) { p[0] = (uint8_t)v; p[1] = (uint8_t)(v >> 8); }

can_msg_t can_tx_torque(uint16_t cw, float torque_nm, uint32_t max_rpm)
{
    can_msg_t m = { .id = CFG_INV_RPDO1, .len = 8 };
    float t = torque_nm > 0.0f ? torque_nm / CFG_INV_RATED_NM * 1000.0f : 0.0f;     /* never against the driving direction; NAN = 0 */
    if (t > 32767.0f) t = 32767.0f;
    put16(m.d, cw);
    put16(m.d + 2, (uint16_t)(int16_t)(CFG_INV_FORWARD_SIGN * (int16_t)t));         /* rounds towards zero */
    put16(m.d + 4, (uint16_t)max_rpm);
    put16(m.d + 6, (uint16_t)(max_rpm >> 16));
    return m;
}

can_msg_t can_tx_heartbeat(void) { return (can_msg_t){ .id = 0x700u + CFG_VCU_NODE, .len = 1, .d = { 0x05 } }; }          /* operational */
can_msg_t can_tx_nmt_start(void) { return (can_msg_t){ .id = 0, .len = 2, .d = { 0x01, CFG_INV_NODE } }; }
can_msg_t can_tx_sync(void) { return (can_msg_t){ .id = 0x080, .len = 0 }; }
