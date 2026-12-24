# FDM Design Principles & Reusable `build123d` Patterns (Support-Free P2S Library)

All models in `3D-Automation` use **`build123d`** (OpenCascade B-Rep kernel, compatible with **FreeCAD** and **Bambu Studio** native `.step` & `.3mf` workflows).

---

## 1. Standard Imports & Helper Usage

Every model script in `models/<model-name>/<model-name>.py` can import the workspace helper module:

```python
import sys
from dataclasses import dataclass
from pathlib import Path
from build123d import *

# Import P2S Support-Free CAD Helpers
SKILL_SCRIPTS = Path(__file__).resolve().parents[2] / ".agents" / "skills" / "3d-print-modeling" / "scripts"
sys.path.insert(0, str(SKILL_SCRIPTS))
from p2s_cad_helpers import (
    P2STolerances,
    make_teardrop_cylinder,
    make_sacrificial_counterbore,
    export_and_preview,
)
```

---

## 2. Topological Fillet & Bottom Chamfer Order (Crucial B-Rep Rule)

In B-Rep CAD (`build123d` / FreeCAD):
1. **Never Nest `BuildPart()` Contexts Inside Another `BuildPart()`:** Build helper `Part` solids (`belt`, `cutter`, `ribs`) in their own standalone `BuildPart()` blocks first, then combine them algebraically (`part = base_body.part + belt - cutter`).
2. **Use `extrude()` for Vertical Prisms, Not Multi-Stage `loft()`:** Multi-stage `loft()` with vertical collinear segments can degenerate when chamfered. Always `extrude()` vertical walls and attach `45°` bands/rims via boolean `+`.
3. **First**, fillet the **vertical edges** (`Axis.Z`) so the outer perimeter forms a smooth tangent loop:
   ```python
   vert_edges = part.edges().filter_by(Axis.Z)
   part = fillet(vert_edges, radius=3.0)
   ```
4. **Second**, chamfer the **bottom face loop** (`Z = 0`) at `45°` (`0.8 – 1.6 mm`) so the chamfer sweeps smoothly around the rounded corners without failing or creating overhang curl:
   ```python
   bottom_face = part.faces().sort_by(Axis.Z)[0]
   part = chamfer(bottom_face.edges(), length=1.0)
   ```

---

## 3. Support-Free Horizontal Holes (`make_teardrop_cylinder`)

Horizontal cylinders `> 5 mm` sag at the top (`90°` tangent overhang). `make_teardrop_cylinder(radius, length, truncate=True)` creates a horizontal cutter with a `45°` pointed/truncated crown that prints cleanly with zero supports.

---

## 4. Support-Free Counterbored Screw Holes (`make_sacrificial_counterbore`)

When a socket-head cap screw counterbore faces the build plate (`Z = 0`), a standard counterbore leaves a floating annular shelf in mid-air. `make_sacrificial_counterbore()` leaves a `0.20 mm` (single-layer) sacrificial bridge between the counterbore roof and the upper clearance shaft so the P2S bridges straight across the hole without supports.

---

## 5. Bulky Model Speed Optimization (`0.28 mm` Draft vs. `0.20 mm` Standard)

For large, volumetric models (planters, pots, saucers, stacking extensions, storage crates):
1. **Clarify Intent Early:** Proactively ask the user if they prioritize fine surface resolution (`0.20 mm Standard`) or high print speed (`0.28 mm Extra Draft`, saving 35–45% print time).
2. **Dimension Multiples:** When designing vertical steps, rebates, and interlocking male/female pins, ensure Z-heights align cleanly with both `0.20 mm` and `0.28 mm` (e.g., `2.8 mm`, `5.6 mm`, `8.4 mm`, or multiples of `1.4 mm`).
3. **Bridge Sizing:** Parameterize sacrificial bridges to match layer height:
   ```python
   layer_height = 0.28 if speed_draft else 0.20
   bridge_thickness = layer_height
   ```
4. **Mechanical Advantage:** `0.28 mm` layers provide thicker extruded beads with greater thermal retention, yielding superior layer-to-layer weld strength, impact resistance, and water retention for hydroponic and planter applications.

---

