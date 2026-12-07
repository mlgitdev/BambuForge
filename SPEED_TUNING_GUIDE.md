# 3D Benchy Speed & Quality Tuning Guide — Bambu Lab P2S

> **Target Printer:** Bambu Lab P2S (`0.4 mm` Hardened Steel Nozzle)  
> **Slicer:** Bambu Studio / OrcaSlicer  
> **Filaments Covered:** UJOYBIO Elite PLA+, Kingroon PLA Basic, Kingroon PLA Matte, Inslogic Silk PLA Multi-Color, Kingroon Silk PLA, SUNLU PLA+ Transparent, Frucindra PETG, Vertexfil PETG Basic, Kingroon PETG, Kingroon TPU 95A.  
> **Purpose:** Progressive speed calibration matrix with interactive test logging columns for post-print evaluation, failure diagnosis, and permanent profile optimization.

---

## 1. Physical Speed Governors & Safety Rules

Before increasing speeds, keep these 3 inviolable rules in mind:
1. **Never Touch the First Layer:** Keep Initial Layer Speed at `50 mm/s`, Infill at `105 mm/s`, Bed at `60 °C` (`75–80 °C` for PETG), and Fan `OFF` for layers 1–3.
2. **Initial Layer Nozzle Temp (Prime Line Snap):** Set Initial Layer Nozzle Temp slightly cooler — **`202 – 205 °C` for PLA** (`235 – 245 °C` for PETG) — even if upper layers run hotter. This prevents the prime line from dragging an elastic ooze string across the plate.
3. **The Volumetric Flow Ceiling ($V_{max}$):**
   $$\text{Actual Linear Speed (mm/s)} = \min\left(\text{Target Speed}, \frac{V_{max}}{\text{Layer Height} \times \text{Line Width}}\right)$$
   If $V_{max} = 15\text{ mm}^3/\text{s}$, at `0.20 mm` height and `0.42 mm` width, your maximum physical speed is **`178.5 mm/s`**. To print infill at `270 mm/s`, you must ensure $V_{max} \ge 23\text{ mm}^3/\text{s}$ and increase nozzle temperature so the hotend can melt plastic fast enough.

---

## 2. Progressive Benchy Speed-Tuning Matrix (With Test Note Columns)

Use this table to record settings and results as you dial in your printer.

| Tuning Parameter | Stage 1: Quality Baseline (Precision) | Stage 2: Balanced Sport (Fast Functional) | Stage 3: Ludicrous (Max Flow Limit) | Test 1 Notes & Settings | Test 2 Notes & Settings | Test 3 Notes & Settings | Final Dialed-In Profile |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Layer Height** | `0.08 mm` / `0.12 mm` / `0.16 mm` | `0.20 mm` / `0.24 mm` | `0.24 mm` / `0.28 mm` | | | | |
| **Initial Layer Height** | `0.20 mm` | `0.20 mm` | `0.20 mm` / `0.24 mm` | | | | |
| **Outer Wall Speed** | `60 mm/s` (Silk: `40 mm/s`) | `90 – 100 mm/s` (Silk: `50 mm/s`) | `120 – 140 mm/s` (Silk: N/A) | | | | |
| **Inner Wall Speed** | `120 mm/s` | `180 – 200 mm/s` | `240 – 260 mm/s` | | | | |
| **Sparse Infill Speed** | `180 mm/s` | `250 – 270 mm/s` | `300 – 330 mm/s` | | | | |
| **Internal Solid Infill** | `150 mm/s` | `200 – 220 mm/s` | `250 – 270 mm/s` | | | | |
| **Top Surface Speed** | `70 – 80 mm/s` | `90 – 100 mm/s` | `120 mm/s` | | | | |
| **Outer Wall Accel** | `2,000 mm/s²` | `3,000 mm/s²` | `4,000 mm/s²` | | | | |
| **Normal Accel** | `5,000 mm/s²` | `8,000 mm/s²` | `10,000 mm/s²` | | | | |
| **Nozzle Temp (1st Layer)** | `202 – 205 °C` | `204 – 206 °C` | `208 – 210 °C` | | | | |
| **Nozzle Temp (Other Layers)**| `204 – 208 °C` | `215 – 218 °C` | `222 – 228 °C` | | | | |
| **Bed Temp (1st / Others)** | `60 °C` / `55 °C` | `60 °C` / `55 °C` | `60 °C` / `55 °C` | | | | |
| **Max Volumetric Speed ($V_{max}$)**| `12 – 14 mm³/s` | `16 – 18 mm³/s` | `20 – 24 mm³/s` | | | | |
| **Observed Benchy Print Time**| `~28 – 35 min` | `~18 – 22 min` | `~13 – 16 min` | | | | |
| **Surface Finish (Gloss/Matte)**| Glossy / Uniform | Smooth satin | Matte patches / Ringing? | | | | |
| **Bow Overhang (60° Quality)** | Perfect, no sag | Clean, minor texture | Sagging or curling? | | | | |
| **Cabin Ceiling Bridge** | Zero droop | Flat, 1–2 loose strands | Drooping or gaps? | | | | |
| **Stern Text Legibility** | Sharp, crisp | Readable | Smudged or blurred? | | | | |
| **Chimney & Mast Rigidity** | Strong, solid | Strong | Delamination or brittle? | | | | |
| **Prime Line Whisker Result** | Clean snap (no hair) | Clean snap | Clean snap | | | | |

