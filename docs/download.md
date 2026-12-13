---
layout: default
title: Download BambuForge
permalink: /download/
description: Clone, onboard with Agentic AI keywords, or download verified release archives for BambuForge — Autonomous Prompt-to-Print B-Rep CAD & 3MF Engine.
---

# ⬇️ Get Started & Download BambuForge

**Autonomous Prompt-to-Print B-Rep CAD, Multi-Color AMS & Structural `.3mf` Engine — built for Bambu Lab printers and portable to any FDM 3D printer.**

Unlike traditional desktop installers, **BambuForge is an AI-native CAD & slicing workspace**. The recommended way to start is to **clone the repository**, open it in your AI coding assistant (Google Antigravity, Claude Code, Cursor, Copilot, Windsurf, or Codex), and trigger automated printer onboarding with a single prompt.

<p id="bf-release-status" style="padding:10px 14px; border-radius:8px; border:1px solid #30363d; background:#161b22; color:#c9d1d9; font-size:14px;">
  📦 Latest Stable Release: <strong id="bf-latest-tag">Latest on GitHub Releases</strong> ·
  <a id="bf-release-notes-link" href="https://github.com/mlgitdev/BambuForge/releases/latest">View Full Release Notes ↗</a>
</p>

---

## 🚀 Option 1: Clone & Agentic AI Onboarding (Recommended)

Cloning via Git gives you the full autonomous skill suite (`.agents/skills/`), calibrated Bambu Studio filament & process profiles (`profiles/`), flagship multi-tray showcase (`examples/`), and effortless `git pull` updates.

### 1. Clone the Workspace & Install Python CAD Dependencies

**Windows (PowerShell):**

```powershell
git clone https://github.com/mlgitdev/BambuForge.git
cd BambuForge
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS / Linux (Bash / Zsh):**

```bash
git clone https://github.com/mlgitdev/BambuForge.git
cd BambuForge
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Trigger Automated Printer Onboarding (Onboarding Keywords)

Open the cloned `BambuForge` folder in your AI coding assistant and send **any** of these onboarding trigger prompts:

| Onboarding Keyword / Prompt | What Your AI Agent Automatically Does |
| :--- | :--- |
| **`How do I use this repository?`** | Reads `AGENTS.md` Section 0, asks *"What printer and model do you have?"*, and starts interactive hardware & nozzle calibration. |
| **`Help me get started`** | Guides you through printer selection (`P2S`, `X1C`, `P1S`, `A1`, `A1 Mini`, `Prusa`, `Voron`, `Ender`, etc.), AMS setup, and quality/speed defaults (`0.20 mm` vs `0.28 mm`). |
| **`Help me set up BambuForge for my printer`** | Recalibrates `AGENTS.md` build volume, safe margins, tolerances, and slicer defaults (Bambu Studio / OrcaSlicer / PrusaSlicer) for your exact machine. |
| *Any direct 3D model request (first run)* | Automatically pauses to confirm your printer model & nozzle first so every generated `.step` / `.3mf` fits your build plate and support-free rules. |

> **No Manual Config Editing Required:** Once you answer your printer model, nozzle diameter (`0.4 mm` default), and AMS / multi-material setup, the agent updates `AGENTS.md` automatically and gives you a tailored quick-start ready for your first prompt-to-print model.

---

## 📦 Option 2: Standalone Release Archives (`.zip` & `.tar.gz`)

Prefer a versioned offline snapshot without `git`? Every tagged release is automatically packaged and published to GitHub Releases by `release.yml`.

| Package | Best For | Direct Download |
| :--- | :--- | :--- |
| **Release Archive (`.zip`)** | Windows & macOS standalone workspace bundle (skills, profiles, scripts, flagship showcase) | <a id="bf-release-zip" href="https://github.com/mlgitdev/BambuForge/releases/latest"><strong>⬇️ Download Latest .zip Archive</strong></a> |
| **Release Archive (`.tar.gz`)** | Linux / UNIX / WSL standalone workspace bundle | <a id="bf-release-tar" href="https://github.com/mlgitdev/BambuForge/releases/latest"><strong>⬇️ Download Latest .tar.gz Archive</strong></a> |

