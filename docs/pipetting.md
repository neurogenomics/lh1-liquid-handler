# Pipetting: the history, the options and our choice

The part of a liquid handler that actually moves liquid is the pipetting channel. It is also the part LH-1 does not design. LH-1 holds a bought eight-channel hand pipette in a cradle and presses its plunger with a motor. This page explains where that idea comes from, what else a builder could use, what the evidence says for and against each option, and what would make us change.

Nothing of LH-1 has been built or measured. Every figure about other machines below comes from the source linked beside it. Figures marked "approximate" come from a search summary or a secondary source rather than the maker's own page, a standard, a patent or a paper; treat them with care. The structured data behind this page, with every source, is in [`evidence/pipetting_technology_2026-12-03.json`][data].

## A short history

**Hand pipettes.** In 1957 Heinrich Schnitger at the University of Marburg built a hand-held, spring-loaded piston pipette with a removable plastic tip, to replace mouth pipetting; Eppendorf licensed it and sold it as the "Marburg pipette" ([Eppendorf history][s1]). Sources disagree on when the patent was granted (1957 application, 1961 grant). In 1972 the adjustable-volume pipette credited to Warren Gilson and Henry Lardy went on sale as the Pipetman ([Smithsonian catalogue][s3], approximate).

**The first automated machines.** Hamilton dates its "Digital Diluter" to 1971 and its Microlab 2000 to 1980 ([Hamilton milestones][s4], approximate). Beckman's first liquid-handling workstation, in 1986, already had interchangeable tools: pipetting heads, a dispenser, plate washing and a photometer ([Science History Institute catalogue][s6], approximate). A 96-channel device followed in 1990 and Tecan's Genesis series in 1995 (secondary sources). Hamilton dates the first Microlab STAR to 2000. A 2020 review puts established workstations at "roughly $50,000-$250,000" ([Tegally et al. 2020][s10]).

**Low-cost and open machines.** In 2014 Opentrons ran a Kickstarter; its OT-One went on sale in 2015 for about USD 2,000 and pressed the plungers of ordinary hand pipettes through adapters ([Wikipedia][s11], secondary). Its successor, the OT-2 (2018), uses Opentrons' own electronic pipettes, and the Flex (2023) adds pressure sensors for detecting liquid ([Flex pipette specifications][s16]). Andrew Alliance followed a similar path: its first robot (catalogue dated 2012) worked ordinary single-channel hand pipettes using a camera ([catalogue][s19], approximate); its successor, Andrew+, drives the maker's own Bluetooth electronic pipettes ([Waters][s20]). We could not find either maker's stated reason for leaving hand pipettes. Academic open machines carried on pressing hand pipettes: OTTO in 2020 for about USD 1,500 ([Florian et al. 2020][s14]), FINDUS in 2020 for under USD 400 ([Barthels et al. 2020][s23]), and PALH, a converted 3D printer, in 2025 for about USD 400 ([Naranbat et al. 2025][s24]). Others avoided the hand pipette: Sidekick used solenoid pumps in 2022 ([Keesey et al. 2022][s26]), the "Digital Pipette" a syringe on a linear actuator in 2023 ([Yoshikawa et al. 2023][s28], approximate), and BioCloneBot a stepper-driven syringe in 2024 ([Wells et al. 2024][s27]).

**Dispensing without tips.** Acoustic droplet ejection, which fires tiny drops upward with focused sound, became a commercial liquid handler in the 2000s ([2015 review][s29], approximate). Today's acoustic instruments move drops of 2.5 or 25 nL ([Beckman Echo technology][s30]). Micro-diaphragm dispensers, solenoid-valve dispensers and peristaltic bulk dispensers fill other niches (see below).

**Rooms of dedicated devices.** Large facilities link many single-purpose instruments with a plate-moving arm. A guide to building a biofoundry recommends starting with "discrete islands of automation" and warns that fully integrated platforms are costly, slow to set up and less flexible ([Holowko et al. 2020][s39]).

## The technologies in plain words