---

## 3. Dedicated Process Profile Matrix (Installed in Bambu Studio)

You can select any of the **60 custom-calibrated process profiles** directly from Bambu Studio's **Process** dropdown. They follow the naming pattern:
`"<layer_height> <Brand> <Type> @BBL P2S"`

| Layer Height | UjoyBio PLA Plus | Kingroon PLA Basic | Kingroon PLA Matte | Inslogic Silk Multi-Color | Kingroon Silk PLA | SUNLU PLA+ Transparent | Frucindra PETG | Vertexfil PETG Basic | Kingroon PETG | Kingroon TPU 95A |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **0.08 mm** | `0.08mm UjoyBio PLA Plus @BBL P2S` | `0.08mm Kingroon PLA Basic @BBL P2S` | `0.08mm Kingroon PLA Matte @BBL P2S` | `0.08mm Inslogic Silk PLA Multi-Color @BBL P2S` | `0.08mm Kingroon Silk PLA @BBL P2S` | `0.08mm SUNLU PLA+ Transparent @BBL P2S` | `0.08mm Frucindra PETG @BBL P2S` | `0.08mm Vertexfil PETG Basic @BBL P2S` | `0.08mm Kingroon PETG @BBL P2S` | `0.08mm Kingroon TPU 95A @BBL P2S` |
| **0.12 mm** | `0.12mm UjoyBio PLA Plus @BBL P2S` | `0.12mm Kingroon PLA Basic @BBL P2S` | `0.12mm Kingroon PLA Matte @BBL P2S` | `0.12mm Inslogic Silk PLA Multi-Color @BBL P2S` | `0.12mm Kingroon Silk PLA @BBL P2S` | `0.12mm SUNLU PLA+ Transparent @BBL P2S` | `0.12mm Frucindra PETG @BBL P2S` | `0.12mm Vertexfil PETG Basic @BBL P2S` | `0.12mm Kingroon PETG @BBL P2S` | `0.12mm Kingroon TPU 95A @BBL P2S` |
| **0.16 mm** | `0.16mm UjoyBio PLA Plus @BBL P2S` | `0.16mm Kingroon PLA Basic @BBL P2S` | `0.16mm Kingroon PLA Matte @BBL P2S` | `0.16mm Inslogic Silk PLA Multi-Color @BBL P2S` | `0.16mm Kingroon Silk PLA @BBL P2S` | `0.16mm SUNLU PLA+ Transparent @BBL P2S` | `0.16mm Frucindra PETG @BBL P2S` | `0.16mm Vertexfil PETG Basic @BBL P2S` | `0.16mm Kingroon PETG @BBL P2S` | `0.16mm Kingroon TPU 95A @BBL P2S` |
| **0.20 mm** | `0.20mm UjoyBio PLA Plus @BBL P2S` | `0.20mm Kingroon PLA Basic @BBL P2S` | `0.20mm Kingroon PLA Matte @BBL P2S` | `0.20mm Inslogic Silk PLA Multi-Color @BBL P2S` | `0.20mm Kingroon Silk PLA @BBL P2S` | `0.20mm SUNLU PLA+ Transparent @BBL P2S` | `0.20mm Frucindra PETG @BBL P2S` | `0.20mm Vertexfil PETG Basic @BBL P2S` | `0.20mm Kingroon PETG @BBL P2S` | `0.20mm Kingroon TPU 95A @BBL P2S` |
| **0.24 mm** | `0.24mm UjoyBio PLA Plus @BBL P2S` | `0.24mm Kingroon PLA Basic @BBL P2S` | `0.24mm Kingroon PLA Matte @BBL P2S` | `0.24mm Inslogic Silk PLA Multi-Color @BBL P2S` | `0.24mm Kingroon Silk PLA @BBL P2S` | `0.24mm SUNLU PLA+ Transparent @BBL P2S` | `0.24mm Frucindra PETG @BBL P2S` | `0.24mm Vertexfil PETG Basic @BBL P2S` | `0.24mm Kingroon PETG @BBL P2S` | `0.24mm Kingroon TPU 95A @BBL P2S` |
| **0.28 mm** | `0.28mm UjoyBio PLA Plus @BBL P2S` | `0.28mm Kingroon PLA Basic @BBL P2S` | `0.28mm Kingroon PLA Matte @BBL P2S` | `0.28mm Inslogic Silk PLA Multi-Color @BBL P2S` | `0.28mm Kingroon Silk PLA @BBL P2S` | `0.28mm SUNLU PLA+ Transparent @BBL P2S` | `0.28mm Frucindra PETG @BBL P2S` | `0.28mm Vertexfil PETG Basic @BBL P2S` | `0.28mm Kingroon PETG @BBL P2S` | `0.28mm Kingroon TPU 95A @BBL P2S` |

