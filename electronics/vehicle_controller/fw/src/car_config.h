/* Choices for this car. Every number is either from the rules (rule named), from a datasheet (named) or our own choice (CHOICE).
 * What no document confirms is NOT here: it is in needs_confirmation.h.
 * Rules: Formula SAE Rules 2027 V1.0. */
#ifndef CAR_CONFIG_H
#define CAR_CONFIG_H

#define VCU_TICK_MS 1                    /* vcu_step() runs once each millisecond */

/* ---- accelerator sensors: ratio = signal / sensor supply. Variohm Euro-XPD-2832-809 used over 36 of its 90 degrees.
 *      Learn the four end points on the car (console: "cal") and write them here. */
#define APPS1_AT_0    0.070f             /* 0.35 V of 5 V, rising  */
#define APPS1_AT_100  0.430f             /* 2.15 V */
#define APPS1_LOW     0.040f             /* below: open wire or short to ground (open reads 0.000) */
#define APPS1_HIGH    0.500f             /* above: short to supply, or the two signals touching */
#define APPS2_AT_0    0.930f             /* 4.65 V of 5 V, falling */
#define APPS2_AT_100  0.570f             /* 2.85 V */
#define APPS2_LOW     0.500f             /* below: short to ground, or the two signals touching */
#define APPS2_HIGH    0.960f             /* above: open wire (open reads 0.982) or short to supply */
#define SENSOR_SUPPLY_MIN_V 4.50f        /* Euro-XPD datasheet: 5 V +/- 0.5 V */
#define SENSOR_SUPPLY_MAX_V 5.50f

#define APPS_MAX_DEVIATION   0.10f       /* T.4.2.4: more than 10 % pedal travel */
#define IMPLAUSIBLE_LIMIT_MS 100         /* T.4.2.5, T.4.3.3: persists for more than 100 ms */
#define PEDAL_CUT            0.25f       /* EV.4.7.1: brakes on and more than 25 % */
#define PEDAL_RELEASE        0.05f       /* EV.4.7.2: until less than 5 % */
#define PEDAL_DEADBAND       0.05f       /* CHOICE: no torque in the first 5 % and full torque from 95 % */

/* ---- brake pressure: Honeywell MLH03KPSB06A, 0.5 to 4.5 V ratiometric over 0 to 3000 psi = 206.8 bar, total error band 2 % = 4.1 bar */
#define BRAKE_RATIO_ZERO   0.100f
#define BRAKE_RATIO_SPAN   0.800f
#define BRAKE_FULL_BAR     206.8f
#define BRAKE_RATIO_LOW    0.060f        /* 0.30 V: open wire or short to ground (zero pressure is at least 0.42 V) */
#define BRAKE_RATIO_HIGH   0.940f        /* 4.70 V: short to supply */
#define BRAKE_ON_BAR       7.0f          /* CHOICE: mechanical brakes engaged; above the sensor's zero error */
#define BRAKE_OFF_BAR      5.0f
#define BRAKE_START_BAR    10.0f         /* CHOICE: pressed firmly enough to start ready-to-drive */
#define BRAKE_START_HELD_MS 200          /* CHOICE: "pressed and held", EV.10.6.2 */

/* ---- ready to drive */
#define TS_ACTIVE_V        60.0f         /* above this the tractive system counts as active; the lights on board T use the same */
#define TS_INACTIVE_V      50.0f
#define TS_MIN_OF_PACK     0.90f         /* EV.5.6.2: at least 90 % of the pack before the second relay */
#define SDC_DEBOUNCE_MS    10            /* CHOICE: noise on the sense lines; the relays themselves open without us */
#define BUTTON_DEBOUNCE_MS 30
#define BUZZER_MS          2000          /* EV.10.7.2: 1 to 3 s without a break */

/* ---- torque: every term can only reduce the driver's request (EV.3.1.3) */
#define MOTOR_MAX_NM       120.0f        /* ME1616 peak (maker's drawing) */
#define MOTOR_MAX_RPM      4600.0f       /* back-EMF reaches the 120 V working limit of the controller above this */
#define MOTOR_TAPER_RPM    4300.0f       /* CHOICE: torque falls to zero between these two */
#define PACK_MAX_A         500.0f        /* limit asked of the controller kit */
#define PACK_CURRENT_USE   0.95f         /* CHOICE: stay this much below the battery's own limit */
#define PACK_MAX_W         76000.0f      /* EV.3.3.1: 80 kW, less 5 % */
#define DRIVE_EFFICIENCY   0.85f         /* CHOICE, low on purpose: limits battery current too early, never too late */
#define TORQUE_RISE_NM_S   1200.0f       /* CHOICE: full torque in 0.1 s; falling is not limited */
#define CURRENT_TRIM_DOWN  0.010f        /* per ms while the measured current is above the limit */
#define CURRENT_TRIM_UP    0.001f

/* ---- time-outs: no message for longer than this = zero torque */
#define INVERTER_TIMEOUT_MS 100
#define BMS_TIMEOUT_MS      250

/* ---- cooling */
#define FAN_ON_C   45.0f                 /* CHOICE */
#define FAN_OFF_C  40.0f
#define WATER_HOT_C 65.0f                /* CHOICE: warning only */

/* ---- vehicle, for the display */
#define WHEEL_ROLL_M 1.634f              /* 2 pi x 0.260 m loaded radius (calc/car.py) */

/* ---- networks */
#define CAN1_KBIT 250                    /* the TSM2500 charger speaks 250 kbit/s only (TSM2500 CAN protocol, 1.1) */

#endif