| Technology | How it works | Typical range | What it is good and bad at | Can a builder make one? |
|---|---|---|---|---|
| [Air displacement](glossary.md#air-displacement) with disposable tips | A piston moves a cushion of air that draws liquid into a plastic tip. Liquid never touches the piston. This is the ordinary hand pipette ([ISO 8655-2][s43] calls it Type A). | About 0.5-1,000 uL across a family; each tool covers about 10:1 to 50:1 ([OT-2 pipettes][s15]) | A fresh tip per sample stops carry-over. The air cushion makes viscous, volatile or warm liquids less accurate ([guidance][s47], approximate). | The piston, cone and seal are precision parts. Buying a pipette avoids making them. |
| [Positive displacement](glossary.md#positive-displacement) | The piston sits inside the tip and touches the liquid. No air cushion ([ISO 8655-2][s43], Type D). | Down to tens of nanolitres in special tips | Far less sensitive to dense or volatile liquids ([Tegally et al. 2020][s10]); tips cost more. | Needs a gripper for the piston inside each tip. No open design found. |
| Fixed washable tips on a liquid-filled line | A syringe pump pushes water through tubing to a steel tip; an air gap separates it from the sample ([Tecan][s44], approximate). | Set by the pump | Almost no consumables, but carry-over must be washed away, and one report found water alone was not enough for a sensitive use ([Lab Manager][s46], secondary). | Pumps and valves can be bought; priming without bubbles and washing are the hard parts. |
| Syringe pump | A stepper turns a lead screw that moves a syringe plunger. | Set by the syringe | Stiff, cheap, high resolution at full stroke; a large syringe loses resolution at small volumes. | The easiest precise option; the tip interface has to be improvised. |
| Time and pressure (solenoid valve) | Liquid under pressure is released through a fast valve; the volume is set by how long the valve opens and the pressure ([Lee Company][s37], approximate). | About 10 nL upward | Non-contact. Each liquid needs its own calibration. | Valves and drivers can be bought; calibration is the burden. |
| Peristaltic | Rollers squeeze a tube. | 0.5-2,500 uL on one 8-channel bulk dispenser ([Thermo spec sheet][s38], approximate) | Fast whole-plate fills of one reagent; dispense only. | Open pumps exist; accuracy not published. |
| [Acoustic](glossary.md#acoustic-dispenser) | Focused ultrasound ejects drops upward from a source well into an upside-down plate above it ([Beckman][s30]). | 25 nL-5 uL per transfer on one model ([Echo 525][s53]) | No tips and no contact; needs special source plates with limited working volumes; viscous liquids are its weak point. | Not realistic for a builder. |
| [Micro-diaphragm](glossary.md#micro-diaphragm-dispenser) | A disposable chip with a tiny diaphragm pump meters fixed volumes ([Mantis chip table][s31]). | 0.1 uL steps upward | Fast reagent addition across many plates, down to 0.1 uL; dispense only; one reagent per chip. | The chips are proprietary. |

**How pipettes are checked.** The standard is [ISO 8655](glossary.md#iso-8655) (revised in 2022). Part 6 is the method by weight, part 8 the method by dye absorbance. For multichannel pipettes it also limits how far each tip end may sit from its nominal position: +/-0.5 mm below 100 uL, +/-1.0 mm from 100 to 350 uL, and +/-1.5 mm above 350 uL ([ISO 8655-2:2022 preview][s43]). Keep that 0.5 mm in mind; it comes back below.

## The builder's options for a pipetting channel

| Option | Who has done it | Evidence for | Evidence against |
|---|---|---|---|
| **A motor pressing a bought hand pipette** | OT-One, the first Andrew robot, OTTO, FINDUS, PALH; robot-arm studies ([OTTO][s14]; [FINDUS][s23]; [PALH][s24]) | The cheapest route: builds cost about USD 400-1,500. You use a calibrated instrument the lab already owns and can service. OTTO measured 2.5 % average error in one dye test against the pipette's own 1.5 % specification; FINDUS reports under 0.3 % (authors' figure). | The volume dial is set by hand; we found no project that sets it automatically. The motor must deliver the blow-out force, 12-32 N on manual pipettes ([Lichty et al. 2011][s63]). There is no liquid or clot sensing. Tip loading fails at about 0.5 mm misalignment (OTTO). No full ISO 8655 test of a machine-pressed pipette, and no wear or drift data, were found. Opentrons and Andrew both moved away, reasons not published. |
| **Driving a bought electronic pipette** | Integra ASSIST PLUS and Andrew+ (makers' own pipettes only); open drivers exist for DLAB and Sartorius pipettes ([dpette-usb-driver][dpette]; [picus2][picus]) | The motor sets the volume and blow-out; the maker calibrates it. | Control is proprietary; tips still need 2-26 N to eject ([Lichty et al. 2011][s63]); no open project has published measured accuracy with one. The Digital Pipette authors say commercial electronic pipettes "do not integrate well with standard robot grippers" ([Yoshikawa et al.][s28], approximate). |
| **A purpose-built piston pipette with a stepper** | Opentrons OT-2 and Flex pipettes; Science Jubilee mounts an OT-2 pipette ([Science Jubilee pipette tool][s65]); Pipettin' bot is developing its own ([project docs][s66], secondary) | Programmable volume. Published specifications, for example the OT-2 P300 at 300 uL: +/-0.6 % and 0.3 % CV ([OT-2 pipettes][s15]). | Bought: about USD 2,750-3,950 each for an OT-2 pipette, depending on page version ([Opentrons][s18], approximate). Open designs have no published accuracy. Designing a piston of our own is a project in itself. |
| **A syringe and stepper used as a pipette** | BioCloneBot, the Digital Pipette, MULA ([BioCloneBot][s27]; [MULA][s67], approximate) | Cheap, stiff, high resolution. BioCloneBot measured 0.95 % at 200 uL and 1.05 % at 20 uL ([paper][bcb]). | The tip interface is improvised; small volumes from a large syringe lose resolution; BioCloneBot's CV at 1 uL was 11 %; no sensing unless added. |
| **A bought OEM pipetting module with pressure sensing** | Tecan Cavro Air Displacement Pipettor; Hamilton ZEUS ([Tecan][s68]; [Hamilton][s45], both approximate) | [Liquid-level detection](glossary.md#liquid-level-sensing) by pressure and capacitance, detection of clots, empty wells and foam from the pressure trace ([Hamilton][s70], approximate), tip-presence sensing, factory calibration, CAN control. ZEUS X1: under 5 % at 1 uL and under 1 % at 1,000 uL (maker). | Sold through OEM channels; we found no public price and no sign they are sold to individuals. Proprietary tips. |
| **A multichannel head (8 or 96)** | OT-2 and Flex 8-channel; Flex 96-channel | Eight or ninety-six times the throughput. | Force grows with the number of tips (next section). Precision is worse than single-channel at low volume: OT-2 P20 at 1 uL, 10 % CV for the 8-channel against 5 % for the single ([OT-2 pipettes][s15]). The Flex senses liquid only on the end channels ([Flex][s16]). |

## Tip forces, and why they decide how stiff a machine must be

A plastic tip is held on the pipette's cone by friction. To seal it, the cone has to be pushed into the tip hard. To remove it, something has to push it off. Both forces go through the machine.

| What | Force | Source |
|---|---|---|
| Seating one tip by hand | 53-67 N | a patent, approximate ([EP1884286][s73]) |
| Friction-fit tips tested at | about 37, 47 and 62 N; below about 39 N tips may leak or fall off | vendor note, approximate ([Thermo ClipTip][s74]) |
| Lip-seal cones | about 5 N per cone, about 40 N for an eight-tip head | a patent family, approximate ([patent][s75]) |
| Robot arm holding a hand pipette | tip attachment likely fails below 10 N | approximate ([Sandu et al. 2025][s61]) |
| Ejecting one tip, five manual pipettes | 4-41 N (0.44-4.21 kgf) | measured ([Lichty et al. 2011][s63]) |
| Ejecting one tip, maker's survey | 1 to over 8 kg, average 4 kg (about 10-80 N) | maker paper ([Rainin 2001][s64]) |
| Plunger to first stop; blow-out | 4-7 N; 12-32 N | measured ([Lichty et al. 2011][s63]) |
| 96 tips at once | 75-250 lb (about 330-1,110 N) | a patent ([US9238227][s72]) |
| 384 tips at once | 500 lb or more (about 2,200 N) | a patent ([US11534750B2][s76]) |

Multiply by eight and the range is wide. At 5-12 N per tip (the per-tip figures implied by the 96-tip patent and the lip-seal patent), eight tips need about 40-93 N. At the force a person uses by hand, eight tips need about 300-530 N. Those eight-tip numbers are our arithmetic from per-tip figures; only the 40 N lip-seal figure was published for eight tips at once. No open project has published a measured eight-tip seating force.

**Why that matters for stiffness.** When a robot pushes eight tips on, the same force pushes the robot's own frame the other way. The head is held on a beam above the deck, so the push tries to rotate the beam, bend the carriage and stretch the rails' fit. A small rotation high up becomes a large sideways shift at the tip ends, far below. If the nozzles shift sideways by more than the tips tolerate (OTTO found 0.5 mm enough to miss a tip, and ISO allows +/-0.5 mm for small tips), the tips seat crooked, leak, or do not seat at all. As a rough guide, a hobby CNC router whose maker measured under 0.1 mm of deflection at 10 N ([Sienci][s79], approximate) would, if it behaved linearly, move about 0.5-3 mm under 100-300 N. That is our extrapolation from mixed sources, not a measurement, but it shows the scale of the problem.

Commercial machines get round this in a few ways. Hamilton's CO-RE coupling compresses an O-ring into a groove in the tip to seal "without the use of mechanical force" ([Hamilton][s69], approximate). The Flex 96-channel head pulls the tip rack up onto the nozzles with an adapter, so the force stays inside the head ([Flex][s16]). Open machines limit the force with a spring or [flexure](glossary.md#flexure) that trips a switch (OTTO's floating head, Science Jubilee's flexure), strip tips against a fixed post instead of using the pipette's ejector, or pick up fewer tips at a time ([Opentrons partial pick-up][s71]).

LH-1's design assumed 120 N for eight tips. That figure was never measured. The [gantry](gantry.md) page shows what happens to the calculated sideways shift if the real number is higher.

## Why LH-1 starts with a pressed hand pipette

The rule in LH-1's design record is short: do not build the piston; drive factory-made pipettes. Several open builds already do this and have published accuracy, the pipettes can be ordered today, and disposable tips stop carry-over from one sample to the next. The record looked at the other options in the table above. Positive-displacement tips are made for one vendor's pipette or instrument. Fixed tips that are washed were judged fine for bulk buffers only. A home-made piston and cone works above about 20 uL in one open build but its seal failed at small volumes. Driving an electronic pipette over USB rested on one community driver with no accuracy data, so it is kept as an alternative. A bought pressure-sensing module is a planned upgrade for the single channel, but its price is by quotation only.

How LH-1 uses the pipette matters too. The volume dial stays at maximum, and the motorised pusher presses the plunger by part of its stroke. Tips are pressed on until a spring-loaded force switch in the cradle trips. The pipette maker's accuracy figures do not transfer to this way of working: what it achieves at any volume is unknown until it is measured.

We do not claim it is the right answer. Opentrons and Andrew both left hand pipettes for their own motorised ones, and we could not find out why. So the first stage of the [build path](build-path.md) is a test of this choice, with a rule for when to give it up.

**Stage 0: the pipette test stand.** One vertical axis, one pipette in its cradle, the [plunger pusher](glossary.md#plunger-pusher), [load cells](glossary.md#load-cell) and a balance, with no [gantry](glossary.md#gantry). The parts are the [bench rig](bench-rig.md) in [`cad/lh1/bench_rig/`][rig]. It needs one addition that is not yet drawn: an adjustable sideways offset and tilt between the head and the tip rack. It measures, in order of importance:

1. eight-tip seating success against a sideways offset of 0 to 1 mm and against head tilt, with the force logged, for two or three tip families including a [lip-seal](glossary.md#lip-seal-tip) type, with seal and ejection checked per channel;
2. the volume dispensed per channel, by weight, at three volumes across the pipette's range;
3. the plunger force;
4. all of the above again after 1,000 pick-up and eject cycles.

**Proposed pass figures** (proposed; to be agreed by the builders before the stage starts): all eight tips seated and sealed in at least 999 of 1,000 picks at the nominal position; a seating window of at least +/-0.5 mm; per-channel error and CV no worse than twice the pipette maker's own specification after calibration; 1,000 of 1,000 ejections; less than 1 % volume drift after 1,000 cycles.

**The stop rule and the fallbacks.** If a pressed hand pipette fails these figures, we try lip-seal tips and a [floating (sprung) head](glossary.md#floating-head) on the same rig. If that also fails, we test a bought robot pipette head on the rig. We will not design our own piston.

**What Stage 0 decides.** Which tip family to use. Whether pressed hand pipettes are good enough at all. How stiff any gantry has to be: the deflection at the measured force must stay well inside the measured seating window. And where the 0.5 mm limit in our design really comes from, since nothing in the design record derives it.

**What else would change our mind.** A measured eight-tip force far above 120 N with no tip family that brings it down; drift or wear of a pressed pipette that calibration cannot correct; or evidence that a 30-300 uL eight-channel pipette cannot cover the small additions real procedures need, in which case the first machine needs a second, smaller pipette.

## What could not be sourced

- The ISO 8655-2:2022 tolerance table itself (it is behind a paywall). Only the superseded 2002 values were found, through a university procedure document.
- Why Opentrons and Andrew Alliance moved from hand pipettes to their own motorised pipettes.
- Any measurement of wear or calibration drift in a hand pipette pressed by a robot.
- Any project that sets a hand pipette's volume dial automatically.
- The stiffness, payload and positioning repeatability of the Opentrons OT-2 and Flex gantries.
- Measured stiffness of desktop 3D printers and of tool-changing platforms such as Jubilee.
- Public prices for OEM pipetting modules (Tecan, Hamilton) and for most dedicated dispensers.
- Full texts of several force sources (the robot-arm study, the ClipTip note and two patents) could not be read in full; their figures above come from search summaries and are marked approximate.

[data]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/evidence/pipetting_technology_2026-12-03.json
[rig]: https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/bench_rig
[s1]: https://eppendorf.com/SK-sk/discover/60-years-pipette-anniversary/pipettes-no-longer-suck
[s3]: https://si.edu/object/pipetman-micropipettor:nmah_1427344
[s4]: https://www.hamiltoncompany.com/history
[s6]: https://digital.sciencehistory.org/works/nv935311q
[s10]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7576741
[s11]: https://en.wikipedia.org/wiki/Opentrons
[s14]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7424513/
[s15]: https://docs.opentrons.com/ot-2/pipettes/
[s16]: https://docs.opentrons.com/flex/system-description/pipettes/
[s18]: https://opentrons.com/products/pipettes/
[s19]: https://pdf.medicalexpo.com/pdf/andrew-alliance-sa/better-pipetting-better-data-better-science/107076-152002.html
[s20]: https://www.waters.com/nextgen/us/en/products/laboratory-automation-and-equipment/andrew-plus-pipetting-robot.html
[s23]: https://doi.org/10.1177/2472630319877374
[s24]: https://doi.org/10.1016/j.slast.2024.100239
[s26]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9168727
[s27]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10955647
[bcb]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10955647
[s28]: https://pubs.rsc.org/en/content/articlelanding/2023/dd/d3dd00115f
[s29]: https://journals.sagepub.com/doi/10.1177/2211068215615096
[s30]: https://www.beckman.com/liquid-handlers/echo-acoustic-technology
[s31]: https://help.formulatrix.com/mantis/5.1/Content/Chip_Specifications_Reference.htm
[s37]: https://www.theleeco.com/uploads/2021/12/vhs-series-spotlight.pdf
[s38]: https://assets.thermofisher.com/TFS-Assets/LPD/Specification-Sheets/multidrop-combi-specsheet.pdf
[s39]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7998708
[s43]: https://cdn.standards.iteh.ai/samples/68797/22112a5d4edc44e8b371f0d3db6ef112/ISO-8655-2-2022.pdf
[s44]: https://tecan.com/blog/how-to-choose-the-right-liquid-handling-automation-system-for-your-lab-needs
[s45]: https://www.hamiltoncompany.com/product-specs/6606801-01
[s46]: https://www.labmanager.com/minimizing-cross-contamination-in-automated-liquid-handling-workflows-35194
[s47]: https://www.labmanager.com/environmental-lab-pipetting-techniques-for-viscous-and-volatile-sample-matrices-35510
[s53]: https://www.beckman.com/liquid-handlers/echo-525
[s61]: https://doi.org/10.3390/robotics14010002
[s63]: https://stacks.cdc.gov/view/cdc/216425/cdc_216425_DS1.pdf
[s64]: https://www.mt.com/dam/RAININ/PDFs/ErgoPapers/tr2001_2.pdf
[s65]: https://science-jubilee.readthedocs.io/en/stable/building/pipette_tool.html
[s66]: https://mkdocs-site-pipettin-bot-c53301f6e672325d7f7c6b853ac7d6eb1cdcd9.gitlab.io/Technical-Overview
[s67]: https://doaj.org/article/fa33bf41c8b144c3a28ecbcf26f5fd94
[s68]: https://partnering.tecan.com/cavro-air-displacement-pipettor-for-oem-liquid-handling
[s69]: https://www.hamiltoncompany.com/what-is-co-re-ii-technology
[s70]: https://www.hamiltoncompany.com/automated-liquid-handling/everything-you-need-to-know-about-liquid-handling/using-pressure-data-to-address-challenges-of-automated-pipetting
[s71]: https://docs.opentrons.com/python-api/pipettes/partial-tip-pickup/
[s72]: https://patents.google.com/patent/US9238227
[s73]: https://data.epo.org/publication-server/rest/v1.2/patents/EP1884286NWB1/document.xml
[s74]: https://www.fishersci.at/content/dam/fishersci/en_EU/promotions/TS_ClipTip_Pipetting_Systems/Thermo_Scientific_ClipTip_Technology_Part_2.pdf
[s75]: https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10933411
[s76]: https://patents.google.com/patent/US11534750B2/en
[s79]: https://sienci.com/2022/09/09/stiffness-and-deflection-testing-on-the-longmill-mk2/
[dpette]: https://github.com/Lambda-Biolab/dpette-usb-driver
[picus]: https://github.com/kelvinchow23/picus2
