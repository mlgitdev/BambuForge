"""
render_tpu_p2s_visual_guides.py
===============================
Generates high-resolution visual schematics and reference cards for printing
Kingroon TPU 95A (SKU C0468) on the Bambu Lab P2S (0.4 mm nozzle):
  1. profiles/guides/p2s_tpu_feeding_comparison.png
  2. profiles/guides/bambu_studio_tpu_setup_flow.png
  3. profiles/guides/kingroon_tpu_95a_cheatsheet.png
"""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle, Polygon, FancyArrowPatch

WORKSPACE = Path(r"<WORKSPACE_ROOT>")
OUT_DIR = WORKSPACE / "profiles" / "guides"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Clean dark-slate engineering palette (high contrast, crisp readability)
BG = "#0F172A"
CARD_BG = "#1E293B"
CARD_LIGHT = "#273449"
BORDER = "#334155"
TEXT = "#F8FAFC"
MUTED = "#94A3B8"
GREEN = "#10B981"
GREEN_BG = "#064E3B"
AMBER = "#F59E0B"
AMBER_BG = "#451A03"
RED = "#EF4444"
RED_BG = "#450A0A"
CYAN = "#38BDF8"
CYAN_BG = "#0C4A6E"
PURPLE = "#A78BFA"
PTFE_COLOR = "#E2E8F0"
TPU_COLOR = "#22D3EE"


def rbox(ax, x, y, w, h, fc=CARD_BG, ec=BORDER, lw=1.5, r=0.02, zorder=2, ls="-", alpha=1.0):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls,
        alpha=alpha, zorder=zorder
    )
    ax.add_patch(patch)
    return patch


def draw_spool(ax, cx, cy, r_outer=0.075, r_inner=0.028, label="TPU 95A", color="#111827", accent=TPU_COLOR, zorder=5):
    ax.add_patch(Circle((cx, cy), r_outer, facecolor=color, edgecolor=accent, linewidth=2.2, zorder=zorder))
    ax.add_patch(Circle((cx, cy), r_outer * 0.72, facecolor="none", edgecolor="#475569", linewidth=1.0, ls="--", zorder=zorder + 1))
    ax.add_patch(Circle((cx, cy), r_inner, facecolor=BG, edgecolor="#94A3B8", linewidth=1.4, zorder=zorder + 2))
    ax.text(cx, cy - r_outer - 0.028, label, color=TEXT, fontsize=8.5, fontweight="bold", ha="center", va="top", zorder=zorder + 3)


def draw_p2s_frame(ax, x0, y0, w, h, top_glass_on=True, door_open=False):
    # Main P2S cabinet
    rbox(ax, x0, y0, w, h, fc="#172033", ec="#64748B", lw=2.0, r=0.015, zorder=2)
    # Build chamber window
    rbox(ax, x0 + 0.03, y0 + 0.06, w - 0.06, h - 0.14, fc="#0B1220", ec="#334155", lw=1.2, r=0.01, zorder=3)
    # Gantry rail
    gantry_y = y0 + h - 0.14
    ax.plot([x0 + 0.035, x0 + w - 0.035], [gantry_y, gantry_y], color="#64748B", lw=3.0, zorder=4)
    # Toolhead
    th_x = x0 + w * 0.50
    th_y = gantry_y - 0.055
    rbox(ax, th_x - 0.045, th_y, 0.09, 0.075, fc="#334155", ec="#CBD5E1", lw=1.6, r=0.008, zorder=6)
    # Nozzle triangle
    nozzle = Polygon(
        [(th_x - 0.014, th_y), (th_x + 0.014, th_y), (th_x, th_y - 0.024)],
        facecolor="#F59E0B", edgecolor="#FEF3C7", lw=0.8, zorder=7
    )
    ax.add_patch(nozzle)
    # Pneumatic collet on top of toolhead
    rbox(ax, th_x - 0.014, th_y + 0.074, 0.028, 0.018, fc="#0F172A", ec=CYAN, lw=1.3, r=0.004, zorder=7)
    ax.text(th_x, th_y + 0.037, "P2S\nHead", color=TEXT, fontsize=7.0, fontweight="bold", ha="center", va="center", zorder=8)

    # Heated bed + Textured PEI + Glue layer
    bed_y = y0 + 0.11
    rbox(ax, x0 + 0.055, bed_y, w - 0.11, 0.022, fc="#475569", ec="#94A3B8", lw=1.0, r=0.003, zorder=4)
    ax.plot([x0 + 0.06, x0 + w - 0.06], [bed_y + 0.024, bed_y + 0.024], color="#FBBF24", lw=2.2, zorder=5)
    ax.text(x0 + w * 0.5, bed_y - 0.022, "Textured PEI (35 C + Glue Stick)", color="#FDE68A", fontsize=7.2, ha="center", va="top", zorder=6)

    # Top Glass status
    if top_glass_on:
        rbox(ax, x0 + 0.01, y0 + h + 0.005, w - 0.02, 0.018, fc="#38BDF8", ec="#BAE6FD", lw=1.0, r=0.004, alpha=0.45, zorder=5)
        ax.text(x0 + w * 0.5, y0 + h + 0.030, "Top Glass CLOSED (Heat Trap!)", color="#FCA5A5", fontsize=7.2, fontweight="bold", ha="center", va="bottom", zorder=8)
    else:
        ax.plot([x0 + 0.01, x0 + w - 0.01], [y0 + h, y0 + h], color=GREEN, lw=1.5, ls="--", zorder=5)
        ax.text(x0 + 0.035, y0 + 0.025, "Top Glass: REMOVED (< 30 C)", color="#6EE7B7", fontsize=7.0, fontweight="bold", ha="left", va="bottom", zorder=8)

    # Front door status
    if door_open:
        ax.text(x0 + w - 0.035, y0 + 0.025, "Door: OPEN", color="#6EE7B7", fontsize=7.2, fontweight="bold", ha="right", va="bottom", zorder=8)
    else:
        ax.text(x0 + w - 0.035, y0 + 0.025, "Door: Closed", color="#FCA5A5", fontsize=7.2, ha="right", va="bottom", zorder=8)

    return th_x, th_y + 0.092


