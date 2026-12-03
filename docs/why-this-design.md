# Why each part is as it is

This page goes through LH-1 part by part: what each part is, what we chose, the reason the design record gives, the alternative, what other open projects did, how well the choice is justified, and what result would change our mind. It does not defend the design. Then it sets out where LH-1 differs from other open machines, and lists the choices that have no recorded reason at all.

Nothing has been built or measured. Every figure here is **calculated** (hand formulas, CAD, simulation), **assumed**, or **sourced** from a named public page.

## How justified is each choice?

We use four plain labels:

- **Argued with numbers**: the record contains a calculation that supports the choice, and it recomputes.
- **Reasoned but unmeasured**: there is a stated reason, but the numbers that matter are guesses or untested.
- **No reason recorded**: the choice is in the design and nobody wrote down why.
- **Contradicted by a later check**: an independent design check found a fault that the choice has not survived.

| # | Part | Verdict |
|---|---|---|
| 1 | [Overall layout: a gantry over a fixed deck](#1-overall-layout-a-gantry-over-a-fixed-deck) | no reason recorded |
| 2 | [Frame, base and enclosure](#2-frame-base-and-enclosure) | reasoned but unmeasured |
| 3 | [The gantry: beam, rails, belts, motors](#3-the-gantry-beam-rails-belts-motors) | reasoned but unmeasured |
| 4 | [The vertical (Z) axes](#4-the-vertical-z-axes) | argued with numbers |
| 5 | [Two carriages on one beam, and the gripper axis](#5-two-carriages-on-one-beam-and-the-gripper-axis) | argued with numbers, but rests on tool exchange |
| 6 | [Pipetting: bought hand pipettes and a plunger pusher](#6-pipetting-bought-hand-pipettes-and-a-plunger-pusher) | reasoned but unmeasured |
| 7 | [Automatic tool exchange](#7-automatic-tool-exchange) | contradicted by a later check |
| 8 | [The deck and the module standard](#8-the-deck-and-the-module-standard) | reasoned but unmeasured; the pitch has no reason recorded |
| 9 | [Deck modules](#9-deck-modules) | reasoned but unmeasured |
| 10 | [Tips: supply, waste, parking and the tip check](#10-tips-supply-waste-parking-and-the-tip-check) | contradicted by a later check (parking) |
| 11 | [Sensing](#11-sensing) | reasoned but unmeasured |
| 12 | [Electronics and firmware](#12-electronics-and-firmware) | reasoned but unmeasured; Klipper has no reason recorded |
| 13 | [The size family and the first-stage machine](#13-the-size-family-and-the-first-stage-machine) | contradicted by a later check |

"Independent design checks" below means two independent reviews of the full design files, made in November 2026. They read the files and recomputed figures; they did not test hardware.

## Part by part

### 1. Overall layout: a gantry over a fixed deck

**What it is.** A [Cartesian](glossary.md#cartesian-machine) machine, like many 3D printers: a beam rides front to back on two side rails, a carriage runs along the beam, and vertical axes on the carriage hold the pipettes. The plates sit still on a fixed [deck](glossary.md#deck) and the tools come to them.

**What we chose and why.** The record never decides this for the liquid handler itself. The nearest argument is in an earlier concept for moving plates, where a gantry was called the cheapest option because it shares axes with the pipette head and reaches every place by construction. Moving-deck layouts were dismissed in one line because the existing CAD and guarding assumed a fixed deck.

**The alternatives.** A moving bed under a fixed head (as on many desktop printers), a [SCARA](glossary.md#scara) arm, or a jointed robot arm. None was compared for pipetting.

**What other open projects did.** Most own-frame builds are gantries over a fixed deck ([OTTO](https://pmc.ncbi.nlm.nih.gov/articles/PMC7424513/), [Pipettin' bot](https://gitlab.com/open-la/pipettin-bot), the [Duke machine](https://www.biorxiv.org/content/10.64898/2026.03.02.709168v1.full-text)). Printer conversions such as [BioCloneBot](https://pmc.ncbi.nlm.nih.gov/articles/PMC10955647) move the bed, with the plates on it. Some use arms: [OpenLH](https://github.com/idc-milab/openlh) on a bought desk arm, [Sidekick](https://pmc.ncbi.nlm.nih.gov/articles/PMC9168727) on a four-bar arm.

**Verdict: no reason recorded.** A fixed deck is a sensible default for open plates of liquid (nothing sloshes), but it was assumed, not argued.

**What would change our mind.** A comparison showing that an arm or a moving bed gives the same eight-tip seating at a lower cost or a smaller footprint.

### 2. Frame, base and enclosure

**What it is.** A rectangular frame of bought 20 x 40 mm aluminium [T-slot extrusion](glossary.md#t-slot-extrusion), standing on 200 mm feet over a drawer for tip waste, with a control compartment underneath. Aluminium sheet panels and a polycarbonate door enclose it; a coded door sensor and an emergency stop both cut motor power. The first-stage machine is 1,344 x 894 x 1,190 mm and about 114 kg (estimated); size S is about 150 kg (estimated), of which the enclosure is the largest single group, about 43 kg.

**What we chose and why.** Width and height are built at the largest size from the start, so that the machine can grow in depth only (see 13). The enclosure is there because the design requires that opening the door removes motor power: an open frame with only an emergency stop would give less guarding. The panels are the starter's own parts, so fitting them early costs nothing later. The enclosure also limits how much solvent vapour can build up, with an extraction fan.

**The alternatives.** A narrower starter that cannot grow (calculated to be very slightly stiffer, judged not worth it); an open frame with an emergency stop only (rejected for guarding). A steel or welded frame, or other extrusion sizes, were never considered.

**What other open projects did.** Almost all open machines are open frames on V-slot or similar extrusion ([OTTO](https://github.com/DrD-Flo/OTTO), [Pipettin' bot](https://gitlab.com/open-la/pipettin-bot), [MULA](https://pmc.ncbi.nlm.nih.gov/articles/PMC11421249/)). The [Duke machine](https://www.biorxiv.org/content/10.64898/2026.03.02.709168v1.full-text) is fully enclosed, with the wet deck separate from an electronics cabinet, for containment and long unattended runs.

**Verdict: reasoned but unmeasured.** Each dimension traces to a stated cause, but the mass is simply the sum of the parts, and the frame material and section were never compared with anything.

**What would change our mind.** A costed comparison of the enclosure against a lighter guard that still cuts power when opened; a measured frame that is stiff enough with lighter sections.

### 3. The gantry: beam, rails, belts, motors

**What it is.** A 100 x 50 x 5 mm aluminium box-section beam about 1.19 m long, carried at each end on a 20 mm aluminium plate that rides a [linear rail](glossary.md#linear-rail) on each side. The carriage runs on two MGN15 rails on the beam's front face, 40 mm apart. X and Y are driven by [GT2 belts](glossary.md#belt-drive) from [closed-loop stepper motors](glossary.md#closed-loop-stepper). Firmware limits: 300 mm/s and 2 m/s².

**What we chose and why.** A closed box beam because it is about four times stiffer in twist than an open T-slot profile of similar size (calculated); with an open profile, beam twist alone would put about 0.5 mm at the nozzle (estimated). The beam was enlarged from 80 x 40 x 4 mm after the gantry was raised for the tool dock, to win back the stiffness lost to the longer lever. MGN15 rails because they are about 1.5 times stiffer than MGN12 (assumed from the catalogue class). Bought gantry kits were rejected because none was found that carries the full head (about 14 kg) at the speed and accuracy wanted.

**The alternatives.** An open T-slot beam (rejected on twist); the smaller tube with doubled side beams (superseded). Lead screws, [ball screws](glossary.md#ball-screw) or racks on X and Y: never considered.

**What other open projects did.** [OTTO](https://pmc.ncbi.nlm.nih.gov/articles/PMC7424513/) began with belts and moved Y and Z to lead screws because of belt stretch. The [Duke machine](https://www.biorxiv.org/content/10.64898/2026.03.02.709168v1.full-text) uses a ball screw on Y and ball-screw slides on Z. [Pipettin' bot](https://gitlab.com/open-la/pipettin-bot) and [Jubilee](https://github.com/machineagency/jubilee) use belts.

**Verdict: reasoned but unmeasured.** The beam section and the belt-stiffness requirement are argued with hand calculations that recompute. But every joint, block and belt stiffness behind them is an estimate, and belts, closed-loop motors, rail spacing and the speed limits have no stated reason. The stiffness question has [its own page](gantry.md).

**What would change our mind.** A dial-gauge measurement of the built gantry under a known load; a tolerance stack-up showing belt stretch eats the seating window, which would mean screws.

### 4. The vertical (Z) axes

**What it is.** Each carriage moves on its own vertical rail, driven by a motor turning an 8 mm [lead screw](glossary.md#lead-screw) with a 2 mm lead through an anti-backlash nut and a thrust bearing. The screw does not run backwards under load, so a carriage stays put when power is cut. Tip pick-up drives down until a force switch in the cradle trips. Stroke 345 mm.

**What we chose and why.** A self-locking screw so the tools stay up when the power is cut; a ball-screw module would run backwards unless it had a brake. A thrust bearing because an earlier review found the pick-up load going through a small bearing rated about 210 N against a 150-235 N design load. The record calculates the thrust (about 162 N at the usual motor current, about 234 N at a higher one, 306 N at rated current), the motor current window and the margin against back-driving.

**The alternatives.** Bought linear modules (ball-screw ones back-drive); a faster 4 mm lead screw (open, depends on the measured force); a 48 V supply for faster Z (named, not adopted).

**What other open projects did.** [OTTO](https://pmc.ncbi.nlm.nih.gov/articles/PMC7424513/) uses 8 mm lead screws on Z; the [Duke machine](https://www.biorxiv.org/content/10.64898/2026.03.02.709168v1.full-text) uses ball-screw slides.

**Verdict: argued with numbers.** The costs: the 345 mm stroke exists only for the tool dock; the self-locking margin is thin at the lowest assumed friction (one check called the same screw class "only marginally self-locking"); and the slow screw was later calculated to be a large share of a long run's time.

**What would change our mind.** A measured tip force well under 120 N would allow a faster screw. A measured back-drive under vibration would show whether a brake is needed.

### 5. Two carriages on one beam, and the gripper axis

**What it is.** One carriage plate on the beam carries three vertical axes side by side: two identical pipette carriages, 90 mm apart, and a third axis for a plate gripper. The first-stage machine fits only one.

**What we chose and why.** The full design was meant to exchange pipettes automatically. Counting the exchanges in simulated runs gave 37 to 44 per run with one carriage, 35 to 37 with two carriages each tied to one kind of pipette, and 7 to 13 with two carriages that take any pipette (calculated). Because each exchange can fail, fewer exchanges was the deciding argument. The gripper's separate axis is stated with no reason.

**The alternatives.** One carriage with exchange; two carriages tied to tool types; three universal carriages (counted, not pursued); five fixed axes with pipettes swapped by hand (the fallback).

**What other open projects did.** The [Duke machine](https://www.biorxiv.org/content/10.64898/2026.03.02.709168v1.full-text) has two independent vertical axes, one for its pipette head and one for a gripper, to reduce scheduling constraints and keep a fault in one tool from stopping the other. The [OT-2](https://opentrons.com/robots/ot-2) has two pipette mounts.

**Verdict: argued with numbers, but the whole case rests on automatic exchange working**, and exchange is now deferred (see 7). The plan of record is two fixed pipettes on two carriages. A check also found that, in the CAD, the open gripper fingers are narrower than a standard plate.

**What would change our mind.** If two fixed pipettes cover the real procedures, the "identical carriages" requirement goes away and the head can be simpler and lighter.

### 6. Pipetting: bought hand pipettes and a plunger pusher

**What it is.** Each pipetting tool is an ordinary bought hand pipette, single or eight-channel, clamped in a machined aluminium cradle. Its volume dial stays at maximum. A small motorised linear actuator (the pusher) presses the plunger in partial strokes to set the volume. Tips come off by driving the tool up past its top so a fixed finger presses the pipette's own ejector button.

**What we chose and why.** "Do not build the piston; drive factory-made pipettes." Several open builds do this, and the pipettes are calibrated, serviceable and on sale. Disposable tips prevent carry-over from one sample to the next. The cradles are machined, not printed, because they carry the pick-up force. The pusher sits on the carriage and the tools are passive, so no tool needs a connector or its own electronics. The record also says plainly that the pipette makers' accuracy figures do not transfer to a motor pressing the plunger: what this achieves at any volume is unknown until measured.

**The alternatives.** [Positive-displacement](glossary.md#positive-displacement) tips (coupling them is unpublished); syringes or fixed tips with washing (washing does not remove all carry-over); a home-made piston (good above about 20 µL, poor below 5 µL in one open build); an electronic pipette driven over USB (rests on community drivers with no accuracy data); a bought robot pipetting module with pressure sensing (planned for later; priced only on quotation).

**What other open projects did.** Pressed hand pipettes: [OT-One](https://github.com/Opentrons/otone_hardware), [OTTO](https://pmc.ncbi.nlm.nih.gov/articles/PMC7424513/), [Pipettin' bot](https://gitlab.com/open-la/pipettin-bot). Syringes: [BioCloneBot](https://pmc.ncbi.nlm.nih.gov/articles/PMC10955647), [MULA](https://pmc.ncbi.nlm.nih.gov/articles/PMC11421249/). A bought robot pipette: [Science Jubilee](https://github.com/machineagency/science-jubilee). Pneumatic valves: the [Duke machine](https://www.biorxiv.org/content/10.64898/2026.03.02.709168v1.full-text). More on the [pipetting page](pipetting.md).

**Verdict: reasoned but unmeasured.** The choice of bought pipettes over a home-made piston is argued from published builds. But the accuracy of partial strokes, the eight-tip pick-up force (120 N assumed, possibly several times that) and the eject force are all unmeasured. A check also found that the pusher's own force figure had been back-calculated from the very curve it was checked against.

**What would change our mind.** Stage 0. If pressed hand pipettes fail its pass figures, even with lip-seal tips and a sprung head, we move to a bought robot pipette head.

### 7. Automatic tool exchange

**What it is.** Each tool plate carries three bought steel balls and a pull stud; the carriage carries three hardened vee seats. Together these make a [kinematic coupling](glossary.md#kinematic-coupling), which locates a part in exactly one position every time. A spring latch on the carriage pulls the stud up to seat the balls. Spare tools wait in an eight-bay dock behind the deck, where a motorised bar opens the latch.

**What we chose and why.** The head could carry four fixed pipettes and still lacked half the normal sizes, so the design chose to put pipettes down and pick others up. Tip ejection needs a large holding force, so the coupling was made strong: the record calculates the preload needed and judged the twist-lock couplings of printer tool changers too weak for it.

**The alternatives.** Printer tool changers and magnetic docks (judged too weak); a bought industrial manual changer (manual, short life); a pneumatic changer (needs air); fixed pipettes swapped by hand (the fallback, now the plan).

**What other open projects did.** [Jubilee](https://github.com/machineagency/jubilee), [Science Jubilee](https://github.com/machineagency/science-jubilee) and [Pipettin' bot](https://gitlab.com/open-la/pipettin-bot) change tools automatically with twist-lock kinematic couplings. None publishes a measured repeatability for its own coupling. [OTTO](https://pmc.ncbi.nlm.nih.gov/articles/PMC7424513/) and [EvoBot](https://www.mdpi.com/2076-3417/10/3/814/htm) swap tools by hand. The Duke machine avoids exchange with two fixed tools.

**Verdict: contradicted by a later check.** The need for a strong, fail-safe coupling is well argued. But the first check found the machine could not open its own latch (over 1.5 kN needed against about 162 N available, calculated). The redesign needs the dock bar held within about 0.2 mm of the carriage through the exchange, and its latch pushes the tool sideways about as hard as it pulls it up. The lighter head promised as a benefit came out heavier. Exchange is deferred ([build path](build-path.md)).

**What would change our mind.** An exchange that runs 1,000 times on the test stand with the coupling repeating within 0.10 mm at the nozzle. If it comes back, it will be by adopting the existing open twist-lock coupling, with tips stripped on a fixed post so the ejection force never passes through it.

### 8. The deck and the module standard

**What it is.** An aluminium deck plate with a window at each place. Each place is closed by a 130 x 108 x 5 mm insert located by two dowels and four screws; plain inserts hold labware, module inserts carry a body hanging below. Places come in height classes, and module places have a keyed connector with 24 V, USB and two safety lines. Places are 132 mm apart in X and 110 mm in Y.

**What we chose and why.** A standard interface so that adding a module means fitting a part, not redesigning the machine. USB because nearly every bought module speaks it, and not [CAN](glossary.md#can-bus) because bought modules do not and the firmware cannot accept a board plugged in while running. Connectors only at module places, because commercial decks wire only some of their slots. The pitch itself was inherited unchanged from the first revision, with only the remark that the X pitch "can be tight" because the gripper closes along Y.

**The alternatives.** A connector at every place (judged over-design); CAN for modules (rejected). Other pitches, or a grid matching commercial decks: never considered.

**What other open projects did.** The [OT-2](https://opentrons.com/robots/ot-2) and [Flex](https://docs.opentrons.com/flex/system-description/specs/) use numbered slots of the standard plate footprint ([SBS](glossary.md#sbs-plate)). The [Duke machine](https://www.biorxiv.org/content/10.64898/2026.03.02.709168v1.full-text) uses sheet-metal deck plates with a hole pattern and swappable interface plates. [Science Jubilee](https://github.com/machineagency/science-jubilee) holds up to six plates in a plastic mask.

**Verdict: reasoned but unmeasured** for the interface; **no reason recorded** for the 132 x 110 mm pitch.

**What would change our mind.** A layout showing that a commercial-compatible slot grid fits the same plates in less depth, or lets people reuse existing deck accessories.

### 9. Deck modules

**What it is.** A home-built thermocycler (two places wide, Peltier block, sliding heated lid, bought controller); a passive magnet block, onto which the gripper moves plates; a bought heater-shaker; [Peltier](glossary.md#peltier-module)-cooled blocks for tubes and plates. The first-stage machine has none of them.

**What we chose and why.** A home-built thermocycler because bought deck thermocyclers are expensive: the record judged the one it found to cost more than the whole machine, and the Opentrons deck thermocycler lists at [USD 10,230-11,980](https://docs.opentrons.com/flex/modules/thermocycler/) (read in November 2026). Moving the plate to a fixed magnet keeps the mechanism simple and the bead pellet in a repeatable place. A heater-shaker to remove many manual steps of carrying plates off the deck to mix them, assuming orbital shaking can replace the slower mixing those steps used; that assumption is untested. Cold blocks hold tubes that arrive cold.

**The alternatives.** A bought thermocycler (cost); a motorised magnet lift (kept as an option); a shaker without temperature control (does not reach the needed range); pipette mixing in place of shaking (the fallback).

**What other open projects did.** [Pipettin' bot](https://gitlab.com/open-la/pipettin-bot) offers a gripper, a thermal block, a centrifuge and a shaker. The [Duke machine](https://www.biorxiv.org/content/10.64898/2026.03.02.709168v1.full-text) carries a plate reader and a tip washer.

**Verdict: reasoned but unmeasured.** Each module has a purpose and some calculation. The thermocycler's lid clamp fails the design's own force margin (1.27 against 1.5, calculated) and its heating rate depends on a block nobody has found to buy. Nothing is measured.

**What would change our mind.** A bought module at a reasonable price; a measured lid clamp that passes; evidence that orbital shaking does or does not replace the mixing it is meant to replace.

### 10. Tips: supply, waste, parking and the tip check

**What it is.** Tip racks on the deck, refilled by the gripper from towers on a side shelf. Used tips drop down a chute into a crate in the drawer. A parking comb lets the eight-channel tool put a set of tips down and pick the same set up later. A [through-beam light gate](glossary.md#tip-gate) at the tip waste checks that tips are present or absent after every pick-up and eject.

**What we chose and why.** Tips should never need a person mid-run, so supply and waste are sized with 1.5 times the planned need. Parking saves tips when the same wells are visited again. The light gate exists because the pipettes are blind: it is the one simple sensor inside the safety chain, and the record says a camera is not a substitute for it.

**The alternatives.** An earlier last-in-first-out comb (replaced after a check); a reusable vacuum needle for removing liquid (rejected over carry-over); detecting tips by Z load or a camera (replaced by the gate).

**What other open projects did.** [OTTO](https://pmc.ncbi.nlm.nih.gov/articles/PMC7424513/) added through-beam sensors to check tip alignment, a floating head and a separate tip remover after failed loads. The [Duke machine](https://github.com/chory-lab/oslhs) washes and reuses tips and calibrates rack positions by probing. [Science Jubilee](https://science-jubilee.readthedocs.io/en/stable/building/pipette_tool.html) picks up tips with a flexure that trips an end switch.

**Verdict: contradicted by a later check** for parking: the comb is used by no planned procedure and passes its tolerance check by a factor of only 1.04. Supply and waste are sized with stated margins. The light gate, which the whole "blind channel" argument relies on, has never been switched on, and whether it can see one missing tip in eight is untested.

**What would change our mind.** A procedure that actually needs parking; a measured light gate that reliably sees one tip missing out of eight.

### 11. Sensing

**What it is.** A downward camera on the head photographs each deck place, which carries a marker. A side camera looks at tips against a backlight. Load-cell weighing nests and a balance were planned to check dispenses by weight (they are left out of the smaller sizes). The pipetting channels themselves sense nothing: no pressure monitoring and no [capacitive liquid-level detection](glossary.md#liquid-level-sensing).

**What we chose and why.** Cameras because the machine otherwise cannot know whether the deck holds what the plan expects, where each place really is after an amateur build, or whether liquid entered the tips. Vision never steers a move; it only reports faults. Weighing because 1 µL of water weighs 1 mg. No channel sensing because no open implementation with measured detection rates exists, and the bought module that has it is priced only on quotation. Capacitive detection would also need conductive (black) tips.

**The alternatives.** One fixed overhead camera (cannot see every place square-on); a balance alone (plates must be carried to it); a bought pressure-sensing module now (kept as an upgrade); home-made pressure sensing (unproven anywhere).

**What other open projects did.** No open project we found has pressure or capacitive sensing on its channels. The [Opentrons Flex](https://docs.opentrons.com/flex/system-description/pipettes/) has pressure and capacitance sensors on some channels (on an eight-channel pipette, channels 1 and 8 only).

**Verdict: reasoned but unmeasured.** The record is candid that the channels are blind. The substitutes are argued but unproven, partly missing from the smaller sizes, and the camera check of liquid in the tips is the least proven part.

**What would change our mind.** A bought pressure-sensing head at a price a small lab can pay; or a measured miss rate from the light gate and cameras that is too high.

### 12. Electronics and firmware

**What it is.** Two bought 3D-printer controller boards running [Klipper](glossary.md#klipper) firmware with a Raspberry Pi as host; two bought [CAN-bus](glossary.md#can-bus) motor boards on the head; three 24 V supplies; certified dual-channel [safety relays](glossary.md#safety-relay) switching contactors for the emergency stop and the door; a watchdog relay that cuts heating if the host stops.

**What we chose and why.** Bought boards in place of custom electronics, after a custom head board and a custom thermal board were dropped (one became unnecessary; the other could not be routed without a specialist). A second controller board for inputs rather than a custom expander. The safety relays and contactors "must not be simplified", because merging them into the firmware or using a single relay silently removes monitored reset or weld detection. Tools are passive because the firmware stops if a configured board disappears. Klipper itself was never chosen in a decision: the record only says switching away from it was not worth losing the existing configuration.

**The alternatives.** Custom boards (retired); one larger CAN board on the head (optional); the Pi's own pins for machine signals (rejected as mixing the operating system into real-time signals); Duet boards with RepRapFirmware, which have tool-changing commands built in (not worth the switch, by inference).

**What other open projects did.** [Pipettin' bot](https://gitlab.com/open-la/pipettin-bot) uses a Klipper fork for CNC. [Jubilee](https://github.com/machineagency/jubilee) uses Duet boards and RepRapFirmware. [MULA](https://pmc.ncbi.nlm.nih.gov/articles/PMC11421249/) runs Marlin on the same family of controller board. The [Duke machine](https://www.biorxiv.org/content/10.64898/2026.03.02.709168v1.full-text) uses industrial drives over Modbus and runs its procedures through [PyLabRobot](glossary.md#pylabrobot).

**Verdict: reasoned but unmeasured.** Bought boards and certified safety parts are argued. Klipper, the CAN head boards and the closed-loop motors are inherited without a recorded reason. The configuration has never been loaded by Klipper.

**What would change our mind.** Klipper failing to load or run the configuration on the Stage 0 stand; a run-software library such as PyLabRobot that would save writing our own.

### 13. The size family and the first-stage machine

**What it is.** One design in three depths: S (4 rows of deck places), M (5) and L (6), each made by inserting one 110 mm row. Width, height, gantry, head and electronics are built at full size from the start. The first-stage machine is the S frame, gantry, enclosure and control compartment with one carriage, one eight-channel pipette and five passive places.

**What we chose and why.** Grow in depth only, because growing in width means a new, longer beam, and the beam is the stiffness-critical part: its twist grows with length and its sag with the cube of the length. Nothing in the first build may block larger batches later. The first-stage machine uses the starter's own parts "so nothing is thrown away when the machine grows".

**The alternatives.** Growth in width (rejected); a narrower starter that cannot grow (barely stiffer); a first-stage machine on a smaller frame (never considered).

**What other open projects did.** We found no other open liquid handler designed as a size family. [Pipettin' bot](https://gitlab.com/open-la/pipettin-bot) has 6 plate places in one version and 12 in a preview of the next.

**Verdict: argued with numbers for the growth rule; contradicted by a later check for the first-stage machine.** Depth-only growth is well argued from the stiffness budget. But the first-stage machine inherits the full-size frame, a beam raised for a dock it does not have, and a 345 mm stroke made for that dock.

**What would change our mind.** Stage 2's measured comparison with work by hand. If a short, simpler first machine (or a bought router) carries the head well, the "nothing is thrown away" argument for the full frame weakens.

## Where LH-1 differs from other open projects

| LH-1 | Most other open projects | Our view |
|---|---|---|
| Eight channels | single channel | justified as the target; unproven |
| Pressed hand pipettes | syringes, pumps, or the same approach | unproven |
| Its own gantry | own gantry, or a converted printer | unproven |
| Enclosure and safety chain | open frames | justified |
| Belts on X and Y | mixed; OTTO moved to screws, the Duke machine uses them | unproven; we lean towards screws |
| Klipper, and run software of its own | Marlin, RepRapFirmware, or PyLabRobot | Klipper unproven; writing our own run software is probably a mistake |
| No pressure or capacitive sensing | the same, among open projects | unproven, and a real weakness |
| A deck module standard | ad hoc decks, or commercial slots | unproven; cheap to keep |

**Eight channels.** Nearly every open build is single-channel; the eight-channel ones are the Duke machine (pneumatic), the OT-One and OT-2 (pipettes bought or made by Opentrons), and a few bought electronic pipettes on frames ([landscape](landscape.md)). Eight channels is the point of LH-1: it is what makes a 96-well plate practical. But it is also what makes the tip force large, so it is unproven until Stage 0.

**Pressed hand pipettes.** The first low-cost robots did this: the [OT-One](https://github.com/Opentrons/otone_hardware) pressed bought hand pipettes, as do [OTTO](https://pmc.ncbi.nlm.nih.gov/articles/PMC7424513/) and [Pipettin' bot](https://gitlab.com/open-la/pipettin-bot). The makers of those first robots later moved to their own motorised pipettes ([OT-2](https://opentrons.com/robots/ot-2)), for reasons we could not find stated. That move is a warning we cannot read. Unproven.

**Its own gantry.** Several projects use printers, which are cheap and solved. We do not, because of the head's weight and the push needed (see [alternatives](alternatives.md)). Whether a bought hobby router would do instead is the optional branch in Stage 1. Unproven.

**Enclosure and safety chain.** Almost all open machines are open frames. LH-1 moves about 15 kg on its Y axis in the first stage (calculated) and pushes down with well over 100 N; a door that cuts motor power is reasonable for a machine meant to run unattended, and the Duke machine made the same choice. Justified, at a cost in mass.

**Belts.** [OTTO](https://pmc.ncbi.nlm.nih.gov/articles/PMC7424513/) found belt stretch a problem and moved Y and Z to lead screws; the [Duke machine](https://www.biorxiv.org/content/10.64898/2026.03.02.709168v1.full-text) uses ball screws on Y and Z. Our own calculation makes belt stretch the limiting term while moving (0.28-0.56 mm at 2 m/s²). The tolerance stack-up in Stage 0's paper work decides. Unproven, and we lean towards screws.

**Klipper and our own run software.** Klipper is good printer firmware, and [Pipettin' bot](https://gitlab.com/open-la/pipettin-bot) uses a fork of it. It was never chosen on purpose here, and our configuration has never been loaded. For running procedures, the Duke machine and others use [PyLabRobot](glossary.md#pylabrobot), an existing open library. Writing our own run software instead is probably a mistake.

**No liquid sensing.** The same as every open project we found. The commercial [Flex](https://docs.opentrons.com/flex/system-description/pipettes/) has it on some channels. Without it, a missed tip or an empty well must be caught by a light gate and cameras that have never been switched on. Unproven, and a real weakness.

**A module standard.** Commercial machines have slot standards; open machines mostly do not publish one. Ours costs little to keep. Unproven.

## Not yet justified

These fourteen choices are in the design with no recorded reason. Each could turn out right. Each needs an argument or a measurement.

1. **A gantry over a fixed deck**, never compared with a moving bed, a SCARA arm or a robot arm for pipetting.
2. **Belts on X and Y** rather than lead screws, ball screws or racks. Belt stiffness was analysed; the choice of belts was not.
3. **Closed-loop stepper motors on X and Y.** Specified, never argued.
4. **The X rails only 40 mm apart on a 100 mm beam**, carried over from the smaller beam. The carriage's tilt term depends on it; 70 mm spacing would cut that term to about a third (our arithmetic).
5. **The rail size, MGN15**, supported only by an assumed 1.5 times the stiffness of the next size down.
6. **The 0.5 mm sideways limit at the nozzle.** It governs the whole gantry and was set as a parameter, never derived from tip, rack or well geometry.
7. **300 mm/s and 2 m/s²**, set as targets in the firmware. Another file says 400 mm/s.
8. **The aluminium T-slot frame** and its section sizes, never compared with another construction.
9. **Klipper as the firmware.** Never chosen in a decision.
10. **CAN-bus motor boards on the head.** Specified, never argued.
11. **The plate gripper on its own vertical axis.** Stated as a decision with no reason.
12. **The deck pitch of 132 x 110 mm and the height classes** (21, 72 and 150 mm), inherited from the first revision.
13. **The first-stage machine keeping the tall beam, the 345 mm stroke, the three-axis carriage plate and the full enclosure.** The general reason is reuse; there is no account of what the dock geometry costs in stiffness and speed on a machine with no dock.
14. **The machine's mass**, about 114 kg for the first stage and 150 kg for size S (estimated). It is the sum of the modelled parts, with no target.

## Related pages

- [The gantry question](gantry.md)
- [The build path](build-path.md)
- [Alternatives](alternatives.md)
- [The other open machines](landscape.md) and [pipetting](pipetting.md)
- Reference, generated from the design files: [design decisions](design-decisions.md), [architecture](architecture.md), [open problems](open-problems.md)