## 6. Stackable Modular Alignment Joints (Flush Planar Interface & Zero Sanding)

When designing male alignment rods or stacking pins for stackable modular parts (e.g. extension risers, interlocking tiers):
1. **Flat Planar Shoulder Rule:** Male pins must protrude from a flat planar landing shoulder that meets the receiving module's top rim with 100% planar contact (`0.0 mm` gap).
2. **Never Add Full-Width Conical Transitions:** Do not taper the entire column down to the pin radius. In an inverted print orientation, a smaller pin on top of a larger column is already 100% supported by the column beneath it and requires zero supports. Adding a full-width cone causes severe mating collisions against flat rims.
3. **Root Stress-Relief Fillet:** Provide a small `0.8 mm` 45° chamfer/fillet at the pin root. This eliminates notch stress without colliding, because the receiving socket incorporates a `1.4 mm` lead-in chamfer.
4. **Clearance & Self-Centering:** Provide `0.30 mm` diametral clearance (e.g. `Ø6.20 mm` pin in `Ø6.50 mm` hole) and a `1.2 mm` 45° self-centering lead-in tip chamfer for effortless insertion.

---

## 7. PNG-to-SVG Vectorization for 3D Emblems & Bambu Modifiers (`png_to_svg.py`)

Raster images (PNG logos, silhouettes, scans) can be imported into CAD scripts using `png_to_svg.py`:
- **CLI Usage:** `python .agents/skills/3d-print-modeling/scripts/png_to_svg.py input.png -o output.svg --width-mm 50 --center`
- **Build123d Direct API:**
  ```python
  from png_to_svg import image_to_build123d_faces
  import build123d as b3d

  faces = image_to_build123d_faces("emblem.png", target_width_mm=50.0, center_origin=True)
  solid_inlay = b3d.extrude(faces[0], amount=0.8)
  ```
- **Mask Control:** Use `--channel alpha` for transparent PNGs, `--channel luminance` for dark/light figure extraction, and `--colormode color` for multi-color stacked vectorization.

---

## 8. Universal FDM Text & Inlay Orientation Law (Left-to-Right LTR vs Right-to-Left RTL Validation)

When engineering enclosures, faceplates, signage, or flush multi-color inlays across different languages and print orientations:

### Typographic Reading Direction & Spatial Optics Mechanics:

1. **Typographic Foundations (LTR vs. RTL Scripts):**
   - **Left-to-Right (LTR) Languages:** Latin, Cyrillic, Greek (e.g. English `START`, `OPEN`, `BRAND`). Characters sequence from left ($X_{\min}$) to right ($X_{\max}$).
   - **Right-to-Left (RTL) Languages:** Semitic scripts including Hebrew, Arabic, Persian, Urdu (e.g. Hebrew *קפה*, *שלום*, Arabic *سلام*). Characters sequence from right ($X_{\max}$) to left ($X_{\min}$).
   - **Unicode BiDi Text Shaping:** Modern CAD text renderers (OpenSCAD HarfBuzz/FreeType, FreeCAD ShapeString) automatically position character glyphs in their correct typographic reading order.

2. **Case A: Face-Down Bed Contact ($Z = 0.00\text{ mm}$):**
   - **Physical Reality:** When a part prints face-down on the build plate (e.g. top lids, covers, debossed signs), the surface contacting the textured PEI sheet **is the exterior face of the finished part**.
   - **Viewing Direction & Mathematical Inversion:** When inspecting the first layer in Bambu Studio (bottom camera looking up from $-Z$) or when inspecting the finished part after removing it from the build plate, the horizontal viewing axis is inverted:
     $$\text{screen}_x = -X_{\text{cad}}$$
   - **Mandatory Bed Mirror Rule ($X_{\text{cad}} \to -X_{\text{cad}}$):**
     * Any 2D typography, logo, or multi-color inlay placed on a $Z = 0$ face-down surface in CAD **MUST be mirrored across the X axis ($X_{\text{cad}} = -X_{\text{unmirrored}}$)**.
   - **Result on the Finished Exterior Surface:**
     $$\text{screen}_x = -(-X_{\text{unmirrored}}) = +X_{\text{unmirrored}}$$
     - **LTR Scripts:** Read naturally from **Left to Right** (`LABEL`, `COFFEE`).
     - **RTL Scripts:** Read naturally from **Right to Left** (*שלום*, *קפה*) with correct character stroke direction.
     - **Emblems & Graphics:** Asymmetrical icons, brand emblems, and direction arrows are **100% un-mirrored**.
   - **Slicer Top-View Illusion:** In Bambu Studio, viewing a face-down part from $+Z$ looks through the back of the part into the cavity; seeing mirrored text (`2UƧAᎮƎꟼ` / `EƎꟻꟻOƆ`) from $+Z$ is the exact mathematical guarantee that the bed contact layer prints correctly!
   - **Shared Mating Transform:** The negative body cavity and the positive multi-material inlay mesh MUST share the exact same mirrored transform to mate with $0.0000\text{ mm}$ zero drift.