def render_feeding_comparison():
    fig, ax = plt.subplots(figsize=(18, 9.6), dpi=200)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_xlim(0, 3.0)
    ax.set_ylim(0, 1.55)
    ax.axis("off")

    # Title bar
    ax.text(1.5, 1.50, "Bambu Lab P2S — Kingroon TPU 95A Filament Feeding Architecture", color=TEXT, fontsize=20, fontweight="bold", ha="center", va="top")
    ax.text(1.5, 1.445, "Why Standard 95A TPU Must Bypass AMS & How to Route Your Extra PTFE Tube Directly Into the Toolhead", color=MUTED, fontsize=11.5, ha="center", va="top")

    # ==========================================================
    # PANEL 1: AMS / AMS 2 PRO (RED - NEVER)
    # ==========================================================
    p1_x = 0.04
    rbox(ax, p1_x, 0.04, 0.90, 1.35, fc=CARD_BG, ec=RED, lw=2.2, r=0.025, zorder=1)
    rbox(ax, p1_x + 0.02, 1.29, 0.86, 0.08, fc=RED_BG, ec=RED, lw=1.2, r=0.015, zorder=2)
    ax.text(p1_x + 0.45, 1.33, "DO NOT USE: AMS / AMS 2 Pro", color="#FCA5A5", fontsize=12.5, fontweight="bold", ha="center", va="center", zorder=3)

    th1_x, th1_y = draw_p2s_frame(ax, p1_x + 0.20, 0.44, 0.56, 0.54, top_glass_on=True, door_open=False)

    # AMS Box on top
    rbox(ax, p1_x + 0.22, 1.07, 0.52, 0.16, fc="#1E293B", ec=RED, lw=1.8, r=0.015, zorder=5)
    ax.text(p1_x + 0.48, 1.185, "AMS / AMS 2 Pro", color="#FCA5A5", fontsize=9.5, fontweight="bold", ha="center", va="center", zorder=6)
    for i in range(4):
        sx = p1_x + 0.29 + i * 0.125
        ax.add_patch(Rectangle((sx - 0.028, 1.085), 0.056, 0.075, facecolor="#0F172A", edgecolor="#475569", lw=1.0, zorder=6))
    # Rear buffer
    rbox(ax, p1_x + 0.06, 0.72, 0.11, 0.10, fc="#334155", ec=RED, lw=1.4, r=0.01, zorder=5)
    ax.text(p1_x + 0.115, 0.77, "Rear\nBuffer", color="#FCA5A5", fontsize=7.2, fontweight="bold", ha="center", va="center", zorder=6)

    # Tortuous red PTFE path
    xs1 = [p1_x + 0.22, p1_x + 0.115, p1_x + 0.115, p1_x + 0.20, p1_x + 0.30, th1_x]
    ys1 = [1.12, 1.12, 0.82, 0.77, 0.92, th1_y]
    ax.plot(xs1, ys1, color=RED, lw=3.0, ls="--", zorder=8)
    ax.scatter([p1_x + 0.115, p1_x + 0.25], [0.95, 0.85], color=RED, s=90, marker="x", lw=2.5, zorder=9)
    ax.text(p1_x + 0.115, 0.68, "BUCKLE &\nJAM ZONE", color=RED, fontsize=7.5, fontweight="bold", ha="center", va="top", zorder=9)

    # Explanation box
    rbox(ax, p1_x + 0.04, 0.07, 0.82, 0.32, fc="#161F31", ec="#7F1D1D", lw=1.2, r=0.015, zorder=3)
    notes1 = [
        "Why 95A TPU Fails in AMS:",
        "• Feeder gears compress & wrap soft 95A elastomer",
        "• Long PTFE path + buffer spring = high drag",
        "• Filament stretches like a rubber band -> clogs",
        "• AMS retraction cycles snap/jam flexible strands",
        "• Exception: Only stiff 68D 'TPU for AMS' works",
    ]
    for idx, line in enumerate(notes1):
        col = "#FCA5A5" if idx == 0 else "#E2E8F0"
        wt = "bold" if idx == 0 else "normal"
        ax.text(p1_x + 0.07, 0.355 - idx * 0.047, line, color=col, fontsize=8.7, fontweight=wt, ha="left", va="top", zorder=4)

    # ==========================================================
    # PANEL 2: REAR EXTERNAL SPOOL (AMBER - FALLBACK)
    # ==========================================================
    p2_x = 1.05
    rbox(ax, p2_x, 0.04, 0.90, 1.35, fc=CARD_BG, ec=AMBER, lw=2.2, r=0.025, zorder=1)
    rbox(ax, p2_x + 0.02, 1.29, 0.86, 0.08, fc=AMBER_BG, ec=AMBER, lw=1.2, r=0.015, zorder=2)
    ax.text(p2_x + 0.45, 1.33, "FALLBACK: Rear External Spool", color="#FDE68A", fontsize=12.5, fontweight="bold", ha="center", va="center", zorder=3)

    th2_x, th2_y = draw_p2s_frame(ax, p2_x + 0.28, 0.44, 0.56, 0.54, top_glass_on=False, door_open=True)
    draw_spool(ax, p2_x + 0.12, 0.78, r_outer=0.078, label="Rear Spool\n(Kingroon 95A)", accent=AMBER)

    # Rear coupler & medium PTFE
    rbox(ax, p2_x + 0.24, 0.86, 0.045, 0.045, fc="#334155", ec=AMBER, lw=1.3, r=0.006, zorder=6)
    t = np.linspace(0, 1, 40)
    # Smooth arc from spool -> rear coupler -> toolhead
    ax.plot([p2_x + 0.12, p2_x + 0.24], [0.858, 0.882], color=TPU_COLOR, lw=2.2, zorder=7)
    arc_x = (1 - t)**2 * (p2_x + 0.285) + 2*(1 - t)*t * (p2_x + 0.36) + t**2 * th2_x
    arc_y = (1 - t)**2 * 0.882 + 2*(1 - t)*t * 1.04 + t**2 * th2_y
    ax.plot(arc_x, arc_y, color=PTFE_COLOR, lw=4.5, alpha=0.6, zorder=7)
    ax.plot(arc_x, arc_y, color=AMBER, lw=1.8, zorder=8)
    ax.text(p2_x + 0.40, 1.055, "Stock Rear PTFE\n(Moderate Friction)", color="#FDE68A", fontsize=8.0, fontweight="bold", ha="center", va="bottom", zorder=9)

    rbox(ax, p2_x + 0.04, 0.07, 0.82, 0.32, fc="#161F31", ec="#78350F", lw=1.2, r=0.015, zorder=3)
    notes2 = [
        "Acceptable for 95A, With Caveats:",
        "• Disconnect AMS at rear coupler (bypass buffer)",
        "• Long PTFE curve adds drag during fast moves",
        "• Spool holder friction can stretch 95A strand",
        "• Harder to reach behind printer to check feed",
        "• Still MUST remove top glass & open front door",
    ]
    for idx, line in enumerate(notes2):
        col = "#FDE68A" if idx == 0 else "#E2E8F0"
        wt = "bold" if idx == 0 else "normal"
        ax.text(p2_x + 0.07, 0.355 - idx * 0.047, line, color=col, fontsize=8.7, fontweight=wt, ha="left", va="top", zorder=4)

    # ==========================================================
    # PANEL 3: TOP DIRECT FEED + EXTRA SHORT PTFE (GREEN - BEST)
    # ==========================================================
    p3_x = 2.06
    rbox(ax, p3_x, 0.04, 0.90, 1.35, fc=CARD_BG, ec=GREEN, lw=2.6, r=0.025, zorder=1)
    rbox(ax, p3_x + 0.02, 1.29, 0.86, 0.08, fc=GREEN_BG, ec=GREEN, lw=1.4, r=0.015, zorder=2)
    ax.text(p3_x + 0.45, 1.33, "BEST: Direct Top-Feed + Extra PTFE", color="#6EE7B7", fontsize=12.5, fontweight="bold", ha="center", va="center", zorder=3)

    th3_x, th3_y = draw_p2s_frame(ax, p3_x + 0.17, 0.44, 0.56, 0.54, top_glass_on=False, door_open=True)

    # Overhead Dry Box / Low-Friction Bearing Spool directly above toolhead
    rbox(ax, p3_x + 0.24, 1.07, 0.42, 0.175, fc="#0F2922", ec=GREEN, lw=1.8, r=0.015, zorder=5)
    draw_spool(ax, p3_x + 0.45, 1.155, r_outer=0.065, r_inner=0.023, label="", accent=GREEN, zorder=6)
    ax.text(p3_x + 0.45, 1.253, "Overhead Bearing Roller / Dryer Box", color="#6EE7B7", fontsize=8.0, fontweight="bold", ha="center", va="bottom", zorder=8)

    # Detached stock PTFE parked to the side
    ax.plot([p3_x + 0.17, p3_x + 0.12, p3_x + 0.14], [0.85, 0.94, 1.00], color="#64748B", lw=3.0, ls=":", zorder=6)
    ax.text(p3_x + 0.11, 1.015, "Stock Tube\nDetached", color=MUTED, fontsize=7.2, ha="center", va="bottom", zorder=7)

    # EXTRA SHORT PTFE TUBE: smooth gentle direct sweep into toolhead collet
    t3 = np.linspace(0, 1, 40)
    x_dir = (1 - t3)**2 * (p3_x + 0.45) + 2*(1 - t3)*t3 * (p3_x + 0.51) + t3**2 * th3_x
    y_dir = (1 - t3)**2 * 1.095 + 2*(1 - t3)*t3 * 1.00 + t3**2 * th3_y
    ax.plot(x_dir, y_dir, color=PTFE_COLOR, lw=6.5, alpha=0.85, zorder=8)
    ax.plot(x_dir, y_dir, color=TPU_COLOR, lw=2.4, zorder=9)

    # Callout pointing to the extra short PTFE tube
    ax.annotate(
        "YOUR EXTRA SHORT PTFE\n(~25-45 cm, R >= 60 mm)\nPlugged straight into\ntoolhead collet!",
        xy=(p3_x + 0.48, 1.00), xytext=(p3_x + 0.72, 1.06),
        color="#6EE7B7", fontsize=7.6, fontweight="bold", ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.35", fc=GREEN_BG, ec=GREEN, lw=1.2),
        arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.6),
        zorder=10
    )

    # Swap instructions box
    rbox(ax, p3_x + 0.04, 0.07, 0.82, 0.32, fc="#09211B", ec=GREEN, lw=1.3, r=0.015, zorder=3)
    notes3 = [
        "Gold-Standard Direct Setup (Your Idea!):",
        "1. Remove top glass lid & prop front door OPEN",
        "2. Press black toolhead collet -> pull stock PTFE",
        "3. Push your extra 4x2.5mm PTFE tube firmly in",
        "4. Feed dried 95A spool straight down (< 1% drag)",
        "5. Verify tube reaches all 4 bed corners slack-free",
    ]
    for idx, line in enumerate(notes3):
        col = "#6EE7B7" if idx == 0 else "#ECFDF5"
        wt = "bold" if idx == 0 else "normal"
        ax.text(p3_x + 0.07, 0.355 - idx * 0.047, line, color=col, fontsize=8.7, fontweight=wt, ha="left", va="top", zorder=4)

    out_path = OUT_DIR / "p2s_tpu_feeding_comparison.png"
    plt.tight_layout(pad=0.3)
    fig.savefig(out_path, dpi=200, facecolor=BG)
    plt.close(fig)
    print(f"[OK] Rendered {out_path}")


