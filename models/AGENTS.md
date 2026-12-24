# 3D Model Directory & Execution Guardrails (`models/`)

## 1. Clean `exports/` vs. `exports/parts/` Separation (Mandatory)
Every model under `models/<model-name>/` MUST keep `exports/` strictly uncluttered:
- **`exports/` (top level):** Ready-to-slice **`.3mf` files ONLY** (zero loose `.step` or `.stl` files at the top level of `exports/`).
- **`exports/parts/`:** All individual component **`.step` and `.stl` files** plus any **assembled review `.step` files** (e.g., `exports/parts/<model>_assembled.step`, `exports/parts/<part>.step`, `exports/parts/<part>.stl`).
- **Version Hygiene:** Keep distinct active editions cleanly separated (e.g., `v3` support-free vs. `v4` supported) and remove obsolete superseded editions (`v1`/`v2`) when requested by the user.

## 2. Strictly CPU-Only CAD & Rendering Default (Hardware Safety)
- **Never run GPU compute workloads** (Blender Cycles GPU, ROCm AI mesh generators, or GPU headless browsers) unless the user explicitly asks for GPU Image-to-3D — GPU workloads can freeze/lock up the host machine.
- Default exclusively to pure CPU execution: `build123d` / OpenCASCADE, `analyze.py`, CPU software renderers (`studio_render_helper.py` / `matplotlib`), Bambu Studio CLI slicing, and (when a CAD MCP plugin is installed) `gemcad_check_step` + single Side Panel `CAD Viewport` (`gemcad_viewer_open`) inspection updates.

## 3. STEP Review-First & Interactive 3D Viewport Verification
- For new or significantly refined multi-part models, export the assembled `.step` into `exports/parts/`, verify `0.000000 mm³` B-Rep collisions (`build123d` + `analyze.py` / `gemcad_check_step`), and present it for interactive review before `.3mf` packaging — opening it live in the Side Panel `CAD Viewport` (`gemcad_viewer_open`) when a CAD MCP plugin is installed, and/or generating the standalone interactive HTML 3D viewer (`generate_interactive_viewer.py` with live X/Y/Z cross-section clipping and 3D caliper).
- When merging completed worktree models back to `main`, always verify the final `.3mf` and `previews/*_viewer.html` exist directly under `models/<model-name>/` and clean up the merged temporary worktree & branch.
