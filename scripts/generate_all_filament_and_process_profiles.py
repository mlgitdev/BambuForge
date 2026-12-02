"""
generate_all_filament_and_process_profiles.py
=============================================
Generates and installs calibrated filament and process profiles for Bambu Lab P2S:
- 10 Filaments: UJOYBIO Elite PLA+, Kingroon PLA Basic, Kingroon PLA Matte,
                Inslogic Silk PLA Multi-Color, Kingroon Silk PLA, SUNLU PLA+ Transparent,
                Frucindra PETG, Vertexfil PETG Basic, Kingroon PETG, Kingroon TPU 95A.
- 6 Base Process Presets (0.4mm nozzle): 0.08mm, 0.12mm, 0.16mm, 0.20mm, 0.24mm, 0.28mm Extra Draft.
- Flattened Custom Filaments (`filament/base/`) so third-party filaments appear natively
  in Bambu Studio Custom Filaments, AMS, and External Spool pickers.
Outputs to:
  1. Local workspace `profiles/`
  2. Bambu Studio user presets (`AppData/Roaming/BambuStudio/user/<BAMBU_USER_ID>/`)
"""

import json
import time
import hashlib
from pathlib import Path

WORKSPACE = Path(r"<WORKSPACE_ROOT>")
PROFILES_DIR = WORKSPACE / "profiles"
USER_PRESET_DIR = Path(r"<USER_HOME>\AppData\Roaming\BambuStudio\user\<BAMBU_USER_ID>")
USER_FILAMENT_DIR = USER_PRESET_DIR / "filament"
USER_PROCESS_DIR = USER_PRESET_DIR / "process"

PROFILES_DIR.mkdir(parents=True, exist_ok=True)
USER_FILAMENT_DIR.mkdir(parents=True, exist_ok=True)
USER_PROCESS_DIR.mkdir(parents=True, exist_ok=True)

NOW = int(time.time())

def make_info_file(path: Path, setting_id: str, base_id: str = ""):
    content = f"sync_info = \nuser_id = <BAMBU_USER_ID>\nsetting_id = {setting_id}\nbase_id = {base_id}\nupdated_time = {NOW}\n"
    path.write_text(content, encoding="utf-8")

def gen_id(prefix: str, seed: str) -> str:
    h = hashlib.md5(seed.encode("utf-8")).hexdigest()[:14]
    return f"{prefix}{h}"

# ==========================================
# 1. PROCESS PROFILES (0.08mm -> 0.28mm)
# ==========================================
PROCESSES = [
    {
        "name": "0.08mm Extra Fine @BBL P2S",
        "inherits": "0.08mm High Quality @BBL P2S",
        "base_id": "GP080",
        "layer_height": "0.08",
        "initial_layer_height": "0.16",
        "initial_layer_speed": "35",
        "initial_layer_infill_speed": "65",
        "outer_wall_speed": "50",
        "inner_wall_speed": "100",
        "sparse_infill_speed": "130",
        "internal_solid_infill_speed": "110",
        "top_surface_speed": "40",
        "outer_wall_acceleration": "1500",
        "travel_speed": "400",
        "description": "0.08mm Extra Fine for miniature figurines, ultra-fine threads, and jewel-grade curves."
    },
    {
        "name": "0.12mm Fine @BBL P2S",
        "inherits": "0.12mm High Quality @BBL P2S",
        "base_id": "GP081",
        "layer_height": "0.12",
        "initial_layer_height": "0.20",
        "initial_layer_speed": "40",
        "initial_layer_infill_speed": "80",
        "outer_wall_speed": "70",
        "inner_wall_speed": "140",
        "sparse_infill_speed": "180",
        "internal_solid_infill_speed": "150",
        "top_surface_speed": "60",
        "outer_wall_acceleration": "2000",
        "travel_speed": "450",
        "description": "0.12mm Fine quality for sharp debossed text, crisp logos, and detailed surface art."
    },
    {
        "name": "0.16mm Precision @BBL P2S",
        "inherits": "0.16mm Standard @BBL P2S",
        "base_id": "GP082",
        "layer_height": "0.16",
        "initial_layer_height": "0.20",
        "initial_layer_speed": "50",
        "initial_layer_infill_speed": "105",
        "outer_wall_speed": "80",
        "inner_wall_speed": "160",
        "sparse_infill_speed": "220",
        "internal_solid_infill_speed": "180",
        "top_surface_speed": "80",
        "outer_wall_acceleration": "2500",
        "travel_speed": "500",
        "description": "0.16mm High Precision for tight snap/slide mechanical fits and gear assemblies."
    },
    {
        "name": "0.20mm Precision @BBL P2S",
        "inherits": "0.20mm Standard @BBL P2S",
        "base_id": "GP083",
        "layer_height": "0.20",
        "initial_layer_height": "0.20",
        "initial_layer_speed": "50",
        "initial_layer_infill_speed": "105",
        "outer_wall_speed": "100",
        "inner_wall_speed": "180",
        "sparse_infill_speed": "250",
        "internal_solid_infill_speed": "200",
        "top_surface_speed": "90",
        "outer_wall_acceleration": "3000",
        "travel_speed": "500",
        "description": "0.20mm Calibrated Standard for general functional prints and balanced speed/quality."
    },
    {
        "name": "0.24mm Standard @BBL P2S",
        "inherits": "0.24mm Standard @BBL P2S",
        "base_id": "GP214",
        "layer_height": "0.24",
        "initial_layer_height": "0.20",
        "initial_layer_speed": "50",
        "initial_layer_infill_speed": "105",
        "outer_wall_speed": "120",
        "inner_wall_speed": "200",
        "sparse_infill_speed": "270",
        "internal_solid_infill_speed": "220",
        "top_surface_speed": "100",
        "outer_wall_acceleration": "4000",
        "travel_speed": "500",
        "description": "0.24mm Native Thick-Layer preset for faster printing of planters and housings."
    },
    {
        "name": "0.28mm Extra Draft @BBL P2S",
        "inherits": "fdm_process_single_0.28",
        "base_id": "GP006",
        "layer_height": "0.28",
        "initial_layer_height": "0.24",
        "initial_layer_speed": "50",
        "initial_layer_infill_speed": "105",
        "outer_wall_speed": "110",
        "inner_wall_speed": "180",
        "sparse_infill_speed": "220",
        "internal_solid_infill_speed": "180",
        "top_surface_speed": "100",
        "outer_wall_acceleration": "3500",
        "support_threshold_angle": "40",
        "top_shell_layers": "4",
        "bottom_shell_layers": "3",
        "travel_speed": "500",
        "description": "0.28mm Extra Draft for maximum throughput on bulky planters, saucers, and storage bins (~35-45% faster)."
    }
]