3. **Case B: Normal Face-Up Surfaces ($Z > 0.00\text{ mm}$):**
   - **Physical Reality:** When a part prints upright (e.g. bottom basin floor, top surface of an upright container, desk nameplate), the exterior face points skyward ($+Z$).
   - **Viewing Direction:** Viewed directly from above ($+Z$), $\text{screen}_x = +X_{\text{cad}}$.
   - **No Mirroring ($X_{\text{cad}} \to +X_{\text{cad}}$):** In CAD, text and inlays on an upright face MUST NOT be mirrored. Both LTR and RTL scripts read naturally directly in CAD and slicer top views.

4. **Case C: Angled & Sloped Overhangs ($0^\circ < \theta < 90^\circ$, e.g. $45^\circ$):**
   - When a labeled face is sloped with a positive vertical normal component ($n_z > 0$), it faces upward and outward toward the viewer.
   - **No Mirroring ($X_{\text{cad}} \to +X_{\text{cad}}$):** Like Face-Up surfaces, angled faces MUST NOT be mirrored ($X \to +X$). Slicer views looking perpendicular to the sloped face show un-mirrored LTR and RTL text.

5. **Universal Language Independence Invariant:**
   - The CAD transformation is purely optical and spatial: Face-down on bed ALWAYS requires CAD $X \to -X$ so that BOTH LTR and RTL scripts read correctly on the finished exterior face. Face-up and angled overhangs NEVER require CAD $X \to -X$.

6. **Standalone Artwork STLs Must Be Upright & Non-Mirrored:**
   - Standalone decorative STLs (e.g. `brand_logo_badge.stl`, collectible medallions) meant for custom user placement in Bambu Studio must always be exported upright, sitting flat on their back at $Z = 0$ with the front detail facing $+Z$, reading normally from above (+Z).

5. **Flush Inlay & Engraving Depth Standard (`1.60 – 2.00 mm` / `8–10 Layers`):**
   - Never make multi-color flush inlays, debossed recesses, or standalone decorative badges shallow (`0.60 mm` / 3 layers), as light filaments (Yellow, Gold, Orange, White) over dark shells (Black, Charcoal) suffer from optical color bleed-through and fragile geometry. Always design inlays, recesses, and standalone badges at **`1.60 – 2.00 mm` depth (`8–10 layers` at `0.20 mm`)** (e.g. `1.80 mm` on a `3.00 mm` lid leaving `1.20 mm` backing; `1.60 mm` on a `2.40 mm` floor leaving `0.80 mm` / 4 solid waterproof layers).

---
## 9. Monolithic Blind Pockets (`45°–47°` Tilt) & 3D Kinematic Insertion Audits

1. **Eliminating Trapped Internal Supports via `45°–47°` Un-Engraved Wall Tilt:**
   - A monolithic blind slot (`3–5 mm` high, `50–80 mm` wide) printed at `0°` creates an unbridgeable ceiling that slicers pack with unremovable support material.
   - Instead of reverting to loose glued ramps, tilt the housing **`45°–47°` onto an un-engraved exterior wall** (adding a `2.0 mm` flat stabilization chamfer at `Z_print = 0.00 mm`), flare the internal pocket roof (`+5°..+17°`), and draft opposing vertical inner walls (`5°`) so every internal ceiling sits at **`>= 47°–54°` from horizontal**.
   - Set `support_type = "tree(auto)"`, `support_on_build_plate_only = "1"`, and `support_threshold_angle = "45"` in `Metadata/project_settings.config`. Supports touch **only** the plain exterior bed-facing side; internal pockets receive `0.0 g` support, and branded/text walls face upward or vertical.