---

## 4. Filament-Specific Master Reference Cards

### Card A: UJOYBIO Elite PLA+ (Hyper PLA+ / Toughened Pro)
* **Optimal Flow Sweet Spot:** `16 – 18 mm³/s`
* **Characteristics:** High impact resistance, smooth layer blending, fast melting.
* **Speed Recommendation:**
  * **0.16 mm Precision:** Outer wall `60 mm/s`, Infill `180 mm/s`, Temp `205 °C` (prevents oozing/stringing).
  * **0.20 mm Standard:** Outer wall `80 mm/s`, Infill `250 mm/s`, Temp `212 °C`.
  * **0.24 mm Speed:** Outer wall `100 mm/s`, Infill `270 mm/s`, Temp `218 °C`.
  * **0.28 mm Extra Draft:** Outer wall `110 mm/s`, Infill `220 mm/s`, Temp `220 °C`.

### Card B: Kingroon PLA Basic
* **Optimal Flow Sweet Spot:** `14 – 16 mm³/s`
* **Characteristics:** Standard reliable rapid prototyping PLA.
* **Speed Recommendation:**
  * Outer wall: `80 – 100 mm/s`
  * Infill: `220 – 250 mm/s`
  * Nozzle temp: `210 – 220 °C`
  * Bed temp: `60 °C` / `55 °C`

### Card C: Kingroon PLA Matte
* **Optimal Flow Sweet Spot:** `12 – 14 mm³/s`
* **Characteristics:** Matte additives hide layer lines naturally, but have lower interlayer shear strength.
* **Speed Recommendation:**
  * Do not exceed `14 mm³/s` flow.
  * Outer wall: `70 – 80 mm/s`
  * Infill: `180 – 200 mm/s`
  * Nozzle temp: `210 – 215 °C`

