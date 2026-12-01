# Kingroon TPU 95A — Visual Usage & Setup Guide for Bambu Lab P2S

> **Target Filament:** **Kingroon TPU 95A** (`1.75 ± 0.02 mm`, SKU `C0468`)  
> **Target Printer:** Bambu Lab P2S (`0.4 mm` Hardened Steel Nozzle, `256 × 256 × 256 mm`)  
> **Installed Profiles:** `Kingroon TPU 95A @Bambu Lab P2S 0.4 nozzle` *(Custom Filament)*, `Kingroon TPU 95A 0.4` *(User Filament Preset)*, and 6 process profiles (`0.08 mm` – `0.28 mm`)  
> **Feeding Mode:** **Direct Top-Feed / External Spool ONLY** *(NEVER load standard 95A TPU into AMS / AMS 2 Pro!)*

---

## 1. Quick-Reference Engineering Card

![Kingroon TPU 95A Quick Reference Card for Bambu Lab P2S](profiles/guides/kingroon_tpu_95a_cheatsheet.png)

### Official Product & Calibrated P2S Specifications

| Parameter | Kingroon Official Spec | Calibrated Bambu Lab P2S (`0.4 mm`) Setting | Why It Matters |
| :--- | :--- | :--- | :--- |
| **Filament / SKU** | **Kingroon TPU 95A** (SKU `C0468`, `1.75 ± 0.02 mm`) | Standard flexible TPU elastomer | High elasticity; impact, oil, chemical, UV, and abrasion resistant |
| **Shore Hardness** | **95A** | External Spool / Direct Top-Feed only | Semi-firm elastomer; too flexible for AMS feeder gears |
| **Diameter / Density** | `1.75 ± 0.02 mm` / `1.21–1.25 g/cm³` | `1.75 mm` / **`1.22 g/cm³`** | Accurate mass & volumetric calculation in Bambu Studio |
| **Drying (Mandatory)** | Pre-dried 24h at factory | **`65 – 70 °C` for `6 – 8 h`** *(refresh `55–60 °C / 4–6 h`)* | TPU absorbs ambient moisture within hours; wet TPU pops, bubbles, and strings heavily |
| **Nozzle Temperature** | `200 – 230 °C` | **`222 °C`** (1st Layer) / **`225 °C`** (Other Layers) | Compensates for P2S hardened steel nozzle while staying safely within `200–230 °C` |
| **Build Plate Temp** | `50 – 70 °C` *(general beds)* | **`35 °C`** on Textured PEI (`30 °C` Cool Plate) | **Critical on P2S PEI:** TPU softens above `35–45 °C` and bonds too aggressively to hot PEI |
| **Build Plate & Glue** | Recommended: Cool, High-Temp, **Textured PEI** + **Glue Stick** *(Avoid Engineering Plate)* | **Textured PEI + Thin Glue Stick Layer** | Glue stick acts as a **release barrier** so TPU doesn't tear the PEI coating on removal |
| **Flow Ratio / $V_{max}$** | `20 – 50 mm/s` print speed | Flow **`1.00`** / **$V_{max} = 3.6\text{ mm}^3/\text{s}$** | Caps `0.20 mm` linear speed to `~43 mm/s`, preventing extruder buckling & under-extrusion |
| **Retraction** | Minimal direct-drive retraction | **`0.4 mm` @ `20 mm/s`** (`15 mm/s` deretract), **Wipe ON** | Long/fast retractions stretch TPU like a rubber band and jam the extruder gears |
| **Cooling & Enclosure** | Part cooling ON after L1 | **Fan `100%`** (OFF Layer 1), **Top Glass OFF**, **Door OPEN** | Keeps chamber `< 30 °C` (below TPU vitrification temp) to prevent heat-creep clogs |

---

## 2. Physical Filament Routing on the Bambu Lab P2S (Direct Toolhead Feed with Your Extra PTFE Tube)

Your recollection is **100% right**: standard 95A TPU performs dramatically better when the spool is **as close to the toolhead as possible** and fed **directly into the main toolhead inlet** using a **short extra PTFE guide tube** rather than routing through the AMS or the long rear path.

![Bambu Lab P2S TPU 95A Filament Feeding Comparison](profiles/guides/p2s_tpu_feeding_comparison.png)

### Why Direct Top-Feed with Your Extra Short PTFE Tube Is the Gold Standard

