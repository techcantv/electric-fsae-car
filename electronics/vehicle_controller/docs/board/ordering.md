# FSAE EV vehicle controller and dash board: ordering guide

Board rev A · JLCPCB (Standard FR-4, multilayer) · profile `jlcpcb-4l` read 2026-10-14 · generated 2026-12-28

Every setting the quote form asks for, from the board, the manufacturer profile and the cost estimate. The *source* column says where a value came from: `board` was read from the board file, `dfm` from the DFM report, `cost` from the cost step, `product` is `[product]` in studio.toml, `step` was set on a step there, `profile` is the manufacturer's default for this service, `default` is the usual order option and worth a second look.

## Settings

| Setting | Value | Source |
|---|---|---|
| Layers | 4 | board |
| Dimensions (mm) | 120 x 100 | board |
| PCB thickness (mm) | 1.6 | board |
| Base material | FR-4 | profile |
| Surface finish | HASL (lead-free) | profile |
| Outer copper weight (oz) | 1 | default |
| Inner copper weight (oz) | 0.5 | default |
| Solder mask colour | green | profile |
| Silkscreen colour | white | profile |
| Via covering | Epoxy filled & capped | dfm |
| Impedance control / stackup | Yes: JLC04161H-7628 | board |
| Min track / space (mm) | 0.09 / 0.09, board minimum 0.15 mm; DFM high = 0 | profile |
| Min hole size (mm) | 0.15, board minimum 0.3 mm | profile |
| Delivery format | Single PCB (no panel) | default |
| Mark on PCB (order number) | Specify a location (free): the fab's order number goes where the board's silkscreen says, else remove it | default |
| Gold fingers / castellated holes | No | default |
| Assembly | JLCPCB: top side, 331 placed parts (952 SMT joints, 0 THT joints) | cost |

## Quantities

| Boards | PCB | Assembly | Parts | Total | Per board |
|---|---|---|---|---|---|
| 10 | $50.78 | $161.07 | $456.23 | $668.08 | **$66.81** |
| 50 | $109.96 | $246.60 | $1,977.10 | $2,333.66 | **$46.67** |
| 100 | $170.38 | $311.07 | $3,685.84 | $4,167.29 | **$41.67** |

USD before shipping and tax, from the cost step (prices read 2026-10-14). The first quantity is the prototype run.

## Files

| What | Path | Where it goes |
|---|---|---|
| Gerbers and drill files (one zip) | `manufacturing/vehicle_controller_gerbers.zip` | PCB quote: 'Add gerber file' |
| Assembly BOM (JLCPCB columns) | `manufacturing/jlc_bom.csv` | Assembly: 'Add BOM file' |
| Pick-and-place (CPL) with rotation corrections | `manufacturing/jlc_cpl.csv` | Assembly: 'Add CPL file' |
| Hand-solder list (not uploaded: parts you place yourself) | `manufacturing/hand_solder.csv` | print it |
| Renders (compare with the fab's assembly preview) | `manufacturing/renders/` | no |

The release step writes these into `manufacturing/`; before a release they are in the build's `manufacturing/` folder under the same names.

## Checklist

- [ ] **DRC green**: the drc step passed: 0 errors, 0 unconnected, 0 parity mismatches
- [ ] **DFM high = 0**: the dfm step against this manufacturer's profile reports no High finding (Medium ones reviewed or waived with a note)
- [ ] **DFA stock checked**: the dfa step found every assembled part in stock at the order quantity; extended parts accepted or swapped
- [ ] **CPL rotations reviewed**: every polarised part (diodes, LEDs, ICs, connectors) checked on the fab's assembly preview against renders/
- [ ] **Hand-solder list printed**: hand_solder.csv and the parts for it ordered (through-hole connectors, parts the fab does not stock)
- [ ] **Release package built**: release/rev-X/ exists, MANIFEST.sha256 verifies, the zip is what you upload
- [ ] **Quantities match**: the quantity on the quote matches [product] quantities for this phase (the first is the prototype run)

## After ordering

1. Save the quote (PDF or screenshot) and the order number next to the package: release/rev-X/01_fabrication/.
2. Answer the fab's engineering questions from the DFM report (studio/dfm.json): most are about silkscreen over pads, tented vias and missing fiducials, and the report says what was waived and why.
3. Record the order as an ECO note when a setting differed from this guide (python3 -m npi.release eco), so the next revision's guide starts from what was really built.
4. While the boards are in production: print the hand-solder list, prepare the bring-up plan from studio/testpoints.csv, and set every requirement with verify = "test" to be measured at bring-up.
5. On arrival: compare one bare board with the renders, measure the rails at the test points before fitting the hand-soldered parts, then fill in requirements.toml's measured values.

`quote.json` next to this file holds the same settings as one flat object (`form`), the quantities and the estimate, for a browser helper that fills the quote form.
