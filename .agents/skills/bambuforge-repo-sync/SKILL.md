---
name: bambuforge-repo-sync
description: >-
  Synchronizes agent definitions (AGENTS.md), autonomous skills (.agents/skills/),
  specifications (SDD.md), filament guides, and tooling from the internal
  3D-Automation workspace to the public BambuForge GitHub repository while
  preserving and validating BambuForge's root-deployed GitHub Pages Wiki-style
  documentation site and Clone & Download Hub. Enforces zero-PII sanitization,
  Kramdown table checks, version bumping, PR generation, and branch protection
  compliance. Activate whenever self-learning-cad logs new rules, when skills,
  guides, or Pages docs are modified, or when preparing a public release.
---

# BambuForge Repository Synchronization Skill

This skill synchronizes internal CAD agent improvements, design rules, and skill updates into the public **BambuForge** GitHub repository (`https://github.com/mlgitdev/BambuForge`), while strictly enforcing privacy sanitization and repository governance.

---

## 1. When to Trigger This Skill

Activate this workflow automatically whenever:
1. **Self-Learning CAD Promotion:** The `self-learning-cad` skill updates `AGENTS.md` or design rules (`fdm-design-principles.md`).
2. **Tool / Skill Upgrades:** A script or instruction inside `.agents/skills/` is added, fixed, or enhanced.
3. **Architecture / SDD Updates:** The Spec-Driven Design document or system prompt is revised.
4. **Filaments & Bambu Studio Profiles:** Any filament catalog (`FILAMENTS.md`, `SPEED_TUNING_GUIDE.md`, `TPU_P2S_VISUAL_GUIDE.md`) or Bambu Studio filament/process profile under `profiles/` and `scripts/` is added or updated — calibrated filaments and Bambu Studio profiles are first-class public assets in `BambuForge` (sanitized of local user paths and numeric Bambu user IDs).
5. **GitHub Pages Documentation & Onboarding Hub:** Any change to published Markdown guides, `_config.yml`, `_layouts/default.html`, `_includes/`, or `docs/download.md` (Clone + AI Onboarding keywords + GitHub Releases archives).
6. **Release Preparation:** Bumping the version (`VERSION`) and packaging release distribution archives (`.zip` and `.tar.gz`).

---

## 2. Synchronization Architecture

```
+---------------------------------------+
|  Internal Workspace: 3D-Automation   |
|  - AGENTS.md & models/AGENTS.md       |
|  - FILAMENTS.md                       |
|  - SPEED_TUNING_GUIDE.md              |
|  - profiles/                          |
|  - .agents/skills/                    |
|    - 3d-print-modeling/               |
|    - bambu-studio-ai/                 |
|    - self-learning-cad/               |
|    - bambuforge-repo-sync/            |
|    - worktree/                        |
+---------------------------------------+
                   |
                   | python sync_to_bambuforge.py
                   v
+---------------------------------------+
|  Sanitization & Privacy Audit Filter  |
|  - Replace local user profiles        |
|  - Replace absolute drive paths       |
|  - Audit 0 PII & 0 secrets            |
+---------------------------------------+
                   |
                   v
+---------------------------------------+
|  Public GitHub: BambuForge (main)     |
|  - VERSION, README.md, SDD.md         |
|  - GitHub Pages (_config.yml,         |
|    _layouts/, _includes/,             |
|    docs/download.md, tests/)          |
|  - .github/ (workflows, templates)    |
|  - Protected Branch (Only @mlgitdev)  |
+---------------------------------------+
```

---

## 3. Usage & Execution Commands

### Dry-Run Verification (Sanitization & PII Audit Only)
```powershell
.\.venv\Scripts\python.exe ".agents\skills\bambuforge-repo-sync\scripts\sync_to_bambuforge.py" --dry-run
# macOS / Linux: ./.venv/bin/python .agents/skills/bambuforge-repo-sync/scripts/sync_to_bambuforge.py --dry-run
```

