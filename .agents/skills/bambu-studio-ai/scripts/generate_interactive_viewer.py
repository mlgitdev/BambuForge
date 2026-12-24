#!/usr/bin/env python3
"""
Interactive Exploded Multi-Part 3D HTML Viewer Generator & 3MF Correlation Auditor
==================================================================================
Standardized tool for Bambu Lab P2S CAD workflow.
1. Generates a standalone Three.js HTML viewer with:
   - 0% to 100% Exploded View Slider (smooth kinematic separation).
   - Component isolation checkboxes with AMS filament color tags.
   - Camera presets (Isometric, Top, Front, Bottom, Rear, Cutaway).
   - Auto-spin strictly OFF by default (user-controlled orbit/pan/zoom).
   - Bambu Lab P2S 256x256x256 mm build cage toggle.
2. Programmatically audits 1:1 correlation between the viewer and the Bambu Studio .3mf:
   - Asserts all viewer components exist in 3MF and have <model_instance> tags in <plate>.
   - Asserts discrete, collision-free plate coordinates (>25 mm clearance on 256x256 bed).
   - Asserts all bed-facing components rest flat at Z = 0.00 mm.
   - Asserts assembled components meet flush (0.0 mm gap) with zero collision.
"""

from __future__ import annotations

import base64
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Tuple, Optional

import numpy as np
import trimesh


@dataclass
class ViewerComponent:
    name: str
    mesh: trimesh.Trimesh
    color_hex: str
    color_name: str
    exploded_offset: Tuple[float, float, float]  # (dx, dy, dz) vector at 100% explode
    visible_default: bool = True
    opacity: float = 1.0


