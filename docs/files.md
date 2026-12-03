# What is in this repository

This page is a guide to the files for someone who has never seen the project. It goes through each part of the machine, shows a picture where one exists, says which single file to open first, and explains the rest. Then it explains the file formats, how to remake the CAD and run the checks, and which folders are old library code.

Remember while you look: every file here describes a design. Nothing has been built or measured. The pictures are rendered from the CAD model, not photographed.

Links on this page go to the files on GitHub. To get everything at once, download the repository as a ZIP from the green "Code" button on the [repository page][repo], or clone it with git.

## The short version

| If you want to... | Open |
|---|---|
| See the whole first-stage machine in 3D | [`machine_MVP_assembly.step`][mvp-step] in a free CAD viewer such as FreeCAD |
| See the full starter machine in 3D | [`machine_S_assembly.step`][s-step] (about 19 MB) |
| Read the list of parts for the first stage | [`parts_MVP.csv`][mvp-parts] in any spreadsheet program |
| See how it is wired | [wiring.csv][wiring] and the overview drawing [`system_blocks.svg`](img/system_blocks.svg) |
| Read the firmware configuration | [printer.cfg][printer-cfg] |
| Understand why it is designed this way | [Why this design](why-this-design.md) and the [build path](build-path.md) |

## The parts of the machine

### The first-stage machine (MVP)

![The first-stage machine, rendered from the CAD](img/renders/1_MVP_three_quarter.jpg)

*The first-stage machine as modelled: one carriage holding the eight-channel pipette over a deck of five used places. Rendered from the CAD; not built.*

**What it is.** The smallest machine in the design: the starter's frame, [gantry](glossary.md#gantry), [deck](glossary.md#deck), drawer and enclosure, with one tool carriage holding one eight-channel 30-300 uL hand pipette, clamped by hand. Its deck uses five places (tips, a reservoir, two plates and tip waste); every other place is blanked. The project calls it the MVP. It is the machine that Stage 1 of the [build path](build-path.md) would build, with one important change still to make: the CAD in the repository today is the tall version of the gantry, and the short redraw is the next CAD task (see [gantry](gantry.md)).

**Open first:** [`cad/lh1/machine_family/out/MVP/machine_MVP_assembly.step`][mvp-step] (7 MB).

**The other files** in [`cad/lh1/machine_family/out/MVP/`][mvp-dir]:

- `parts_MVP.csv`: every part, with quantity, whether it is made or bought, material, process, which sub-assembly it belongs to, its size and mass.
- `report.json`: everything the build script calculated for this machine: size, mass, deck places, clearances, the force audit of each mechanism.
- `mvp_notes.txt`: the build notes in plain text.
- `dxf/`: flat drawings, for laser cutting, of the MVP's own pieces (a blanking plate and the hand-tightened tool clamp). The other flat parts are the starter's, in `out/S/dxf/`.
- `roadmap.json`: the old stage plan. Its stage numbers are out of date; the current plan is the [build path](build-path.md).
- `checks_partial.json`, `head_internal_check.json`: results of the model's own interference checks.

More pictures: [the deck from above](img/renders/2_MVP_deck_top_labelled.jpg), [the carriage and tool](img/renders/3_MVP_carriage_and_tool.jpg), [the MVP beside the full starter](img/renders/4_MVP_beside_full_starter_same_scale.jpg), and the [deck map](img/deck_map_MVP.svg). The generated reference page is [mvp.md](mvp.md).

### The starter (size S)

![The starter, rendered from the CAD](img/renders/1_S_front_three_quarter.jpg)

*The starter as modelled, with the door, roof and right panel hidden. Rendered from the CAD; not built.*

**What it is.** The full first machine the design aims at: two tool carriages, a plate gripper, an eight-bay tool dock (part of the automatic tool exchange that is now deferred), eighteen deck places for modules, tip supply towers and tip parking. It is about 1,456 x 894 x 1,190 mm with its extraction fan and about 150 kg, both estimates from the model.

**Open first:** [`cad/lh1/machine_family/out/S/machine_S_assembly.step`][s-step]. It is about 19 MB and may take a minute to open.

**The other files** in [`cad/lh1/machine_family/out/S/`][s-dir]: `parts_S.csv` (the parts list), `report.json` (the calculations, including the gantry stiffness figures quoted on the [gantry](gantry.md) page), `family_S.json` (the deck layout in a form a planning program can read), `dxf/` (thirteen flat drawings for laser-cut deck strips and panels), `proposed_build_parts_S.yaml` (a proposed list of parts to buy and make), `parts_S_vs_rev_L.json` (a comparison with an earlier revision) and `checks_partial.json`.