print("--- Generating Process Profiles ---")
for proc in PROCESSES:
    proc_dict = {
        "from": "User",
        "inherits": proc["inherits"],
        "name": proc["name"],
        "print_settings_id": proc["name"],
        "layer_height": proc["layer_height"],
        "initial_layer_print_height": proc["initial_layer_height"],
        "initial_layer_speed": [proc["initial_layer_speed"], "nil", "nil"],
        "initial_layer_infill_speed": [proc["initial_layer_infill_speed"], "nil", "nil"],
        "outer_wall_speed": [proc["outer_wall_speed"], "nil", "nil"],
        "inner_wall_speed": [proc["inner_wall_speed"], "nil", "nil"],
        "sparse_infill_speed": [proc["sparse_infill_speed"], "nil", "nil"],
        "internal_solid_infill_speed": [proc["internal_solid_infill_speed"], "nil", "nil"],
        "top_surface_speed": [proc["top_surface_speed"], "nil", "nil"],
        "outer_wall_acceleration": [proc["outer_wall_acceleration"], "nil", "nil"],
        "travel_speed": [proc["travel_speed"], "nil", "nil"],
        "compatible_printers": ["Bambu Lab P2S 0.4 nozzle"],
        "version": "2.6.0.5"
    }
    if "support_threshold_angle" in proc:
        proc_dict["support_threshold_angle"] = [proc["support_threshold_angle"]]
    if "top_shell_layers" in proc:
        proc_dict["top_shell_layers"] = [proc["top_shell_layers"]]

    setting_id = gen_id("PPUS", proc["name"])

    # 1. Write to profiles/
    clean_filename = proc["name"].replace(" ", "_").replace("@", "at") + ".json"
    (PROFILES_DIR / clean_filename).write_text(json.dumps(proc_dict, indent=4), encoding="utf-8")

    # 2. Write to Bambu Studio user directory
    user_json = USER_PROCESS_DIR / f"{proc['name']}.json"
    user_info = USER_PROCESS_DIR / f"{proc['name']}.info"
    user_json.write_text(json.dumps(proc_dict, indent=4), encoding="utf-8")
    make_info_file(user_info, setting_id, proc["base_id"])
    print(f"  [OK] Process: {proc['name']}")


