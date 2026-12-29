# test/prodtest/

The production test of FSAE EV vehicle controller rev A: `prodtest.py` (generated once by `npi.test.prodtest` from `test/bringup.json`,
then yours), `results.jsonl` (one line per unit tested), `label_sample.svg` (the 50 x 25 mm label layout).

    python3 prodtest.py --transport manual          # operator types the values
    python3 prodtest.py --transport serial --port /dev/ttyUSB0
    python3 prodtest.py --label fsae_ev_vehicle_controller-A-2653-0001        # the label of a unit
    python3 -m npi.test.prodtest yield results.jsonl

A unit passes only when every step was judged and passed. Skipped steps, and readings without limits that nobody judged,
make it INCOMPLETE (exit code 2): give those steps limits in STEPS or judge them in the test function.

When the bring-up plan changes, the `prodtest` step writes `prodtest.generated.py` next to your script; merge the
new or changed tests by hand and delete it.
