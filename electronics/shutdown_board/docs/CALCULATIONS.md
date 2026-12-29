# Worst case calculations, shutdown board rev A

Written by `calc/thresholds.py`. Limits are datasheet limits over temperature; **worst** = every error at its limit in the same
direction, **typical batch** = 20 000 random boards inside the same limits, 0.1 to 99.9 %.

## BSPD current threshold

5 kW at the 86.4 V nominal pack voltage is **57.9 A**. The trip point must stay below that with every error against us.

| Channel | Trip, nominal | Trip, worst | Typical batch | Releases at |
|---|---|---|---|---|
| A, LEM output 1, +-75 A | 50.2 A (other direction 49.4 A) | **47.1 to 53.1 A** (4.1 to 4.6 kW at 86.4 V) | 47.6 to 52.7 A | 48.4 A |
| B, LEM output 2, +-500 A | 47.0 A (other direction 43.0 A) | **36.7 to 56.1 A** (3.2 to 4.8 kW at 86.4 V) | 39.3 to 53.2 A | 42.6 A |

The two channels work side by side and either one opens the circuit, so the board trips at the lower of the two and at the latest at the
higher limit of channel A (53.1 A) as long as channel A works, and at 56.1 A if only channel B is left. Both are below 57.9 A.
Errors counted: LEM error table at -40/125 C, comparator offset and common mode, 0.1 % resistors, sensor supply against the 5 V of the thresholds, ratiometry.
Not counted: the magnetic field of cables close to the sensor. Keep other high current cables 50 mm away and do the coil test in the car.

**Saturation of the +-75 A output.** Above about 84 A it stops at 4.70 to 4.80 V (LEM table, clamping voltage) and stays above the trip point, so it still
reads as "current". The window that finds a broken wire sits at 4.90 V, between that and a short to the 5 V supply (see below).

## Open and short detection of the sensor inputs

| Tap | Nominal | Worst | Must clear | Margin |
|---|---|---|---|---|
| current high | 4.901 V | 4.893 to 4.908 V | above the 4.80 V clamp, supply error, noise: 4.834 V | 59 mV |
| current high | 4.901 V | 4.893 to 4.908 V | below a wire shorted to 5 V: 4.975 V | 67 mV |
| pressure high | 4.751 V | 4.739 to 4.763 V | above 4.5 V + 2 % at 3000 psi: 4.580 V | 159 mV |
| pressure high | 4.751 V | 4.739 to 4.763 V | below a wire shorted to 5 V: 4.995 V | 232 mV |
| pressure low | 0.249 V | 0.237 to 0.261 V | below 0.5 V - 2 % at no pressure: 0.420 V | 159 mV |
| pressure low | 0.249 V | 0.237 to 0.261 V | above 0 V (open or shorted to 0 V, 50 mV of ground error): 0.050 V | 187 mV |
| current low | 0.099 V | 0.092 to 0.107 V | below the 0.20 V clamp, supply error, noise: 0.189 V | 82 mV |
| current low | 0.099 V | 0.092 to 0.107 V | above 0 V (open or shorted to 0 V, 50 mV of ground error): 0.050 V | 42 mV |

An open wire: 100 k to 0 V at the connector pulls the input to 0 V, so it reads low. The pull-down stands on the sensor side of the 10 k filter resistor and does not shift the reading (LEM allows 10 k or more).

## BSPD pressure threshold

| Sensor | Brake seen at | Worst (sensor +-2 % of full scale and board) | Board alone | Released at |
|---|---|---|---|---|
| MLH03KPSB06A, 0-3000 psi | 30.3 bar (1.086 V) | 25.6 to 34.9 bar | 29.7 to 30.8 bar | 28.2 bar |
| 0-1500 psi sensor | 15.2 bar (1.086 V) | 12.8 to 17.5 bar | 14.9 to 15.4 bar | 14.1 bar |

Another threshold: change R_top (37.4 k, one per circuit, front and rear may differ), 0.1 %:

| Threshold | 20 bar | 25 bar | 30 bar | 40 bar | 50 bar |
|---|---|---|---|---|---|
| R_top, MLH03KPSB06A, 0-3000 psi | 48.7 k | 42.2 k | 37.4 k | 30.1 k | 24.9 k |
| R_top, 0-1500 psi sensor | 30.1 k | 24.9 k | 20.5 k | 14.7 k | 10.7 k |

## BSPD delay

4 x 100 nF C0G (+-5 %, 30 ppm/C) charged through 1.00 M (0.1 %, 25 ppm/C) to 66.2 % of the 5 V; both follow the same 5 V, so the supply drops out.

| | Nominal | Worst | Typical batch |
|---|---|---|---|
| Delay of each timer | 0.434 s | **0.405 to 0.463 s** | 0.416 to 0.453 s |
| Condition to open contact (plus sensor up to 12 ms, filter 1 ms, relay release up to 5 ms, driver 1 ms) | 0.446 s | **0.406 to 0.482 s** | |

Counted: gate output up to 10 mV below its supply (the 74HC limit at 4 mA is 165 ohm; here it gives 5 uA), 25 nA of diode leakage at high temperature, 5 nA of board leakage. A demand that comes back quickly
finds up to 0.5 V left on the capacitor (one diode drop) and trips after 0.39 s instead: earlier, never later.

## Lamp clock (74HC4060): flash rate, lamp check, start-up blanking

RC oscillator 73.2 k, 100 nF C0G, 150 k: 63.1 Hz with the switching point at half supply; the datasheet formula f = 1/(2.5 RC) gives 54.6 Hz.
Worst case: switching point anywhere between 20 and 80 % of the supply (the VIL/VIH limits of the RS pin), C +-5 %, R +-1 %.

| Function | Made from | Nominal | Worst | Rule |
|---|---|---|---|---|
| Red flash | clock / 16, exactly 50 % on | 3.94 Hz | **3.12 to 4.22 Hz** | 2.5 to 5 Hz |
| Lamp check | 256 clocks after the 5 V supervisor (140 to 560 ms, lamps already on) | 4.30 s | **3.93 to 5.69 s** | 2 to 6 s, starts within 1 s |
| Start-up blanking of the red light | 512 clocks | 8.4 s | **7.7 to 10.8 s** | FAQ 387: IR155 ready after 2 s, iso175 after 5 s |

## BMS and IMD inputs (supervised wires)

A resistor at the far end of the wire makes the healthy level a middle voltage. Both a broken wire and a short to 0 V or 12 V then read as a fault.

| Input | Healthy | Window on the board | Open wire | Short to 0 V | Short to 12 V |
|---|---|---|---|---|---|
| BMS: Orion output, 2.2 k in the plug at the Orion, 2.2 k to 5 V here | 2.5 V (1.96 to 3.07 V with 50 ohm of switch and +-0.5 V between grounds) | 1.50 to 3.50 V | 5 V, fault | 0 V, fault | above 5 V, fault |
| IMD: OKHS, 1.0 k in the plug at the IMD, 1.2 k to 0 V here (2.2 k together, as Bender asks) | 42 to 55 % of the 12 V supply (9 to 16 V, output up to 2 V below it) | 25 to 77 % of the 12 V supply | 0 V, fault | 0 V, fault | 100 %, fault |

## Relay coils and supply

- G2RL-1A-E DC12 pulls in at 8.4 V or less with a 23 C coil. With 85 C air and the coil's own 40 K it needs 11.8 V, at 50 C air 10.6 V. The relays may not re-arm on a flat battery in high heat: safe side.
- Coil current 35 mA at 12.6 V, six coils 210 mA and 2.6 W.
- A regulator shorted from input to output: 100 ohm feeds a 5.6 V, 1.5 W Zener diode with 88 mA. Zener 0.51 W, resistor 0.77 W (1 W part), 5 V rail at most 5.88 + 0.05 V, below the 6 V limit of the comparators.
- Lowest battery voltage for the logic: 5.1 V + 0.5 V dropout + 100 ohm x 15 mA + 0.1 V = 7.2 V.