# ==========================================
# 2. FILAMENT PROFILES
# ==========================================
FILAMENTS = [
    {
        "name": "UjoyBio Elite PLA+ 0.4",
        "inherits": "Generic PLA @BBL P2S",
        "base_id": "GFSL99_01",
        "nozzle_temp": "215",
        "nozzle_temp_init": "204",  # Cool first layer eliminates ooze whisker!
        "bed_temp": "55",
        "bed_temp_init": "60",
        "flow_ratio": "0.98",
        "max_volumetric_speed": "17.0",
        "fan_min_speed": "100",
        "fan_max_speed": "100",
        "filament_type": "PLA",
        "description": "UJOYBIO / EjoyBio Elite PLA+ Toughened Hyper PLA. Calibrated 204C 1st layer, 215C high speed."
    },
    {
        "name": "Kingroon PLA Basic 0.4",
        "inherits": "Generic PLA @BBL P2S",
        "base_id": "GFSL99_01",
        "nozzle_temp": "222",
        "nozzle_temp_init": "215",
        "bed_temp": "55",
        "bed_temp_init": "60",
        "flow_ratio": "0.98",
        "max_volumetric_speed": "16.0",
        "fan_min_speed": "100",
        "fan_max_speed": "100",
        "filament_type": "PLA",
        "description": "Kingroon PLA Basic high-speed standard PLA for fast prototyping."
    },
    {
        "name": "Kingroon PLA Matte 0.4",
        "inherits": "Generic PLA @BBL P2S",
        "base_id": "GFSL99_01",
        "nozzle_temp": "215",
        "nozzle_temp_init": "208",
        "bed_temp": "55",
        "bed_temp_init": "60",
        "flow_ratio": "0.98",
        "max_volumetric_speed": "13.5",
        "fan_min_speed": "100",
        "fan_max_speed": "100",
        "filament_type": "PLA",
        "description": "Kingroon PLA Matte. Mineral-dulled satin finish. Capped at 13.5 mm3/s for strong layer fusion."
    },
    {
        "name": "Inslogic Silk PLA Multi-Color 0.4",
        "inherits": "Generic PLA Silk @BBL P2S",
        "base_id": "GFSL96_03",
        "nozzle_temp": "222",
        "nozzle_temp_init": "210",
        "bed_temp": "55",
        "bed_temp_init": "60",
        "flow_ratio": "0.97",
        "max_volumetric_speed": "12.0",  # High gloss sweet spot
        "fan_min_speed": "100",
        "fan_max_speed": "100",
        "filament_type": "PLA",
        "drying_temp": "55",
        "drying_time": "4",
        "extra": {
            "filament_vendor": ["Inslogic"],
            "filament_density": ["1.25"],
            "filament_type": ["PLA"],
            "nozzle_temperature_range_low": ["205"],
            "nozzle_temperature_range_high": ["230"],
            "eng_plate_temp": ["55"],
            "eng_plate_temp_initial_layer": ["60"],
            "hot_plate_temp": ["55"],
            "hot_plate_temp_initial_layer": ["60"],
            "filament_notes": "Inslogic Silk PLA Multi-Color (Dual-Color & Tri-Color, ASIN B0DZHHG3NB / B0DZHK82YC, 1.75 +/- 0.02 mm). Box spec: 205-215 C @ 50-100 mm/s, 215-230 C @ 100-200 mm/s, Bed 50-60 C. Density 1.25 g/cm3. Dry 55 C for 4h. Lock outer wall 40-55 mm/s for mirror luster."
        },
        "description": "Inslogic Silk PLA Multi-Color (Dual-Color & Tri-Color, 1.75 +/- 0.02 mm). 205-215 C @ 50-100 mm/s, 215-230 C @ 100-200 mm/s, Bed 50-60 C, 12 mm3/s max flow."
    },
    {
        "name": "Kingroon Silk PLA 0.4",
        "inherits": "Generic PLA Silk @BBL P2S",
        "base_id": "GFSL96_03",
        "nozzle_temp": "220",
        "nozzle_temp_init": "210",
        "bed_temp": "55",
        "bed_temp_init": "60",
        "flow_ratio": "0.97",
        "max_volumetric_speed": "11.0",
        "fan_min_speed": "100",
        "fan_max_speed": "100",
        "filament_type": "PLA",
        "drying_temp": "50",
        "drying_time": "8",
        "extra": {
            "filament_vendor": ["Kingroon"],
            "filament_density": ["1.21"],
            "filament_type": ["PLA"],
            "nozzle_temperature_range_low": ["195"],
            "nozzle_temperature_range_high": ["230"],
            "eng_plate_temp": ["55"],
            "eng_plate_temp_initial_layer": ["60"],
            "hot_plate_temp": ["55"],
            "hot_plate_temp_initial_layer": ["60"],
            "filament_notes": "Kingroon Silk PLA (SKU KR-SILK003Y-1CH series / ASIN B0BQ6WTMH5, 1.75 mm). Nozzle 195-230 C, Bed 50-70 C, Density 1.21 g/cm3, MFI 12.8 g/10min, HDT 50 C. Dry 50 C / 8h oven (55 C / 8h AMS). Lock outer wall 35-50 mm/s."
        },
        "description": "Kingroon Silk PLA (SKU KR-SILK003Y-1CH series / B0BQ6WTMH5). Rated 195-230 C nozzle, 50-70 C bed, density 1.21 g/cm3, MFI 12.8 g/10min. Capped at 11 mm3/s for high gloss."
    },
    {
        "name": "SUNLU PLA+ Transparent 0.4",
        "inherits": "Bambu PLA Translucent @BBL P2S 0.4 nozzle",
        "base_id": "GFSA17_21",
        "nozzle_temp": "218",
        "nozzle_temp_init": "212",
        "bed_temp": "55",
        "bed_temp_init": "60",
        "flow_ratio": "0.99",
        "max_volumetric_speed": "13.0",
        "fan_min_speed": "40",
        "fan_max_speed": "60",
        "close_fan_first_x_layers": "2",
        "filament_type": "PLA",
        "drying_temp": "50",
        "drying_time": "6",
        "extra": {
            "filament_vendor": ["SUNLU"],
            "filament_density": ["1.24"],
            "filament_type": ["PLA"],
            "nozzle_temperature_range_low": ["195"],
            "nozzle_temperature_range_high": ["220"],
            "additional_cooling_fan_speed": ["0"],
            "overhang_fan_speed": ["80"],
            "eng_plate_temp": ["55"],
            "eng_plate_temp_initial_layer": ["60"],
            "hot_plate_temp": ["55"],
            "hot_plate_temp_initial_layer": ["60"],
            "filament_notes": "SUNLU PLA+ Transparent (ASIN B0F42V48RM, SKU 01660409A, 1.75 +/- 0.02 mm). Spool spec: 195-205 C @ 50-100 mm/s, 205-220 C @ 100-200 mm/s, Bed 50-60 C, Spool temp resistance <70 C. Dry 45-55 C for 6-8h (never >55 C). Low wall cooling + slower outer wall for clarity."
        },
        "description": "SUNLU PLA+ Transparent (ASIN B0F42V48RM, SKU 01660409A, 1.75 +/- 0.02 mm). Spool: 195-220 C nozzle, 50-60 C bed, spool <70 C. Tuned 212/218 C, 0.99 flow, 40-60% cooling for optical clarity."
    },
    {
        "name": "Frucindra PETG 0.4",
        "inherits": "Generic PETG @BBL P2S",
        "base_id": "GFSG99_09",
        "nozzle_temp": "242",
        "nozzle_temp_init": "235",
        "bed_temp": "75",
        "bed_temp_init": "80",
        "flow_ratio": "0.95",
        "max_volumetric_speed": "13.0",
        "fan_min_speed": "30",
        "fan_max_speed": "60",
        "filament_type": "PETG",
        "drying_temp": "55",
        "drying_time": "5",
        "extra": {
            "filament_vendor": ["Frucindra"],
            "filament_density": ["1.27"],
            "filament_type": ["PETG"],
            "nozzle_temperature_range_low": ["220"],
            "nozzle_temperature_range_high": ["250"],
            "overhang_fan_speed": ["60"],
            "eng_plate_temp": ["75"],
            "eng_plate_temp_initial_layer": ["80"],
            "hot_plate_temp": ["75"],
            "hot_plate_temp_initial_layer": ["80"],
            "filament_retraction_length": ["0.4"],
            "filament_wipe": ["1"]
        },
        "description": "Frucindra PETG Black (1 kg, 1.75 +/- 0.02 mm). Spool: 220-250 C nozzle, 60-100 C bed (75-85 C glue-free). Dry 50-60 C for 4-6h."
    },
    {
        "name": "Vertexfil PETG Basic 0.4",
        "inherits": "Generic PETG @BBL P2S",
        "base_id": "GFSG99_09",
        "nozzle_temp": "250",
        "nozzle_temp_init": "245",
        "bed_temp": "80",
        "bed_temp_init": "80",
        "flow_ratio": "0.95",
        "max_volumetric_speed": "16.0",
        "fan_min_speed": "25",
        "fan_max_speed": "55",
        "filament_type": "PETG",
        "drying_temp": "60",
        "drying_time": "5",
        "extra": {
            "filament_vendor": ["Vertexfil"],
            "filament_density": ["1.27"],
            "filament_type": ["PETG"],
            "nozzle_temperature_range_low": ["245"],
            "nozzle_temperature_range_high": ["255"],
            "overhang_fan_speed": ["60"],
            "eng_plate_temp": ["80"],
            "eng_plate_temp_initial_layer": ["80"],
            "hot_plate_temp": ["80"],
            "hot_plate_temp_initial_layer": ["80"],
            "filament_retraction_length": ["0.4"],
            "filament_wipe": ["1"]
        },
        "description": "Vertexfil PETG Basic Black (1 kg, 1.75 +/- 0.02 mm). Spool: 245-255 C nozzle, 75-85 C bed, <=200 mm/s. Dry 55-65 C for 4-6h."
    },
    {
        "name": "Kingroon PETG 0.4",
        "inherits": "Generic PETG @BBL P2S",
        "base_id": "GFSG99_09",
        "nozzle_temp": "245",
        "nozzle_temp_init": "240",
        "bed_temp": "75",
        "bed_temp_init": "80",
        "flow_ratio": "0.95",
        "max_volumetric_speed": "14.5",
        "fan_min_speed": "30",
        "fan_max_speed": "65",
        "filament_type": "PETG",
        "drying_temp": "55",
        "drying_time": "8",
        "extra": {
            "filament_vendor": ["Kingroon"],
            "filament_density": ["1.26"],
            "filament_type": ["PETG"],
            "nozzle_temperature_range_low": ["230"],
            "nozzle_temperature_range_high": ["250"],
            "overhang_fan_speed": ["70"],
            "eng_plate_temp": ["75"],
            "eng_plate_temp_initial_layer": ["80"],
            "hot_plate_temp": ["75"],
            "hot_plate_temp_initial_layer": ["80"],
            "filament_retraction_length": ["0.4"],
            "filament_wipe": ["1"],
            "filament_notes": "Kingroon PETG (1.75 +/- 0.02 mm, SKU series C0377-C0398). Density 1.26 g/cm3, MFI 20 g/10min (250 C/2.16kg), HDT 62 C. Nozzle 230-250 C, Bed 70-90 C. Dry 50-65 C for 8h. AMS compatible."
        },
        "description": "Kingroon PETG (1.75 +/- 0.02 mm, SKU series C0377-C0398). Rated 230-250 C nozzle, 70-90 C bed, MFI 20 g/10min, density 1.26 g/cm3. Dry 50-65 C for 8h."
    },
    {
        "name": "Kingroon TPU 95A 0.4",
        "inherits": "Generic TPU @BBL P2S",
        "base_id": "GFSU99_05",
        "nozzle_temp": "225",
        "nozzle_temp_init": "222",
        "bed_temp": "35",
        "bed_temp_init": "35",
        "flow_ratio": "1.00",
        "max_volumetric_speed": "3.6",
        "fan_min_speed": "100",
        "fan_max_speed": "100",
        "close_fan_first_x_layers": "1",
        "filament_type": "TPU",
        "drying_temp": "65",
        "drying_time": "8",
        "extra": {
            "filament_vendor": ["Kingroon"],
            "filament_density": ["1.22"],
            "filament_type": ["TPU"],
            "filament_cost": ["20"],
            "nozzle_temperature_range_low": ["200"],
            "nozzle_temperature_range_high": ["235"],
            "additional_cooling_fan_speed": ["70"],
            "overhang_fan_speed": ["100"],
            "cool_plate_temp": ["30"],
            "cool_plate_temp_initial_layer": ["30"],
            "eng_plate_temp": ["35"],
            "eng_plate_temp_initial_layer": ["35"],
            "hot_plate_temp": ["35"],
            "hot_plate_temp_initial_layer": ["35"],
            "temperature_vitrification": ["30"],
            "filament_retraction_length": ["0.4", "0.4", "0.4"],
            "filament_retraction_speed": ["20", "20", "20"],
            "filament_deretraction_speed": ["15", "15", "15"],
            "filament_wipe": ["1", "1", "1"],
            "long_retractions_when_ec": ["0", "0", "0"],
            "retraction_distances_when_ec": ["0", "0", "0"],
            "filament_notes": "Kingroon TPU 95A (SKU C0468, 1.75 +/- 0.02 mm). EXTERNAL SPOOL / DIRECT TOP-FEED ONLY (NOT AMS COMPATIBLE). Apply glue stick as release agent on PEI. Top glass OFF, front door OPEN. Dry 65-70 C for 6-8h."
        },
        "description": "Kingroon TPU 95A (SKU C0468, 1.75 +/- 0.02 mm, Shore 95A). Direct external spool / top-feed PTFE only (NO AMS). 222/225 C nozzle, 35 C PEI bed with glue stick release layer, 3.6 mm3/s max flow. Dry 65-70 C for 6-8h."
    }
]