2. **Decoupled Dual-Lock Snap Handle & 6-DOF Insertion Trajectory Verification:**
   - Split enclosed rotary/sliding shutters into:
     1. **Internal Slide-In Blade:** Inserts through the open hopper/top aperture (`0.000000 mm³` collision along a continuous 6-DOF keyframe path) and carries a planar XY elastic C-jaw female socket (`0.35 mm`/side jaw deflection).
     2. **External Snap-In Handle:** Pushes straight through the exterior wall slot into the C-jaw socket with dual anti-rotation key flats (`Snap Lock #1`).
     3. **Coaxial Flush Snap Pivot Pin:** Passes through both the housing bore and a coaxial eye inside the handle tang (`Positive Pin Lock #2`), physically preventing separation under load.

3. **360° Contour-Guided Hopper Slopes & Untwisted Explicit Wire Lofts:**
   - Surround quarter-circle rotary shutters (`R_blade`) with a continuous circular slider guide contour (`R_guide = R_blade + 0.85 mm` clearance) and sweep Front, Left, and Back funnel slopes all the way down to `R_guide` without vertical cut-offs or protruding internal pivot bosses (snap the coaxial pivot pin inside an internal counterbore in the handle tang instead).
   - Keep the blind shutter pocket roof beneath the funnel floor (`-2.0°` slope toward the tilted bed side + `4.5°` wall draft on opposing pocket walls) so `46°` tilted printing yields `0.0 g` internal support.
   - Build multi-vertex ruled lofts directly via `Face(Wire.make_polygon([Vector(x, y, z) for ...]))` and `loft([f_bot, f_top], ruled=True)` to prevent `BuildSketch` vertex re-indexing twists.

---

## 10. Universal Zero-Waste Multi-Color, Engraving, Print-Flat Strength & Texture Patterns

1. **Zero-Waste Single-Color Clip-Together Multi-Color Architecture (`0` Filament Swaps, Zero Glue):**
   - For multi-color flat boards, panels, and inlays without AMS purge waste (or for single-extruder printers), avoid gluing dozens of tiny loose tiles.
   - **2-Piece Flush Interlocking Lattice:** Split a checkered/grid face into (a) a single-color **Raised-Island Base Plate** and (b) a contrasting single-color **Window Lattice Frame** that drops over the raised islands inside a `45°` tapered shell window so both colors sit `100%` flush (`0.18 mm` clearance).
   - **Comb-Linked Multi-Element Strips:** Join repeated color shapes (e.g. triangles, stripes, accents) along a thin concealed perimeter rail with staggered Z-heights (`>= 0.60 mm` vertical separation between colors) and lock all strips flush beneath a single **Snap-In Perimeter Retaining Frame**. Every color prints on its own zero-swap single-color plate.

2. **Single-Color Paint-Fillable Engravings & Flat-Printed Snap-Slide Lids:**
   - For decorative single-color enclosures meant to be accent-painted with a fine brush (acrylic / model paint + wipe-off), print primary artwork faces flat in XY (`0.85–1.00 mm` deep, `>= 1.15 mm` stroke width) so paint pools crisply inside the grooves.
   - On vertical side walls, use **`42°` V-chased or `42°`-roofed grooves (`0.65–0.80 mm` deep)** so overhangs remain `0.00% > 45°`.
   - For two-part card/tool cases with zero-fall-off lids, pair a flat-printed dock with a flat-printed sliding cover captured by **`43.6°` dovetail rails** on three edges plus **twin `38.7°` octahedral snap-detents** (`0.12 mm`/side preload) and a `45°` U-shaped top finger pull-out scoop.