Standard 95A TPU behaves like an elastic cord inside tubing. Every extra centimeter of PTFE tubing and every tight bend adds sliding friction. When the P2S direct-drive extruder gears pull against friction, the TPU stretches thin—causing inconsistent line width, under-extrusion gaps, or gear buckling.

Using a **short, smooth section of your extra PTFE tube (`4 mm OD × 2.5 mm ID`) plugged directly into the P2S toolhead** solves both problems at once:
1. **Zero Rear-Buffer / Long-Tube Friction:** Eliminates `~60–90 cm` of internal drag and the rear buffer spring resistance.
2. **Smooth Guided Entry (Better Than Bare Filament):** Unlike feeding completely bare filament with zero tube, a short **`~25 – 45 cm`** PTFE guide tube stops flexible TPU from rubbing against the metal top frame or kinking sideways when the toolhead travels rapidly toward the corners of the `256 × 256 mm` bed.

### Step-by-Step Physical Setup on the Bambu Lab P2S

1. **Dry the Spool First:**
   * Even fresh vacuum-sealed Kingroon TPU spools should be dried **`65 – 70 °C` for `6 – 8 h`** in a filament dryer if your room humidity is `> 35%`, or printed **directly out of a heated filament dryer box** placed above/beside the printer.
2. **Open the Chamber (Mandatory Heat-Creep Prevention):**
   * **Lift off and remove the Top Glass Lid** completely.
   * **Prop the Front Door open** (`≥ 45°`).
   * *Why:* Enclosed chamber heat `> 35 °C` softens TPU inside the extruder gears before it reaches the hotend, causing sudden mid-print jams.
3. **Prepare the Textured PEI Plate with Glue Stick:**
   * Apply a **thin, even coat of PVA glue stick** (or Bambu Liquid Glue) where the part will print.
   * *Remember:* For TPU on Textured PEI, glue stick is a **protective release layer**, not just an adhesive. Bare TPU can fuse permanently to PEI and rip chunks off the coating.
4. **Swap the Toolhead PTFE Tube (Takes 10 Seconds):**
   * Make sure any previous filament (PLA/PETG) is **unloaded** via the P2S screen first.
   * At the top of the P2S toolhead, **press down the black pneumatic collet ring** with your fingernail/PTFE disconnect clip and gently pull the stock rear PTFE tube straight up. Tuck the stock tube safely to the side of the frame.
   * **Insert your extra PTFE tube (`4 mm OD × 2.5 mm ID`, ideal length `25 – 45 cm`)** straight down into the toolhead pneumatic collet until it hits the internal stop, then tug gently upward to confirm the collet locks onto it.
   * **Corner-Reach Check (Crucial!):** Manually verify (or jog the toolhead) that your extra tube smoothly reaches all 4 bed corners (`Front-Left`, `Front-Right`, `Rear-Left`, `Rear-Right`) with a **gentle bend radius `≥ 60 mm`** and zero pulling/tugging on the spool.
5. **Position the Spool Directly Overhead (or Close Side-High):**
   * Mount the Kingroon TPU 95A spool on a **low-friction ball-bearing spool roller** (or an active filament dryer box with PTFE exit port) positioned **directly above the open P2S top frame** or on an elevated side stand next to the open top.
   * Give the spool a light finger flick—it should spin effortlessly with virtually zero drag.
6. **Load Filament via the P2S Touchscreen:**
   * Cut the Kingroon TPU tip cleanly at a **`45°` angle**.
   * Feed the TPU down through your extra short PTFE tube until it stops against the extruder gears inside the toolhead.
   * On the P2S touchscreen: tap **Filament** → **External Spool** → **Edit** → select **`TPU`** (or **`Kingroon TPU 95A`** once synced) and your spool color → tap **Confirm**.
   * Tap **Load**. While the toolhead heats (`~230 °C`) and the gears start pulling, apply very light downward finger guidance on the TPU until you feel the gears grip it smoothly and see clean TPU purge from the nozzle.
7. **Unloading After Printing (DO NOT YANK!):**
   * **Never pull TPU out manually** while warm or cold—stretching soft filament inside the hotend leaves a plug behind.
   * Always tap **Filament → External Spool → Unload** on the P2S screen and wait for the printer to cut and back the filament cleanly out of the extruder gears before pulling it out of your short PTFE tube.

---

## 3. How to Add & Use Kingroon TPU 95A in Bambu Studio

