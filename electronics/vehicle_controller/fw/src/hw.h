/* Everything that touches the chip. */
#ifndef HW_H
#define HW_H
#include "can_proto.h"
#include "pins.h"

enum { A1_APPS1, A1_APPS1_VS, A1_BP1, A1_BP2, A1_BPREF, A1_HV, A1_IS_FAN, A1_IS_BB, A1_PACK, A1_VREFINT, A1_COUNT };
enum { A2_APPS2, A2_APPS2_VS, A2_THR_RB, A2_NTC1, A2_NTC2, A2_V12, A2_IS_PUMP, A2_IS_SP, A2_COUNT };
typedef struct { uint16_t a1[A1_COUNT], a2[A2_COUNT]; bool ok; } adc_t;

void hw_init(void);
void hw_adc_read(adc_t *a);                      /* both converters, 120 us; ok = false when a conversion never ended */
float hw_vdda(const adc_t *a);                   /* from the factory-calibrated reference */
bool hw_can_send(int bus, const can_msg_t *m);   /* bus 0 = CAN 1, 1 = CAN 2; false = no room */
bool hw_can_pending(int bus);                    /* a frame still waits: nobody acknowledges */
void hw_can_cancel(int bus);                     /* forget what waits: an old torque must never go out late */
bool hw_can_receive(int bus, can_msg_t *m);
void hw_can_service(int bus);                    /* back on the bus after bus-off */
uint32_t hw_can_errors(int bus);
float hw_wheel_hz(int wheel);                    /* FL FR RL RR, pulses per second */
void hw_throttle_v(float v);
void hw_display_put(const char *s);
int hw_display_get(void);                        /* -1 = nothing */
void hw_led_bar(const uint32_t *grb, int n);
void hw_watchdog_start(void);
void hw_watchdog_kick(void);
uint8_t hw_spi(uint8_t out);
void hw_spi_fast(bool fast);
uint32_t hw_reset_cause(void);
uint32_t hw_ms(void);
extern volatile uint32_t hw_tick;

static inline void pin_set(pin_t p, bool on) { p.port->BSRR = on ? 1u << p.bit : 1u << (p.bit + 16); }
static inline bool pin_get(pin_t p) { return p.port->IDR >> p.bit & 1u; }
#endif