print("\n--- Generating Filament Profiles ---")
for fil in FILAMENTS:
    fil_dict = {
        "from": "User",
        "inherits": fil["inherits"],
        "name": fil["name"],
        "filament_settings_id": [fil["name"]],
        "nozzle_temperature": [fil["nozzle_temp"], "nil", "nil"],
        "nozzle_temperature_initial_layer": [fil["nozzle_temp_init"], "nil", "nil"],
        "textured_plate_temp": [fil["bed_temp"], "nil", "nil"],
        "textured_plate_temp_initial_layer": [fil["bed_temp_init"], "nil", "nil"],
        "filament_flow_ratio": [fil["flow_ratio"]],
        "filament_max_volumetric_speed": [fil["max_volumetric_speed"], "nil", "nil"],
        "fan_min_speed": [fil["fan_min_speed"]],
        "fan_max_speed": [fil["fan_max_speed"]],
        "close_fan_the_first_x_layers": [fil.get("close_fan_first_x_layers", "3")],
        "compatible_printers": ["Bambu Lab P2S 0.4 nozzle"],
        "version": "2.6.0.5"
    }
    if "drying_temp" in fil and "drying_time" in fil:
        fil_dict["filament_dev_ams_drying_temperature"] = [fil["drying_temp"]] * 8
        fil_dict["filament_dev_ams_drying_time"] = [fil["drying_time"]] * 8
    if "extra" in fil:
        fil_dict.update(fil["extra"])

    setting_id = gen_id("PFUS", fil["name"])

    # 1. Write to profiles/
    clean_filename = fil["name"].replace(" ", "_").replace("@", "at") + ".json"
    (PROFILES_DIR / clean_filename).write_text(json.dumps(fil_dict, indent=4), encoding="utf-8")

    # 2. Write to Bambu Studio user directory
    user_json = USER_FILAMENT_DIR / f"{fil['name']}.json"
    user_info = USER_FILAMENT_DIR / f"{fil['name']}.info"
    user_json.write_text(json.dumps(fil_dict, indent=4), encoding="utf-8")
    make_info_file(user_info, setting_id, fil["base_id"])
    print(f"  [OK] Filament: {fil['name']}")