![Bambu Studio Kingroon TPU 95A Step-by-Step Workflow](profiles/guides/bambu_studio_tpu_setup_flow.png)

### Option A — Ready Right Now (Already Pre-Installed on This Machine!)

The workspace profile scripts have **already generated and installed** all Kingroon TPU 95A presets directly into your Bambu Studio user directory (`%APPDATA%\BambuStudio\user\<BAMBU_USER_ID>\`):

| Installed Preset Type | Exact Name in Bambu Studio | Location |
| :--- | :--- | :--- |
| **Custom Filament (Native + Cloud Sync)** | **`Kingroon TPU 95A @Bambu Lab P2S 0.4 nozzle`** | `filament/base/` (shows under **Custom Filaments** & **External Spool**) |
| **User Filament Preset** | **`Kingroon TPU 95A 0.4`** | `filament/` (shows under **User Presets**) |
| **6 Calibrated Process Profiles** | **`0.08mm` … `0.28mm Kingroon TPU 95A @BBL P2S`** | `process/` (shows under **Process → User Presets**) |

> **Action:** Simply **close and reopen Bambu Studio** so it reloads the user profile directory. You will immediately see **`Kingroon TPU 95A`** in your Filament list and all 6 **`Kingroon TPU 95A @BBL P2S`** layer-height presets in your Process dropdown!

---

### Option B — How to Manually Add a Third-Party Filament in Bambu Studio (Step-by-Step UI Guide)

If you ever want to add another third-party filament (or recreate Kingroon TPU 95A on another computer) directly inside the Bambu Studio UI:

1. **Open the Custom Filaments Manager:**
   * Go to the **Prepare** tab.
   * In the left-hand **Filament** section, click the **Gear icon (⚙ Manage Filaments / Custom Filaments)** — or click the **Pencil (✎ Edit)** icon next to any filament and open **Custom Filaments**.
   * Click **Create New**.
2. **Enter Filament Identity:**
   * **Vendor:** `Kingroon` *(type it in if not in dropdown)*
   * **Type:** `TPU` *(critical—this activates Bambu Studio's TPU vitrification, cooling, and AMS-protection logic)*
   * **Serial / Name:** `95A` *(Bambu Studio combines this into `Kingroon TPU 95A`)*
3. **Copy Base System Preset & Printer:**
   * Under **Copy current filament preset** (or **Base Preset**), choose **`Bambu TPU 95A @BBL P2S`** *(preferred for 95A)* or **`Generic TPU @BBL P2S`**.
   * Check **`Bambu Lab P2S 0.4 nozzle`** in the compatible printers checklist.
   * Click **Create**.
4. **Tune the Calibrated Kingroon 95A Parameters:**
   * Back in the **Prepare** tab, select **`Kingroon TPU 95A`** in your filament slot and click the **Pencil (✎)** icon to edit:
     * **Filament Tab:**
       * Recommended Nozzle Temp: Min `200 °C`, Max `235 °C`
       * Density: `1.22 g/cm³`
       * Flow Ratio: **`1.00`**
       * Nozzle Temperature: First Layer **`222 °C`**, Other Layers **`225 °C`**
       * Textured PEI Plate: First Layer **`35 °C`**, Other Layers **`35 °C`**
       * Max Volumetric Speed: **`3.6 mm³/s`**
     * **Cooling Tab:**
       * No cooling for the first: **`1`** layer
       * Min / Max Fan Speed: **`100%`** / **`100%`**
       * Auxiliary Part Cooling Fan: **`70%`**
     * **Setting Overrides Tab:**
       * Retraction Length: **`0.4 mm`**
       * Retraction Speed: **`20 mm/s`**
       * Deretraction Speed: **`15 mm/s`**
       * Wipe while retracting: **`Checked (ON)`**
   * Click the **Save (💾)** icon!
5. **Assign External Spool & Slice Without AMS Errors:**
   * In **Prepare**, pick **`Kingroon TPU 95A`** for your model and select **`0.20mm Kingroon TPU 95A @BBL P2S`** (or `0.16 mm` / `0.24 mm`) under **Process**.
   * Verify under **Quality / Others** that **Avoid Crossing Walls** is **ON** (already pre-enabled in all 6 `Kingroon TPU 95A` process presets!).
   * Click **Slice Plate** and verify in the **Speed** preview mode that speeds stay around `25–45 mm/s`.
   * Click **Print Plate**.
   * **CRITICAL STEP IN PRINT POPUP:** **UNCHECK `Enable AMS`** so Bambu Studio maps the filament directly to the **External Spool** (otherwise the slicer will refuse to send TPU to an AMS slot).
   * Click **Send**!

---

## 4. Calibrated Process Profile Matrix (`Kingroon TPU 95A @BBL P2S`)

| Process Preset Name | Layer Height | 1st Layer Speed | Outer Wall | Inner Wall | Sparse Infill | Solid Infill | Outer / Normal Accel | Avoid Crossing Walls | Best Use Case |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`0.08mm Kingroon TPU 95A @BBL P2S`** | `0.08 mm` | `20 mm/s` | `25 mm/s` | `35 mm/s` | `40 mm/s` | `35 mm/s` | `800 / 1,500 mm/s²` | **ON** | Ultra-smooth micro-gaskets, watch bands |
| **`0.12mm Kingroon TPU 95A @BBL P2S`** | `0.12 mm` | `20 mm/s` | `30 mm/s` | `40 mm/s` | `45 mm/s` | `40 mm/s` | `1,000 / 1,800 mm/s²` | **ON** | Detailed phone cases, soft tactile grips |
| **`0.16mm Kingroon TPU 95A @BBL P2S`** | `0.16 mm` | `20 mm/s` | `30 mm/s` | `40 mm/s` | `45 mm/s` | `40 mm/s` | `1,000 / 2,000 mm/s²` | **ON** | Waterproof seals, snap-on protective covers |
| **`0.20mm Kingroon TPU 95A @BBL P2S`** | `0.20 mm` | `20 mm/s` | `35 mm/s` | `45 mm/s` | `45 mm/s` | `40 mm/s` | `1,200 / 2,000 mm/s²` | **ON** | **Default Daily TPU:** Bumpers, feet, tires, straps |
| **`0.24mm Kingroon TPU 95A @BBL P2S`** | `0.24 mm` | `20 mm/s` | `30 mm/s` | `35 mm/s` | `35 mm/s` | `30 mm/s` | `1,200 / 2,000 mm/s²` | **ON** | Thick vibration pads, heavy-duty mats |
| **`0.28mm Kingroon TPU 95A @BBL P2S`** | `0.28 mm` | `20 mm/s` | `25 mm/s` | `30 mm/s` | `30 mm/s` | `25 mm/s` | `1,000 / 1,800 mm/s²` | **ON** | Thick-wall cushions, airless spheres, coarse bumpers |

> **Infill Elasticity Tip:** TPU stiffness is controlled primarily by **Wall Loops** and **Sparse Infill %**:
> * **Squishy / Cushioned:** `2` walls + `10 – 15%` **Gyroid** infill.
> * **Balanced Grip / Phone Case / Gasket:** `3` walls + `20 – 30%` **Gyroid** infill.
> * **Firm Rubber Bumper / Tire / Mechanical Stop:** `4+` walls + `40 – 60%` **Gyroid** or **Cubic** infill.

---

## 5. Fast Troubleshooting Reference

| Symptom | Root Cause | Fix |
| :--- | :--- | :--- |
| **Spiderweb stringing, popping sounds, rough matte blobs** | Absorbed moisture in TPU | Dry spool **`65 – 70 °C` for `6 – 8 h`**; confirm **Avoid Crossing Walls = ON** & nozzle `222–225 °C`. |
| **Intermittent thin walls / under-extrusion** | Spool or tube drag stretching TPU | Switch to **Direct Top-Feed + Extra Short PTFE**, ensure ball-bearing spool spins freely, check no tube kinks. |
| **Extruder clicks or stops feeding mid-print** | Heat creep or speed exceeding melt flow | Confirm **Top Glass OFF & Front Door OPEN**; lower $V_{max}$ from `3.6` to `3.0 mm³/s`. |
| **Part welded to Textured PEI plate** | Printed bare without release layer | **Do NOT pry cold with scraper!** Warm bed to `50 °C`, drip **99% Isopropyl Alcohol (IPA)** around the perimeter, wait 60s, and peel gently. Always apply glue stick before next TPU print. |
| **Bambu Studio says filament incompatible with AMS** | AMS enabled in Print Plate popup | Click **Print Plate** → **Uncheck `Enable AMS`** → select **External Spool**. |