### Card D: Inslogic Silk PLA Multi-Color (`Dual-Color & Tri-Color`, ASIN `B0DZHHG3NB` / `B0DZHK82YC`)
* **Optimal Flow Sweet Spot:** `10 – 12 mm³/s` *(for mirror sheen; Density `1.25 g/cm³`)*
* **Drying:** `55 °C` for `4 h`.
* **The Silk Golden Rule:** **Speed dictates reflectivity.** Faster printing cools into a dull matte plastic; slow printing yields deep metallic luster.
* **Speed Recommendation:**
  * **Outer Wall:** Strictly **`40 – 55 mm/s`** across ALL layer heights.
  * **Inner Wall:** `120 – 160 mm/s`
  * **Infill:** `180 – 220 mm/s`
  * **Nozzle Temp:** `205 – 215 °C` (`50–100 mm/s`) / `215 – 230 °C` (`100–200 mm/s`, calibrated `210 / 222 °C`)
  * **Bed Temp:** `50 – 60 °C` (`60 °C` 1st / `55 °C` others)

### Card E: Kingroon Silk PLA (`SKU KR-SILK003Y-1CH` series / ASIN `B0BQ6WTMH5`)
* **Optimal Flow Sweet Spot:** `10 – 11 mm³/s` (`11.0 mm³/s` max cap; Density `1.21 g/cm³`, MFI `12.8`)
* **Drying:** `50 °C` for `8 h` oven (`55 °C / 8 h` AMS 2 Pro).
* **Speed Recommendation:**
  * **Outer Wall:** Strictly **`35 – 50 mm/s`**
  * **Inner Wall:** `100 – 150 mm/s`
  * **Infill:** `160 – 210 mm/s`
  * **Nozzle Temp:** `210 °C` (1st layer) / `220 °C` (others; rated `195–230 °C`)
  * **Bed Temp:** `60 °C` / `55 °C` (rated `50–70 °C`)

### Card F: Frucindra PETG (`Black`, `1 kg`)
* **Optimal Flow Sweet Spot:** `11 – 13 mm³/s` (`13.0 mm³/s` max cap)
* **Drying (Mandatory if stringing/popping):** `50 – 60 °C` for `4 – 6 h` *(manual spec)*.
* **Speed & Thermal Recommendation:**
  * **Outer Wall:** `45 – 80 mm/s` (moderate speed keeps glossy PETG finish & tight snaps)
  * **Inner Wall / Infill:** `90 – 170 mm/s`
  * **Nozzle Temp:** `235 °C` (1st layer) / `242 °C` (others; spool range `220–250 °C`)
  * **Bed Temp:** `80 °C` (1st layer) / `75 °C` (others; box glue-free range `75–85 °C`, spool `60–100 °C`)
  * **Fan:** `0%` first 3 layers -> `30 – 60%` (`60%` overhangs)

### Card G: Vertexfil PETG Basic (`Black`, `1 kg`)
* **Optimal Flow Sweet Spot:** `14 – 16 mm³/s` (`16.0 mm³/s` max cap; MFI `28 g/10 min` @ `250 °C`)
* **Drying:** `55 – 65 °C` for `4 – 6 h` (`8 – 12 h` if saturated).
* **Speed & Thermal Recommendation:**
  * **Outer Wall:** `55 – 95 mm/s`
  * **Inner Wall / Infill:** `110 – 195 mm/s` *(spool rated `≤ 200 mm/s*`)*
  * **Nozzle Temp:** `245 °C` (1st layer) / `250 °C` (others; spool range `245–255 °C`)
  * **Bed Temp:** `80 °C` (1st & other layers; spool range `75–85 °C`)
  * **Fan:** `0%` first 3 layers -> `25 – 55%` (`60%` overhangs)