3. **Print-Flat Axial Strength (Rods, Handles & Zero-Hardware Clamps):**
   - Never print thin high-stress rods, poles, or blade-clamping studs upright along Z where interlayer delamination causes snapping.
   - Print solid rods and handles **flat along X/Y on `Z = 0`** using a narrow planar bed strip (`~2.0–2.4 mm`) transitioning via `45°` lower bevels into the rounded/octagonal crown so filament strands run continuously along the load axis.
   - Slice structural rods at **`40–50%` `gyroid` infill** (rather than brittle `100%` solid or weak hollow shells) for optimal flex ductility and impact resistance.
   - For zero-hardware clamping (e.g. replaceable blades or tool inserts), lock parts via **twin `45°` sliding dovetails blocked by a 360° knurled sliding collar** or a **`45°` 3-wing bayonet twist-lock**, shielding sharp edges in a snap-detent scabbard (`>= 1.3 mm` internal edge clearance).

4. **Upward-Facing Heightfield Texture Lofting (`n_z > 0` → `0.00%` Overhangs) & Support-Free Inverted Collars:**
   - When adding continuous woven/rope/fluted textures across concave troughs and steep rising walls, compute the surface modulation strictly as a single-valued heightfield `z(x, y) = z_base(y) + Δz(x, y)` sampled uniformly in trough arc length `s` and lofted via explicit `Face(Wire.make_polygon(...))` sections. Because `n_z > 0` mathematically everywhere on a heightfield, overhangs `> 45°` stay strictly **`0.00%`**.
   - Replace support-heavy curved stacking collars (downward fillets at `Z = 0`) with **inverted `42°–43°` beveled domes + `44°` self-centering nesting cradles**, and sculpt horizontal decorative wall coils with `<= 42.5°` beveled undersides transitioning into rounded crests (`0.00%` overhangs).

5. **Cross-Suite Interface Locking & Flip-Proof Captive Travel Storage:**
   - In `0° → 180°` folding travel cases, keep playing surfaces unobstructed and house loose pieces in **removable contoured cassettes with flush-nesting snap-on captive lids** plus stepped hold-down bridges (`<= 0.55 mm` gap) so inverting the closed case cannot dislodge components.
   - When companion models mate across separate projects, lock exact outer/inner envelope contracts (`±0.05 mm`) upfront and verify **`0.000000 mm³` collision** via an automated cross-suite `.step`-to-B-Rep boolean intersection test before release.

6. **Support-Free Corrugated Wavy-Bottom Shells & Localized Interlock Piers:**
   - For wide wavy/ribbed trays or cradles (`>= 25 mm` crest height), never leave a solid flat `Z = 0` prism beneath every ridge. Generate a backward-swept corrugated underside `z_bot(u)` enforcing `z_bot[i] <= max(0, z_bot[i+1] - tan(47°) * du)` and minimum wall thickness `>= 3.2 mm`.
   - This leaves flat `13–16 mm` `Z = 0` stability feet under every valley trough while rising at `47°` from horizontal (`43°` overhang → strictly `<= 45°`, `0.00%` overhangs) to pointed cathedral arches beneath each crest and thin curved outer wings—typically cutting solid volume by **`~55–60%`** and real sliced filament by **`~28–40%`**.
   - Place compact vertical-walled `Z = 0` piers ONLY where mechanical interlocks require backing (corner sockets, dovetail ends, bow-tie bosses, short spine piers), allowing the open `47°` wavy underside tunnel itself to double as the drop-in loading bay for underside locking keys.

7. **Flexible TPU (`95A`) Direct-Feed Slicing & Concise Filament Catalog Hygiene:**
   - **Direct Top-Feed & Zero AMS for Standard `95A` TPU:** Standard flexible TPU (`85A–95A`) must bypass AMS / rear-buffer routing to prevent gear buckling and rubber-band stretching. Route a short extra `4 × 2.5 mm` PTFE guide tube (`~25–45 cm`, bend radius `R >= 60 mm`) directly from an overhead/close low-friction dry spool straight into the toolhead pneumatic collet, with **Top Glass REMOVED** and **Front Door OPEN** (`chamber < 30 °C`).
   - **PEI Release Layer & Flow Ceiling:** Print `95A` TPU at `222 / 225 °C` nozzle, **`35 °C` Textured PEI with Glue Stick as a release barrier** (never `> 50 °C` bare PEI), Flow `1.00`, **$V_{max} = 3.6\text{ mm}^3/\text{s}$** (`25–45 mm/s` linear speeds), Retraction `0.4 mm @ 20 mm/s` + Wipe `ON`, **Avoid Crossing Walls `ON`**, and dry **`65–70 °C` for `6–8 h`**. Always use the printer's **Unload** command rather than yanking warm filament manually.
   - **Filament Profile & Catalog Hygiene Rule:** When cataloging filaments, profiles, and visual guides, record only **brand, filament type/grade, SKU (e.g., `Kingroon TPU 95A`, SKU `C0468`), and technical printing specs** (temperatures, drying, flow, retraction, bed prep, feeding). Never clutter profiles, tables, or reference cards with store/listing packaging details (`10KG`, `10 × 1 kg bundle`, warehouse region `US/EU`, or color-specific purchase variants).

