---
name: bambuforge-repo-sync
description: >-
  Synchronizes agent definitions (AGENTS.md), autonomous skills (.agents/skills/),
  specifications (SDD.md), and tooling from the internal 3D-Automation workspace
  to the public BambuForge GitHub repository. Enforces zero-PII sanitization, version
  bumping, PR generation, and branch protection compliance. Activate whenever
  self-learning-cad logs new rules, when skills or agents are modified, or when
  preparing a public release.
---

# BambuForge Repository Synchronization Skill

This skill synchronizes internal CAD agent improvements, design rules, and skill updates into the public **BambuForge** GitHub repository (`https://github.com/mlgitdev/BambuForge`), while strictly enforcing privacy sanitization and repository governance.

---

## 1. When to Trigger This Skill

Activate this workflow automatically whenever:
1. **Self-Learning CAD Promotion:** The `self-learning-cad` skill updates `AGENTS.md` or design rules (`fdm-design-principles.md`).
2. **Tool / Skill Upgrades:** A script or instruction inside `.agents/skills/` is added, fixed, or enhanced.
3. **Architecture / SDD Updates:** The Spec-Driven Design document or system prompt is revised.
4. **Filaments & Bambu Studio Profiles:** Any filament catalog (`FILAMENTS.md`, `SPEED_TUNING_GUIDE.md`, visual guides) or Bambu Studio filament/process profile under `profiles/` and `scripts/` is added or updated — calibrated filaments and Bambu Studio profiles are first-class public assets in `BambuForge` (sanitized of local user paths and numeric Bambu user IDs).
5. **Release Preparation:** Bumping the version (`VERSION`) and packaging release distribution archives (`.zip` and `.tar.gz`).

---

## 2. Synchronization Architecture

```
+---------------------------------------+
|  Internal Workspace: 3D-Automation   |
|  - AGENTS.md                          |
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
|  - .github/ (workflows, templates)    |
|  - Protected Branch (Only @mlgitdev)  |
+---------------------------------------+
```

---

## 3. Usage & Execution Commands

### Dry-Run Verification (Sanitization & PII Audit Only)
```powershell
python ".agents\skills\bambuforge-repo-sync\scripts\sync_to_bambuforge.py" --dry-run
```

### Full Synchronization with Patch Version Bump & Atomic Source Commit
```powershell
python ".agents\skills\bambuforge-repo-sync\scripts\sync_to_bambuforge.py" --bump patch --commit-source --commit-msg "feat(skills): sync self-learning and cad improvements"
```
- **Dual-Repository Commit Rule:** Without `--commit-source`, `sync_to_bambuforge.py` commits only inside `../BambuForge` and prints a warning if `3D-Automation` still has uncommitted changes. Always pass `--commit-source` (or record a dedicated atomic local `git commit` in `3D-Automation` on `main`) so both the local workspace and `BambuForge` stay cleanly committed with zero leftover agent branches.

### Pull Request & Governance Rules
- All changes submitted to `BambuForge` must target `main` via PR.
- PR titles must follow Conventional Commits with a **single scope** (no commas — e.g., `feat(skills): ...`, `fix(slicer): ...`; NOT `feat(cad,skills): ...` which fails `pr-validator.yml`).
- Pass PR descriptions via **`--body-file <file.md>`** on Windows PowerShell (avoids backtick mangling) and include all 5 required template headings: `## Summary`, `## Motivation / Context`, `## Changes`, `## Verification & Testing`, `## Checklist`.
- Verify zero-PII audit passes with `0` personal paths, usernames, personal model specs, or numeric Bambu Studio cloud user IDs (`<BAMBU_USER_ID>`).
- Only **`@mlgitdev`** can approve, merge, or force merge (`gh pr merge --admin --squash`).
- **Post-Release Notes Polish:** After `release.yml` publishes `vX.Y.Z` archives (`.zip` / `.tar.gz`), update the GitHub Release body via `gh release edit vX.Y.Z --notes-file <changelog.md>` so real changelog highlights replace the static workflow boilerplate.