**Quick Start from Release Archive:**

```bash
# Extract archive (Linux / macOS)
tar -xzf BambuForge-vX.Y.Z.tar.gz
cd BambuForge-vX.Y.Z
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Then open the extracted folder in your AI coding assistant and type **`Help me set up BambuForge for my printer`**.

---

## 🛠️ Companion Toolchain

| Tool | Requirement | Purpose |
| :--- | :--- | :--- |
| **Python `3.11+`** | **Required** | Runs `build123d` (OpenCascade 8.0 B-Rep), `trimesh`, `vtracer`, 11-point printability analyzer, and preview renderers. |
| **Bambu Studio** *(or **OrcaSlicer**)* | **Recommended** | Slices `.step` / `.3mf` files and powers headless multi-plate `.3mf` verification (`--export-3mf`). |
| **FreeCAD `1.1+`** | Optional | Interactive visual B-Rep `.step` inspection and direct solid editing. |
| **CADCraft** | Optional | Pure-Rust 2D `.dxf` / `.scr` drafting with MCP support for 2D profiles extruded in `build123d`. |

---

## 🛡️ Verification, Releases & Documentation

- **All Releases & Changelogs**: [github.com/mlgitdev/BambuForge/releases](https://github.com/mlgitdev/BambuForge/releases)
- **GitHub Repository**: [github.com/mlgitdev/BambuForge](https://github.com/mlgitdev/BambuForge)
- **Architecture Specification**: [Spec-Driven Design (`SDD.md`)]({{ '/SDD' | relative_url }})
- **Filament & Speed Guides**: [Calibrated Filaments (`FILAMENTS.md`)]({{ '/FILAMENTS' | relative_url }}) · [Speed Tuning Guide]({{ '/SPEED_TUNING_GUIDE' | relative_url }}) · [TPU 95A Visual Guide]({{ '/TPU_P2S_VISUAL_GUIDE' | relative_url }})
- **Zero-PII & Multi-OS CI Gate**: Every release passes Multi-OS Python compilation, Pages & Kramdown layout contract tests, and automated secret/PII scanning.

<script>
(function () {
  var API_URL = "https://api.github.com/repos/mlgitdev/BambuForge/releases/latest";
  fetch(API_URL, { headers: { Accept: "application/vnd.github+json" } })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (rel) {
      if (!rel || !rel.tag_name) return;
      var tag = rel.tag_name;
      var date = rel.published_at ? " (" + rel.published_at.slice(0, 10) + ")" : "";
      var tagEl = document.getElementById("bf-latest-tag");
      if (tagEl) tagEl.textContent = tag + date;
      var notesEl = document.getElementById("bf-release-notes-link");
      if (notesEl && rel.html_url && /^https:\/\//.test(rel.html_url)) {
        notesEl.href = rel.html_url;
        notesEl.textContent = "Release Notes for " + tag + " ↗";
      }
      var assets = Array.isArray(rel.assets) ? rel.assets : [];
      function findAsset(pred) {
        for (var i = 0; i < assets.length; i++) {
          if (assets[i] && pred(assets[i].name || "") && /^https:\/\//.test(assets[i].browser_download_url || "")) {
            return assets[i];
          }
        }
        return null;
      }
      function setDownloadLink(el, asset) {
        if (!el || !asset) return;
        el.href = asset.browser_download_url;
        var strong = document.createElement("strong");
        strong.textContent = "⬇️ Download " + asset.name;
        el.textContent = "";
        el.appendChild(strong);
      }
      setDownloadLink(
        document.getElementById("bf-release-zip"),
        findAsset(function (n) { return /^BambuForge-.*\.zip$/i.test(n); })
      );
      setDownloadLink(
        document.getElementById("bf-release-tar"),
        findAsset(function (n) { return /^BambuForge-.*\.tar\.gz$/i.test(n); })
      );
    })
    .catch(function () { /* Static fallback links remain active */ });
})();
</script>