8. **Thin-Contact Parts (Rings, Curved Skirts/Petals, Narrow Rims) & Micro-Hardware Brim + Centering + PETG Z-Hop Rule (Post-Print Verified):**
   - **Why Thin-Contact & Micro-Hardware Fail Without Brims:** Full-bottom plates hold reliably on Textured PEI without brims, but **any geometry with a narrow or small `Z = 0` contact footprint**—hollow rings, crowns, stacking collars, **curved masking skirt petals** (e.g., spiral cage planter skirts), tall thin walls (`Z = 0` wall `<= 8 mm`), and **micro-hardware** (`Ø < 15 mm` retaining rings, clips, lay-down split-barb pins)—can lift into bowstring chords, pop loose when cooling starts near the cooler (`-3 to -6 °C`) outer bed edge, or get knocked loose by sticky PETG nozzle passes.
   - **Mandatory `.3mf` Pre-Configuration by Geometry Class:**
     - *Hollow Rings, Curved Skirts / Petals & Thin-Wall Rims (`<= 8 mm` wall):* Pre-enable **`brim_type = "outer_and_inner"`**, **`brim_width = "8"`** (`5–8 mm`), **`brim_object_gap = "0.10"`** (PLA) / **`"0.12"`** (PETG) whenever `footprint + 2 × brim <= 252 mm` (or **`brim_type = "inner_only"` `8 mm`** on full rings with `OD > 236 mm`).
     - *Micro-Hardware (`Ø < 15 mm` Retaining Rings, Lay-Down Split-Barb Pins, Small Clips):* **NEVER place tiny pins/rings in the outer `30 mm` cold/oily border of a shared plate.** Position them in the **warm center zone (`X/Y ∈ [55, 200]`)** (or a dedicated centered fast hardware plate), spaced `~8 mm` apart with **`brim_type = "outer_only"`**, **`brim_width = "5"`**, **`brim_object_gap = "0.12"`** (PETG) / `"0.10"` (PLA) so brims fuse into one anchored mat while keeping small inner bores clean.
   - **First-Layer, Cooling & PETG Anti-Knock Settings:** Pair with `initial_layer_speed = 20–25 mm/s`, `initial_layer_line_width = 0.55 mm`, `close_fan_the_first_x_layers = 4`, **`additional_cooling_fan_speed = 0%`** (Aux fan OFF all print), and Textured PEI `60–65 °C` (PLA/Silk) / `80 °C` (PETG). For **PETG micro-hardware**, also use `0.20 mm` layer height (preferable over `0.16 mm` to avoid sticky-nozzle drag), `35–45 mm/s` walls, `200–250 mm/s` travel, and **`Z hop = 0.4 mm`**.
   - **Mandatory `ASSEMBLY_GUIDE.md` & Plate Wash Callout:** Always advise brims in `ASSEMBLY_GUIDE.md` for every thin-contact plate (rings, curved skirts/petals, thin rims, micro-hardware) and warn users to **wash Textured PEI with warm water + plain dish soap** whenever switching between **PETG and PLA/Silk PLA** (IPA alone does not strip residue).

---

## 11. Toolless Hinge & Latch Pins + Push-On Snap Retaining Rings ("Collars") Standard

Unless the user explicitly requests screws, threaded rods, or a different fastener, **all toolless 3D-printed hinged boxes, clamshell lids, flip-leaves, and pivoting latches MUST use the Extended Snap-Pin + Push-On Retaining Ring ("Collar") architecture** (implemented in `p2s_cad_helpers.build_toolless_snap_pin_and_ring()`):

