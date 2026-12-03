# The gantry question: will it bend too much?

The short answer: on paper the gantry just passes its own limit, at a force we guessed. The beam itself is sound. The weak point is the long drop from the beam to the nozzles, which turns tiny twists into a visible sideways shift. Nothing has been measured, and people who say the gantry will flex are probably right. This page explains why, gives the calculated figures with how each was obtained, and says what would settle it.

## What the gantry is

A [gantry](glossary.md#gantry) is a bridge that moves over a fixed table. In LH-1 a horizontal beam spans the machine from left to right and rides front to back on two side rails (the Y axis). A carriage runs along the beam (the X axis) and carries a vertical axis (Z) that holds the pipette. The plates sit still on the [deck](glossary.md#deck) below.

The beam is an aluminium box tube 100 x 50 mm with 5 mm walls, standing on edge, about 1.19 m long. The carriage runs on two small [linear rails](glossary.md#linear-rail) (size MGN15) fixed to the beam's front face, 40 mm apart. Belts drive X and Y.

![A render of the eight-channel pipette on its carriage: a blue vertical plate carrying the motor and vertical rail, with the orange cradle holding a white pipette body and eight orange nozzles at the bottom](img/renders/3_MVP_carriage_and_tool.jpg)

*A render of the design (not built): the carriage, the vertical axis and the eight-channel pipette in its cradle. The nozzles at the bottom are where the tips are pushed on.*

## Why a long lever matters

To put tips on, the machine drives the pipette's eight nozzles down into a rack of tips. The tips push back up. That upward push acts at the nozzles, which are about 100 mm in front of the beam's rails and, in the current design, about 490 mm below the middle of the beam.

Think of holding a broom by the very end of its handle and pressing the head on the floor. Your wrist barely turns, yet the head moves a long way sideways. The gantry is the same. The upward push twists the beam a little, tilts the carriage a little on its rail blocks, and flexes the joints a little. Each of those is a small rotation at the top. At the nozzle, each rotation is multiplied by the length of the drop.

A worked example, simple arithmetic: a twist of one thousandth of a radian (about 0.06 degrees) at the beam moves a nozzle 490 mm below it sideways by 0.49 mm. That is about the whole of the design's limit.

![Diagram of the gantry lever: the beam at the top, a 490 mm drop to the nozzle, the tip-seating force pushing up at the nozzle, and the resulting sideways shift; beside it the short redraw with a shorter drop and a smaller shift](img/gantry_lever.svg)

*The lever, drawn to show the idea, not to scale.*

Why does sideways shift matter? A tip only seats if the nozzle lands close enough to the centre of the tip's collar. [OTTO](https://pmc.ncbi.nlm.nih.gov/articles/PMC7424513/), an open single-channel robot, found that a position error of 0.5 mm could stop a tip loading. The international pipette standard ([ISO 8655](glossary.md#iso-8655)-2) allows the tips of a multichannel pipette to sit up to about ±0.5 mm out of position in the smallest volume class (from the standard's [preview pages](https://cdn.standards.iteh.ai/samples/68797/22112a5d4edc44e8b371f0d3db6ef112/ISO-8655-2-2022.pdf) and a laboratory's reproduction of an older edition's table; we could not read the current table itself, which is behind a paywall).

### How the drop got so long

In earlier revisions the drop from beam to nozzle was about 331 mm. Then we raised the beam 145 mm so that a tool dock behind the deck could hang spare pipettes underneath it. That lengthened the drop to about 490 mm. The design record multiplied every rotation term by about 1.44 to account for it, then enlarged the beam and stiffened other parts to win the margin back.

The first-stage machine has no dock, but it kept the tall beam. That is one of the [things we got wrong](https://github.com/neurogenomics/lh1-liquid-handler#what-we-got-wrong). The fix is to redraw it short.

## The numbers

All are **calculated**. None is measured: nothing has been built.

The design rule is that the sideways shift at the nozzle, while tips are pushed on, stays at or below 0.4 mm, with 0.5 mm as the hard limit (0.4 is 0.5 divided by a safety factor of 1.25). The force is an **assumed** 120 N for eight tips, with 150 N as the design load (1.25 x 120).

| Load at the nozzle | Sideways shift at the nozzle | Including the vertical shift | Against the 0.4 mm rule | How obtained |
|---|---|---|---|---|
| 120 N (assumed) | 0.26 mm | 0.36 mm | passes, 0.14 mm to spare | hand formulas, design record |
| 150 N (design load) | 0.32 mm | 0.45 mm | sideways passes with 0.08 mm to spare; the total fails | hand formulas, design record |
| 187 N | 0.40 mm | | at the rule | design record (the load at which the sideways sum reaches 0.4 mm) |
| 250 N | about 0.53 mm | about 0.75 mm | exceeds even the 0.5 mm limit | 150 N figures scaled in proportion |
| 380 N | about 0.81 mm | about 1.1 mm | far over | 150 N figures scaled in proportion |

Published per-tip forces suggest eight tips could need anywhere from about 40 N to over 400 N (see [the open question](https://github.com/neurogenomics/lh1-liquid-handler#the-open-question)). So the bottom two rows are not far-fetched.

### Where the 0.32 mm comes from (at 150 N)

| Contribution to sideways shift | mm | Kind |
|---|---|---|
| Beam twisting (torsion) | 0.062 | rotation at the beam |
| Plates that carry the beam on the side rails | 0.056 | rotation at the beam |
| X rail blocks (carriage tilting on the beam's rails) | 0.052 | rotation at the beam |
| Carriage plate bending | 0.050 | rotation, lower down |
| Bolted joints between beam and side carriages | 0.022 | rotation at the beam |
| Uneven seating across the cradle | 0.021 | at the pipette |
| Y rail blocks | 0.018 | |
| Coupling bracket | 0.011 | |
| Three-ball coupling | 0.011 | |
| Z rail blocks, pitch and roll | 0.017 | |
| **Total (added with worst signs)** | **0.32** | |

The first five rows are rotations multiplied by the long drop. Together they are about 0.24 mm of the 0.32.

### Belt stretch while moving

A separate effect happens while the head accelerates, not while it pushes. The X belt stretches like a spring and the head bounces until the vibration dies away.

| X belt | Stretch at 2 m/s² | Bounce frequency | Time to settle within 0.05 mm |
|---|---|---|---|
| stiffer belt (15 mm glass-fibre or 9 mm steel-cord class) | 0.28 mm | 13.5 Hz | 0.67 s |
| 9 mm glass-fibre belt | 0.56 mm | 9.6 Hz | 1.34 s |

These are calculated with a spring-and-mass model and an assumed belt stiffness and damping. The design waits about one second before every tip pick-up, so the weaker belt fails its own settling rule. Belt stretch, not the beam, is the limiting term while moving.

### How the figures were obtained, and how far to trust them

- **Hand formulas only.** Beam bending and twisting, plate bending, springs for joints and rail blocks, and a spring-and-mass model for the belts. There is no [finite-element analysis](glossary.md#finite-element-analysis) anywhere in the design.
- **Many inputs are estimates.** The stiffness of the bolted joints, of the rail blocks (taken from the catalogue class, not a data sheet), of the carriage-plate stiffeners, of the pipette's contact with its cradle, and of the belts are all assumed. Several figures were scaled from earlier revisions rather than calculated afresh.
- **We rechecked the arithmetic.** Recalculating from the stated geometry gives the same order for the beam bending (0.040 mm against the record's 0.042), the beam twist at the nozzle (0.074-0.080 mm against 0.062), the X rail blocks (0.045 against 0.052) and the belt (13.5 Hz and 0.28 mm, exactly). The formulas are not where the doubt lies.
- **The doubt lies in the estimated stiffnesses and the guessed force.** If the joints and blocks are half as stiff as assumed, the rotation terms double, and that alone uses up the 0.4 mm rule (our arithmetic).
- **An earlier independent review** of an older, lower version of the gantry put the realistic total at 0.8 to 1 mm, well over the limit.
- **The 0.5 mm limit itself was never derived.** It was set as a parameter, not worked out from tip, rack or well geometry. Stage 0 is meant to replace it with a measured seating window.
- **Not modelled at all:** bending while moving (apart from belt stretch), heat, the straightness of rails bolted to an as-extruded tube, the tolerances of an amateur assembly.

## Our verdict

It looks solid, because the beam and frame are heavy. On paper it passes its own limit by a small margin, at a load we assumed. The beam is sound and its figures recompute. The weak point is the 490 mm lever. If the real tip force is nearer 250 N, it fails. The people who say the flex is there are probably right.

None of the other open projects publishes how much its gantry bends under tip force, so there is nothing to compare against. The [Duke machine](https://github.com/chory-lab/oslhs), built from industrial parts, reports that its X axis yields when a nozzle touches the rim of a tip rack.

## What would settle it

1. **Measure the force** (Stage 0 of the [build path](build-path.md)). Push eight tips on with a load cell under the rack, for several tip families, with known sideways offsets. That gives the real force and the real seating window, so the limit stops being a guess.
2. **Redraw the gantry short.** With about 150 mm of vertical travel instead of 345 mm, the drop to the nozzle shrinks and every rotation term shrinks with it. As a rough guide only, reversing the design's own scaling suggests the sideways shift at 150 N would fall from 0.32 to about 0.24 mm (our arithmetic). The redraw must be recalculated properly.
3. **Use low-force tips** if Stage 0 shows they seat reliably. One patent text, read through a search summary, puts lip-seal tips at about 40 N for eight. At that force the calculated shift would be under 0.1 mm (the 150 N figures scaled in proportion).
4. **Measure the built gantry.** Push up at the nozzle with a force gauge through a known load, 0 to 200 N, with dial gauges reading sideways movement in X and Y. The pass figure proposed in Stage 1 is that the bend under the measured seating force is no more than half the measured seating window.

Cheap improvements worth calculating in the redraw: the two X rails sit only 40 mm apart on a 100 mm beam, and no reason for that spacing is recorded. On our arithmetic, with the rails 70 mm apart the X-block term would be about a third of its present size.

## Related pages

- [Why each part is as it is](why-this-design.md), including the gantry's verdict
- [The build path](build-path.md)
- [The other open machines](landscape.md)
- Gantry figures in the design files: [the size S report](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/S/report.json) (stiffness and dynamics sections)