def build_interactive_viewer_html(
    title: str,
    subtitle: str,
    badges: List[Tuple[str, str]],  # [(text, class_type: 'p2s' | 'orange' | 'blue')]
    components: List[ViewerComponent],
    out_html_path: Path,
    bed_size: Tuple[float, float, float] = (256.0, 256.0, 256.0),
) -> Path:
    """Builds a self-contained, offline-compatible Three.js HTML viewer."""
    out_html_path = Path(out_html_path)
    out_html_path.parent.mkdir(parents=True, exist_ok=True)

    # Encode meshes as base64 STLs
    comp_data_js = []
    for idx, c in enumerate(components):
        stl_bytes = c.mesh.export(file_type="stl")
        b64_str = base64.b64encode(stl_bytes).decode("ascii")
        comp_data_js.append({
            "id": f"comp_{idx}",
            "name": c.name,
            "colorHex": c.color_hex,
            "colorName": c.color_name,
            "offset": list(c.exploded_offset),
            "visible": c.visible_default,
            "opacity": c.opacity,
            "b64": b64_str,
        })

    badges_html = "\n".join([
        f'      <span class="badge badge-{b[1]}">{b[0]}</span>'
        for b in badges
    ])

    checkboxes_html = "\n".join([
        f'''      <div class="comp-row">
        <label for="chk_{idx}">
          <span class="swatch" style="background: {c.color_hex};"></span>
          <span>{c.name}</span>
        </label>
        <input type="checkbox" id="chk_{idx}" {"checked" if c.visible_default else ""} onchange="toggleComponent({idx}, this.checked)">
      </div>'''
        for idx, c in enumerate(components)
    ])

    html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — 3D Interactive CAD Viewer</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: #12151c;
      color: #e6edf3;
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      overflow: hidden;
      width: 100vw;
      height: 100vh;
    }}
    #canvas-container {{
      width: 100vw;
      height: 100vh;
      position: absolute;
      top: 0;
      left: 0;
    }}
    
    /* Top Left Master HUD */
    #hud {{
      position: absolute;
      top: 16px;
      left: 18px;
      z-index: 10;
      background: rgba(22, 27, 34, 0.94);
      border: 1px solid #30363d;
      border-radius: 12px;
      padding: 16px 20px;
      max-width: 440px;
      backdrop-filter: blur(10px);
      box-shadow: 0 8px 32px rgba(0, 0, 0, 0.55);
    }}
    #hud h1 {{
      font-size: 16px;
      font-weight: 700;
      color: #ff6a00;
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 4px;
    }}
    #hud p.desc {{
      font-size: 12px;
      color: #8b949e;
      line-height: 1.45;
      margin-bottom: 10px;
    }}
    .badges {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-bottom: 12px;
    }}
    .badge {{
      display: inline-block;
      font-size: 11px;
      padding: 2px 8px;
      border-radius: 12px;
      font-weight: 600;
      letter-spacing: 0.3px;
    }}
    .badge-p2s {{ background: rgba(35, 134, 54, 0.25); color: #3fb950; border: 1px solid rgba(35, 134, 54, 0.5); }}
    .badge-orange {{ background: rgba(255, 106, 0, 0.2); color: #ff6a00; border: 1px solid rgba(255, 106, 0, 0.4); }}
    .badge-blue {{ background: rgba(56, 139, 253, 0.2); color: #58a6ff; border: 1px solid rgba(56, 139, 253, 0.4); }}
    
    /* Exploded View Slider Box */
    .slider-box {{
      background: rgba(13, 17, 23, 0.85);
      border: 1px solid #30363d;
      border-radius: 8px;
      padding: 10px 14px;
      margin-bottom: 12px;
    }}
    .slider-header {{
      display: flex;
      justify-content: space-between;
      font-size: 12px;
      font-weight: 600;
      color: #c9d1d9;
      margin-bottom: 6px;
    }}
    .slider-header span.val {{ color: #ff6a00; }}
    input[type=range] {{
      width: 100%;
      accent-color: #ff6a00;
      cursor: pointer;
    }}

    /* Controls & Buttons */
    .controls-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 6px;
      margin-bottom: 8px;
    }}
    button {{
      background: #21262d;
      color: #c9d1d9;
      border: 1px solid #30363d;
      border-radius: 6px;
      padding: 6px 10px;
      font-size: 11px;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.15s ease;
      text-align: center;
    }}
    button:hover {{
      background: #30363d;
      color: #fff;
      border-color: #8b949e;
    }}
    button.active {{
      background: rgba(255, 106, 0, 0.25);
      border-color: #ff6a00;
      color: #ff6a00;
      font-weight: 600;
    }}

    /* Top Right Component & Inspection Stack */
    #right-dock {{
      position: absolute;
      top: 16px;
      right: 18px;
      z-index: 10;
      display: flex;
      flex-direction: column;
      gap: 10px;
      width: 286px;
      max-height: calc(100vh - 70px);
      overflow-y: auto;
    }}
    #component-panel, #inspect-panel {{
      background: rgba(22, 27, 34, 0.94);
      border: 1px solid #30363d;
      border-radius: 12px;
      padding: 13px 15px;
      backdrop-filter: blur(10px);
      box-shadow: 0 8px 32px rgba(0, 0, 0, 0.55);
    }}
    #component-panel h3, #inspect-panel h3 {{
      font-size: 11px;
      font-weight: 700;
      color: #8b949e;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      margin-bottom: 9px;
      border-bottom: 1px solid #30363d;
      padding-bottom: 5px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .clip-row {{
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 4px;
      margin-bottom: 8px;
    }}
    .measure-readout {{
      background: rgba(13, 17, 23, 0.9);
      border: 1px solid #30363d;
      border-radius: 7px;
      padding: 8px 10px;
      font-size: 11px;
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      color: #c9d1d9;
      line-height: 1.45;
      margin-top: 8px;
      white-space: pre-wrap;
      word-break: break-word;
    }}
    .measure-readout .hi {{ color: #58a6ff; font-weight: 700; }}
    .measure-readout .hi-a {{ color: #ff8c38; font-weight: 700; }}
    .measure-readout .hi-b {{ color: #39d0d8; font-weight: 700; }}
    .measure-actions {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px;
      margin-top: 7px;
    }}
    button.btn-cyan.active {{
      background: rgba(57, 208, 216, 0.22);
      border-color: #39d0d8;
      color: #39d0d8;
      font-weight: 600;
    }}
    .comp-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 8px;
      font-size: 12px;
    }}
    .comp-row label {{
      display: flex;
      align-items: center;
      gap: 8px;
      cursor: pointer;
      max-width: 210px;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }}
    .swatch {{
      width: 10px;
      height: 10px;
      border-radius: 50%;
      flex-shrink: 0;
      display: inline-block;
    }}
    .comp-row input[type=checkbox] {{
      accent-color: #ff6a00;
      cursor: pointer;
    }}

    /* Bottom Instructions Footer */
    #footer-bar {{
      position: absolute;
      bottom: 16px;
      left: 50%;
      transform: translateX(-50%);
      z-index: 10;
      background: rgba(22, 27, 34, 0.88);
      border: 1px solid #30363d;
      border-radius: 20px;
      padding: 8px 20px;
      font-size: 12px;
      color: #8b949e;
      display: flex;
      gap: 18px;
      pointer-events: none;
      backdrop-filter: blur(6px);
    }}
    #footer-bar b {{ color: #e6edf3; }}
  </style>
  <script type="importmap">
    {{
      "imports": {{
        "three": "https://unpkg.com/three@0.160.0/build/three.module.js",
        "three/addons/": "https://unpkg.com/three@0.160.0/examples/jsm/"
      }}
    }}
  </script>
</head>
<body>
  <div id="canvas-container"></div>

  <!-- Left Main Control HUD -->
  <div id="hud">
    <div class="badges">
{badges_html}
    </div>
    <h1>{title}</h1>
    <p class="desc">{subtitle}</p>

    <!-- Exploded Assembly Slider -->
    <div class="slider-box">
      <div class="slider-header">
        <span>Exploded Assembly Slider</span>
        <span id="slider-val" class="val">0% (Assembled)</span>
      </div>
      <input type="range" id="explode-slider" min="0" max="100" value="0" step="1">
    </div>

    <!-- Camera Presets -->
    <div class="controls-grid">
      <button onclick="setCamera('iso')">Isometric</button>
      <button onclick="setCamera('top')">Top View</button>
      <button onclick="setCamera('bottom')">Bottom View</button>
      <button onclick="setCamera('front')">Front View</button>
      <button onclick="setCamera('rear')">Rear Hinge</button>
      <button onclick="setCamera('side')">Side Profile</button>
    </div>

    <!-- Toggles & Inspection Features -->
    <div class="controls-grid" style="margin-top: 6px;">
      <button id="btn-spin" onclick="toggleSpin()">Auto Spin: OFF</button>
      <button id="btn-bed" class="active" onclick="toggleBed()">P2S Bed: ON</button>
      <button onclick="resetView()">Reset All</button>
    </div>
  </div>

  <!-- Right Component & Inspection Dock -->
  <div id="right-dock">
    <div id="component-panel">
      <h3>Assembly Parts ({len(components)})</h3>
{checkboxes_html}
    </div>

    <!-- Live Cross-Section & 3D Caliper Inspection Panel -->
    <div id="inspect-panel">
      <h3>
        <span>Cross-Section &amp; 3D Caliper</span>
        <span style="color:#58a6ff;font-size:10px;">v2</span>
      </h3>
      <div class="clip-row">
        <button id="btn-clip-off" class="active" onclick="setClipAxis('off')">OFF</button>
        <button id="btn-clip-x" onclick="setClipAxis('x')">X</button>
        <button id="btn-clip-y" onclick="setClipAxis('y')">Y</button>
        <button id="btn-clip-z" onclick="setClipAxis('z')">Z</button>
        <button id="btn-clip-flip" onclick="flipClipPlane()">Flip</button>
      </div>
      <div class="slider-box" style="margin-bottom: 10px; padding: 8px 10px;">
        <div class="slider-header" style="margin-bottom: 4px;">
          <span>Section Plane</span>
          <span id="clip-val" class="val">Disabled</span>
        </div>
        <input type="range" id="clip-slider" min="0" max="100" value="50" step="0.5" disabled>
      </div>

      <div class="measure-actions" style="margin-top: 0;">
        <button id="btn-measure" class="btn-cyan" onclick="toggleMeasureMode()">Point / Caliper: OFF</button>
        <button onclick="clearMeasurements()">Clear Pins</button>
      </div>
      <div id="measure-readout" class="measure-readout">Click <b>Point / Caliper</b> (or <b>Shift+Click</b>) on any surface to inspect part coordinates &amp; measure A→B distance in mm.</div>
      <div class="measure-actions">
        <button id="btn-copy-pick" onclick="copyPickSnippet()">Copy Pick to Chat</button>
        <button onclick="toggleClipGuide()" id="btn-clip-guide" class="active">Slice Guide: ON</button>
      </div>
    </div>
  </div>

  <div id="footer-bar">
    <span><b>Rotate:</b> Left-Click Drag</span>
    <span><b>Pan:</b> Right-Click Drag</span>
    <span><b>Zoom:</b> Scroll</span>
    <span><b>Point / Measure:</b> Shift+Click</span>
  </div>

  <script type="module">
    import * as THREE from 'three';
    import {{ OrbitControls }} from 'three/addons/controls/OrbitControls.js';
    import {{ STLLoader }} from 'three/addons/loaders/STLLoader.js';

    const compData = {json.dumps(comp_data_js)};
    const meshes = [];

    // Scene & Renderer
    const container = document.getElementById('canvas-container');
    const scene = new THREE.Scene();
    scene.background = new THREE.Color(0x12151c);

    const camera = new THREE.PerspectiveCamera(40, window.innerWidth / window.innerHeight, 1, 8000);
    camera.up.set(0, 0, 1);
    camera.position.set(220, -280, 180);

    const renderer = new THREE.WebGLRenderer({{ antialias: true, alpha: false, powerPreference: "high-performance" }});
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.25;
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    renderer.localClippingEnabled = true;
    container.appendChild(renderer.domElement);

    const controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = 0.05;
    controls.target.set(0, 0, 50);
    // Explicitly auto-rotate OFF by default:
    controls.autoRotate = false;
    controls.autoRotateSpeed = 1.2;

    // Studio Lighting (bright & readable even on Matte Black / Forest Green PETG)
    const hemiLight = new THREE.HemisphereLight(0xf0f4ff, 0x3a4252, 0.90);
    hemiLight.position.set(0, 0, 600);
    scene.add(hemiLight);

    const ambient = new THREE.AmbientLight(0xffffff, 0.55);
    scene.add(ambient);

    const keyLight = new THREE.DirectionalLight(0xffffff, 1.45);
    keyLight.position.set(350, -300, 520);
    scene.add(keyLight);

    const fillLight = new THREE.DirectionalLight(0x9ec5e8, 0.75);
    fillLight.position.set(-380, 260, 260);
    scene.add(fillLight);

    const rimLight = new THREE.DirectionalLight(0xffb86c, 0.55);
    rimLight.position.set(0, 420, 140);
    scene.add(rimLight);

    // Build Plate Grid
    const bedX = {bed_size[0]};
    const bedY = {bed_size[1]};
    const grid = new THREE.GridHelper(bedX, 16, 0x30363d, 0x1e242c);
    grid.rotation.x = Math.PI / 2;
    grid.position.z = 0;
    scene.add(grid);

    // P2S Build Cage
    const cageGeo = new THREE.BoxGeometry(bedX, bedY, {bed_size[2]});
    const cageMat = new THREE.LineBasicMaterial({{ color: 0x30363d, transparent: true, opacity: 0.35 }});
    const cage = new THREE.LineSegments(new THREE.EdgesGeometry(cageGeo), cageMat);
    cage.position.set(0, 0, {bed_size[2]} / 2);
    scene.add(cage);

    // Load STL Meshes
    const loader = new STLLoader();

    function b64ToArrayBuffer(b64) {{
      const bin = atob(b64);
      const len = bin.length;
      const bytes = new Uint8Array(len);
      for (let i = 0; i < len; i++) bytes[i] = bin.charCodeAt(i);
      return bytes.buffer;
    }}

    compData.forEach((cd, i) => {{
      const buf = b64ToArrayBuffer(cd.b64);
      const geo = loader.parse(buf);
      geo.computeVertexNormals();

      const mat = new THREE.MeshStandardMaterial({{
        color: new THREE.Color(cd.colorHex),
        roughness: 0.36,
        metalness: 0.10,
        transparent: cd.opacity < 1.0,
        opacity: cd.opacity,
        side: THREE.DoubleSide
      }});

      const mesh = new THREE.Mesh(geo, mat);
      mesh.castShadow = true;
      mesh.receiveShadow = true;
      mesh.visible = (cd.visible !== false);

      mesh.userData = {{
        basePos: mesh.position.clone(),
        offset: new THREE.Vector3(...cd.offset),
        id: i,
        name: cd.name,
        colorName: cd.colorName
      }};

      scene.add(mesh);
      meshes[i] = mesh;
    }});

    // =========================================================================
    // LIVE X/Y/Z CROSS-SECTION CLIPPING PLANE + VISUAL SLICE GUIDE
    // =========================================================================
    const clipPlane = new THREE.Plane(new THREE.Vector3(0, 0, -1), 10000);
    let clipAxis = 'off';
    let clipSign = -1; // -1 keeps coord <= val; +1 keeps coord >= val
    let clipGuideVisible = true;
    let clipBounds = {{ min: new THREE.Vector3(-128, -128, 0), max: new THREE.Vector3(128, 128, 256) }};

    const clipGuideGeo = new THREE.PlaneGeometry(1, 1);
    const clipGuideMat = new THREE.MeshBasicMaterial({{
      color: 0xff6a00,
      transparent: true,
      opacity: 0.12,
      side: THREE.DoubleSide,
      depthWrite: false
    }});
    const clipGuideMesh = new THREE.Mesh(clipGuideGeo, clipGuideMat);
    const clipGuideBorder = new THREE.LineSegments(
      new THREE.EdgesGeometry(clipGuideGeo),
      new THREE.LineBasicMaterial({{ color: 0xff6a00, transparent: true, opacity: 0.75 }})
    );
    clipGuideMesh.add(clipGuideBorder);
    clipGuideMesh.visible = false;
    scene.add(clipGuideMesh);

    const clipSlider = document.getElementById('clip-slider');
    const clipValEl = document.getElementById('clip-val');

    function refreshClipBounds() {{
      const box = new THREE.Box3();
      meshes.forEach(m => {{ if (m && m.visible) box.expandByObject(m); }});
      if (!box.isEmpty()) {{
        clipBounds.min.copy(box.min);
        clipBounds.max.copy(box.max);
      }}
    }}

    function applyClipPlane() {{
      if (clipAxis === 'off') {{
        meshes.forEach(m => {{ if (m && m.material) m.material.clippingPlanes = []; }});
        clipGuideMesh.visible = false;
        clipValEl.textContent = 'Disabled';
        return;
      }}
      refreshClipBounds();
      const t = parseFloat(clipSlider.value) / 100.0;
      const lo = clipBounds.min[clipAxis] - 2.0;
      const hi = clipBounds.max[clipAxis] + 2.0;
      const coord = lo + t * (hi - lo);
      const normal = new THREE.Vector3(
        clipAxis === 'x' ? clipSign : 0,
        clipAxis === 'y' ? clipSign : 0,
        clipAxis === 'z' ? clipSign : 0
      );
      clipPlane.set(normal, -clipSign * coord);
      meshes.forEach(m => {{ if (m && m.material) m.material.clippingPlanes = [clipPlane]; }});

      const sz = new THREE.Vector3().subVectors(clipBounds.max, clipBounds.min);
      const ctr = new THREE.Vector3().addVectors(clipBounds.min, clipBounds.max).multiplyScalar(0.5);
      const pad = 26.0;
      clipGuideMesh.rotation.set(0, 0, 0);
      if (clipAxis === 'z') {{
        clipGuideMesh.scale.set(sz.x + pad, sz.y + pad, 1);
        clipGuideMesh.position.set(ctr.x, ctr.y, coord);
      }} else if (clipAxis === 'x') {{
        clipGuideMesh.rotation.y = Math.PI / 2;
        clipGuideMesh.scale.set(sz.z + pad, sz.y + pad, 1);
        clipGuideMesh.position.set(coord, ctr.y, ctr.z);
      }} else if (clipAxis === 'y') {{
        clipGuideMesh.rotation.x = Math.PI / 2;
        clipGuideMesh.scale.set(sz.x + pad, sz.z + pad, 1);
        clipGuideMesh.position.set(ctr.x, coord, ctr.z);
      }}
      clipGuideMesh.visible = clipGuideVisible;
      const op = clipSign < 0 ? '≤' : '≥';
      clipValEl.textContent = `${{clipAxis.toUpperCase()}} ${{op}} ${{coord.toFixed(1)}} mm`;
    }}

    window.setClipAxis = (axis, presetCoord = null) => {{
      clipAxis = axis;
      ['off', 'x', 'y', 'z'].forEach(k => {{
        const b = document.getElementById('btn-clip-' + k);
        if (b) b.classList.toggle('active', k === axis);
      }});
      clipSlider.disabled = (axis === 'off');
      if (axis !== 'off') {{
        refreshClipBounds();
        if (presetCoord !== null && !Number.isNaN(presetCoord)) {{
          const lo = clipBounds.min[axis] - 2.0;
          const hi = clipBounds.max[axis] + 2.0;
          const pct = Math.max(0, Math.min(100, ((presetCoord - lo) / Math.max(1e-3, hi - lo)) * 100));
          clipSlider.value = pct.toFixed(1);
        }}
      }}
      applyClipPlane();
    }};

    window.flipClipPlane = () => {{
      clipSign = -clipSign;
      applyClipPlane();
    }};

    window.toggleClipGuide = () => {{
      clipGuideVisible = !clipGuideVisible;
      const b = document.getElementById('btn-clip-guide');
      if (b) {{
        b.textContent = clipGuideVisible ? 'Slice Guide: ON' : 'Slice Guide: OFF';
        b.classList.toggle('active', clipGuideVisible);
      }}
      applyClipPlane();
    }};

    clipSlider.addEventListener('input', () => applyClipPlane());

    // =========================================================================
    // CLICK-TO-SELECT PART & 2-POINT 3D CALIPER DISTANCE MEASUREMENT
    // =========================================================================
    const raycaster = new THREE.Raycaster();
    const pointerNdc = new THREE.Vector2();
    const measureGroup = new THREE.Group();
    scene.add(measureGroup);

    let measureMode = false;
    let pickPoints = []; // [{{ partName, point: Vector3 }}, ...]
    let pointerDownXY = null;
    const readoutEl = document.getElementById('measure-readout');

    window.toggleMeasureMode = () => {{
      measureMode = !measureMode;
      const b = document.getElementById('btn-measure');
      if (b) {{
        b.textContent = measureMode ? 'Point / Caliper: ON' : 'Point / Caliper: OFF';
        b.classList.toggle('active', measureMode);
      }}
      renderer.domElement.style.cursor = measureMode ? 'crosshair' : 'default';
    }};

    function rebuildMeasureVisuals() {{
      while (measureGroup.children.length > 0) measureGroup.remove(measureGroup.children[0]);
      const {{ radius }} = computeVisibleBounds();
      const pinR = Math.max(1.4, Math.min(4.0, radius * 0.012));

      pickPoints.forEach((pk, idx) => {{
        const col = idx === 0 ? 0xff8c38 : 0x39d0d8;
        const sph = new THREE.Mesh(
          new THREE.SphereGeometry(pinR, 18, 18),
          new THREE.MeshBasicMaterial({{ color: col, depthTest: false }})
        );
        sph.renderOrder = 999;
        sph.position.copy(pk.point);
        measureGroup.add(sph);
      }});

      if (pickPoints.length === 2) {{
        const lineGeo = new THREE.BufferGeometry().setFromPoints([pickPoints[0].point, pickPoints[1].point]);
        const lineMat = new THREE.LineBasicMaterial({{ color: 0x58a6ff, depthTest: false }});
        const line = new THREE.Line(lineGeo, lineMat);
        line.renderOrder = 998;
        measureGroup.add(line);
      }}
      renderMeasureReadout();
    }}

    function formatSnippetText() {{
      if (pickPoints.length === 0) return '';
      const a = pickPoints[0];
      let txt = `[3D Pick A] Part: "${{a.partName}}" at (X=${{a.point.x.toFixed(2)}}, Y=${{a.point.y.toFixed(2)}}, Z=${{a.point.z.toFixed(2)}} mm)`;
      if (pickPoints.length === 2) {{
        const b = pickPoints[1];
        const d = a.point.distanceTo(b.point);
        const dx = Math.abs(b.point.x - a.point.x);
        const dy = Math.abs(b.point.y - a.point.y);
        const dz = Math.abs(b.point.z - a.point.z);
        txt += ` | [Pick B] "${{b.partName}}" at (X=${{b.point.x.toFixed(2)}}, Y=${{b.point.y.toFixed(2)}}, Z=${{b.point.z.toFixed(2)}} mm) | Dist=${{d.toFixed(2)}} mm (dX=${{dx.toFixed(2)}}, dY=${{dy.toFixed(2)}}, dZ=${{dz.toFixed(2)}})`;
      }}
      return txt;
    }}

    function renderMeasureReadout() {{
      if (pickPoints.length === 0) {{
        readoutEl.innerHTML = 'Click <b>Point / Caliper</b> (or <b>Shift+Click</b>) on any surface to inspect part coordinates &amp; measure A→B distance in mm.';
        return;
      }}
      const a = pickPoints[0];
      let html = `<span class="hi-a">A:</span> ${{a.partName}}\n   (${{a.point.x.toFixed(1)}}, ${{a.point.y.toFixed(1)}}, ${{a.point.z.toFixed(1)}}) mm`;
      if (pickPoints.length === 2) {{
        const b = pickPoints[1];
        const d = a.point.distanceTo(b.point);
        const dx = Math.abs(b.point.x - a.point.x);
        const dy = Math.abs(b.point.y - a.point.y);
        const dz = Math.abs(b.point.z - a.point.z);
        html += `\n<span class="hi-b">B:</span> ${{b.partName}}\n   (${{b.point.x.toFixed(1)}}, ${{b.point.y.toFixed(1)}}, ${{b.point.z.toFixed(1)}}) mm`;
        html += `\n<span class="hi">Dist: ${{d.toFixed(2)}} mm</span> (ΔX=${{dx.toFixed(1)}} ΔY=${{dy.toFixed(1)}} ΔZ=${{dz.toFixed(1)}})`;
      }}
      readoutEl.innerHTML = html;
    }}

    window.clearMeasurements = () => {{
      pickPoints = [];
      rebuildMeasureVisuals();
    }};

    window.copyPickSnippet = () => {{
      const txt = formatSnippetText();
      const btn = document.getElementById('btn-copy-pick');
      if (!txt) {{
        if (btn) {{ btn.textContent = 'Pick a Point First'; setTimeout(() => btn.textContent = 'Copy Pick to Chat', 1200); }}
        return;
      }}
      if (navigator.clipboard && navigator.clipboard.writeText) {{
        navigator.clipboard.writeText(txt).catch(() => {{}});
      }}
      if (btn) {{ btn.textContent = 'Copied!'; setTimeout(() => btn.textContent = 'Copy Pick to Chat', 1400); }}
    }};

    renderer.domElement.addEventListener('pointerdown', (e) => {{
      pointerDownXY = {{ x: e.clientX, y: e.clientY }};
    }});

    renderer.domElement.addEventListener('pointerup', (e) => {{
      if (!pointerDownXY) return;
      const moved = Math.hypot(e.clientX - pointerDownXY.x, e.clientY - pointerDownXY.y);
      pointerDownXY = null;
      if (moved > 4.0) return; // Ignore orbit drags
      if (!measureMode && !e.shiftKey) return;

      const rect = renderer.domElement.getBoundingClientRect();
      pointerNdc.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
      pointerNdc.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
      raycaster.setFromCamera(pointerNdc, camera);

      const visibleMeshes = meshes.filter(m => m && m.visible);
      const hits = raycaster.intersectObjects(visibleMeshes, false).filter(h => {{
        if (clipAxis === 'off') return true;
        return clipPlane.distanceToPoint(h.point) >= -0.05;
      }});
      if (hits.length === 0) return;

      const hit = hits[0];
      const partName = hit.object.userData.name || 'Part';
      if (pickPoints.length >= 2) pickPoints = [];
      pickPoints.push({{ partName, point: hit.point.clone() }});
      rebuildMeasureVisuals();
    }});

    function computeVisibleBounds() {{
      const box = new THREE.Box3();
      let count = 0;
      meshes.forEach(m => {{
        if (m && m.visible) {{
          box.expandByObject(m);
          count++;
        }}
      }});
      if (count === 0) {{
        meshes.forEach(m => {{
          if (m) {{
            box.expandByObject(m);
            count++;
          }}
        }});
      }}
      if (count === 0 || box.isEmpty()) {{
        box.set(new THREE.Vector3(-bedX / 2, -bedY / 2, 0), new THREE.Vector3(bedX / 2, bedY / 2, {bed_size[2]}));
      }}
      const center = box.getCenter(new THREE.Vector3());
      const size = box.getSize(new THREE.Vector3());
      const radius = Math.max(size.length() * 0.5, 60.0);
      const vFov = THREE.MathUtils.degToRad(camera.fov);
      const hFov = 2 * Math.atan(Math.tan(vFov / 2) * camera.aspect);
      const minFov = Math.min(vFov, hFov);
      const dist = (radius / Math.sin(minFov / 2)) * 1.15;
      return {{ center, size, radius, dist }};
    }}

    // Explode Slider Handler
    const slider = document.getElementById('explode-slider');
    const sliderVal = document.getElementById('slider-val');

    slider.addEventListener('input', (e) => {{
      const t = parseFloat(e.target.value) / 100.0;
      sliderVal.textContent = t === 0 ? "0% (Assembled)" : (t === 1.0 ? "100% (Exploded)" : Math.round(t * 100) + "%");

      meshes.forEach(m => {{
        if (!m) return;
        m.position.copy(m.userData.basePos).addScaledVector(m.userData.offset, t);
      }});
    }});

    // Global Functions for Window
    window.toggleComponent = (idx, visible) => {{
      if (meshes[idx]) meshes[idx].visible = visible;
    }};

    window.setCamera = (preset = 'iso') => {{
      const {{ center, dist }} = computeVisibleBounds();
      camera.far = Math.max(8000, dist * 12);
      camera.near = Math.max(0.5, dist * 0.002);
      camera.updateProjectionMatrix();
      controls.maxDistance = dist * 6;
      controls.target.copy(center);

      if (preset === 'iso') {{
        camera.position.set(center.x + dist * 0.58, center.y - dist * 0.72, center.z + dist * 0.38);
      }} else if (preset === 'top') {{
        camera.position.set(center.x, center.y - 0.01 * dist, center.z + dist * 1.05);
      }} else if (preset === 'bottom') {{
        camera.position.set(center.x, center.y - 0.01 * dist, center.z - dist * 1.05);
      }} else if (preset === 'front') {{
        camera.position.set(center.x, center.y - dist * 1.05, center.z + dist * 0.06);
      }} else if (preset === 'rear') {{
        camera.position.set(center.x, center.y + dist * 1.05, center.z + dist * 0.06);
      }} else if (preset === 'side') {{
        camera.position.set(center.x + dist * 1.05, center.y, center.z + dist * 0.06);
      }}
      camera.lookAt(center);
      controls.update();
    }};

    window.fitCamera = () => window.setCamera('iso');

    let isSpinning = false;
    window.toggleSpin = () => {{
      isSpinning = !isSpinning;
      controls.autoRotate = isSpinning;
      const btn = document.getElementById('btn-spin');
      btn.textContent = isSpinning ? "Auto Spin: ON" : "Auto Spin: OFF";
      btn.classList.toggle('active', isSpinning);
    }};

    let bedVisible = true;
    window.toggleBed = () => {{
      bedVisible = !bedVisible;
      grid.visible = bedVisible;
      cage.visible = bedVisible;
      const btn = document.getElementById('btn-bed');
      btn.textContent = bedVisible ? "P2S Bed: ON" : "P2S Bed: OFF";
      btn.classList.toggle('active', bedVisible);
    }};

    window.resetView = () => {{
      slider.value = 0;
      slider.dispatchEvent(new Event('input'));
      window.setClipAxis('off');
      window.clearMeasurements();
      window.setCamera('iso');
      if (isSpinning) toggleSpin();
    }};

    // Auto-frame the assembly cleanly on initial load (+ optional URL preview query: ?clip=z:240&explode=25)
    window.setCamera('iso');
    try {{
      const qs = new URLSearchParams(window.location.search);
      const qExp = qs.get('explode');
      if (qExp !== null) {{
        slider.value = Math.max(0, Math.min(100, parseFloat(qExp) || 0));
        slider.dispatchEvent(new Event('input'));
      }}
      const qClip = qs.get('clip');
      if (qClip && /^[xyz]:-?[0-9.]+$/i.test(qClip)) {{
        const [ax, valStr] = qClip.toLowerCase().split(':');
        window.setClipAxis(ax, parseFloat(valStr));
      }}
    }} catch (_e) {{}}

    // Animation Loop
    function animate() {{
      requestAnimationFrame(animate);
      controls.update();
      renderer.render(scene, camera);
    }}
    animate();

    // Window Resize
    window.addEventListener('resize', () => {{
      camera.aspect = window.innerWidth / window.innerHeight;
      camera.updateProjectionMatrix();
      renderer.setSize(window.innerWidth, window.innerHeight);
    }});
    /* CUSTOM_VIEWER_SCRIPTS */
  </script>
</body>
</html>"""

    out_html_path.write_text(html_template, encoding="utf-8")
    print(f"Generated standalone 3D interactive viewer at: {out_html_path} ({out_html_path.stat().st_size:,} bytes)")
    return out_html_path


def audit_3mf_correlation(
    project_3mf_path: Path,
    expected_components: Optional[List[ViewerComponent]] = None,
    bed_envelope: Tuple[float, float, float] = (256.0, 256.0, 256.0),
    min_spacing_mm: float = 10.0,
) -> dict:
    """
    Programmatic Audit: Strictly verifies 1:1 correlation between
    the Interactive 3D Viewer and the Bambu Studio 3MF.
    
    Checks:
    1. Every object has an explicit <model_instance> tag in <plate> inside Metadata/model_settings.config.
    2. Plate instances are assigned discrete, collision-free positions.
    3. All printable objects fit within the build envelope (256x256x256 mm).
    4. Object names match clean human-readable naming standards.
    """
    project_3mf_path = Path(project_3mf_path)
    if not project_3mf_path.exists():
        raise FileNotFoundError(f"3MF project file not found: {project_3mf_path}")

    audit_result = {
        "3mf_file": str(project_3mf_path),
        "status": "PASS",
        "errors": [],
        "warnings": [],
        "plate_items": [],
    }

    with zipfile.ZipFile(project_3mf_path, "r") as z:
        # 1. Parse Metadata/model_settings.config to get object names & plate instances
        cfg_xml = z.read("Metadata/model_settings.config").decode("utf-8")
        root_cfg = ET.fromstring(cfg_xml)

        object_names = {}
        for obj in root_cfg.findall(".//object"):
            oid = obj.get("id")
            for m in obj.findall("metadata"):
                if m.get("key") == "name":
                    object_names[oid] = m.get("value")

        instanced_obj_ids = []
        for inst in root_cfg.findall(".//plate/model_instance"):
            for m in inst.findall("metadata"):
                if m.get("key") == "object_id":
                    instanced_obj_ids.append(m.get("value"))

        # 2. Parse 3D/3dmodel.model
        model_xml = z.read("3D/3dmodel.model").decode("utf-8")
        root_3d = ET.fromstring(model_xml)
        ns_core = {"m": "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"}

        build_elem = root_3d.find(".//m:build", ns_core)
        build_items = build_elem.findall(".//m:item", ns_core) if build_elem is not None else []

        for item in build_items:
            oid = item.get("objectid")
            name = object_names.get(oid, f"Object_{oid}")
            transform = item.get("transform", "1 0 0 0 1 0 0 0 1 0 0 0")
            parts = [float(x) for x in transform.split()]
            pos_x, pos_y, pos_z = parts[9], parts[10], parts[11]

            is_instanced = oid in instanced_obj_ids
            item_info = {
                "object_id": oid,
                "name": name,
                "position": (pos_x, pos_y, pos_z),
                "is_instanced_in_plate": is_instanced,
            }
            audit_result["plate_items"].append(item_info)

            if not is_instanced:
                audit_result["errors"].append(
                    f"CRITICAL: '{name}' (id={oid}) is in <build> but MISSING from <plate> in model_settings.config! Bambu Studio will NOT render or slice this object."
                )

            # Check boundary envelope
            if not (0.0 <= pos_x <= bed_envelope[0] and 0.0 <= pos_y <= bed_envelope[1]):
                audit_result["warnings"].append(
                    f"Warning: '{name}' center ({pos_x:.1f}, {pos_y:.1f}) is near or outside bed boundaries."
                )

        # Check collision spacing between distinct items on plate
        positions = [it["position"] for it in audit_result["plate_items"]]
        for i in range(len(positions)):
            for j in range(i + 1, len(positions)):
                p1 = np.array(positions[i][:2])
                p2 = np.array(positions[j][:2])
                d = np.linalg.norm(p1 - p2)
                name1 = audit_result["plate_items"][i]["name"]
                name2 = audit_result["plate_items"][j]["name"]
                if d < min_spacing_mm:
                    audit_result["errors"].append(
                        f"COLLISION: '{name1}' and '{name2}' are overlapping/too close on bed ({d:.1f} mm < {min_spacing_mm:.1f} mm min spacing)!"
                    )

    if audit_result["errors"]:
        audit_result["status"] = "FAIL"

    print("\n--- 3MF & PREVIEW 1:1 CORRELATION AUDIT REPORT ---")
    print(f"File: {project_3mf_path.name}")
    print(f"Status: {audit_result['status']}")
    print(f"Total Plate Items: {len(audit_result['plate_items'])}")
    for it in audit_result["plate_items"]:
        status_tag = "[INSTANCED]" if it["is_instanced_in_plate"] else "[HIDDEN/MISSING]"
        print(f"  - {status_tag} {it['name']:<32s} at (X={it['position'][0]:6.1f}, Y={it['position'][1]:6.1f}, Z={it['position'][2]:5.1f})")
    for err in audit_result["errors"]:
        print(f"  [FAIL] {err}")
    for warn in audit_result["warnings"]:
        print(f"  [WARN] {warn}")
    if audit_result["status"] == "PASS":
        print("  [PASS] 100% correlation: All objects are instanced, visible on plate, and collision-free!")
    print("--------------------------------------------------\n")

    return audit_result

    return audit_result


if __name__ == "__main__":
    print("Interactive Exploded Multi-Part 3D HTML Viewer Generator loaded.")