1. **Why Bare Barb-Only Pins Fail vs. Pin + Snap Retaining Ring:**
   - Relying solely on a tiny `0.15 mm` radial barb to catch directly against an outer hinge knuckle bore edge invites wear and accidental pull-back through the `Ø 3.00–3.10 mm` bore.
   - Extending the pin shaft past the outer knuckle by a dedicated **`+2.40 mm` flat landing seat** and snapping a matching **counterbored retaining ring (`Ø 5.20 mm` OD)** over the split barb locks the pin mechanically between two symmetrical `Ø 5.20 mm` flanges (head on entry side, snap collar on exit side) with zero metal hardware.

2. **Calibrated Geometry & Tolerances (`0.4 mm` Nozzle, `0.20 / 0.24 mm` Layer Height):**
   - **Knuckle Through-Bore:** `Ø 3.00–3.10 mm` horizontal teardrop bore (`45°` roof, `0.0%` overhang).
   - **Pin Shaft:** `Ø 2.75 mm` (`0.25–0.35 mm` total diametral clearance for effortless rotation).
   - **Flanged Entry Head:** `Ø 5.20 mm × 1.92 mm` (`8 × 0.24 mm`), resting flush against the outer left knuckle (`0.20 mm` axial play).
   - **Mandatory Extra Shaft Length Past Outer Knuckle:**
     $$L_{\text{grip}} = L_{\text{knuckle\_span}} + 0.40\text{ mm (axial play)} + 2.00\text{ mm (flat ring landing seat)} = L_{\text{knuckle\_span}} + 2.40\text{ mm}$$
   - **Split Cantilever Barb & Pilot Tip:** Flares `Ø 2.75 → Ø 3.16 mm` over `0.50 mm`, tapers `Ø 3.16 → Ø 1.80 mm` over `1.50 mm`, plus `0.70 mm` rounded pilot nose (`+5.10 mm` total protrusion beyond the outer knuckle); bisected by a `0.75 mm × 5.80 mm` flex relief slot so the two prongs compress cleanly through both the knuckle bore and retaining ring.
   - **Print Orientation (`0.0%` Overhang, `5×` Axial Shear Strength):** Print flat horizontally at `Z = 0.00 mm` using a `45°` D-profile flat-bottom cross-section (`z_axis = 0.90 mm`) so continuous extruded filaments run along the full pin axis.
   - **Matching Push-On Snap Retaining Ring ("Collar"):**
     - `OD = Ø 5.20 mm` (matches the pin flanged head), `H = 1.92 mm` (`8 × 0.24 mm`), `0.24 mm` `45°` outer chamfers.
     - Inner retention bore `Ø 2.85 mm` (`+0.10 mm` over `Ø 2.75 mm` shaft; positively blocks `Ø 3.16 mm` barb).
     - Upward-opening top counterbore detent recess **`Ø 3.28 mm × 0.72 mm`** (`3 × 0.24 mm`, prints flat at `Z = 0` with **`0.0%` overhang**). Assembled flat-face inward against the outer knuckle, counterbore outward toward the barb.

3. **Mandatory `.3mf` Plate Parity, Warm-Center Brim Placement & Programmatic Verification:**
   - Ship **`1` Snap Retaining Ring per active pin PLUS at least `1` spare ring** laid out beside their matching pins on the `.3mf` plate (`4` walls, `100%` infill). **NEVER place pins/rings along the outer `30 mm` edge of a shared plate**—place them in the **warm center zone (`X/Y ∈ [55, 200]`)** (or on a dedicated centered hardware plate), spaced `~8 mm` apart with a **`5 mm` `outer_only` brim** (`0.12 mm` PETG / `0.10 mm` PLA gap) so brims merge while leaving the `Ø 2.85 mm` inner bore clean, plus **`Z hop = 0.4 mm`** for PETG.
   - Include every assembled pin AND retaining ring in the assembled `.step` export and interactive HTML 3D viewer.
   - Run `verify_pin_ring_retention(pin_asm, ring_asm)` asserting **`0.000000 mm³`** resting collision AND positive **`> 0.15 mm³`** axial interference when pulling the ring outward over the barb.

