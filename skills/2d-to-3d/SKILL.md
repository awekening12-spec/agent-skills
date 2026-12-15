---
name: 2d-to-3d
description: "Convert 2D character art (official art, SVG, or a raster image) into a 3D-printable figure by tracing its outlines into vector paths and extruding them with CadQuery. Use when the user wants a 2D drawing, logo, or character turned into a printable STL, a flat/relief figure, or a 2D-to-3D conversion. Runs fully locally on CPU — no GPU, no paid API, no API key. Not for AI single-image 3D reconstruction (needs 8GB+ GPU or a paid API), photogrammetry (needs many photos + GPU), or sculpted organic 3D."
---

# 2D → 3D (traced-path extrusion)

## Source

Adapted from Kayforkind/skill-slice `3d-image-to-model` v1.0.1 (MIT License,
https://github.com/Kayforkind/skill-slice/blob/HEAD/skills/3d-image-to-model/SKILL.md).
The upstream skill is instructions-only (it ships no helper scripts) and
Windows-oriented. This skill keeps its approach matrix and implements the
SVG-extrusion method concretely for Linux + the parametric-3d-printing
CadQuery venv. See `references/upstream.md` for provenance and what was
adapted.

## Approach selection (from upstream)

| Method | Input | Needs | Verdict here |
|---|---|---|---|
| AI image-to-3D (Meshy/Tripo) | 1 image | Paid API key | NOT usable (paid) |
| AI image-to-3D (InstantMesh) | 1 image | NVIDIA GPU 8GB+ VRAM | NOT usable (no GPU) |
| Depth estimation (MiDaS / Depth Anything V2) | 1 image | torch, CPU OK | 2.5D relief only, not a figure |
| Photogrammetry (Meshroom / COLMAP) | 30–200+ photos | NVIDIA GPU | NOT usable (no GPU) |
| **SVG extrusion** | Vector art / traced paths | None (CPU) | **THE method here: exact, instant, free** |
| Lithophane / heightmap | 1 photo | None (CPU) | Backlit photo display only |

Do not attempt the GPU/paid methods on this hardware (no GPU, 6 GB RAM,
1.5 shared CPUs). If a future machine has a GPU, re-evaluate InstantMesh /
TripoSR from the upstream skill.

## When to use

- Flat character art, logos, or vector art → printable figure / relief.
- A single official-art image is the design source and the front profile must
  match the art exactly (eyes, proportions, silhouette).
- Do NOT use for: photorealistic 3D reconstruction from one photo, game
  assets, or anything needing a sculpted organic back. The output is a
  **2.5D extruded figure**: exact front profile, flat back, beveled edges.

## Method (SVG extrusion, the only method implemented here)

1. **Trace** the reference raster into vector paths
   (`scripts/trace_reference.py`): crop to the character, segment by colour
   (outline / fill colours / face details) in HSV, extract contours with
   OpenCV, simplify with `approxPolyDP`, save as JSON polygons (+ an SVG and
   a debug PNG for visual inspection). Measure, don't guess: the script prints
   every contour's area / centroid / bounding box — read those numbers and
   assign each contour its role (silhouette, cap, eye, blush, mouth) from the
   measurements, not from memory.
2. **Split** the silhouette into colour regions with shapely: each printed
   colour is one extruded part. Parts share boundary curves (touching, zero
   overlap volume) so the assembly is watertight per part and
   interference-free. A colour fill's contour sits *inside* the dark outline,
   so extend fill regions out to the silhouette edge when splitting, or the
   parts will gap.
3. **Extrude** each region with CadQuery (`scripts/svg_to_cq.py`): polygon →
   face → extrude to depth, chamfer/fillet the front rim. Face details
   (eyes, blush, mouth) are shallow reliefs (1.0–1.5 mm proud) on the front
   face, painted after printing. Parts not visible in the front view (e.g. a
   tail) are modelled as swept tubes from side-view references.
4. **Verify**: every STL watertight (trimesh), bounding box within the
   printer bed, part-to-part intersection 0.00 mm³ (OCC), render 4 views and
   compare with the reference image before delivering.

## Environment

- Use the parametric-3d-printing venv:
  `~/workspace/custom-skills/parametric-3d-printing/.venv/bin/python`
  with `PYOPENGL_PLATFORM=osmesa` for renders.
- Packages in that venv: cadquery 2.8.0, trimesh, shapely 2.2.0, pyrender,
  Pillow, numpy, plus `svgpathtools` and `opencv-python-headless` (cv2)
  installed for this skill.
- Export STL with tolerance=0.01, angularTolerance=0.1.

## Scripts

- `scripts/trace_reference.py` — raster → colour-segmented contours →
  JSON polygons + SVG + debug PNG.
- `scripts/svg_to_cq.py` — polygon/JSON → CadQuery extruded solid → STL +
  watertight check; also the shapely split helper.
- `test/test_simple.py` — simple-shape test (disc + star) proving the
  pipeline emits a watertight STL.

## Pitfalls (upstream + local experience)

- JPEG anti-aliasing blurs colour boundaries: threshold in HSV with a margin,
  then clean masks with a small morphological close before contouring.
- The dark outline is thicker than the fill boundary: the silhouette is the
  OUTSIDE of the outline; a colour fill's contour sits inside it. Extend fill
  regions out to the silhouette edge when splitting parts, or parts will gap.
- `svgpathtools` fails on SVGs with nested groups, transforms, or text
  elements. Flatten and outline text first (the trace script writes flat,
  transform-free paths).
- OCC tessellation of spheres can drop degenerate triangles at poles (v1
  lesson): use the repair step (drop degenerate faces → merge vertices →
  fill holes → fix normals) when a mesh reports non-watertight.
- Keep face reliefs ≥ 0.8 mm wide and ≥ 1.0 mm proud, or the 0.4 mm nozzle
  cannot resolve them.
- Do not put a part's back face coplanar with another part's front face AND
  overlapping in XY — that is an interference. Touching faces (shared
  boundary, zero overlap volume) are correct; overlapping volumes are not.
- Do not trust a remembered "design fact" about a character's face over the
  reference image itself. Measure the reference (eye size, head width/height,
  head:body ratio) and compare the render against it side by side.

## Test

Run `test/test_simple.py` in the venv; it must print `WATERTIGHT: True` and
a bounding box. Do not model a character with an untested pipeline.