def render_bambu_studio_flow():
    fig, ax = plt.subplots(figsize=(18, 10.6), dpi=200)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_xlim(0, 2.0)
    ax.set_ylim(0, 1.25)
    ax.axis("off")

    ax.text(1.0, 1.21, "How to Add & Print Kingroon TPU 95A in Bambu Studio (Bambu Lab P2S)", color=TEXT, fontsize=19, fontweight="bold", ha="center", va="top")
    ax.text(1.0, 1.16, "Both Pre-Installed Auto-Profiles AND Manual Custom Filament Setup — Zero AMS Errors", color=MUTED, fontsize=11, ha="center", va="top")

    # Pre-installed status banner
    rbox(ax, 0.05, 1.055, 1.90, 0.075, fc=GREEN_BG, ec=GREEN, lw=1.8, r=0.015, zorder=2)
    ax.text(
        1.0, 1.092,
        "PRE-INSTALLED ON THIS PC:  Custom Filament 'Kingroon TPU 95A @Bambu Lab P2S 0.4 nozzle' + 'Kingroon TPU 95A 0.4' + 6 Process Presets (0.08-0.28mm).\n"
        "Just restart Bambu Studio to see them immediately — or follow Steps 1-2 below if adding manually on another computer!",
        color="#A7F3D0", fontsize=9.8, fontweight="bold", ha="center", va="center", zorder=3
    )

    cards = [
        {
            "x": 0.05, "y": 0.56, "w": 0.92, "h": 0.46, "accent": CYAN, "bg": CYAN_BG,
            "step": "STEP 1 — ADD CUSTOM FILAMENT IN BAMBU STUDIO",
            "subtitle": "Prepare Tab -> Filament Gear/Pencil -> Custom Filaments -> Create New",
            "rows": [
                ("1. Open Prepare Tab", "Click the Gear (Manage Filaments) or Pencil icon next to Filament"),
                ("2. Custom Filaments", "Select 'Custom Filaments' tab -> click 'Create New'"),
                ("3. Identity Fields", "Vendor: Kingroon   |   Type: TPU   |   Serial: 95A"),
                ("4. Copy Base Preset", "Choose 'Bambu TPU 95A @BBL P2S' (or 'Generic TPU @BBL P2S')"),
                ("5. Select Printer", "Check 'Bambu Lab P2S 0.4 nozzle' -> click 'Create'"),
                ("6. Or Use Auto-Install", "Restart Bambu Studio: 'Kingroon TPU 95A' is already installed!"),
            ],
        },
        {
            "x": 1.03, "y": 0.56, "w": 0.92, "h": 0.46, "accent": PURPLE, "bg": "#2E1065",
            "step": "STEP 2 — DIAL IN KINGROON 95A FILAMENT PARAMETERS",
            "subtitle": "Click Pencil Icon next to 'Kingroon TPU 95A' -> Save Preset",
            "rows": [
                ("Nozzle Temp", "First Layer: 222 C   |   Other Layers: 225 C   (Range 200-235 C)"),
                ("Textured PEI Bed", "First Layer: 35 C    |   Other Layers: 35 C   (+ Glue Stick!)"),
                ("Flow & Density", "Flow Ratio: 1.00     |   Density: 1.22 g/cm3"),
                ("Max Volumetric Flow", "3.6 mm3/s  (Caps 0.20mm speed to ~43 mm/s — zero buckling!)"),
                ("Cooling Fan", "No cooling Layer 1 -> Min 100% / Max 100% / Aux 70%"),
                ("Setting Overrides", "Retraction: 0.4 mm @ 20 mm/s   |   Wipe: ON   |   Z-Hop: Auto"),
            ],
        },
        {
            "x": 0.05, "y": 0.05, "w": 0.92, "h": 0.46, "accent": AMBER, "bg": AMBER_BG,
            "step": "STEP 3 — LOAD SPOOL ON P2S EXTERNAL SPOOL",
            "subtitle": "Physical Direct Top-Feed + Printer Touchscreen / Device Tab",
            "rows": [
                ("1. Dry Spool First", "Dry Kingroon TPU 95A at 65-70 C for 6-8 h (even if newly opened!)"),
                ("2. Prep Chamber", "Remove P2S Top Glass Lid + open Front Door + apply Glue Stick"),
                ("3. Direct PTFE Tube", "Swap stock toolhead PTFE for your extra short tube (~25-45 cm)"),
                ("4. Push Filament In", "Cut tip at 45 deg -> feed down short PTFE until extruder catches"),
                ("5. P2S Screen / Device", "Tap Filament -> External Spool -> Edit -> TPU / Kingroon TPU 95A"),
                ("6. Tap 'Load'", "Nozzle heats to 230 C & purges. NEVER yank manually — use Unload!"),
            ],
        },
        {
            "x": 1.03, "y": 0.05, "w": 0.92, "h": 0.46, "accent": GREEN, "bg": GREEN_BG,
            "step": "STEP 4 — SLICE & PRINT WITHOUT AMS ERRORS",
            "subtitle": "Prepare Tab -> Process Preset -> Print Plate Dialog",
            "rows": [
                ("1. Pick Filament", "Assign 'Kingroon TPU 95A' to your model in Prepare tab"),
                ("2. Pick Process", "Select '0.20mm Kingroon TPU 95A @BBL P2S' (25-45 mm/s)"),
                ("3. Key Process Flags", "Avoid Crossing Walls = ON (drastically cuts TPU stringing!)"),
                ("4. Click Slice Plate", "Verify Speed Preview stays <= 45 mm/s (blue/cyan range)"),
                ("5. Print Plate Popup", "CRITICAL: UNCHECK 'Enable AMS' -> Map Slot to External Spool"),
                ("6. Send & Watch L1", "Watch first layer adhere cleanly; keep spool spinning zero-drag!"),
            ],
        },
    ]

    for c in cards:
        rbox(ax, c["x"], c["y"], c["w"], c["h"], fc=CARD_BG, ec=c["accent"], lw=2.0, r=0.02, zorder=2)
        rbox(ax, c["x"] + 0.015, c["y"] + c["h"] - 0.088, c["w"] - 0.03, 0.075, fc=c["bg"], ec=c["accent"], lw=1.2, r=0.012, zorder=3)
        ax.text(c["x"] + 0.035, c["y"] + c["h"] - 0.035, c["step"], color=TEXT, fontsize=11.0, fontweight="bold", ha="left", va="center", zorder=4)
        ax.text(c["x"] + 0.035, c["y"] + c["h"] - 0.068, c["subtitle"], color="#CBD5E1", fontsize=8.8, ha="left", va="center", zorder=4)

        for idx, (k, v) in enumerate(c["rows"]):
            ry = c["y"] + c["h"] - 0.13 - idx * 0.055
            rbox(ax, c["x"] + 0.02, ry - 0.022, 0.23, 0.044, fc=CARD_LIGHT, ec=BORDER, lw=0.9, r=0.008, zorder=3)
            ax.text(c["x"] + 0.032, ry, k, color=c["accent"], fontsize=8.6, fontweight="bold", ha="left", va="center", zorder=4)
            ax.text(c["x"] + 0.265, ry, v, color=TEXT, fontsize=8.8, ha="left", va="center", zorder=4)

    # Flow arrows connecting Step 1 -> 2 -> 3 -> 4
    ax.annotate("", xy=(1.028, 0.79), xytext=(0.972, 0.79), arrowprops=dict(arrowstyle="-|>", color=CYAN, lw=2.5))
    ax.annotate("", xy=(1.028, 0.28), xytext=(0.972, 0.28), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2.5))
    ax.annotate("", xy=(0.51, 0.514), xytext=(0.51, 0.558), arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=2.5))

    out_path = OUT_DIR / "bambu_studio_tpu_setup_flow.png"
    plt.tight_layout(pad=0.3)
    fig.savefig(out_path, dpi=200, facecolor=BG)
    plt.close(fig)
    print(f"[OK] Rendered {out_path}")