### Card H: Kingroon TPU 95A (`SKU C0468`)
* **Optimal Flow Sweet Spot:** **`3.0 – 3.6 mm³/s`** (`3.6 mm³/s` max cap; Flow Ratio `1.00`)
* **Hardware Setup (MANDATORY):** **NO AMS!** Feed directly into the P2S toolhead using an extra short PTFE guide tube (`~25–45 cm`), **Top Glass OFF**, **Front Door OPEN**, **Glue Stick release layer on Textured PEI**. *(Full visual walkthrough: [`TPU_P2S_VISUAL_GUIDE.md`](TPU_P2S_VISUAL_GUIDE.md))*
* **Drying:** **`65 – 70 °C` for `6 – 8 h`** before printing (`55–60 °C / 4–6 h` mild refresh).
* **Speed & Thermal Recommendation:**
  * **1st Layer Speed:** `20 mm/s` (infill `30 mm/s`)
  * **Outer Wall:** Strictly **`25 – 35 mm/s`** (`800 – 1,200 mm/s²` accel)
  * **Inner Wall / Infill:** **`30 – 45 mm/s`** (`1,500 – 2,000 mm/s²` accel)
  * **Nozzle Temp:** `222 °C` (1st layer) / `225 °C` (others; spool range `200–230 °C`)
  * **Bed Temp:** **`35 °C`** Textured PEI (+ Glue Stick release barrier!)
  * **Retraction & Travel:** `0.4 mm` @ `20 mm/s` (`15 mm/s` deretract), Wipe `ON`, **Avoid Crossing Walls `ON`**
  * **Fan:** `0%` Layer 1 -> `100%` (Aux `70%`)

### Card I: Kingroon PETG (`SKU C0377`–`C0398`)
* **Optimal Flow Sweet Spot:** **`12.5 – 14.5 mm³/s`** (`14.5 mm³/s` max cap; MFI `20 g/10 min` @ `250 °C`, Density `1.26 g/cm³`, **AMS Ready**)
* **Drying:** **`50 – 65 °C` for `8 h`** (`50 °C / 8 h` per Kingroon spec; store sealed with desiccant).
* **Speed & Thermal Recommendation:**
  * **Outer Wall:** `50 – 85 mm/s` (`2,000 – 3,200 mm/s²` accel)
  * **Inner Wall / Infill:** `100 – 180 mm/s` (`5,500 – 8,500 mm/s²` accel)
  * **Nozzle Temp:** `240 °C` (1st layer) / `245 °C` (others; rated `230–250 °C`)
  * **Bed Temp:** `80 °C` (1st layer) / `75 °C` (others; rated `70–90 °C`)
  * **Retraction & Fan:** `0.4 mm` w/ Wipe `ON`, Fan `0%` first 3 layers -> `30 – 65%` (`70%` overhangs)

### Card J: SUNLU PLA+ Transparent (`ASIN B0F42V48RM`, `SKU 01660409A`)
* **Optimal Flow Sweet Spot:** **`11 – 13 mm³/s`** (`13.0 mm³/s` max cap; Flow Ratio `0.99`, Density `1.24 g/cm³`)
* **Drying (Clarity Critical):** **`45 – 55 °C` for `6 – 8 h`** *(spool rated `< 70 °C` — never dry `> 55 °C`!)*.
* **Speed & Thermal Recommendation:**
  * **Outer Wall:** **`40 – 70 mm/s`** (slower outer walls maximize translucency & reduce hazy layer lines)
  * **Inner Wall / Infill:** `90 – 190 mm/s`
  * **Nozzle Temp:** `212 °C` (1st layer) / `218 °C` (others; spool rated `195–205 °C @ 50–100 mm/s`, `205–220 °C @ 100–200 mm/s`)
  * **Bed Temp:** `60 °C` (1st layer) / `55 °C` (others; rated `50–60 °C`)
  * **Fan:** `0%` layers 1–2 -> **`40 – 60%`** (Aux `0%`, Overhang `80%`)

---

## 5. Benchy Diagnostic Defect & Correction Cheat Sheet

