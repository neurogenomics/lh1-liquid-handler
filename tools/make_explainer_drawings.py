#!/usr/bin/env python3
"""Draw the four explanatory figures used by the README and the website.

Run from the repository root:   python tools/make_explainer_drawings.py
Writes: docs/img/build_path.svg, gantry_lever.svg, which_machine.svg, open_machines_map.svg, and a PNG copy of each
        (PNG needs cairosvg; if this interpreter lacks it, another python3 on the PATH that has it is used; otherwise the
        PNGs are skipped and the script says so).

Pure Python writing SVG. Every figure sits on its own white card with dark ink, so it reads the same on a white or a
dark page. The figures are diagrams of the argument, not drawings of parts: the numbers on them are quoted from the
documents named beside each function, and every one is labelled calculated, assumed or proposed. Nothing is built or
measured.
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / "docs" / "img"
FONT = "Helvetica, Arial, 'DejaVu Sans', sans-serif"
INK, MUTED, LINE = "#1b1f24", "#4b5563", "#9ca3af"
BLUE, BLUE_BG = "#1d4ed8", "#dbeafe"
GREEN_BG, AMBER_BG, GREY_BG, RED = "#dcfce7", "#fef3c7", "#f3f4f6", "#b91c1c"
STATUS = "LH-1 is a design. Nothing is built or measured."
CHAR_W = 0.47          # average glyph width as a fraction of the font size (Helvetica, mixed text)


def wrap(s: str, width_px: float, size: float) -> list[str]:
    n = max(8, int(width_px / (size * CHAR_W)))
    out = []
    for para in str(s).split("\n"):
        cur = ""
        for w in para.split():
            if cur and len(cur) + 1 + len(w) > n:
                out.append(cur)
                cur = w
            else:
                cur = f"{cur} {w}".strip()
        out.append(cur)
    return out


class Svg:
    def __init__(self, w: int, h: int, title: str, subtitle: str = ""):
        self.w, self.h, self.items, self.title = w, h, [], title
        self.text(28, 44, title, size=26, weight="bold")
        if subtitle:
            self.text(28, 72, subtitle, size=16, fill=MUTED)

    def fit(self, h):
        """set the card height once the content is laid out"""
        self.h = int(h)

    def rect(self, x, y, w, h, fill="none", stroke=INK, sw=1.5, rx=6, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" '
                          f'stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def line(self, x1, y1, x2, y2, stroke=INK, sw=1.5, arrow=False, dash=None, start_arrow=False):
        a = ' marker-end="url(#arr)"' if arrow else ""
        a += ' marker-start="url(#arr)"' if start_arrow else ""
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" '
                          f'stroke-width="{sw}"{a}{d}/>')

    def path(self, d, stroke=INK, sw=1.5, fill="none", arrow=False, dash=None):
        a = ' marker-end="url(#arr)"' if arrow else ""
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(f'<path d="{d}" stroke="{stroke}" stroke-width="{sw}" fill="{fill}"{a}{ds}/>')

    def circle(self, x, y, r, fill="none", stroke=INK, sw=2):
        self.items.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def text(self, x, y, s, size=16, anchor="start", weight="normal", fill=INK, italic=False):
        st = ' font-style="italic"' if italic else ""
        for i, ln in enumerate(str(s).split("\n")):
            self.items.append(f'<text x="{x:.1f}" y="{y + i * size * 1.25:.1f}" font-family="{FONT}" font-size="{size}" '
                              f'font-weight="{weight}" text-anchor="{anchor}" fill="{fill}"{st}>{escape(ln)}</text>')

    def para(self, x, y, s, width, size=16, **kw) -> float:
        """wrapped text; returns the y below the last line"""
        lines = wrap(s, width, size)
        self.text(x, y, "\n".join(lines), size=size, **kw)
        return y + len(lines) * size * 1.25

    def box(self, x, y, w, head, body, fill=GREY_BG, stroke=INK, dash=None, head_size=20, body_size=17, pad=14):
        """a box sized to its wrapped text; returns its height"""
        hl = wrap(head, w - 2 * pad, head_size)
        bl = []
        for b in body:
            bl += wrap(b, w - 2 * pad, body_size)
        h = pad + len(hl) * head_size * 1.25 + (6 + len(bl) * body_size * 1.3 if bl else 0) + pad - 4
        self.rect(x, y, w, h, fill=fill, stroke=stroke, dash=dash)
        yy = y + pad + head_size * 0.9
        self.text(x + pad, yy, "\n".join(hl), size=head_size, weight="bold")
        yy += len(hl) * head_size * 1.25 + 4
        for i, ln in enumerate(bl):
            self.text(x + pad, yy + i * body_size * 1.3, ln, size=body_size)
        return h

    def svg(self) -> str:
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{escape(self.title)}">'
                f'<title>{escape(self.title)}</title>'
                '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="13" markerHeight="13" '
                f'markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>')
        card = (f'<rect x="0.5" y="0.5" width="{self.w - 1}" height="{self.h - 1}" rx="10" fill="#ffffff" '
                f'stroke="#d1d5db" stroke-width="1"/>')
        status = (f'<text x="28" y="{self.h - 18}" font-family="{FONT}" font-size="14" fill="{MUTED}">'
                  f'{escape(STATUS)}</text>')
        return head + card + "\n".join(self.items) + status + "</svg>\n"


def save(name: str, s: Svg, written: list):
    (IMG / f"{name}.svg").write_text(s.svg())
    written.append(name)


# ---------------------------------------------------------------------------------------------------------------------
def build_path(written):
    """docs/build-path.md: stages 0-7, the paper work beside Stage 0, the optional router branch, tool exchange deferred"""
    W, H = 1240, 1290
    s = Svg(W, H, "The LH-1 build path",
            "Each stage must pass before the next starts. All pass figures are proposed, to be agreed before the stage.")
    X, BW = 40, 640
    SX, SW = 740, 460
    y = 104
    stages = [
        ("Stage 0. Pipette test stand",
         ["One vertical axis, one pipette in its cradle, the plunger pusher, load cells and a balance. No gantry.",
          "Proves: eight tips seat and seal against sideways offset and tilt; volume per channel by weight; forces.",
          "Stop rule: if a pressed hand pipette fails, try lip-seal tips and a sprung head; then a bought robot "
          "pipette head. We will not design our own piston."], BLUE_BG),
        ("Stage 1. Move liquid",
         ["One eight-channel head over five fixed places: tips, reservoir, two plates, tip waste.",
          "Proves: a full 96-well plate filled within tolerance; 1,920 tips with no failure; nozzle deflection and "
          "repeatability measured.",
          "Stop rule: if deflection or repeatability fails, fix the gantry before adding anything."], BLUE_BG),
        ("Stage 2. Run a real procedure unattended",
         ["Software: deck definitions, catching a missed tip, error recovery, a log.",
          "Proves: five runs in a row with no undetected error, compared with the same work by hand."], BLUE_BG),
        ("Stage 3. Second carriage with a single-channel pipette", [], GREY_BG),
        ("Stage 4. Plate gripper and lids", [], GREY_BG),
        ("Stage 5. Deck modules, one at a time",
         ["Magnet, heater-shaker, cold block, then the thermocycler."], GREY_BG),
        ("Stage 6. Cameras, tip supply towers, tip parking", [], GREY_BG),
        ("Stage 7. Larger sizes (M and L)", [], GREY_BG),
    ]
    tops, bottoms = [], []
    for i, (head, body, fill) in enumerate(stages):
        h = s.box(X, y, BW, head, body, fill=fill, head_size=21 if i < 3 else 20)
        tops.append(y)
        bottoms.append(y + h)
        y += h + 30
    for i in range(len(stages) - 1):
        s.line(X + BW / 2, bottoms[i] + 2, X + BW / 2, tops[i + 1] - 3, arrow=True, sw=2)

    # paper work beside Stage 0
    ph = s.box(SX, tops[0], SW, "In parallel with Stage 0, on paper",
               ["Redraw the gantry short: a low beam and about 150 mm of Z travel instead of 345 mm.",
                "Cost the parts for Stages 0 and 1.",
                "A tolerance stack-up that decides belts or screws.",
                "A competent review of the mains wiring and interlocks."], fill=AMBER_BG, dash="7 5")
    s.line(SX - 4, tops[0] + 40, X + BW + 4, tops[0] + 40, dash="5 4", sw=1.5)

    # optional router branch beside Stage 1
    by = max(tops[1], tops[0] + ph + 24)
    bh = s.box(SX, by, SW, "Optional shortcut: a branch, not a stage",
               ["If Stage 0 passed and the short gantry is not ready: mount the same head on a bought hobby CNC router "
                "with rails, ball screws and a fixed bed.",
                "Untested. It must push at least 180 N down and hold 0.4 mm at the nozzle. Nobody has built a liquid "
                "handler on one."], fill=GREEN_BG, dash="7 5")
    s.path(f"M{X + BW + 4},{bottoms[0] - 20} C{X + BW + 40},{bottoms[0] - 20} {SX - 40},{by + 30} {SX - 4},{by + 30}",
           arrow=True, dash="5 4")
    s.path(f"M{SX - 4},{by + bh - 20} C{SX - 50},{by + bh - 20} {X + BW + 50},{tops[2] + 30} {X + BW + 4},{tops[2] + 30}",
           arrow=True, dash="5 4")
    s.text(SX + 10, by + bh + 26, "If the router carries the head well, LH-1's own", size=16, fill=MUTED, italic=True)
    s.text(SX + 10, by + bh + 46, "frame may not be justified for this stage.", size=16, fill=MUTED, italic=True)

    # deferred tool exchange
    dy = max(tops[4], by + bh + 90)
    s.box(SX, dy, SW, "Deferred, not numbered: automatic tool exchange",
          ["Failed two independent design checks. Until a coupling is proven on the test stand, pipettes are changed "
           "by hand: one screw on a clamp, about a minute.",
           "If it returns, it will adopt the twist-lock kinematic coupling that open tool-changing machines use."],
          fill="#ffffff", stroke=LINE, dash="3 5")
    s.text(SX + SW / 2, dy - 12, "set aside", size=14, anchor="middle", fill=MUTED, italic=True)
    s.fit(bottoms[-1] + 60)
    save("build_path", s, written)


# ---------------------------------------------------------------------------------------------------------------------
def gantry_lever(written):
    """docs/gantry.md. Figures: cad/lh1/machine_family/out/S/report.json -> stiffness (0.26 mm at 120 N, 0.32 mm at
    150 N horizontal; 0.4 mm rule, 0.5 mm limit), the drop of about 490 mm from beam mid-height to the nozzle and the
    102.5 mm offset (MVP report deck_places and head geometry), 331 mm drop in revisions H-K (head_l build notes).
    The 250 N figure is a linear scaling of the 150 N rows. Drawn to scale vertically (0.8 px per mm)."""
    W = 1240
    s = Svg(W, 1000, "Why the tall gantry is the weak point",
            "Side view. Pushing eight tips on pushes the head back up. A small turn at the beam becomes a sideways "
            "shift at the tips.")
    k = 0.8                      # px per mm
    BEAM_Y = 300

    def panel(cx, drop, label, sub):
        beam_y = BEAM_Y
        bw, bh = 50 * k, 100 * k
        s.rect(cx - bw / 2, beam_y - bh / 2, bw, bh, fill="#e5e7eb", stroke=INK, sw=2, rx=2)
        s.rect(cx - bw / 2 + 4, beam_y - bh / 2 + 4, bw - 8, bh - 8, fill="#ffffff", stroke=INK, sw=1, rx=1)
        s.text(cx - bw / 2 - 10, beam_y + 52, "beam", size=16, anchor="end", weight="bold")
        front = cx + bw / 2
        nx = front + 102.5 * k
        ny = beam_y + drop * k
        s.rect(front, beam_y - 26, 12, 16, fill="#9ca3af", stroke=INK, sw=1, rx=1)
        s.rect(front, beam_y + 10, 12, 16, fill="#9ca3af", stroke=INK, sw=1, rx=1)
        plate_x = front + 12
        pip_top = ny - 230 * k
        plate_h = (pip_top + 60) - (beam_y - 40)
        s.rect(plate_x, beam_y - 40, 12, plate_h, fill="#cbd5e1", stroke=INK, sw=1.5, rx=1)
        s.rect(plate_x + 12, pip_top, nx - plate_x - 12 + 22, ny - 18 - pip_top, fill="#f1f5f9", stroke=INK, sw=1.5, rx=4)
        s.text((plate_x + nx + 22) / 2 + 6, pip_top + 28, "pipette", size=15, anchor="middle")
        s.text((plate_x + nx + 22) / 2 + 6, pip_top + 47, "on its", size=15, anchor="middle")
        s.text((plate_x + nx + 22) / 2 + 6, pip_top + 66, "Z axis", size=15, anchor="middle")
        s.text(plate_x - 6, beam_y + 110, "carriage", size=14, anchor="end", fill=MUTED)
        s.text(plate_x - 6, beam_y + 127, "plate", size=14, anchor="end", fill=MUTED)
        s.rect(nx - 6, ny - 18, 12, 18, fill="#94a3b8", stroke=INK, sw=1, rx=1)
        s.path(f"M{nx - 6},{ny} L{nx - 2},{ny + 47} L{nx + 2},{ny + 47} L{nx + 6},{ny} Z", fill="#e0f2fe", sw=1.2)
        s.rect(nx - 60, ny + 22, 120, 34, fill=BLUE_BG, stroke=INK, sw=1.2, rx=3)
        s.text(nx + 66, ny + 46, "tip rack", size=15)
        ang = 2.0
        s.items.append(f'<g transform="rotate({-ang} {cx} {beam_y})" opacity="0.6">'
                       f'<rect x="{plate_x:.1f}" y="{beam_y - 40:.1f}" width="12" height="{plate_h:.1f}" '
                       f'fill="none" stroke="{RED}" stroke-width="1.5" stroke-dasharray="5 4"/>'
                       f'<rect x="{plate_x + 12:.1f}" y="{pip_top:.1f}" width="{nx - plate_x - 12 + 22:.1f}" '
                       f'height="{ny - pip_top:.1f}" fill="none" stroke="{RED}" stroke-width="1.5" stroke-dasharray="5 4"/>'
                       f'</g>')
        s.line(nx - 85, ny + 40, nx - 85, ny - 45, stroke=BLUE, sw=4, arrow=True)
        s.text(nx - 95, ny - 12, "push back", size=15, anchor="end", fill=BLUE, weight="bold")
        s.text(nx - 95, ny + 7, "from the tips", size=15, anchor="end", fill=BLUE, weight="bold")
        dx = cx - bw / 2 - 80
        s.line(dx, beam_y, dx, ny, start_arrow=True, arrow=True, sw=1.5)
        s.line(dx - 8, beam_y, cx - bw / 2 - 4, beam_y, stroke=LINE, sw=1, dash="3 3")
        s.line(dx - 8, ny, nx - 100, ny, stroke=LINE, sw=1, dash="3 3")
        s.text(dx - 12, (beam_y + ny) / 2 - 10, label, size=20, anchor="end", weight="bold")
        s.text(dx - 12, (beam_y + ny) / 2 + 12, sub, size=14, anchor="end", fill=MUTED)
        oy = beam_y - bh / 2 - 24
        s.line(front, oy, nx, oy, start_arrow=True, arrow=True, sw=1.2)
        s.line(nx, oy - 6, nx, pip_top - 4, stroke=LINE, sw=1, dash="3 3")
        s.line(front, oy - 6, front, beam_y - bh / 2, stroke=LINE, sw=1, dash="3 3")
        s.text((front + nx) / 2, oy - 8, "102.5 mm", size=14, anchor="middle")
        r = 72
        a1, a2 = math.radians(250), math.radians(195)
        p1 = (cx + r * math.cos(a1), beam_y + r * math.sin(a1))
        p2 = (cx + r * math.cos(a2), beam_y + r * math.sin(a2))
        s.path(f"M{p1[0]:.1f},{p1[1]:.1f} A {r} {r} 0 0 0 {p2[0]:.1f},{p2[1]:.1f}", stroke=RED, sw=2.5, arrow=True)
        s.text(p2[0] - 8, p2[1] - 18, "small turn", size=15, anchor="end", fill=RED, weight="bold")
        s.text(p2[0] - 8, p2[1] + 1, "at the beam", size=15, anchor="end", fill=RED, weight="bold")
        return nx, ny

    nx, ny = panel(340, 491, "about 490 mm", "beam to nozzle, from the CAD")
    s.line(nx + 12, ny - 9, nx + 70, ny - 9, stroke=RED, sw=3, arrow=True)
    s.text(nx + 78, ny - 22, "sideways shift", size=16, fill=RED, weight="bold")
    s.text(nx + 78, ny - 3, "at the tips", size=16, fill=RED, weight="bold")
    s.text(40, 122, "As drawn now: tall beam, raised for a tool dock", size=19, weight="bold")

    nx2, ny2 = panel(960, 331, "shorter", "not yet drawn")
    s.line(nx2 + 12, ny2 - 9, nx2 + 46, ny2 - 9, stroke=RED, sw=3, arrow=True)
    s.text(nx2 + 54, ny2 - 22, "smaller", size=16, fill=RED, weight="bold")
    s.text(nx2 + 54, ny2 - 3, "shift", size=16, fill=RED, weight="bold")
    s.text(660, 122, "Short redraw: the next CAD task", size=19, weight="bold")
    s.text(660, 144, "drawn at the 331 mm of earlier revisions, whose beam was 145 mm lower", size=14, fill=MUTED)
    s.line(640, 110, 640, ny + 70, stroke="#e5e7eb", sw=1.5)
    s.text(W - 40, ny + 80, "The turn is exaggerated for clarity (dashed red).", size=14, anchor="end", fill=MUTED,
           italic=True)

    yb = ny + 105
    s.rect(40, yb, W - 80, 170, fill=AMBER_BG, stroke=INK, sw=1.2)
    s.text(60, yb + 30, "Calculated sideways shift at the nozzle on the tall gantry", size=18, weight="bold")
    s.text(60, yb + 52, "Hand formulas with estimated joint, rail and belt stiffness. No finite-element analysis. "
           "Nothing measured.", size=15, fill=MUTED)
    for i, (big, small) in enumerate([("0.26 mm at 120 N", "the assumed eight-tip force"),
                                      ("0.32 mm at 150 N", "the design load"),
                                      ("about 0.53 mm at 250 N", "over the 0.5 mm limit")]):
        x = 60 + i * 380
        s.text(x, yb + 90, big, size=21, weight="bold")
        s.text(x, yb + 112, small, size=15)
    s.text(60, yb + 148, "Design rule 0.4 mm; limit 0.5 mm (never derived). Shift = turn at the beam x drop to the "
           "nozzle. The short redraw's figure is not yet calculated.", size=15)
    s.fit(yb + 170 + 50)
    save("gantry_lever", s, written)


# ---------------------------------------------------------------------------------------------------------------------
def which_machine(written):
    """docs/alternatives.md decision guide."""
    W, H = 1240, 900
    s = Svg(W, H, "Which machine for which job", "Start from the work you do, not from the machine.")
    rows = [
        ("One channel and one plate",
         "Convert a 3D printer, or build an open single-channel machine",
         "Printer conversions cost about USD 150-400 as published (liquid-handler-marlin, i3mega-pipettebot, PALH). "
         "Measured single-channel builds: BioCloneBot, OTTO.", GREEN_BG),
        ("The same reagents added across many plates",
         "A bulk or non-contact dispenser",
         "Peristaltic or micro-diaphragm dispensers fill whole plates fast. They dispense only.", AMBER_BG),
        ("Transfers under a microlitre",
         "An acoustic or micro-diaphragm dispenser",
         "Drops of nanolitres with no tips. They cannot aspirate from a sample well.", AMBER_BG),
        ("Multi-step plate work, a fresh tip per sample, small irregular batches",
         "One tip-based eight-channel machine",
         "Aspirates, mixes, dilutes, clears beads on a magnet. A commercial low-cost robot does this today. "
         "This is what LH-1 is designed for; it is not built.", BLUE_BG),
        ("You need it working next month",
         "Buy a commercial robot",
         "Built, measured and supported. Every commercial machine beats LH-1 today on every measured property, "
         "because LH-1 has none.", GREY_BG),
    ]
    LX, LW, RX, RW = 40, 430, 560, 640
    s.text(LX, 112, "If your work is...", size=19, weight="bold", fill=MUTED)
    s.text(RX, 112, "...look at", size=19, weight="bold", fill=MUTED)
    y = 130
    for left, right, note, fill in rows:
        ll = wrap(left, LW - 70, 19)
        lh = len(ll) * 19 * 1.25 + 28
        rl = wrap(right, RW - 28, 19)
        nl = wrap(note, RW - 28, 15)
        rh = len(rl) * 19 * 1.25 + 8 + len(nl) * 15 * 1.3 + 22
        h = max(lh, rh, 96)
        s.rect(LX, y, LW, h, fill="#ffffff", stroke=INK, sw=1.5)
        s.text(LX + 14, y + (h - (len(ll) - 1) * 23.75) / 2 + 6, "\n".join(ll), size=19, weight="bold")
        s.rect(RX, y, RW, h, fill=fill, stroke=INK, sw=1.5)
        yy = y + 30
        s.text(RX + 14, yy, "\n".join(rl), size=19, weight="bold")
        yy += len(rl) * 19 * 1.25 + 4
        s.text(RX + 14, yy, "\n".join(nl), size=15)
        s.line(LX + LW + 4, y + h / 2, RX - 6, y + h / 2, sw=2.5, arrow=True)
        y += h + 22
    s.text(LX, y + 12, "Validated or regulated work needs a validated instrument: buy one.", size=16, fill=MUTED)
    s.fit(y + 70)
    save("which_machine", s, written)


# ---------------------------------------------------------------------------------------------------------------------
def open_machines_map(written):
    """docs/landscape.md. Positions from evidence/open_liquid_handler_landscape_2026-12-03.json (channels,
    work_area_plate_positions); LH-1 places from cad/lh1/machine_family/out/{MVP,S,L}/report.json via docs/mvp.md and
    docs/capabilities.md (MVP 5 used places, S 18, L 28). Projects that state only a work area are left off."""
    W, H = 1240, 900
    s = Svg(W, H, "Open liquid handlers: channels against plate places",
            "Places on the deck as each project states them. Filled = built. Hollow = design only.")
    x0, x1, y0, y1 = 110, 1000, 760, 150          # plot box (y0 bottom)
    cats = {1: 300, 4: 510, 8: 700, 10: 905}
    ymax = 30

    def Y(v):
        return y0 - (y0 - y1) * v / ymax

    s.rect(x0, y1, x1 - x0, y0 - y1, fill="#fafafa", stroke=LINE, sw=1, rx=0)
    for v in range(0, ymax + 1, 5):
        s.line(x0, Y(v), x1, Y(v), stroke="#e5e7eb", sw=1)
        s.text(x0 - 12, Y(v) + 5, str(v), size=15, anchor="end", fill=MUTED)
    for c, x in cats.items():
        s.line(x, y1, x, y0, stroke="#eceef1", sw=1)
    s.text(x0 - 12, y0 + 26, "", size=14)
    labels = {1: "1 channel", 4: "4 pumps", 8: "8 channels", 10: "up to 10 pumps"}
    for c, x in cats.items():
        s.text(x, y0 + 28, labels[c], size=17, anchor="middle", weight="bold")
    s.text((x0 + x1) / 2, y0 + 58, "Pipetting channels", size=17, anchor="middle", fill=MUTED)
    s.items.append(f'<text x="{50}" y="{(y0 + y1) / 2:.1f}" font-family="{FONT}" font-size="17" fill="{MUTED}" '
                   f'text-anchor="middle" transform="rotate(-90 50 {(y0 + y1) / 2:.1f})">Plate places on the deck</text>')

    def mark(x, y, enclosed, built, colour=INK):
        fill = colour if built else "#ffffff"
        if enclosed:
            s.rect(x - 9, y - 9, 18, 18, fill=fill, stroke=colour, sw=2.5, rx=1)
        else:
            s.circle(x, y, 9, fill=fill, stroke=colour, sw=2.5)

    def label(x, y, txt, anchor="start", dx=16, dy=6, size=15, colour=INK, weight="normal"):
        s.text(x + (dx if anchor == "start" else -dx), y + dy, txt, size=size, anchor=anchor, fill=colour, weight=weight)

    c1, c4, c8, c10 = cats[1], cats[4], cats[8], cats[10]
    # one channel, one plate
    mark(c1 - 14, Y(1), False, True)
    mark(c1 + 14, Y(1), False, True)
    label(c1 + 14, Y(1), "liquid-handler-marlin (1)", dy=-30)
    label(c1 + 14, Y(1), "i3mega-pipettebot (1)", dy=-12)
    # one channel, about six places
    s.line(c1 - 30, Y(4), c1 - 30, Y(6), sw=3)
    mark(c1 - 30, Y(5), False, True)
    label(c1 - 30, Y(5), "BioCloneBot (4-6)", anchor="end", dx=14)
    mark(c1, Y(6), False, True)
    mark(c1 + 28, Y(6), False, True)
    label(c1 + 28, Y(6), "Pipettin' bot, Science Jubilee (6)")
    mark(c1, Y(12), False, False)
    label(c1, Y(12), "Pipettin' bot MK4 preview (12)")
    # pumps
    mark(c4, Y(1), False, True)
    label(c4, Y(1), "Sidekick (1)", dy=6)
    mark(c10, Y(1), False, True)
    label(c10, Y(1), "PHIL (1)", dy=-12)
    # eight channels
    mark(c8, Y(8), False, True)
    label(c8, Y(8), "OpenWorkstation (8; sits in a safety cabinet)", dy=8)
    mark(c8, Y(9.3), True, True)
    label(c8, Y(9.3), "Duke OLH (about 9 deck items in its code)", anchor="end", dy=2)
    mark(c8, Y(11), True, True)
    label(c8, Y(11), "Opentrons OT-2 (11; commercial, partly open)", dy=-2)
    mark(c8, Y(5), True, False, colour=BLUE)
    label(c8, Y(5), "LH-1 first stage (5): design only", colour=BLUE, weight="bold")
    mark(c8, Y(18), True, False, colour=BLUE)
    label(c8, Y(18), "LH-1 starter S (18): design only", colour=BLUE, weight="bold")
    mark(c8, Y(28), True, False, colour=BLUE)
    label(c8, Y(28), "LH-1 large L (28): design only", colour=BLUE, weight="bold")
    s.line(c8, Y(5) - 12, c8, Y(18) + 12, stroke=BLUE, sw=1.5, dash="4 4")
    s.line(c8, Y(18) - 12, c8, Y(28) + 12, stroke=BLUE, sw=1.5, dash="4 4")

    # legend
    lx, ly = x1 + 20, y1 + 10
    s.text(lx, ly + 10, "Key", size=17, weight="bold")
    mark(lx + 10, ly + 40, False, True)
    s.text(lx + 28, ly + 46, "open frame, built", size=15)
    mark(lx + 10, ly + 72, True, True)
    s.text(lx + 28, ly + 78, "enclosed, built", size=15)
    mark(lx + 10, ly + 104, False, False)
    s.text(lx + 28, ly + 110, "design only", size=15)
    mark(lx + 10, ly + 136, True, False, colour=BLUE)
    s.text(lx + 28, ly + 142, "LH-1, design", size=15, fill=BLUE)
    s.text(lx, ly + 182, "Left off: projects", size=14, fill=MUTED)
    s.text(lx, ly + 200, "that give only a", size=14, fill=MUTED)
    s.text(lx, ly + 218, "work area.", size=14, fill=MUTED)
    save("open_machines_map", s, written)


# ---------------------------------------------------------------------------------------------------------------------
def to_png(names):
    try:
        import cairosvg  # noqa: F401
        for n in names:
            cairosvg.svg2png(url=str(IMG / f"{n}.svg"), write_to=str(IMG / f"{n}.png"), scale=1.0)
        return "cairosvg"
    except ImportError:
        pass
    for cand in ("python3", "/opt/homebrew/bin/python3", "/usr/local/bin/python3", "/usr/bin/python3"):
        w = shutil.which(cand) or (cand if Path(cand).exists() else None)
        if w and Path(w).resolve() != Path(sys.executable).resolve():
            if subprocess.run([w, "-c", "import cairosvg"], capture_output=True).returncode == 0:
                r = subprocess.run([w, __file__, "--png-only"] + names, capture_output=True, text=True)
                if r.returncode == 0:
                    return f"cairosvg via {Path(w).name}"
    if shutil.which("rsvg-convert"):
        for n in names:
            subprocess.run(["rsvg-convert", "-o", str(IMG / f"{n}.png"), str(IMG / f"{n}.svg")], check=True)
        return "rsvg-convert"
    return None


def main(argv):
    if "--png-only" in argv:
        import cairosvg
        for n in argv[argv.index("--png-only") + 1:]:
            cairosvg.svg2png(url=str(IMG / f"{n}.svg"), write_to=str(IMG / f"{n}.png"), scale=1.0)
        return 0
    written = []
    build_path(written)
    gantry_lever(written)
    which_machine(written)
    open_machines_map(written)
    how = to_png(written)
    print(json.dumps({"svg": written, "png": how or "SKIPPED: install cairosvg (pip install cairosvg) to write the PNG copies"}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
