/* ############################################################################################################
 * NEEDS CONFIRMATION BEFORE THE CAR MOVES.
 * Nothing in this file is confirmed by a document we have. Each line says where the answer comes from.
 * Set VCU_CONFIRMED to 1 only when every line was checked: until then the firmware never asks for torque
 * (the display and the console show "CONFIG").
 * ############################################################################################################ */
#ifndef NEEDS_CONFIRMATION_H
#define NEEDS_CONFIRMATION_H

#ifndef VCU_CONFIRMED
#define VCU_CONFIRMED 0
#endif

/* ==== Motor controller, Sevcon Gen4 Size 6 =================================================================
 * Manual Rev 3.4 confirms: CANopen DS301/DS402; node ID and baud rate in object 5900h; EMCY COB-ID = 80h + node (1014h);
 * SYNC = 80h (1005h); heartbeat 1016h/1017h; 5 RPDOs and 5 TPDOs whose identifiers and contents are free (1400h.., 1A00h..);
 * RPDO time-out reaction 5902h; torque mode 2900h/6060h; rated torque 6076h; heatsink temperature 5100h sub 3.
 * It does NOT confirm: the identifiers and the PDO contents below. They follow the CiA 301 default connection set and CiA 402.
 * Ask the kit's supplier for the DCF file, load ours into the controller, or change these to match theirs. */
#define CFG_INV_CAN_KBIT     250         /* 5900h; maker's default is 1000. Board T's isolated repeater is made for 250, 500 at most */
#define CFG_INV_NODE         1           /* 5900h */
#define CFG_INV_RPDO1        (0x200 + CFG_INV_NODE)  /* 1400h:1; mapped 1600h: 6040h controlword, 6071h target torque, 6080h max speed */
#define CFG_INV_TPDO1        (0x180 + CFG_INV_NODE)  /* 1800h:1; mapped 1A00h: 6041h statusword, 606Ch speed (32 bit), 6077h torque */
#define CFG_INV_TPDO2        (0x280 + CFG_INV_NODE)  /* 1801h:1; mapped 1A01h: battery V, battery A, heatsink C, motor C (5100h, 4600h) */
#define CFG_INV_HEARTBEAT    (0x700 + CFG_INV_NODE)  /* 1017h: send each 50 ms */
#define CFG_VCU_NODE         10          /* the controller watches our heartbeat 70Ah: 1016h, and RPDO1 time-out 5902h = 100 ms */
#define CFG_INV_RATED_NM     45.0f       /* 6076h; 6071h and 6077h count in 0.1 % of it */
#define CFG_INV_FORWARD_SIGN 1           /* +1 or -1: which sign drives the car forwards. Wheels off the ground. */
#define CFG_INV_VOLT_LSB     0.0625f     /* 5100h battery voltage per bit */
#define CFG_INV_AMP_LSB      0.0625f     /* 5100h battery current per bit */

/* 1 = torque by CAN. 0 = kit without CAN torque control: 0 to 5 V on THR_OUT, status lines not checked by CAN. */
#define CFG_TORQUE_BY_CAN    1
#define CFG_THR_AT_0_V       0.8f        /* 2910h throttle start voltage; 0 V then reads as a broken wire = no drive */
#define CFG_THR_AT_100_V     4.2f        /* 2910h throttle end voltage */

/* ==== Battery management, Orion BMS 2 =======================================================================
 * Orion ("Editing Custom CANBUS Messages"): there is no default set of messages; identifiers, contents, scaling and speed (steps of
 * 8 ms) are typed in by the user. Confirmed there: SOC counts 0.5 %, DCL counts 1 A in 2 bytes, the byte order is a setting.
 * docs/can.md is the table to type in. These lines must match it. */
#define CFG_BMS_ID_MAIN      0x6B0       /* pack current, pack voltage, SOC, custom flag 1, checksum; 48 ms */
#define CFG_BMS_ID_LIMITS    0x6B1       /* DCL, CCL, highest and lowest temperature, checksum; 48 ms */
#define CFG_BMS_ID_CELLS     0x6B2       /* lowest and highest cell voltage; 104 ms */
#define CFG_BMS_AMP_LSB      0.1f        /* pack current per bit, positive = discharge: check the sign with a load */
#define CFG_BMS_VOLT_LSB     0.1f        /* pack voltage per bit */
#define CFG_BMS_CELL_LSB     0.0001f     /* cell voltage per bit */
#define CFG_BMS_CHECKSUM     1           /* 1: byte 7 = low byte of (identifier + length + bytes 0 to 6), 0: byte 7 not checked */
#define CFG_BMS_FLAG_DISCHARGE 0x01      /* bit of custom flag 1 = discharge enabled */

/* ==== Board T: values of its rev A design, to be measured on the built board ================================ */
#define CFG_HV_VOLTS_PER_VOLT 30.27f     /* VEH_OUT and PACK_OUT: 4.5 V = 136 V (tractive_board/calc) */
#define CFG_USE_T_STATUS      1          /* 1: ST_PLUS must be high (plus relay closed, precharge finished) */

/* ==== Sensors not bought yet =============================================================================== */
#define CFG_WHEEL_TEETH       24         /* trigger wheel */
#define CFG_NTC_R25           2057.0f    /* water sensor resistance at 25 C, ohm */
#define CFG_NTC_BETA          3500.0f

/* ==== Display not bought yet ================================================================================
 * Written for a 4.3 inch Nextion type (5 V, 115200 baud, commands ended by three FFh) with text fields t0 to t7 on its page: docs/README.md */
#define CFG_DISPLAY_NEXTION   1

#endif