More pictures: [the tool dock](img/renders/3_S_dock.jpg), [tip parking](img/renders/5_S_tip_parking.jpg), the [deck map](img/deck_map_S.svg).

### The larger sizes (M and L)

![The starter beside the large size, same scale](img/renders/4_S_beside_L_same_scale.jpg)

*The starter (left) and the large size (right) at the same scale. The machine grows in depth only. Rendered from the CAD; not built.*

**What it is.** The same machine made deeper: M adds one row of deck places and L adds two, for 23 and 28 places. Width, height, gantry and head stay the same. These are the last stage of the [build path](build-path.md).

**Open first:** [`cad/lh1/machine_family/out/L/parts_L.csv`][l-parts]. There is no assembled 3D file for M or L in the repository; according to its own notes, the build script writes one when run with `--step-all`.

**The other files:** `report.json`, `family_M.json`/`family_L.json` and `checks_partial.json` in [out/M/][m-dir] and [out/L/][l-dir]; the upgrade kits from one size to the next are in [`kit_S_to_M.csv`][kit-sm], [`kit_M_to_L.csv`][kit-ml] and [kits.json][kits]. A drawing of the three outlines is [`outline_sizes.svg`](img/outline_sizes.svg).

### The head and the pipette tools

![The carriage and the eight-channel tool](img/renders/3_MVP_carriage_and_tool.jpg)

*One tool carriage with the eight-channel tool. Rendered from the CAD; not built.*

**What it is.** The parts that carry and work the pipettes. Each tool is a bought hand pipette held in a machined cradle on a tool plate. The carriage has its own Z axis and a small motor (the "pusher") that presses the pipette's plunger. The tool plate sits on three balls in vee-shaped seats, a [kinematic coupling](glossary.md#kinematic-coupling), so it goes back to the same place each time it is fitted. This folder also holds the latch and dock for the automatic tool exchange that failed two design checks and is now deferred; those files are kept for the record.

**Open first:** [`cad/lh1/head_l/out/head_l_assembly.step`][head-step].

**The other files** in [`cad/lh1/head_l/out/`][head-dir]: one STEP file per part, named by a part code (`CP-L_carriage_plate`, `TPL-L_tool_plate`, `CBL-M300_cradle_body` for the eight-channel 30-300 uL cradle, and so on); `head_l_parts.csv` (the parts list); `report.json` (masses, forces and the stiffness rows); and the latch files (`LTG-L_...`, `LA-L_...`, `DB-L2_dock_base`). Some cradle and Z-axis parts that the current head still uses come from the older folder [cad/lh1/head/][head-old]. A drawing of the deferred exchange sequence is [`tool_exchange_sequence.svg`](img/tool_exchange_sequence.svg).

### The bench rig (the pipette test stand)

There is no rendered picture of the bench rig yet.

**What it is.** One vertical axis, one pipette in its cradle, the plunger pusher, load cells and a balance, on a bench, with no gantry. It is meant to measure plunger force, tip pick-up and strip forces and dispensed volume before any machine is bought. In the [build path](build-path.md) it is Stage 0, with one addition that is not yet drawn: an adjustable sideways offset and tilt between the head and the tip rack. The generated reference page is [bench-rig.md](bench-rig.md).

**Open first:** [`cad/lh1/bench_rig/out/br1_assembly.step`][rig-step].

**The other files:** in [`cad/lh1/bench_rig/out/`][rig-dir], `BR1_parts_list.csv`, `report.json`, and one STEP (and DXF for flat parts) per part; in [electronics/lh1/][elec-dir], `bench_rig_bom.csv` (electrical parts) and `bench_rig_wiring.csv`; and the firmware configuration [`firmware/lh1/bench_rig.cfg`][rig-cfg].

### The thermocycler module (TC-1)

There is no rendered picture of the thermocycler yet.

**What it is.** A deck module that heats and cools one 96-well plate, with a heated lid that the machine opens and closes. It is the last module in Stage 5 of the [build path](build-path.md), and its lid clamp currently fails the design's own force margin (see [open problems](open-problems.md)).

**Open first:** [`cad/lh1/thermocycler/out/tc1_assembly_lid_closed.step`][tc-step] (and `tc1_assembly_lid_open.step` for the open position).