# ==========================================
# 3. BAMBU STUDIO CUSTOM FILAMENT BASES (filament/base/)
#    Makes custom filaments appear natively under Custom Filaments, AMS & External Spool
# ==========================================
BBL_SYSTEM_FILAMENT_DIR = Path(r"<USER_HOME>\AppData\Roaming\BambuStudio\system\BBL\filament")
if not BBL_SYSTEM_FILAMENT_DIR.exists():
    BBL_SYSTEM_FILAMENT_DIR = Path(r"C:\Program Files\Bambu Studio\resources\profiles\BBL\filament")

def load_system_filament_chain(name: str, sys_dir: Path) -> dict:
    p = sys_dir / f"{name}.json"
    if not p.exists():
        return {}
    d = json.loads(p.read_text(encoding="utf-8"))
    res = {}
    if d.get("inherits"):
        res.update(load_system_filament_chain(d["inherits"], sys_dir))
    for inc in d.get("include", []):
        res.update(load_system_filament_chain(inc, sys_dir))
    res.update(d)
    return res

def install_custom_base_filament(base_system_name: str, custom_name: str, workspace_filename: str, overrides: dict):
    if not (BBL_SYSTEM_FILAMENT_DIR / f"{base_system_name}.json").exists():
        return
    flat = load_system_filament_chain(base_system_name, BBL_SYSTEM_FILAMENT_DIR)
    for drop_key in ("type", "instantiation", "setting_id", "include", "description"):
        flat.pop(drop_key, None)

    custom_fil_id = "P" + hashlib.md5(custom_name.encode("utf-8")).hexdigest()[:7]
    flat.update({
        "from": "User",
        "inherits": "",
        "name": custom_name,
        "filament_id": custom_fil_id,
        "filament_settings_id": [custom_name],
        "default_filament_colour": [""],
        "compatible_printers": ["Bambu Lab P2S 0.4 nozzle"],
        "compatible_printers_condition": "",
        "compatible_prints": [],
        "compatible_prints_condition": "",
        "version": "2.9.0.75",
    })
    flat.update(overrides)
    flat = dict(sorted(flat.items()))

    (PROFILES_DIR / workspace_filename).write_text(json.dumps(flat, indent=4), encoding="utf-8")

    user_base_dir = USER_FILAMENT_DIR / "base"
    user_base_dir.mkdir(parents=True, exist_ok=True)
    (user_base_dir / f"{custom_name}.json").write_text(json.dumps(flat, indent=4), encoding="utf-8")
    make_info_file(user_base_dir / f"{custom_name}.info", gen_id("PFUS", custom_name), "")
    print(f"  [OK] Custom Base Filament: {custom_name} (ID: {custom_fil_id})")