| Symptom on Benchy | Root Cause | Immediate Slicer Fix |
| :--- | :--- | :--- |
| **Ghosting / Ringing Waves** on hull near anchor hole | Excessive outer wall acceleration vibrating toolhead | Reduce **Outer Wall Acceleration** from `4,000` to `2,500 – 3,000 mm/s²`. |
| **Loose Sagging Strands** under cabin roof bridge | Bridge speed too fast or cooling inadequate | Set **Bridge Speed** to `25 – 30 mm/s` and ensure Auxiliary/Part Fan is `100%` (PLA) / `60%` (PETG). |
| **Curling / Upturned Edges** on bow overhang ($60^\circ$) | Plastic staying molten too long on shallow overhang | Under Speed -> Overhang Speed: set $50-75\%$ overhangs to `30 mm/s` and $75-100\%$ to `15 mm/s`. |
| **Prime Line Whisker** stretching to model brim | High nozzle temp causing ooze during initial travel | Set **Initial Layer Nozzle Temp** to `202 – 205 °C` for PLA (`235 – 245 °C` for PETG). |
| **Extruder Clicking / Under-extrusion** during infill | Volumetric flow limit exceeded by linear speed demand | Increase nozzle temp by `5 °C` OR reduce Infill Speed by `30 mm/s` OR cap $V_{max}$ (`13` Frucindra / `16` Vertexfil PETG). |
| **Silk Filament Turning Dull / Chalky** | Printing outer wall too fast | Lock Outer Wall Speed to `40 – 50 mm/s`. |
| **Thin-Contact Part (Ring, Curved Skirt Petal, Narrow Rim) Lifting or Pulling Into Chords on Layer 1** | Thin `<= 8 mm` bed contact area, elastic pull, cooler outer bed edge, or PETG↔PLA residue on PEI | **Wash Textured PEI with warm water + plain dish soap**; enable **`Outer and Inner Brim` (`5–8 mm`, `0.10 mm` PLA / `0.12 mm` PETG gap)** (or `8 mm` Inner Brim if `OD > 236 mm`); slow Initial Layer to `20–25 mm/s`, bump Initial Layer Line Width to `0.55 mm`, keep **Aux Fan = `0%`** all print, and set PEI bed to `60–65 °C` (PLA) / `80 °C` (PETG). |
| **PETG Tiny Rings (`Ø 5 mm`) or Split-Barb Pin Tips Detaching / Smeared at Plate Edge** | Micro-footprint (`~11 mm²`) placed near cold/oily outer `30 mm` plate edge + sticky PETG nozzle knock-off at `0.16 mm` / fast travels | Move micro-hardware to **warm center (`X/Y ∈ [55, 200]`)** (or dedicated centered hardware plate), enable **`Outer Brim Only` (`5 mm`, `0.12 mm` gap)** spaced `~8 mm` apart, print at **`0.20 mm`** with `35–45 mm/s` walls, `200–250 mm/s` travel, **`Z hop = 0.4 mm`**, `0%` fan L1–L4, and `80 °C` PEI. |
| **PETG Fine Hairs, Blobs, Popping, or Rough Matte Walls** | Absorbed moisture in hygroscopic PETG or excessive cooling | Dry spool (**`50–60 °C` Frucindra / `55–65 °C` Vertexfil for `4–6 h`**); verify `0.4 mm` retraction + wipe `ON` + fan `<= 60%`. |
| **TPU Stringing, Buckling, Under-Extrusion, or Sticking to PEI** | Wet TPU, long tube/AMS drag, enclosed chamber heat creep, or missing glue release layer | Dry **`65–70 °C / 6–8 h`**; bypass AMS with **Direct Top-Feed + short PTFE**; **Top Glass OFF + Door OPEN**; apply **Glue Stick** on `35 °C` PEI; cap $V_{max} \le 3.6\text{ mm}^3/\text{s}$ & keep **Avoid Crossing Walls ON**. |
| **Brittle Layers / Snapping at Z seam** | Inadequate melt fusion at high speed | Raise nozzle temperature by `5 – 8 °C` (and reduce PETG part fan toward `25 – 40%`). |
