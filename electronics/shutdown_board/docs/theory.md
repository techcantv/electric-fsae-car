**BSPD.** Two channels work side by side. Each has a pressure comparator, a current comparator for both directions, a gate, a timer and a latch with its own relay. The pressure comparators share one line, so either brake circuit counts for both channels. When braking and current are there together, a 1 M resistor fills 400 nF; at 66 % of the 5 V, after 0.43 s, the comparator clears the latch. Threshold and capacitor follow the same 5 V, so the supply does not matter. Channel A reads the 75 A output of the sensor, channel B the 500 A output.

**Sensor wires.** Eight comparators watch the four signals for values no healthy sensor can give. The 75 A output of the LEM stops at 4.70 to 4.80 V above its range; the limit for a broken wire is 4.90 V, so a high current is not taken for a fault. Sensor supplies come from trackers that survive a short to the battery.

**BMS and IMD.** A resistor in the far plug makes the healthy signal a middle voltage. Two comparators accept only that. A fault clears the latch at once and also pulls down the second relay directly.

**Latches.** A 74HC74 flip-flop per relay pair. It is cleared by a fault and at power-up, and set by the rising edge that comes when the reset button is let go. A second flip-flop remembers the fault for the lamps.

**Lamps.** A 74HC4060 runs at about 60 Hz. Divided by 16 it gives the flash, after 256 clocks it ends the lamp check, after 512 it lets the red light work. A four channel protected switch drives the lamps.

**Supplies.** BSPD, IMD, BMS and lamps each have their own 5 V regulator, fed through 100 ohm and held by a Zener diode.
