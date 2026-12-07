# The arguments against this design

People who know lab automation raise five objections to LH-1. Each is set out here as strongly as we can put it, with its sources, before our answer. Several of them are right for some readers, and one of them changed our plan. The page ends with a short guide to which kind of machine suits which job.

Nothing in LH-1 is built or measured. Where we say another machine "beats" LH-1, that is true today on every measured property, because LH-1 has none.

## 1. "Start from a 3D printer: XY motion is solved and mass-produced"

**The argument at its strongest.** A desktop 3D printer is a cheap, accurate, three-axis robot made by the million. Converting one is quick and well documented. Published conversions cost about USD 150-400: [i3mega-pipettebot](https://github.com/qte77/i3mega-pipettebot) about USD 150 with a used printer and a bought electronic pipette; [liquid-handler-marlin](https://github.com/zlite/liquid-handler-marlin) under USD 250 including its controller; a [Monash build](https://research.monash.edu/en/publications/automated-liquid-handler-from-a-3d-printer/) USD 325 with a manual pipette; and PALH about USD 400 (from an [abstract mirror](https://library.kab.ac.ug/Record/doaj-art-97a06a6a27a74645a8e03a1865772323/Description), a secondary source). A larger conversion, [BioCloneBot](https://pmc.ncbi.nlm.nih.gov/articles/PMC10955647) (CA$1,577 with tools), measured about 1 % error at 20-200 µL with a custom syringe pump. Building your own gantry, as LH-1 does, means redoing work that the printer industry has already done better and cheaper.

**What the printer builders themselves report.** Their own write-ups list the limits:

- the carriage loses steps above about 300 g ([i3mega-pipettebot](https://github.com/qte77/i3mega-pipettebot));
- one plate fits on the bed ([i3mega-pipettebot](https://github.com/qte77/i3mega-pipettebot), [liquid-handler-marlin](https://github.com/zlite/liquid-handler-marlin)), or four to six with a bed extension kit ([BioCloneBot](https://pmc.ncbi.nlm.nih.gov/articles/PMC10955647));
- the bed moves, carrying open liquid with it; one author notes only 2.2 mm of headspace in a full reservoir and advises testing gently for spills while the bed moves ([liquid-handler-marlin](https://github.com/zlite/liquid-handler-marlin));
- the vertical envelope barely fits a pipette and tip: 280 mm of pipette and tip in 290 mm ([i3mega-pipettebot](https://github.com/qte77/i3mega-pipettebot));
- the firmware had to be replaced; BioCloneBot's authors found the usual printer firmware too large to modify;
- no printer-based project publishes how much its frame bends under the force of pushing tips on.

**Our answer.** For one channel over one plate, a converted printer is the right answer. Build one.

It is not the right base for an eight-channel head. Our eight-channel tool weighs about 1 kg with its pusher (calculated), and about 7 kg with its vertical axis and carriage plate. It must be pushed down with tens to hundreds of newtons to seat eight tips at once (see [the open question](https://github.com/neurogenomics/lh1-liquid-handler#the-open-question)), with the plates standing still. That is far outside what the printer builds above report carrying.

**But the point behind the argument is right, and it changed our plan.** The gantry is not where the risk is. The pipette head is. Nobody has published whether eight hand-pipette tips seat reliably when a machine pushes them on, or how much misalignment they tolerate. So the [build path](build-path.md) now starts with a test stand for the head alone, with no gantry (Stage 0). And Stage 1 has an optional branch that puts the head on a bought hobby CNC router (linear rails, ball screws, fixed bed) instead of LH-1's own frame. If that works, LH-1's own frame may not be justified for the first machine.

**When a printer is the right answer:** one channel, one or two plates, a budget of a few hundred dollars, teaching, or a first taste of automation.

## 2. "Use an open tool-changing platform such as Jubilee"

**The argument at its strongest.** [Jubilee](https://github.com/machineagency/jubilee) is an open motion platform built for changing tools. It already solves the problems LH-1's automatic tool exchange failed on: a [kinematic coupling](glossary.md#kinematic-coupling) that locates each tool, docks for parking tools, and firmware built around tools. [Science Jubilee](https://github.com/machineagency/science-jubilee) carries bought robot pipettes (from the OT-2) or syringes, holds up to six standard plates, and is reported to match the pipette maker's accuracy after calibration. The platform costs about USD 1,350-1,400 self-sourced ([Jubilee specifications](https://jubilee3d.com/index.php?title=Specs)), or about USD 1,800 as a kit ([kit seller](https://filastruder.com/products/jubilee-motion-platform-kit), a secondary source). [Pipettin' bot](https://gitlab.com/open-la/pipettin-bot) has its own tool changer compatible with it. Why design a fourth coupling when good open ones exist and are built?

**Our answer.** For single-channel work with tool changing, Jubilee and Pipettin' bot are ahead of us, and they exist. Use them.

We are not using Jubilee for the eight-tip head for two reasons:

- Its makers describe it as meant for automation that does not bear load ([README](https://github.com/machineagency/jubilee)) and publish no payload figure. So our concern is a judgement, not a measurement: nobody has published what it does with an eight-channel head pushed down with 100 N or more.
- Its bed moves up and down under the plates (on three lead screws). LH-1's plates stand still.

Science Jubilee's own documentation is also frank about the learning curve: it warns new users that they will almost certainly crash the machine, and says crash detection by motor stall had not been made to work ([Science Jubilee](https://github.com/machineagency/science-jubilee)). Its authors advise against buying OT-2 pipettes for it, because of cost.

What we take from it: if LH-1 ever returns to automatic tool exchange, it will adopt this kind of open twist-lock coupling rather than design its own again, and test it on the stand first.

## 3. "Do not use a liquid handler at all: use dispensers"

**The argument at its strongest.** High-throughput labs often do not use a general-purpose pipetting robot for most of their work. They use dedicated instruments, each excellent at one thing:

- **Acoustic dispensers** move droplets from 25 nL to 5 µL from well to well with sound, without tips, with a CV under 8 % ([Echo 525, maker's page](https://www.beckman.com/liquid-handlers/echo-525)).
- **Micro-diaphragm dispensers** add reagents from 0.1 µL upward with a CV under 2-3 %, with 6-15 µL of dead volume per reagent ([Mantis chip specifications](https://help.formulatrix.com/mantis/5.1/Content/Chip_Specifications_Reference.htm)).
- **Bulk dispensers** fill whole plates, eight channels at a time, from 0.5 µL to 2,500 µL ([Multidrop Combi specification sheet](https://assets.thermofisher.com/TFS-Assets/LPD/Specification-Sheets/multidrop-combi-specsheet.pdf), read through a search summary).

A published miniaturised preparation in 384-well plates did all its dispensing acoustically and reported over 80 % saving in reagent cost and about 10 hours instead of about 166 hours of preparation for 384 samples, compared with working by hand ([Mayday et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6328170/)). No tips are used, so nothing is carried over between samples. Why build a slow, tip-hungry robot?

**Our answer.** For high-throughput work, this is right. Dispensers beat any tip-based machine at sub-microlitre many-to-many transfers and at adding the same reagents across many plates.

But dispensers only dispense. They cannot draw liquid back out of a sample well, so they cannot remove a supernatant from beads on a magnet, mix by pipetting up and down, make a serial dilution, or work from tubes. The same paper that saved 80 % of its reagents kept a tip-based head for the bead clean-ups, because those steps need liquid drawn back out of the wells ([Mayday et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6328170/)). The authors of the dispense-only [Sidekick](https://pmc.ncbi.nlm.nih.gov/articles/PMC9168727) robot note the same limit in their own machine: no serial dilutions or transfers between sample wells.

A room full of dedicated instruments also costs far more than one machine, in money and in people. A review by people who built an academic [biofoundry](glossary.md#biofoundry) ([Holowko et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7998708)) advises starting small with standalone instruments ("islands of automation"). It found fully integrated platforms costly and slow to set up, running costs that can be an order of magnitude higher than a normal lab, maintenance of up to 15 % of the purchase price a year, and five to ten staff for a small facility. Established liquid-handling workstations were priced at USD 50,000-250,000 in a [2020 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7576741). We found no public prices for most dedicated dispensers.

Dead volume matters more when batches are small. If a dispenser needs 6-15 µL of each reagent just to prime, that is a small loss across a 384-well plate and a large one across eight samples.

So, for a small lab running small, irregular batches of multi-step work, one tip-based machine is the better first instrument. Add a bulk dispenser when one reagent is routinely added to many wells.

## 4. "Just buy one"

**The argument at its strongest.** Commercial low-cost robots exist, are built, measured and supported, and cost less than a person's time spent building one. The [Opentrons OT-2](https://opentrons.com/robots/ot-2) was priced at about USD 5,000 in a [2020 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7576741); the maker now lists it from USD 15,950 with one pipette ([product page](https://opentrons.com/products/ot-2-robot), read 7 December 2026). The [Opentrons Flex](https://docs.opentrons.com/flex/system-description/specs/) robot lists at USD 38,125 with pipettes extra ([shop page](https://shop.opentrons.com/opentrons-flex-robot/), read 24 November 2026). Second-hand machines from larger makers are advertised too, though asking prices vary widely and are not sale prices (see [comparison](comparison.md)). A home-built robot has no warranty, no service, no validation and no track record.

**Our answer.** If you can, and you need results soon, buy one. Today every commercial machine beats LH-1 on every measured property, because LH-1 has no measured properties. In particular:

| What you get | OT-2 | Opentrons Flex | LH-1 |
|---|---|---|---|
| A built machine | yes | yes | no |
| Published pipetting accuracy | yes, for example P300 ±4 % at 20 µL ([maker](https://opentrons.com/robots/ot-2)) | yes, for example 8-channel ±1 %, CV 0.25 % at 200 µL ([maker](https://docs.opentrons.com/flex/system-description/pipettes/)) | none |
| Liquid sensing | not in the specification we read | pressure and capacitance on some channels | none |
| Picking up fewer than eight tips | | yes | not designed in |
| Plate gripper | not in the specification we read | optional, USD 9,750 list | Stage 4, designed only |
| Support and warranty | yes | 1 year, with service plans | none |
| Hardware design files | reference model only ([repository](https://github.com/Opentrons/ot2)) | none ([open-source page](https://docs.opentrons.com/flex/open-source/)) | all of them, under an open hardware licence |

The last row is the only one where LH-1 offers something, and it is a design, not a machine. A full comparison with the Flex, the OT-2, the Hamilton STARlet and the Duke Open Liquid Handler is in [comparison.md](comparison.md).

## 5. "Use industrial parts, like the Duke machine"

**The argument at its strongest.** The [Duke Open Liquid Handler](https://www.biorxiv.org/content/10.64898/2026.03.02.709168v1.full-text) shows how to do this properly. It is enclosed, eight-channel, with a plate gripper on its own vertical axis, built from industrial motion and pneumatic parts with ball screws. Its makers built it twice; the second machine, built from the parts list and assembly guide, took about a week according to the abstract (about 1.5 weeks according to the discussion). They measured it against a hand pipette at 20-200 µL and it did better: a mean absolute error of 4.05 µL against 7.17 µL. The parts cost under USD 40,000. Industrial parts come with data sheets, stiffness figures and support. Hobby parts come with none of that.

**Our answer.** It is the best-evidenced open eight-channel machine we found, and we have learned from it: two independent vertical axes, an enclosure for long unattended runs, and calibration of the tip-rack positions by probing ([code](https://github.com/chory-lab/oslhs)). Its makers still list alignment, backlash, vibration, cable drag and tip pick-up reliability among its limits.

Today, though, you cannot build one from its files. Its CAD, parts list and wiring have not been released (the preprint says they will be on final publication), part of its software depends on private repositories, and the paper is not yet peer reviewed ([landscape](landscape.md)).

LH-1 bets that hobby-grade bought parts can get near that performance for much less money. That bet is unproven. If Stage 0 or Stage 1 show that only industrial-grade parts hold the tips, we will say so.

## Which machine for which job

![Chart of which kind of machine suits which job: one channel and one plate, the same reagents across many plates, sub-microlitre transfers, multi-step work with a fresh tip per sample in small batches, and needing a machine next month](img/which_machine.svg)

| If you need... | Then... |
|---|---|
| a working machine next month | buy one ([Opentrons OT-2 or Flex](https://opentrons.com/robots/ot-2), or second-hand) |
| validated or regulated work | buy a supported commercial machine and validate it |
| one channel over one or two plates, cheaply | convert a 3D printer ([liquid-handler-marlin](https://github.com/zlite/liquid-handler-marlin), [BioCloneBot](https://pmc.ncbi.nlm.nih.gov/articles/PMC10955647)) |
| single-channel work with automatic tool changing | build [Science Jubilee](https://github.com/machineagency/science-jubilee) or [Pipettin' bot](https://gitlab.com/open-la/pipettin-bot) |
| the same reagents added across many plates | a bulk or micro-diaphragm dispenser |
| sub-microlitre, many-to-many transfers | an acoustic dispenser |
| multi-step plate work with a fresh tip per sample, in small irregular batches, on a machine you can change | this is what LH-1 is aimed at; it is a design to help build and test, not yet a machine |
| an enclosed eight-channel open machine with measured accuracy, and a budget near USD 40,000 | watch for the [Duke machine](https://www.biorxiv.org/content/10.64898/2026.03.02.709168v1.full-text)'s build files |

## Related pages

- [The build path](build-path.md)
- [Why each part is as it is](why-this-design.md)
- [The other open machines](landscape.md) and [pipetting](pipetting.md)
- [Comparison with three commercial machines and the Duke machine](comparison.md)
