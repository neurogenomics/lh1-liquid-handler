# LH-1

**A published design for an enclosed, eight-channel liquid-handling robot that a careful amateur could build from bought parts. Nothing has been built or measured yet.**

![Computer render of the LH-1 first-stage machine: an aluminium frame with see-through panels, a blue gantry beam carrying one eight-channel pipette, and a green deck with a tip rack, a reservoir and two plates](img/renders/1_MVP_three_quarter.jpg)

*A render of the design, not a photograph: designed, not built, not measured.*

## Where the project stands

LH-1 is an open design plus a staged test programme. Every CAD file, wiring list and firmware setting is public under an open hardware licence ([CERN-OHL-S v2](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/LICENSE)). There is no machine yet, no measured figure, no costed parts list for the current design, and no safety assessment. Every number on these pages is labelled as calculated, assumed or taken from a named source.

The **target** is a machine that no open project yet offers with full files: enclosed, eight channels, many plates, a plate mover and heating and cooling modules, built from hobby-grade bought parts, with parametric CAD anyone can change. The first thing we expect to contribute is smaller and more useful: measured data on how reliably eight pipette tips seat, against force and misalignment, and how much a low-cost gantry bends while they do.

## Start here

**[Is it for you?](alternatives.md)**
It is meant for small labs doing multi-step plate work with a fresh tip per sample, in small irregular batches, who want to own and change their machine, and for build groups and workshops. It is not for you if you need a machine next month (buy one), if your work is the same reagents across many plates (use a dispenser), if you need one channel over one plate (convert a 3D printer), or if you need validated work. The alternatives page puts each argument against LH-1 at its strongest.

**[The build path](build-path.md)**
What gets built first and what it must prove. Stage 0 is a test stand for the pipette head alone, with no gantry. Each stage has proposed pass figures, a stop rule, and the files to open. Every stage needs an owner.

**[Why this design](why-this-design.md)**
Each part of the machine, the reason recorded for it, what other open projects did, and a verdict on how well each is justified. Fourteen choices have no recorded reason, and they are listed.

> **The open question.** We do not know how hard you have to push to seat eight tips at once, nor how far off-centre a tip can be and still seat. The design assumed 120 N. Published per-tip figures suggest anywhere from about 40 N to over 400 N for eight, depending on the tip (our arithmetic on figures read from patent summaries). No open project has published this number, and every project that measured tip loading found it was where things failed. The whole design hangs on it, so Stage 0 measures it first. The [gantry page](gantry.md) explains why it matters so much for a beam with a long drop to the nozzle.

## What we got wrong

We designed automatic tool exchange twice and it failed two independent design checks, so it is deferred. We raised the beam for a tool dock and the first-stage machine inherited the height without the dock; it is being redrawn short. We assumed the tip force. We designed for two weeks before comparing with other open machines. There is no costed parts list. The full list is in the [README](https://github.com/neurogenomics/lh1-liquid-handler#what-we-got-wrong).

## All pages

**The story**

- [Is it for you? The arguments against LH-1](alternatives.md)
- [The build path](build-path.md)
- [Why each part is as it is](why-this-design.md)
- [The gantry question](gantry.md)
- [Pipetting: history, options and tip forces](pipetting.md)
- [Every open-source liquid handler we found](landscape.md)
- [What is in the repository](files.md)
- [Glossary](glossary.md)

**Reference (generated from the design files)**

- [The first-stage machine (MVP)](mvp.md)
- [Bench rig (the Stage 0 test stand)](bench-rig.md)
- [Capabilities as designed](capabilities.md)
- [Comparison with the Opentrons Flex and OT-2, the Hamilton STARlet and the Duke Open Liquid Handler](comparison.md)
- [Architecture](architecture.md)
- [Design decisions](design-decisions.md)
- [Open problems](open-problems.md)
- [Safety](safety.md)
- [Pictures](pictures.md)
- [Drawings](drawings.md)

**Project**

- [Source repository](https://github.com/neurogenomics/lh1-liquid-handler)
- [Contributing](https://github.com/neurogenomics/lh1-liquid-handler/blob/main/docs/CONTRIBUTING.md)
