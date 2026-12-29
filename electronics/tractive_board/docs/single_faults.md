# Single faults

What happens when one thing fails, and who notices. "Simulated" = a case in `calc/sequence_sim.py`. "Off" = both isolation relays open and discharge on, until the shutdown circuit has been cycled.

| Fault | What happens | Who notices |
|---|---|---|
| **Plus relay welded**, auxiliary contacts wired | Next start is refused: minus relay stays open (simulated) | STOP light, RUN stays low |
| **Plus relay welded**, relays without auxiliary contacts (JP1) | **Not found.** Next start: about 2900 A through the minus relay, which may weld too (simulated) | nobody. Check the open relays with a meter regularly |
| **Minus relay welded** | One pole still opens, no voltage outside. Next start refused if the auxiliary contacts are wired | as above |
| **Both welded** | High voltage stays. Discharge resistor 31 W without limit (rated 100 W) | indicator, Ready to Move light, VEH_OUT does not fall |
| Precharge relay K1 stuck open, or resistor or its wire open | Voltage does not rise, off after 5.5 s | STOP |
| Precharge relay K1 welded | Vehicle plus joined to pack plus through 47 ohm. No voltage outside: the minus relay is open | **nobody**; at the insulation test only |
| Discharge relay K2 stuck closed | Precharge stops at 88 %, off after 5.5 s (simulated); resistor 27 W meanwhile | STOP |
| Discharge relay stuck open, resistor or wire open | Capacitors stay charged after shutdown; only the lights draw (10 mA) | indicator stays on, VEH_OUT falls slowly. The vehicle controller should warn above 60 V after 5 s |
| Short on the vehicle side at start | 2.1 A at most through the resistor, off after 5.5 s (simulated) | STOP |
| Short on the vehicle side while driving | Pack fuse | |
| **Shutdown circuit lost** (switch, wire, F5) | All coils off, relays open in 12 ms | |
| **12 V of the car lost** (master switch, wire, F6), shutdown circuit still there | Measurement reads zero: off within 0.2 s (simulated). Ready to Move light dark, CAN silent. Discharge and the voltage indicator still work | VEH_OUT, ST_RUN |
| Plus relay's coil wire off at start | K1 lets go, voltage sinks, off after 0.1 to 3 s (simulated) | STOP |
| Coil wire of either isolation relay breaks while driving | Voltage falls under load, off within 0.2 s (simulated) | STOP |
| Coil output shorted to ground | Switch limits to 5 A and cools itself; that relay stays open | STOP or F5 |
| Switch U16 shorted (plus relay closes at once) | **Not prevented:** inrush as with a welded relay (simulated). The relays still open with the shutdown circuit | nobody |
| Pack sense fuse F2 or wire off | Reads zero: no start, or off within 0.2 s (simulated) | STOP |
| Vehicle sense fuse F3, F4 or wire off | Same. **F3 or F4 blown also darkens the voltage indicator and the Ready to Move light** | both lights dark while VEH_OUT is zero and the pack is on: no start is possible either |
| Divider resistor opens | Reads zero or over 115 %: no start, or off (simulated) | STOP |
| Indicator detector fails | Indicator dark or always on; Ready to Move light not affected (own parts) | the two lights disagree |
| Ready to Move detector or optocoupler fails | That light stays dark or keeps flashing; indicator not affected | the lamp check only proves the lamps |
| One Ready to Move lamp shorted | Its switch limits, the other lamp keeps flashing | lamp check |
| Outside indicator lamp or its wire off | The three LEDs on the board still light | look |
| Throttle wire or 5 V lost | 0 V to the controller, which reads it as a wire fault if its limit is set above 0.2 V | controller |
| KEY_EN wire off | Key open, controller off | controller silent on CAN |
| Sevcon minus wire (J8 pin 3) off | CAN side held by 47 k only; throttle reads about a third low | CAN errors |
| Isolator breaks through | High voltage minus meets the chassis | insulation monitor |

A second fault on top of a hidden one (K1 or a relay welded unnoticed) is not covered. Therefore: with the pack disconnected, measure all three relays open before every event.