install_custom_base_filament(
    base_system_name="Generic PLA Silk @BBL P2S",
    custom_name="Inslogic Silk PLA Multi-Color @Bambu Lab P2S 0.4 nozzle",
    workspace_filename="Inslogic_Silk_PLA_Multi-Color_Custom_Filament_P2S.json",
    overrides={
        "filament_vendor": ["Inslogic"],
        "filament_type": ["PLA"],
        "filament_density": ["1.25"],
        "filament_cost": ["22"],
        "nozzle_temperature": ["222", "222", "222"],
        "nozzle_temperature_initial_layer": ["210", "210", "210"],
        "nozzle_temperature_range_low": ["205"],
        "nozzle_temperature_range_high": ["230"],
        "textured_plate_temp": ["55"],
        "textured_plate_temp_initial_layer": ["60"],
        "eng_plate_temp": ["55"],
        "eng_plate_temp_initial_layer": ["60"],
        "hot_plate_temp": ["55"],
        "hot_plate_temp_initial_layer": ["60"],
        "filament_flow_ratio": ["0.97", "0.97", "0.97"],
        "filament_max_volumetric_speed": ["12", "12", "12"],
        "fan_min_speed": ["100"],
        "fan_max_speed": ["100"],
        "close_fan_the_first_x_layers": ["3"],
        "filament_dev_ams_drying_temperature": ["55"] * 8,
        "filament_dev_ams_drying_time": ["4"] * 8,
        "filament_notes": "Inslogic Silk PLA Multi-Color (Dual-Color & Tri-Color, ASIN B0DZHHG3NB / B0DZHK82YC, 1.75 +/- 0.02 mm). Box spec: 205-215 C @ 50-100 mm/s, 215-230 C @ 100-200 mm/s, Bed 50-60 C. Density 1.25 g/cm3. Dry 55 C for 4h. Lock outer wall 40-55 mm/s for mirror luster.",
    },
)