---

## 12. Clean Export Separation, Interactive 3D Inspection, 12-DOF Audits, Organic Lofting & Targeted Tree Supports

1. **Clean `exports/` (`.3mf` Only) vs. `exports/parts/` (`.step`/`.stl`) Separation:**
   - Keep `models/<model-name>/exports/` strictly uncluttered with **ready-to-slice `.3mf` project files only**.
   - Place all individual component `.step`/`.stl` exports and assembled review `.step` files under **`models/<model-name>/exports/parts/`**.
   - Pair every multi-part model with a **STEP review-first** check (via the interactive `CAD Viewport` MCP app when installed, plus the bundled standalone HTML viewer) before final `.3mf` packaging.

2. **Interactive 3D Viewer v2 (`generate_interactive_viewer.py` — Cross-Section Clipping, 3D Caliper & Pick-to-Chat):**
   - Every generated HTML viewer (`previews/<model>_viewer.html`) provides:
     - **Live X / Y / Z Cross-Section Clipping Planes** with plane-flip and translucent slice-guide visualization to inspect internal cavities, snap-pin barbs, wicking chimneys, and clearances without re-rendering.
     - **3D Point-to-Point Caliper (`Point / Caliper` mode)** displaying Euclidean distance plus `ΔX / ΔY / ΔZ` deltas between any two clicked B-Rep/mesh surface picks.
     - **`Copy Pick to Chat`** coordinate snippets so users can click exact problem spots on a 3D model and paste precise `(X, Y, Z)` millimeter coordinates directly back into chat for targeted CAD fixes.

3. **12-DOF Slip Retention & Cantilever Flexure Isolation Audits (`p2s_cad_helpers.py`):**
   - **`audit_6dof_slip_retention()`:** Tests every mating joint, click-latch, or socket across all **12 directional degrees of freedom** (`±X, ±Y, ±Z` translations and `±Rx, ±Ry, ±Rz` rotations) to immediately flag open-U-channel sideways `FREE_SLIP` defects before printing.
   - **`audit_cantilever_flexure_isolation()`:** Verifies that snap-fit cantilever arms and living-hinge latches have true unobstructed relief slots so they flex cleanly instead of fusing rigidly to adjacent walls.

4. **Real Outer-Base-Edge Tipping Physics & 4-Sided Matched-Taper Cradles:**
   - Never judge tall pot or insert tipping stability about the part centerline; compute free tilt angle around the **real outer base edge pivot** under single-part eccentric loading.
   - For removable square/tapered pots on multi-bay trays, replace tiny corner nubs with **full-height 4-sided matched-taper cradle sockets** (`+0.35 mm`/side slip clearance, `<= 45°` water-flow gable arches, and a `~27°` self-centering funnel rim) to cut free tilt from `> 30°` down to **`< 1°` (`0` supports)**.

5. **Organic Sculpted Leaf / Rib Lofting (Flush-Root 3D Sweeps & Pre-Cavity Fusion):**
   - **Zero Blunt Vein Roots:** Sweep organic raised veins along continuous 3D spine curves starting flush inside the lower body shell (`0` protruding base ledges) so veins print seamlessly with zero lower-wall support trees.
   - **Pre-Cavity Planar-Normal Blade Fusion:** Construct arched/curved overhanging blades via planar cross-sections oriented along curve normals and fuse them onto the full outer wall **before** subtracting the inner soil/hollow cavity so inner-wall booleans never slice through thin blade margins or create overhanging rim corners.

6. **Per-Object `<object>` Tree Supports & G-Code Support-Interface Z-Audit:**
   - When an organic feature intentionally uses minimal tip-only tree supports, leave project defaults at `enable_support = "0"` and inject `enable_support = "1"`, `support_type = "tree(auto)"`, and `support_on_build_plate_only = "1"` **strictly on the specific `<object>` node(s)** in `Metadata/model_settings.config` (never blindly on `<plate>` or globally).
   - After live CLI slicing, parse `;TYPE:Support interface` Z-layers in the generated `.gcode` to mathematically prove `0` unwanted supports touch lower walls or vertical roots.

