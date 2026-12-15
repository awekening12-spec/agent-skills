# Upstream provenance — 2d-to-3d skill

## Source skill

- **Repo**: Kayforkind/skill-slice
- **Skill**: `skills/3d-image-to-model` (name `3d-image-to-model`, version 1.0.1)
- **URL**: https://github.com/Kayforkind/skill-slice/blob/HEAD/skills/3d-image-to-model/SKILL.md
- **License**: MIT (repo `LICENSE`, checked 2026-11-28) — free to use, copy,
  modify, and distribute with the license notice.
- **What it is**: instructions-only (ships no helper scripts). Covers five
  methods: AI image-to-3D (Meshy/Tripo paid API, InstantMesh local GPU),
  depth estimation (MiDaS / Depth Anything V2), photogrammetry (Meshroom /
  COLMAP), SVG extrusion (OpenSCAD + svgpathtools/numpy-stl), lithophane /
  heightmap. Includes a pitfalls list and a 5-check verification section.

## What was adapted here

- Kept: the approach matrix and the verdict that SVG extrusion is the exact,
  instant, free, CPU-only method for flat art. Kept the pitfalls (outline vs
  fill boundary, svgpathtools nested-group limits, watertight verification).
- Changed: Windows/PowerShell → Linux; OpenSCAD / numpy-stl triangle-soup
  extrusion → CadQuery/OCC solids (true watertight solids, bevels, booleans);
  added the missing pieces the upstream skill does not ship — a real
  raster-tracing script (`scripts/trace_reference.py`, OpenCV colour
  segmentation → contours) and a CadQuery extrusion helper
  (`scripts/svg_to_cq.py`).
- Ruled out on this hardware (no GPU, 6 GB RAM, 1.5 shared CPUs): InstantMesh
  (needs NVIDIA 8GB+ VRAM), Meshy/Tripo (paid API keys), Meshroom/COLMAP
  dense reconstruction (needs NVIDIA CUDA). Depth estimation would only give
  a 2.5D relief, not a figure, so it is not used for character figures.

## Other candidates considered and rejected

- **Bingeljell/image-to-3dlab (AssetFurnace)**, Apache-2.0, free local
  image-to-3D studio — needs multi-GB model downloads (FLUX.2 / TRELLIS.2 /
  Hunyuan3D) and a GPU or Apple Silicon; not runnable on this VM.
- **Hunyuan3D 2.1 / TripoSR** — same GPU/VRAM problem; TripoSR alone wants
  ~6 GB VRAM.