install_custom_base_filament(
    base_system_name="Generic PLA Silk @BBL P2S",
    custom_name="Kingroon Silk PLA @Bambu Lab P2S 0.4 nozzle",
    workspace_filename="Kingroon_Silk_PLA_Custom_Filament_P2S.json",
    overrides={
        "filament_vendor": ["Kingroon"],
        "filament_type": ["PLA"],
        "filament_density": ["1.21"],
        "filament_cost": ["20"],
        "nozzle_temperature": ["220", "220", "220"],
        "nozzle_temperature_initial_layer": ["210", "210", "210"],
        "nozzle_temperature_range_low": ["195"],
        "nozzle_temperature_range_high": ["230"],
        "textured_plate_temp": ["55"],
        "textured_plate_temp_initial_layer": ["60"],
        "eng_plate_temp": ["55"],
        "eng_plate_temp_initial_layer": ["60"],
        "hot_plate_temp": ["55"],
        "hot_plate_temp_initial_layer": ["60"],
        "filament_flow_ratio": ["0.97", "0.97", "0.97"],
        "filament_max_volumetric_speed": ["11", "11", "11"],
        "fan_min_speed": ["100"],
        "fan_max_speed": ["100"],
        "close_fan_the_first_x_layers": ["3"],
        "filament_dev_ams_drying_temperature": ["50"] * 8,
        "filament_dev_ams_drying_time": ["8"] * 8,
        "filament_notes": "Kingroon Silk PLA (SKU KR-SILK003Y-1CH series / ASIN B0BQ6WTMH5, 1.75 mm). Nozzle 195-230 C, Bed 50-70 C, Density 1.21 g/cm3, MFI 12.8 g/10min, HDT 50 C. Dry 50 C / 8h oven (55 C / 8h AMS). Lock outer wall 35-50 mm/s.",
    },
)

install_custom_base_filament(
    base_system_name="Bambu PLA Translucent @BBL P2S 0.4 nozzle",
    custom_name="SUNLU PLA+ Transparent @Bambu Lab P2S 0.4 nozzle",
    workspace_filename="SUNLU_PLA+_Transparent_Custom_Filament_P2S.json",
    overrides={
        "filament_vendor": ["SUNLU"],
        "filament_type": ["PLA"],
        "filament_density": ["1.24"],
        "filament_cost": ["20"],
        "nozzle_temperature": ["218", "218", "218"],
        "nozzle_temperature_initial_layer": ["212", "212", "212"],
        "nozzle_temperature_range_low": ["195"],
        "nozzle_temperature_range_high": ["220"],
        "textured_plate_temp": ["55"],
        "textured_plate_temp_initial_layer": ["60"],
        "eng_plate_temp": ["55"],
        "eng_plate_temp_initial_layer": ["60"],
        "hot_plate_temp": ["55"],
        "hot_plate_temp_initial_layer": ["60"],
        "filament_flow_ratio": ["0.99", "0.99", "0.99"],
        "filament_max_volumetric_speed": ["13", "13", "13"],
        "fan_min_speed": ["40"],
        "fan_max_speed": ["60"],
        "close_fan_the_first_x_layers": ["2"],
        "additional_cooling_fan_speed": ["0"],
        "overhang_fan_speed": ["80"],
        "filament_dev_ams_drying_temperature": ["50"] * 8,
        "filament_dev_ams_drying_time": ["6"] * 8,
        "filament_notes": "SUNLU PLA+ Transparent (ASIN B0F42V48RM, SKU 01660409A, 1.75 +/- 0.02 mm). Spool spec: 195-205 C @ 50-100 mm/s, 205-220 C @ 100-200 mm/s, Bed 50-60 C, Spool temp resistance <70 C. Dry 45-55 C for 6-8h (never >55 C). Low wall cooling + slower outer wall for clarity.",
    },
)