### Full Synchronization with Patch Version Bump & Atomic Source Commit
```powershell
.\.venv\Scripts\python.exe ".agents\skills\bambuforge-repo-sync\scripts\sync_to_bambuforge.py" --bump patch --commit-source --commit-msg "feat(skills): sync self-learning and cad improvements"
```
- **Dual-Repository Commit Rule:** Without `--commit-source`, `sync_to_bambuforge.py` commits only inside `../BambuForge` and prints a warning if `3D-Automation` still has uncommitted changes. Always pass `--commit-source` (or record a dedicated atomic local `git commit` in `3D-Automation` on `main`) so both the local workspace and `BambuForge` stay cleanly committed with zero leftover agent branches.

### Pull Request & Governance Rules
- All changes submitted to `BambuForge` must target `main` via PR.
- PR titles must follow Conventional Commits with a **single scope** (no commas — e.g., `feat(skills): ...`, `fix(slicer): ...`; NOT `feat(cad,skills): ...` which fails `pr-validator.yml`).
- Pass PR descriptions via **`--body-file <file.md>`** on Windows PowerShell (avoids backtick mangling) and include all 5 required template headings: `## Summary`, `## Motivation / Context`, `## Changes`, `## Verification & Testing`, `## Checklist`.
- Verify zero-PII audit passes with `0` personal paths, usernames, personal model specs, or numeric Bambu Studio cloud user IDs (`<BAMBU_USER_ID>`).
- Only **`@mlgitdev`** can approve, merge, or force merge (`gh pr merge --admin --squash`).
- **Post-Release Notes Polish:** After `release.yml` publishes `vX.Y.Z` archives (`.zip` / `.tar.gz`), update the GitHub Release body via `gh release edit vX.Y.Z --notes-file <changelog.md>` so real changelog highlights replace the static workflow boilerplate.

---

## 4. GitHub Pages Site & Clone/Download Hub Awareness

BambuForge deploys its documentation directly from `main` / `/` to **`https://mlgitdev.github.io/BambuForge/`** using standard folder-based Jekyll conventions (zero custom plugins, zero extra GitHub Actions workflows):

- **Preserved Public Pages Files (owned by `BambuForge`, never overwritten by sync):**
  - `_config.yml` (`baseurl: /BambuForge`, `markdown: kramdown` GFM, `layout: default`, excludes `.agents`, `.github`, `.venv`, `.worktrees`, `scripts`, `tests`, `AGENTS.md`, `CONTRIBUTING.md`, `VERSION`, `build.ps1`, `requirements.txt`, while keeping `assets/`, `profiles/` guide PNGs, and showcase `previews/` published).
  - `_layouts/default.html`, `_includes/sidebar.html`, `_includes/footer.html`, `_includes/styles.html`.
  - `docs/download.md` (`permalink: /download/`): **Clone + AI Onboarding & Release Archive Hub**. Leads with `git clone https://github.com/mlgitdev/BambuForge.git` and the onboarding trigger keywords (`"How do I use this repository?"`, `"Help me get started"`, `"Help me set up BambuForge for my printer"`), paired with live GitHub Releases `.zip`/`.tar.gz` download links.
  - `tests/test_pages_layout.py`: Contract tests for `_config.yml`, layout includes, sidebar internal links, Kramdown table syntax, and `SDD.md` parity.
- **Automated Sync Validation (`sync_to_bambuforge.py`):**
  1. Verifies all preserved Pages files remain present in `BambuForge`.
  2. Audits all synced & published Markdown guides (`FILAMENTS.md`, `SPEED_TUNING_GUIDE.md`, `TPU_P2S_VISUAL_GUIDE.md`, `README.md`, `SDD.md`, `docs/**/*.md`) for Kramdown GFM pipe-table syntax (preceding blank line + ASCII `---` delimiters) and `<div align="center" markdown="1">`.
  3. Warns if any newly added root `.md` guide in `SYNC_ITEMS` is not yet wired into `_includes/sidebar.html`.
  4. Executes `tests/test_pages_layout.py` inside the target `BambuForge` repository during live sync (bypassable only via `--skip-pages-check`).
- **When Adding a New Public Guide:** Add the guide to `SYNC_ITEMS` in `sync_to_bambuforge.py`, add its sidebar link to `BambuForge/_includes/sidebar.html`, and confirm `tests/test_pages_layout.py` passes before opening the PR.