**The other files** in [cad/lh1/thermocycler/out/][tc-dir]: one STEP per part, DXF files for the flat sheet parts (the `_flat.dxf` files are bent sheet parts unfolded), STL files for printed parts, `report.json` and `tc1_protocol.yaml` (the proposed command interface between the machine and the module's own controller).

### The electrical design

![System blocks](img/system_blocks.svg)

*How the electrical parts connect, drawn from the electrical design file.*

**What it is.** The power supplies, controller boards, motor drivers, sensors and safety relays, and every cable between them. Mains wiring and the safety relays need a competent person; read [safety](safety.md) first.

**Open first:** [electronics/lh1/system.yaml][system-yaml]. It is a text file that lists every device, power rail and signal, with comments.

**The other files** in [electronics/lh1/][elec-dir]:

- `wiring.csv`: the wiring list, one row per cable: where it starts and ends, which pins, what it carries, wire size, length, connector, and the fuse that protects it.
- `electrical_bom.csv`: the electrical parts to buy.
- `control_bay.yaml`, `cable_types.yaml`, `harness_style.yaml`: the layout of the control compartment, the cable types and how the harness drawing is styled.
- [harness.svg][harness]: a drawing of the wiring harness.
- `out/`: generated results, including the first-stage machine's own wiring list and parts in `out/mvp/`, and the firmware configuration resolved for each size.
- `check.py`, `fw_render_check.py` and their case files (`guard_cases*.yaml`): the paper checks described below.

### The firmware

There is no picture for the firmware.

**What it is.** The configuration for [Klipper](glossary.md#klipper), the open-source firmware that drives the motors and reads the switches. Klipper normally runs 3D printers; here it is set up for a liquid handler, with safety macros that refuse unsafe commands (for example moving into the dock with tips on). Klipper itself has not yet loaded this configuration. The program that would plan runs and send commands to Klipper is not in this repository.

**Open first:** [firmware/lh1/printer.cfg][printer-cfg], the shared core.

**The other files** in [firmware/lh1/][fw-dir]: one file per size (`lh1_size_S.cfg`, `_M`, `_L`), `printer_MVP.cfg`, the file Klipper would load for the first-stage machine (the core without the devices it does not have), with `lh1_profile_MVP.cfg`, which makes commands for those absent devices refuse; and `bench_rig.cfg` for the test stand. The MVP files are generated by `electronics/lh1/gen_size_files.py`: change the core and regenerate them rather than editing them.

## The file formats

| Format | What it is | Free programs that open it |
|---|---|---|
| `.step` | A 3D model in the standard exchange format for CAD (ISO 10303). It holds exact solid shapes, so it can be measured and machined from. Most files here are single parts; the `_assembly.step` files hold whole machines. | FreeCAD; most CAD programs import it; some online viewers |
| `.dxf` | A flat 2D drawing, used here for parts cut from sheet by laser or waterjet. Send it to a cutting service with the material and thickness from the parts list. | LibreCAD, QCAD, FreeCAD, Inkscape |
| `.stl` | A 3D mesh of triangles, used here for the few 3D-printed parts. Load it into a slicer. | PrusaSlicer, Cura, FreeCAD |
| `.py` in `cad/` | Python scripts using [CadQuery](glossary.md#cadquery) ([its documentation](https://cadquery.readthedocs.io/)), a library that builds 3D models from code. Every STEP, DXF, STL, parts list and report here is made by these scripts. To change a part, change the script and run it again; do not edit the outputs. | Any text editor; CQ-editor shows the models |
| `.csv` | A table in plain text: parts lists, the wiring list, upgrade kits. | Any spreadsheet program, such as LibreOffice Calc |
| `.json`, `.yaml` | Structured text: the reports written by the build scripts, the electrical design, check cases. | Any text editor; a web browser shows JSON neatly |
| `.cfg` | Klipper configuration: plain text, one section per device. | Any text editor |
| `.svg`, `.png`, `.jpg` | Drawings (SVG, with a PNG copy) and rendered pictures (JPG). | A web browser |

## How to remake the CAD and run the checks

You need Python 3.12 and, for the CAD, the CadQuery library, which is large. The checks do not need CadQuery. From the repository's top folder:

```sh
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
pip install cadquery==2.5.2 ezdxf==1.4.5        # only if you want to remake the CAD

python cad/lh1/machine_family/build.py MVP       # the first-stage machine: report, parts list, STEP and DXF
python cad/lh1/machine_family/build.py S         # the starter (writes a 19 MB STEP file)
python cad/lh1/machine_family/build.py M L       # the larger sizes: reports and parts lists
python cad/lh1/bench_rig/build.py                # the bench rig (slow: about 15 minutes)
python cad/lh1/thermocycler/build.py             # the thermocycler module
python cad/lh1/head_l/build.py                   # the head, cradles, tool plate and the deferred latch and dock

python electronics/lh1/check.py                  # electrical design and Klipper configuration, checked on paper
python electronics/lh1/fw_render_check.py        # firmware safety macros against their test cases
python tools/make_drawings.py                    # the drawings in docs/img from the CAD and electrical reports
python tools/make_explainer_drawings.py          # the build path, gantry, which-machine and open-machines drawings
python tools/make_landscape_table.py             # the tables on the "other machines" page
python tools/check_no_private_content.py         # fails if any forbidden word is in the repository
python tools/check_site.py                       # links, images and website safety of README.md and docs/
pytest -q tests                                  # all of the above checks as tests, plus a CAD smoke test
```

The scripts write over their outputs in place, so run them on a clean copy and look at what changed with `git diff`. A PNG copy of each drawing needs the `cairosvg` package; without it the scripts write only the SVG and say so.

What the checks do, and what they do not: `check.py` compares the electrical design with the wiring list, the parts list and the firmware configuration and reports mismatches. `fw_render_check.py` runs each firmware safety macro against a list of cases and checks that unsafe commands are refused. The CAD scripts check their own models for parts that collide and for mechanisms that fail their force margin. These compare files with each other. None of them tests a machine.

## Folders that are current, and folders that are library code

| Folder | Status |
|---|---|
| `cad/lh1/machine_family/` | **Current.** The machine in every size, including the MVP. |
| `cad/lh1/head_l/` | **Current** for the head and tools; the latch and dock in it are deferred. |
| `cad/lh1/bench_rig/`, `cad/lh1/thermocycler/` | **Current.** |
| `cad/lh1/head/`, `cad/lh1/deck_modules/`, `cad/lh1/deck_k/` | **Mixed.** Parts the current design still uses (cradles, Z-axis parts, deck inserts, tip waste) and library code from earlier revisions that the current scripts import. |
| `cad/lh1/machine_l/`, `cad/lh1/size_family/`, `cad/lh1/assembly/`, `cad/lh1/frame_gantry/` | **Library code and reports from earlier revisions.** The current scripts read them; they hold no current CAD of their own. |
| `cad/lh1/params.py` | Shared dimensions and loads used by all the CAD scripts. |
| `cad/lh1/visualise/` | The scripts that render the pictures in `docs/img/renders/`. |
| `electronics/lh1/` | **Current** electrical design. |
| `electronics/lh1/hib1/`, `electronics/tcb1/`, `firmware/tcb1/` | **Retired.** Custom circuit boards replaced by bought parts; kept for the record (each folder has a `RETIRED.txt`). |
| `firmware/lh1/` | **Current** Klipper configuration. |
| `evidence/` | Sourced research used by these pages: the comparison with commercial machines, the survey of open machines, the pipetting research, and a note on sourcing the plunger actuator. |
| `tools/` | The drawing and table scripts, the checkers, and small helper libraries in `tools/vendor/`. |
| `tests/` | The tests that CI runs on every change. |
| `docs/` | This website. |

[repo]: https://github.com/neurogenomics/lh1-liquid-handler
[mvp-step]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/MVP/machine_MVP_assembly.step
[mvp-parts]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/MVP/parts_MVP.csv
[mvp-dir]: https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/machine_family/out/MVP
[s-step]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/S/machine_S_assembly.step
[s-dir]: https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/machine_family/out/S
[m-dir]: https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/machine_family/out/M
[l-dir]: https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/machine_family/out/L
[l-parts]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/L/parts_L.csv
[kit-sm]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/kit_S_to_M.csv
[kit-ml]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/kit_M_to_L.csv
[kits]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/machine_family/out/kits.json
[head-step]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/head_l/out/head_l_assembly.step
[head-dir]: https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/head_l/out
[head-old]: https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/head
[rig-step]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/bench_rig/out/br1_assembly.step
[rig-dir]: https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/bench_rig/out
[rig-cfg]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/firmware/lh1/bench_rig.cfg
[tc-step]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/cad/lh1/thermocycler/out/tc1_assembly_lid_closed.step
[tc-dir]: https://github.com/neurogenomics/lh1-liquid-handler/tree/main/cad/lh1/thermocycler/out
[elec-dir]: https://github.com/neurogenomics/lh1-liquid-handler/tree/main/electronics/lh1
[system-yaml]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/electronics/lh1/system.yaml
[wiring]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/electronics/lh1/wiring.csv
[harness]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/electronics/lh1/harness.svg
[printer-cfg]: https://github.com/neurogenomics/lh1-liquid-handler/blob/main/firmware/lh1/printer.cfg
[fw-dir]: https://github.com/neurogenomics/lh1-liquid-handler/tree/main/firmware/lh1
