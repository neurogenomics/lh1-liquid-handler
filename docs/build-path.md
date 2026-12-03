# The build path

This is the order in which LH-1 would be built and tested. It replaces the earlier roadmap. Nothing on this page has been built or measured.

![Diagram of the build path: Stage 0 pipette test stand, then Stage 1 moving liquid, Stage 2 an unattended procedure, then Stages 3 to 7; paper work runs alongside Stage 0, an optional bought-router branch sits beside Stage 1, and automatic tool exchange is shown as deferred](img/build_path.svg)

## How to read this page

Each stage says what you physically build, what it proves, the pass figure, the stop rule, the cost, the owner and the files to open.

- **Pass figures are proposed.** Every one of them is *proposed, to be agreed by the builders before the stage starts*. None has been tried. If a builder argues one is too strict or too loose, that argument is welcome before the stage starts and unwelcome after it.
- **A stage passes or it does not.** The next stage starts only when the one before has passed. If it fails, the stop rule says what to try next. We would rather stop early than build a frame around a pipette that does not work.
- **Cost:** not yet known for every stage. Nothing has been costed against current prices.
- **Owner:** open for every stage. Volunteers wanted.
- Words in the [glossary](glossary.md) are linked the first time they appear.

## Stage 0: the pipette test stand

**What you build.** One vertical axis carrying one eight-channel pipette in its cradle, the plunger pusher (a small motorised linear actuator that presses the plunger), [load cells](glossary.md#load-cell) under the [tip rack](glossary.md#tip-rack) and the tip stripper, and a lab balance. There is no [gantry](glossary.md#gantry). This is the bench rig already drawn in the repository ([description](bench-rig.md)). It needs one addition that is not yet drawn: a fixture under the tip rack that sets a sideways offset (0 to 1 mm, in both directions) and a tilt between the pipette head and the rack.

**What it measures, in order of importance:**

1. **Eight-tip seating.** How often all eight tips seat, against sideways offset from 0 to 1 mm and against head tilt, with the force logged on every pick. This is done for two or three tip families, including at least one [lip-seal](glossary.md#lip-seal-tip) type. After each pick, each channel is checked for a seal, and then for a clean ejection.
2. **Volume per channel**, by weight ([gravimetric](glossary.md#gravimetric-test)), at three volumes across the pipette's range.
3. **Plunger force** through the stroke.
4. **All of the above again after 1,000 pick-up and eject cycles**, to see wear.

**Proposed pass figures** (proposed, to be agreed by the builders before the stage starts):

- all eight tips seated and sealed in at least 999 of 1,000 picks at the nominal position;
- a seating window of at least ±0.5 mm: every pick inside it succeeds;
- per-channel error and [CV](glossary.md#cv-coefficient-of-variation) no worse than twice the pipette maker's own specification, after calibration;
- 1,000 of 1,000 ejections clean;
- less than 1 % drift in volume after 1,000 cycles.

**Stop rule.** If a pressed hand pipette fails these, try lip-seal tips and a [floating head](glossary.md#floating-head) (one on springs, so the force is capped and the nozzles can find the tips) on the same stand. If that fails too, test a bought robot pipette head on the stand. We will not design our own piston: home-made pistons and syringes do well at tens of microlitres and poorly at one (for example a CV of 11 % at 1 µL in [BioCloneBot](https://pmc.ncbi.nlm.nih.gov/articles/PMC10955647)), and the pipette makers have already solved the seal. More in [pipetting](pipetting.md).

**What it decides.**

- Which tip family the machine uses.
- Whether pressed hand pipettes are good enough at all.
- How stiff any gantry has to be. The rule: at the measured seating force, the sideways bend at the nozzle must stay well inside the measured seating window. The [gantry page](gantry.md) explains why.
- Where the design's 0.5 mm sideways limit should really be. At present it is a number nobody derived.

**Cost:** not yet known. **Owner:** open, volunteer wanted.

**Files to open.**

- [Bench rig description](bench-rig.md)
- CAD folder: [cad/lh1/bench_rig/](https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/bench_rig); assembly: [br1_assembly.step](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/bench_rig/out/br1_assembly.step); parts: [BR1_parts_list.csv](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/bench_rig/out/BR1_parts_list.csv)
- Wiring and electrical parts: [bench_rig_wiring.csv](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/electronics/lh1/bench_rig_wiring.csv), [bench_rig_bom.csv](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/electronics/lh1/bench_rig_bom.csv)
- Firmware: [bench_rig.cfg](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/firmware/lh1/bench_rig.cfg)

The bench rig description also lists tests for the automatic tool exchange (CT-0a, CT-0b, CT-1 and others). Those are deferred along with the exchange (see the end of this page). Stage 0 needs only the pipetting tests.

### In parallel, on paper

While the stand is being built, four pieces of paper work can go ahead. None needs hardware.

1. **Redraw the gantry short.** Bring the beam down, with about 150 mm of vertical travel instead of 345 mm. The tall beam exists only to clear a tool dock that the first stages do not have. Then recalculate the stiffness.
2. **Cost the parts for Stages 0 and 1** from current suppliers.
3. **A tolerance stack-up for the nozzle.** Add up everything that moves the nozzle away from the tip: gantry bend, belt stretch, deck flatness, labware tolerance, wear of the pipette's tip cones. That sum decides whether belts are good enough or the axes need screws.
4. **Arrange a competent review of the mains wiring and the interlocks** (the door switch and emergency stop that cut motor power). See [safety](safety.md).

## Stage 1: move liquid

**What you build.** One eight-channel head over five fixed deck places: a tip rack, a reservoir, two 96-well plates and a tip waste chute.

- **The default** is LH-1's own frame with the short gantry from the paper work above. The CAD in the repository today is the *tall* version ([cad/lh1/machine_family/out/MVP/](https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/machine_family/out/MVP)). The short redraw is the next CAD task.
- The pipette is held by a hand-tightened clamp, not an automatic latch. Changing it means loosening one screw.

![Render of the Stage 1 deck seen from above, with places labelled: p300 tips at G3, tip waste at B1, plate 1 at B2, plate 2 at B4, the reservoir at F2, and blank plates everywhere else](img/renders/2_MVP_deck_top_labelled.jpg)

*A render of the design's deck for this stage, seen from above. The green places are blank covers. Not built.*

**Optional shortcut: a bought router.** This is a branch, not a stage. If Stage 0 has passed, and the short gantry is not yet redrawn and checked, the same head could be mounted on a bought hobby CNC router: one with linear rails, ball screws and a fixed bed. Public prices for such routers ran from about USD 1,400 to 3,800 in 2026 (approximate; taken from retailer pages through search summaries, for example the [Shapeoko 5 Pro](https://shop.carbide3d.com/)). Be clear about what is unknown:

- Nobody has built a liquid handler on a hobby router that we could find ([landscape](landscape.md)).
- It must push at least 180 N downward with the reaction about 100 mm in front of its rails, and hold the nozzle within 0.4 mm sideways while it does. That is untested.
- One router maker's own deflection test, seen only through a search summary, implies a stiffness of about 125-205 N/mm ([Sienci LongMill MK2](https://sienci.com/2022/09/09/stiffness-and-deflection-testing-on-the-longmill-mk2/)). At 150 N that would be roughly 0.7-1.2 mm of bend (our arithmetic), more than the design allows. A router with rails and ball screws may be stiffer. Nobody knows until it is measured.
- It would carry about 7.3 kg on its moving axis (calculated, for this head), need about 150 mm of vertical travel, and its vertical axis must not drop when the power is off.
- It has no enclosure or door interlock, so it would need guarding added.

And if a router carries the head acceptably, LH-1's own frame may not be justified for this stage. We would want to know that.

**Not a desktop 3D printer, and not a printer-derived tool changer**, for the eight-tip head. The reasons are on the [alternatives page](alternatives.md). That page also says when a printer *is* the right answer.

**Proposed pass figures** (proposed, to be agreed by the builders before the stage starts):

- a full 96-well plate filled from the reservoir, with every well inside an agreed tolerance, checked by dye absorbance or by weight;
- 20 racks of tips (1,920 tips) with no seating failure and no crash;
- sideways bend at the nozzle under the seating force measured in Stage 0 no more than half the seating window measured in Stage 0 (measured on the built gantry with a dial gauge under a known load);
- returning to the same position, the tip lands within 0.1 mm over 100 returns.

The design files also carry an earlier acceptance test for this machine (weighed transfers of 8 x 100 µL and 8 x 30 µL with per-channel mean within 2 % and CV within 1.5 %, a serial dilution, 200 pick-up and eject cycles, 20 re-clamps of the tool within 0.10 mm). It is in [mvp_notes.txt](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/MVP/mvp_notes.txt) and is worth reading alongside the figures above. Its accuracy targets were borrowed from the pipette standard ([ISO 8655](glossary.md#iso-8655)) and assumed for this machine.

**Stop rule.** If the bend or the repeatability fails on LH-1's own gantry, fix the gantry before adding anything else.

**Cost:** not yet known. **Owner:** open, volunteer wanted.

**Files to open** (tall version, until the redraw):

- [The MVP build guide](mvp.md): what it is, assembly order, commissioning checks
- Assembly: [machine_MVP_assembly.step](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/MVP/machine_MVP_assembly.step); parts list: [parts_MVP.csv](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/MVP/parts_MVP.csv); notes: [mvp_notes.txt](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/MVP/mvp_notes.txt)
- Electrics: [electronics/lh1/out/mvp/](https://github.com/neurogenomics/lh1-liquid-handler/tree/main/electronics/lh1/out/mvp)
- Firmware: [printer_MVP.cfg](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/firmware/lh1/printer_MVP.cfg), [lh1_profile_MVP.cfg](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/firmware/lh1/lh1_profile_MVP.cfg)
- Deck map: [deck_map_MVP.svg](img/deck_map_MVP.svg)

## Stage 2: run a real procedure unattended

**What you build.** Mostly software, which is why it is its own stage.

- **Deck definitions**: where each place is, what labware sits on it, how deep the tips may go.
- **Tip-failure detection.** The pipettes sense nothing: there is no pressure or [liquid-level sensing](glossary.md#liquid-level-sensing). A missed or dropped tip must be caught by the tip check, a [through-beam light gate](glossary.md#tip-gate) at the tip waste that the tips pass through. The gate is designed but has never been switched on.
- **Error recovery**: what the machine does when a check fails, and how a person resumes the run.
- **A log** of every action and every check.

Then one real multi-step plate procedure (for example a serial dilution followed by reagent additions, or a bead clean-up once Stage 5's magnet exists) is run end to end and compared with the same procedure done by hand. The person's time is measured both ways, hands-on minutes as well as hours on the clock.

Why measure the person's time? A machine can take longer on the clock than a person and still be worth having, if it runs unattended while the person does something else. Our planning simulations could not settle this. Their estimate of the hands-on time by hand turned out several times too low once the steps were counted, and the machine's own time depended on cautious speed limits nobody has tested. Stage 2 is where the question gets a measured answer.

**Proposed pass figure** (proposed, to be agreed by the builders before the stage starts): five consecutive unattended runs with no undetected error.

**Cost:** not yet known. **Owner:** open, volunteer wanted.

**Files to open.** The run software does not exist yet. The firmware's safety macros and their test cases are a starting point: [guard_cases_MVP.yaml](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/electronics/lh1/guard_cases_MVP.yaml), [fw_render_check.py](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/electronics/lh1/fw_render_check.py). Whether to write the run software on [PyLabRobot](glossary.md#pylabrobot), as the [Duke machine](https://www.biorxiv.org/content/10.64898/2026.03.02.709168v1.full-text) does, is an open choice.

## Stage 3: a second carriage with a single-channel pipette

**What you build.** A second vertical axis on the same beam, carrying a single-channel 0.5-10 µL pipette, plus a rack for small tips and a rack for small tubes. Two pipettes, each fixed on its own carriage, is the plan of record. Swapping pipettes by hand stays possible.

**Proposed pass figures** (proposed, to be agreed by the builders before the stage starts; taken from the design's own stage tests): both carriages run the Stage 1 programme interleaved for 4 hours with no trip of the collision guard; the single channel weighed at 1, 5 and 10 µL.

**Known issue.** In the current design, the flat cable to the second carriage carries the plunger-pusher current at 99 % of its contact rating (calculated). It needs a better cable or a lower current.

**Cost:** not yet known. **Owner:** open, volunteer wanted. **Files:** [cad/lh1/head_l/](https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/head_l) (carriages, cradles, tool plates).

## Stage 4: plate gripper and lids

**What you build.** A gripper on its own vertical axis that moves plates between places and lifts lids, so a run can pass plates along without a person.

**Proposed pass figures** (proposed, to be agreed by the builders before the stage starts): 500 plate moves and 200 lid lifts with no drop; the grip force measured at the firmware's motor current (the design has no figure for it).

**Known issue.** In the CAD, the open gripper fingers are 84 mm apart on their inner faces, less than the 85.48 mm width of a standard plate. So the check that reports no collisions cannot be modelling the open gripper. This has not been rechecked.

**Cost:** not yet known. **Owner:** open, volunteer wanted. **Files:** [cad/lh1/head/](https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/head) (gripper force), [cad/lh1/head_l/](https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/head_l).

## Stage 5: deck modules, one at a time

**What you build.** Each module drops into a standard deck place. Add them in this order, and pass each before the next:

1. **Magnet block** (passive; the gripper moves the plate onto it) for bead clean-ups.
2. **Heater-shaker** (bought; no model has been chosen).
3. **Cold block** (a Peltier-cooled block that holds tubes at a set temperature).
4. **Thermocycler** (home-built, two places wide, with a sliding heated lid). Its lid clamp currently fails the design's own force margin: 1.27 against a rule of 1.5 (calculated). Its heating rate depends on a thin-walled block nobody has yet found to buy.

**Proposed pass figures** (proposed, to be agreed by the builders before the stage starts; from the design's own stage tests): for each module, its own test (set temperature held; beads captured; a plate shaken without spilling), and the deck clearance checks rerun with that module in place. For the thermocycler: the lid clamp force measured on a test rig, block temperature uniformity, and proof that the lid cannot move unless every pipette is up.

**Safety note.** A heater-shaker brings its own mains supply, heater and motor inside the enclosure. If flammable solvents are ever used on the deck, it has to be included in the assessment of ignition sources.

**Cost:** not yet known. **Owner:** open, volunteer wanted. **Files:** [cad/lh1/deck_modules/](https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/deck_modules), [cad/lh1/deck_k/](https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/deck_k), [cad/lh1/thermocycler/](https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/thermocycler).

## Stage 6: cameras, tip supply towers and tip parking

**What you build.** A camera on the head that checks each deck place, a camera at the tip gate, towers on a side shelf that refill the tip racks (moved by the gripper), and a comb where a set of eight tips can be put down and picked up again later.

**Proposed pass figures** (proposed, to be agreed by the builders before the stage starts; from the design's own stage tests): 500 park-and-re-pick cycles with real tips in the comb, with no strike and no tip left behind; each deck place re-measured by camera within 0.3 mm of the CAD position.

**Known issues.** The parking comb passes its own tolerance check by a factor of only 1.04, and only if its plates are cut to a scanned nozzle row. No planned procedure uses parking yet. It may not be worth building.

**Cost:** not yet known. **Owner:** open, volunteer wanted. **Files:** [cad/lh1/deck_k/](https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/deck_k) (tip gate camera), [5_S_tip_parking.jpg](img/renders/5_S_tip_parking.jpg) (a render).

## Stage 7: larger sizes

**What you build.** Size M adds one row of deck places in depth, size L two. Width and height do not change: they are built at full size from the start, because a longer beam would bend and twist more.

**Proposed pass figure** (proposed, to be agreed by the builders before the stage starts): the machine recommissioned after each upgrade, following the kit's own steps.

**Known issue.** The M and L layouts still carry an older parking comb that the design has since replaced.

**Cost:** not yet known. **Owner:** open, volunteer wanted. **Files:** [kits.json](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/kits.json), [kit_S_to_M.csv](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/kit_S_to_M.csv), [kit_M_to_L.csv](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/kit_M_to_L.csv), [outputs for S, M and L](https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/machine_family/out).

## Deferred, not numbered: automatic tool exchange

The full design has an eight-bay dock behind the deck, where the machine would put down one pipette and pick up another by itself. It failed two independent design checks:

1. In the first design, the machine could not open its own latch. The springs went solid before the latch opened, and opening it needed over 1.5 kN against about 162 N available from the vertical axis (calculated).
2. In the redesign, the dock bar and the carriage must stay aligned to about 0.2 mm through the whole exchange. And the latch pulls the tool up through a one-sided wedge, which pushes it sideways about as hard as it pulls it up: about twice what the [kinematic coupling](glossary.md#kinematic-coupling) can resist (calculated). With that sideways push, the coupling's position is set by friction, and its promised repeatability has no basis.

So, until an exchange is proven on the test stand, **pipettes are changed by hand.** The clamp has one screw: support the tool, loosen the screw two turns, pull the fork forward, lower the tool out, and reverse to fit. We estimate about a minute.

If automatic exchange comes back, it will be by adopting the twist-lock kinematic coupling that open tool-changing machines already use ([Jubilee](https://github.com/machineagency/jubilee), and [Pipettin' bot](https://gitlab.com/open-la/pipettin-bot), which is compatible with it), tested on the stand first. An earlier study in this project judged such couplings too weak for ejecting tips through the pipette's own button. No maker figure settles that, so the stand would test it, and tips could be stripped against a fixed post so the ejection force never passes through the coupling.

The design's own exchange tests, kept for that day: latch release and re-latch forces measured on the rig; coupling repeatability within 0.10 mm at the nozzle over 500 exchanges; 20 exchanges per carriage per bay. Details in [open problems](open-problems.md) and the [tool-exchange drawing](img/tool_exchange_sequence.svg).

## What is missing from this plan

These gaps are known and not yet filled:

- **A named owner for each stage.**
- **Cost and build time for each stage.**
- **A plan for recalibrating and servicing the pipettes.** A hand pipette needs routine testing under its standard ([ISO 8655](glossary.md#iso-8655)), and nobody has measured how a pipette pressed by a robot wears or drifts.
- **Whether a 30-300 µL eight-channel pipette covers the small additions real procedures need.** If it does not, the first machine needs a second, smaller pipette. One note in the design records also says the eight-channel model on sale may be 50-300 µL rather than 30-300 µL; that needs checking before anything is bought.

## Reference

- [Bench rig](bench-rig.md), [MVP build guide](mvp.md), [open problems](open-problems.md), [safety](safety.md)
- [Why each part is as it is](why-this-design.md), [the gantry question](gantry.md), [alternatives](alternatives.md)
- The design's own stage list, with its older numbering: [roadmap.json](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/MVP/roadmap.json)