install_custom_base_filament(
    base_system_name="Generic PETG @BBL P2S",
    custom_name="Kingroon PETG @Bambu Lab P2S 0.4 nozzle",
    workspace_filename="Kingroon_PETG_Custom_Filament_P2S.json",
    overrides={
        "filament_vendor": ["Kingroon"],
        "filament_type": ["PETG"],
        "filament_density": ["1.26"],
        "filament_cost": ["20"],
        "nozzle_temperature": ["245", "245", "245"],
        "nozzle_temperature_initial_layer": ["240", "240", "240"],
        "nozzle_temperature_range_low": ["230"],
        "nozzle_temperature_range_high": ["250"],
        "textured_plate_temp": ["75"],
        "textured_plate_temp_initial_layer": ["80"],
        "eng_plate_temp": ["75"],
        "eng_plate_temp_initial_layer": ["80"],
        "hot_plate_temp": ["75"],
        "hot_plate_temp_initial_layer": ["80"],
        "filament_flow_ratio": ["0.95", "0.95", "0.95"],
        "filament_max_volumetric_speed": ["14.5", "14.5", "14.5"],
        "filament_retraction_length": ["0.4", "0.4", "0.4"],
        "filament_wipe": ["1", "1", "1"],
        "fan_min_speed": ["30"],
        "fan_max_speed": ["65"],
        "close_fan_the_first_x_layers": ["3"],
        "overhang_fan_speed": ["70"],
        "filament_dev_ams_drying_temperature": ["55"] * 8,
        "filament_dev_ams_drying_time": ["8"] * 8,
        "filament_notes": "Kingroon PETG (1.75 +/- 0.02 mm, SKU series C0377-C0398). Density 1.26 g/cm3, MFI 20 g/10min (250 C/2.16kg), HDT 62 C. Nozzle 230-250 C, Bed 70-90 C. Dry 50-65 C for 8h. AMS compatible.",
    },
)

install_custom_base_filament(
    base_system_name="Bambu TPU 95A @BBL P2S",
    custom_name="Kingroon TPU 95A @Bambu Lab P2S 0.4 nozzle",
    workspace_filename="Kingroon_TPU_95A_Custom_Filament_P2S.json",
    overrides={
        "filament_vendor": ["Kingroon"],
        "filament_type": ["TPU"],
        "filament_density": ["1.22"],
        "filament_cost": ["20"],
        "nozzle_temperature": ["225", "225", "225"],
        "nozzle_temperature_initial_layer": ["222", "222", "222"],
        "nozzle_temperature_range_low": ["200"],
        "nozzle_temperature_range_high": ["235"],
        "textured_plate_temp": ["35"],
        "textured_plate_temp_initial_layer": ["35"],
        "cool_plate_temp": ["30"],
        "cool_plate_temp_initial_layer": ["30"],
        "eng_plate_temp": ["35"],
        "eng_plate_temp_initial_layer": ["35"],
        "hot_plate_temp": ["35"],
        "hot_plate_temp_initial_layer": ["35"],
        "filament_flow_ratio": ["1", "1", "1"],
        "filament_max_volumetric_speed": ["3.6", "3.6", "3.6"],
        "filament_retraction_length": ["0.4", "0.4", "0.4"],
        "filament_retraction_speed": ["20", "20", "20"],
        "filament_deretraction_speed": ["15", "15", "15"],
        "filament_wipe": ["1", "1", "1"],
        "fan_min_speed": ["100"],
        "fan_max_speed": ["100"],
        "close_fan_the_first_x_layers": ["1"],
        "additional_cooling_fan_speed": ["70"],
        "overhang_fan_speed": ["100"],
        "filament_dev_ams_drying_temperature": ["65"] * 8,
        "filament_dev_ams_drying_time": ["8"] * 8,
        "filament_notes": "Kingroon TPU 95A (SKU C0468, 1.75 +/- 0.02 mm). EXTERNAL SPOOL / DIRECT TOP-FEED ONLY (NOT AMS COMPATIBLE). Apply glue stick as release agent on PEI. Top glass OFF, front door OPEN. Dry 65-70 C for 6-8h.",
    },
)

print(f"\n[SUCCESS] All {len(PROCESSES)} process presets and {len(FILAMENTS)} filament profiles generated and installed!")