def render_cheatsheet():
    fig = plt.figure(figsize=(18, 9.8), dpi=200, facecolor=BG)

    # Top header & KPI cards canvas
    ax_top = fig.add_axes([0.02, 0.66, 0.96, 0.32], facecolor=BG)
    ax_top.set_xlim(0, 1.0)
    ax_top.set_ylim(0, 1.0)
    ax_top.axis("off")

    ax_top.text(0.5, 0.93, "Kingroon TPU 95A (SKU C0468) — Bambu Lab P2S Quick Reference Card", color=TEXT, fontsize=19, fontweight="bold", ha="center", va="top")
    ax_top.text(0.5, 0.79, "Shore 95A Flexible Elastomer  |  1.75 +/- 0.02 mm  |  Density 1.22 g/cm3  |  0.4 mm Hardened Steel Nozzle  |  Direct Feed / External Spool ONLY", color=MUTED, fontsize=10.5, ha="center", va="top")

    kpis = [
        ("SHORE HARDNESS", "95A", "Semi-firm elastic\n(NOT AMS safe)", CYAN),
        ("DRYING (CRITICAL)", "65-70 C", "6 - 8 hours before\nprinting (sealed!)", AMBER),
        ("NOZZLE TEMP", "222 / 225 C", "1st Layer / Others\n(Spool 200-230 C)", "#FB7185"),
        ("PEI BED + GLUE", "35 C", "Glue Stick = RELEASE\nagent (protects PEI!)", GREEN),
        ("MAX VOL. FLOW", "3.6 mm3/s", "Flow Ratio: 1.00\nCaps speed <= 45 mm/s", PURPLE),
        ("RETRACTION", "0.4 mm", "Speed: 20 mm/s\nWipe: ON, Cross: OFF", "#34D399"),
    ]
    for i, (title, val, sub, col) in enumerate(kpis):
        kx = 0.01 + i * 0.165
        rbox(ax_top, kx, 0.06, 0.155, 0.62, fc=CARD_BG, ec=col, lw=1.8, r=0.025, zorder=2)
        ax_top.text(kx + 0.0775, 0.59, title, color=MUTED, fontsize=8.5, fontweight="bold", ha="center", va="center", zorder=3)
        ax_top.text(kx + 0.0775, 0.39, val, color=col, fontsize=16.5, fontweight="bold", ha="center", va="center", zorder=3)
        ax_top.text(kx + 0.0775, 0.18, sub, color=TEXT, fontsize=8.0, ha="center", va="center", zorder=3)

    # Bottom-left chart: Speed Matrix vs Volumetric Ceiling (3.6 mm3/s)
    ax_plot = fig.add_axes([0.06, 0.09, 0.44, 0.52], facecolor=CARD_BG)
    lhs = [0.08, 0.12, 0.16, 0.20, 0.24, 0.28]
    labels = ["0.08mm", "0.12mm", "0.16mm", "0.20mm", "0.24mm", "0.28mm"]
    outer_spds = [25, 30, 30, 35, 30, 25]
    inner_spds = [35, 40, 40, 45, 35, 30]
    infill_spds = [40, 45, 45, 45, 35, 30]
    # Physical max linear speed at Vmax = 3.6 mm3/s, line width = 0.44 mm
    vmax_linear = [min(60, 3.6 / (lh * 0.44)) for lh in lhs]

    x = np.arange(len(labels))
    w = 0.25
    ax_plot.bar(x - w, outer_spds, width=w, label="Outer Wall (mm/s)", color=CYAN, edgecolor="#0F172A", zorder=3)
    ax_plot.bar(x, inner_spds, width=w, label="Inner Wall (mm/s)", color=GREEN, edgecolor="#0F172A", zorder=3)
    ax_plot.bar(x + w, infill_spds, width=w, label="Sparse Infill (mm/s)", color=PURPLE, edgecolor="#0F172A", zorder=3)
    ax_plot.plot(x, vmax_linear, color=AMBER, marker="o", lw=2.5, ls="--", label="V_max = 3.6 mm3/s Ceiling (0.44mm width)", zorder=5)

    for i, val in enumerate(outer_spds):
        ax_plot.text(x[i] - w, val + 1.0, str(val), color=CYAN, fontsize=8.5, fontweight="bold", ha="center", va="bottom", zorder=6)
    for i, val in enumerate(infill_spds):
        ax_plot.text(x[i] + w, val + 1.0, str(val), color=PURPLE, fontsize=8.5, fontweight="bold", ha="center", va="bottom", zorder=6)

    ax_plot.set_title("Calibrated Kingroon TPU 95A Speeds Across Layer Heights (@BBL P2S)", color=TEXT, fontsize=12, fontweight="bold", pad=12)
    ax_plot.set_xticks(x)
    ax_plot.set_xticklabels(labels, color=TEXT, fontsize=10, fontweight="bold")
    ax_plot.set_ylabel("Linear Print Speed (mm/s)", color=TEXT, fontsize=10, fontweight="bold")
    ax_plot.set_ylim(0, 68)
    ax_plot.tick_params(colors=TEXT)
    ax_plot.grid(axis="y", color=BORDER, linestyle=":", alpha=0.7, zorder=0)
    for spine in ax_plot.spines.values():
        spine.set_color(BORDER)
    ax_plot.legend(facecolor="#0F172A", edgecolor=BORDER, labelcolor=TEXT, fontsize=8.5, loc="upper right")

    # Bottom-right panel: Pre-Print Safety & Troubleshooting Matrix
    ax_chk = fig.add_axes([0.53, 0.06, 0.45, 0.56], facecolor=BG)
    ax_chk.set_xlim(0, 1.0)
    ax_chk.set_ylim(0, 1.0)
    ax_chk.axis("off")

    rbox(ax_chk, 0.0, 0.50, 1.0, 0.48, fc=CARD_BG, ec=GREEN, lw=1.8, r=0.025, zorder=2)
    ax_chk.text(0.03, 0.92, "MANDATORY PRE-PRINT CHECKLIST (P2S + TPU 95A)", color="#6EE7B7", fontsize=11.5, fontweight="bold", ha="left", va="center", zorder=3)
    checks = [
        ("[OK]  Build Plate:", "Textured PEI / Cool / High-Temp Plate + THIN GLUE STICK (release layer!)"),
        ("[NO]  Avoid Plate:", "Engineering Plate (not recommended by Kingroon)"),
        ("[OK]  Chamber Cooling:", "Top Glass Lid REMOVED + Front Door OPEN (prevents heat-creep jams)"),
        ("[OK]  Filament Path:", "Bypass AMS! Use Direct Top-Feed w/ Extra Short PTFE into Toolhead"),
        ("[OK]  Dryness Check:", "Dried 65-70 C / 6-8 h; print directly from dry box if humidity > 40%"),
        ("[OK]  Post-Print:", "NEVER yank TPU manually! Always tap 'Unload' on P2S screen first"),
    ]
    for idx, (tag, desc) in enumerate(checks):
        yy = 0.83 - idx * 0.062
        tcol = "#FCA5A5" if tag.startswith("[NO]") else "#6EE7B7"
        ax_chk.text(0.035, yy, tag, color=tcol, fontsize=8.8, fontweight="bold", ha="left", va="center", zorder=3)
        ax_chk.text(0.27, yy, desc, color=TEXT, fontsize=8.6, ha="left", va="center", zorder=3)

    rbox(ax_chk, 0.0, 0.0, 1.0, 0.46, fc=CARD_BG, ec=AMBER, lw=1.8, r=0.025, zorder=2)
    ax_chk.text(0.03, 0.40, "FAST TROUBLESHOOTING MATRIX (KINGROON TPU 95A)", color="#FDE68A", fontsize=11.5, fontweight="bold", ha="left", va="center", zorder=3)
    fixes = [
        ("Heavy Stringing / Popping", "Wet TPU! Dry 65-70 C for 6-8 h. Verify 'Avoid Crossing Walls' ON."),
        ("Under-Extrusion / Thin Gaps", "Spool drag too high -> switch to Top Direct Feed + shorter PTFE."),
        ("Extruder Clicks / Buckles", "Speed/flow too high -> cap V_max to 3.0 mm3/s & remove top glass."),
        ("Stuck Permanently to PEI", "Forgot glue stick! Drip IPA around base edges & warm bed to 50 C."),
        ("AMS Error on Print Start", "Uncheck 'Enable AMS' in Print Plate dialog & select External Spool."),
    ]
    for idx, (sym, fix) in enumerate(fixes):
        yy = 0.315 - idx * 0.062
        ax_chk.text(0.035, yy, sym, color="#FDE68A", fontsize=8.7, fontweight="bold", ha="left", va="center", zorder=3)
        ax_chk.text(0.355, yy, "-> " + fix, color=TEXT, fontsize=8.4, ha="left", va="center", zorder=3)

    out_path = OUT_DIR / "kingroon_tpu_95a_cheatsheet.png"
    fig.savefig(out_path, dpi=200, facecolor=BG)
    plt.close(fig)
    print(f"[OK] Rendered {out_path}")


if __name__ == "__main__":
    render_feeding_comparison()
    render_bambu_studio_flow()
    render_cheatsheet()
    print("[SUCCESS] All 3 visual TPU guides rendered!")
