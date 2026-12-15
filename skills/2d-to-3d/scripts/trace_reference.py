#!/usr/bin/env python3
"""Trace a flat character-art raster into colour-segmented vector paths.

Usage:
    python3 trace_reference.py <image> <out_prefix>
      [--crop x0 y0 x1 y1] [--debug]

Writes:
  <out_prefix>.json  - {name: {"points": [[x, y], ...]}} in image pixels
                       (origin top-left, y down), plus a "meta" entry.
  <out_prefix>.svg   - the same contours as flat SVG paths (inspection).
  <out_prefix>_debug.png - masks/contours overlaid on the original.

Method (2d-to-3d skill step 1):
  crop to the character -> segment by colour in HSV -> OpenCV contours ->
  approxPolyDP simplify. The script prints every contour's area / centroid /
  bounding box so the operator can assign each contour its role from the
  measurements instead of guessing.

Thresholds are constants at the top; tune them from the printed probe
values if the segmentation is off.
"""
import argparse
import json
import sys

import cv2
import numpy as np

# --- HSV thresholds (OpenCV: H 0-179, S 0-255, V 0-255) ---
DARK_V_MAX = 90          # dark outline / black features
BLUE_H = (95, 115)       # sky blue cap/ears
BLUE_S_MIN = 70
BLUE_V_MIN = 70
PINK_H = ((0, 10), (165, 180))  # light pink blush
PINK_S = (30, 160)
PINK_V_MIN = 150


def mask_dark(hsv):
    return cv2.inRange(hsv, np.array([0, 0, 0]), np.array([179, 255, DARK_V_MAX]))


def mask_blue(hsv):
    return cv2.inRange(hsv,
                       np.array([BLUE_H[0], BLUE_S_MIN, BLUE_V_MIN]),
                       np.array([BLUE_H[1], 255, 255]))


def mask_pink(hsv):
    lo1 = np.array([PINK_H[0][0], PINK_S[0], PINK_V_MIN])
    hi1 = np.array([PINK_H[0][1], PINK_S[1], 255])
    lo2 = np.array([PINK_H[1][0], PINK_S[0], PINK_V_MIN])
    hi2 = np.array([PINK_H[1][1], PINK_S[1], 255])
    return cv2.bitwise_or(cv2.inRange(hsv, lo1, hi1),
                          cv2.inRange(hsv, lo2, hi2))


def clean(mask):
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    return cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=1)


def silhouette_from_background(hsv, min_area=500, eps=2.0):
    """True filled silhouette: everything that is not the green background.

    The dark outline is a thin ring; tracing it returns the ring itself
    (fill ratio ~0.09), not the filled character. Segmenting 'not green
    background' and taking the largest connected component gives the
    filled silhouette (fill ratio ~0.72). Verified on ref_003.
    """
    bg = cv2.inRange(hsv, np.array([40, 25, 120]), np.array([95, 255, 255]))
    char = cv2.bitwise_not(bg)
    n, labels, stats, _ = cv2.connectedComponentsWithStats(char,
                                                           connectivity=8)
    if n <= 1:
        return []
    idx = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    mask = (labels == idx).astype(np.uint8) * 255
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)
    return contours_of(mask, min_area=min_area, eps=eps)


def contours_of(mask, min_area=20, eps=2.0):
    cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL,
                               cv2.CHAIN_APPROX_SIMPLE)
    out = []
    for c in cnts:
        area = cv2.contourArea(c)
        if area < min_area:
            continue
        approx = cv2.approxPolyDP(c, eps, True)
        pts = approx.reshape(-1, 2)
        m = cv2.moments(c)
        cx = m["m10"] / m["m00"] if m["m00"] else 0.0
        cy = m["m01"] / m["m00"] if m["m00"] else 0.0
        x, y, w, h = cv2.boundingRect(c)
        out.append({"points": pts.tolist(), "area": float(area),
                    "centroid": [float(cx), float(cy)],
                    "bbox": [int(x), int(y), int(w), int(h)]})
    out.sort(key=lambda d: -d["area"])
    return out


def components_of(mask, min_area=20):
    """Connected components with measurements (for eyes/mouth/lines)."""
    n, labels, stats, cents = cv2.connectedComponentsWithStats(
        mask, connectivity=8)
    out = []
    for i in range(1, n):
        area = int(stats[i, cv2.CC_STAT_AREA])
        if area < min_area:
            continue
        x = int(stats[i, cv2.CC_STAT_LEFT])
        y = int(stats[i, cv2.CC_STAT_TOP])
        w = int(stats[i, cv2.CC_STAT_WIDTH])
        h = int(stats[i, cv2.CC_STAT_HEIGHT])
        out.append({"area": area, "centroid": [float(cents[i][0]),
                                               float(cents[i][1])],
                    "bbox": [x, y, w, h]})
    out.sort(key=lambda d: -d["area"])
    return out


def component_contours(mask, min_area=15, eps=1.0):
    """Contours of each connected component (for eyes/mouth/lines).

    Returns a list of dicts {points, area, centroid, bbox} sorted by area.
    Unlike contours_of (external only), this keeps every dark blob separate.
    """
    n, labels, stats, cents = cv2.connectedComponentsWithStats(
        mask, connectivity=8)
    out = []
    for i in range(1, n):
        area = int(stats[i, cv2.CC_STAT_AREA])
        if area < min_area:
            continue
        comp = (labels == i).astype(np.uint8) * 255
        cnts, _ = cv2.findContours(comp, cv2.RETR_EXTERNAL,
                                   cv2.CHAIN_APPROX_SIMPLE)
        if not cnts:
            continue
        c = max(cnts, key=cv2.contourArea)
        approx = cv2.approxPolyDP(c, eps, True)
        x = int(stats[i, cv2.CC_STAT_LEFT])
        y = int(stats[i, cv2.CC_STAT_TOP])
        w = int(stats[i, cv2.CC_STAT_WIDTH])
        h = int(stats[i, cv2.CC_STAT_HEIGHT])
        out.append({"points": approx.reshape(-1, 2).tolist(),
                    "area": area,
                    "centroid": [float(cents[i][0]), float(cents[i][1])],
                    "bbox": [x, y, w, h]})
    out.sort(key=lambda d: -d["area"])
    return out


def write_svg(polys, path, width, height):
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
             f'height="{height}" viewBox="0 0 {width} {height}">']
    colors = {"silhouette": "black", "blue": "#3f7fd0", "pink": "#f2a0a8",
              "eye": "#222222", "mouth": "#222222", "line": "#222222"}
    for name, poly in polys.items():
        if "points" not in poly:
            continue
        pts = poly["points"]
        d = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
        col = colors.get(name.split("_")[0], "#888888")
        parts.append(f'<path d="{d}" fill="none" stroke="{col}" '
                     f'stroke-width="2"/>')
    parts.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("out_prefix")
    ap.add_argument("--crop", nargs=4, type=int, default=None,
                    help="x0 y0 x1 y1 crop in pixels")
    args = ap.parse_args()

    img = cv2.imread(args.image)
    if img is None:
        print(f"cannot read {args.image}", file=sys.stderr)
        sys.exit(1)
    h, w = img.shape[:2]
    print(f"image: {w}x{h}")

    if args.crop:
        x0, y0, x1, y1 = args.crop
    else:
        x0, y0, x1, y1 = 0, 0, w, h
    crop = img[y0:y1, x0:x1]
    ch, cw = crop.shape[:2]
    hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)

    dark = clean(mask_dark(hsv))
    blue = clean(mask_blue(hsv))
    pink = clean(mask_pink(hsv))

    sil = silhouette_from_background(hsv, min_area=500, eps=2.0)
    blu = contours_of(blue, min_area=200, eps=2.0)
    pnk = contours_of(pink, min_area=100, eps=2.0)
    dark_comps = components_of(dark, min_area=15)
    dark_polys = component_contours(dark, min_area=15, eps=1.0)

    # --- classify dark blobs into face features ---
    sx, sy, sw, sh = sil[0]["bbox"] if sil else (0, 0, cw, ch)
    cx_char = sx + sw / 2.0
    outline_area = dark_comps[0]["area"] if dark_comps else 0
    feats = [c for c in dark_polys if c["area"] < 0.9 * outline_area]
    # eyes: mid-size, roughly square, upper 2/3 of the character
    eye_cands = [c for c in feats
                 if 400 <= c["area"] <= 3000
                 and 0.6 <= c["bbox"][2] / max(1, c["bbox"][3]) <= 1.6
                 and c["centroid"][1] < sy + 0.62 * sh]
    eye_cands.sort(key=lambda c: -c["area"])
    eyes = sorted(eye_cands[:2], key=lambda c: c["centroid"][0])
    # mouth: wide, thin, near horizontal centre, below the eyes
    eye_y = max([c["centroid"][1] for c in eyes]) if eyes else sy + 0.4 * sh
    mouth_cands = [c for c in feats
                   if 150 <= c["area"] <= 1200
                   and c["bbox"][2] > 1.8 * c["bbox"][3]
                   and abs(c["centroid"][0] - cx_char) < 0.15 * sw
                   and c["centroid"][1] > eye_y]
    mouth_cands.sort(key=lambda c: -c["area"])
    mouth = mouth_cands[0] if mouth_cands else None
    # mouth dot: tiny, near centre, just below the mouth
    mouth_dot = None
    if mouth:
        mb = mouth["bbox"]
        dot_cands = [c for c in feats
                     if 10 <= c["area"] <= 150
                     and abs(c["centroid"][0] - cx_char) < 0.12 * sw
                     and mb[1] + mb[3] <= c["centroid"][1] <= mb[1] + mb[3] + 0.12 * sh]
        dot_cands.sort(key=lambda c: c["centroid"][1])
        mouth_dot = dot_cands[0] if dot_cands else None
    # blush lines: small thin blobs whose centroid falls in a pink bbox
    pink_boxes = [c["bbox"] for c in pnk[:4]]
    line_cands = []
    for c in feats:
        if not (30 <= c["area"] <= 500):
            continue
        ccx, ccy = c["centroid"]
        for (px, py, pw, ph) in pink_boxes:
            if px - 8 <= ccx <= px + pw + 8 and py - 8 <= ccy <= py + ph + 8:
                line_cands.append(c)
                break
    line_cands.sort(key=lambda c: c["centroid"][0])
    lines = line_cands[:8]
    # forehead dots: tiny, just above each eye (small eyebrow-like dots)
    dots = []
    if len(eyes) == 2:
        for e in eyes:
            ex, ey_top = e["centroid"][0], e["bbox"][1]
            cands = [c for c in feats
                     if 15 <= c["area"] <= 120
                     and abs(c["centroid"][0] - ex) < 20
                     and ey_top - 35 <= c["centroid"][1] < ey_top - 5]
            if cands:
                dots.append(max(cands, key=lambda c: c["area"]))
    dots.sort(key=lambda c: c["centroid"][0])
    print(f"  forehead dots: {[(c['centroid'], c['bbox']) for c in dots]}")
    print(f"\n-- face features --")
    print(f"  eyes: {[(c['centroid'], c['bbox']) for c in eyes]}")
    print(f"  mouth: {(mouth['centroid'], mouth['bbox']) if mouth else None}")
    print(f"  mouth_dot: "
          f"{(mouth_dot['centroid'], mouth_dot['bbox']) if mouth_dot else None}")
    print(f"  blush lines: {len(lines)}")
    for c in lines:
        print(f"    line centroid={c['centroid']} bbox={c['bbox']} "
              f"area={c['area']}")

    print(f"\n-- silhouette candidates (dark, external) --")
    for c in sil[:5]:
        print(f"  area={c['area']:.0f} centroid={c['centroid']} "
              f"bbox={c['bbox']} npts={len(c['points'])}")
    print(f"-- blue regions --")
    for c in blu[:5]:
        print(f"  area={c['area']:.0f} centroid={c['centroid']} "
              f"bbox={c['bbox']} npts={len(c['points'])}")
    print(f"-- pink regions --")
    for c in pnk[:6]:
        print(f"  area={c['area']:.0f} centroid={c['centroid']} "
              f"bbox={c['bbox']} npts={len(c['points'])}")
    print(f"-- dark components (outline + eyes + mouth + lines) --")
    for c in dark_comps[:20]:
        print(f"  area={c['area']} centroid={c['centroid']} bbox={c['bbox']}")

    polys = {"meta": {"crop": [x0, y0, x1, y1],
                      "size": [cw, ch],
                      "source": args.image}}
    if sil:
        polys["silhouette"] = sil[0]
    if blu:
        polys["blue"] = blu[0]
    for i, c in enumerate(pnk[:4]):
        polys[f"pink_{i}"] = c
    if len(eyes) == 2:
        polys["eye_left"] = eyes[0]
        polys["eye_right"] = eyes[1]
    if mouth:
        polys["mouth"] = mouth
    if mouth_dot:
        polys["mouth_dot"] = mouth_dot
    if len(dots) == 2:
        polys["dot_left"] = dots[0]
        polys["dot_right"] = dots[1]
    for i, c in enumerate(lines):
        polys[f"line_{i}"] = c

    with open(args.out_prefix + ".json", "w", encoding="utf-8") as f:
        json.dump(polys, f)
    write_svg(polys, args.out_prefix + ".svg", cw, ch)
    print(f"\nwrote {args.out_prefix}.json / .svg")

    # debug overlay
    dbg = crop.copy()
    if sil:
        cv2.drawContours(dbg, [np.array(sil[0]["points"], dtype=np.int32)],
                         -1, (0, 0, 255), 2)
    if blu:
        cv2.drawContours(dbg, [np.array(blu[0]["points"], dtype=np.int32)],
                         -1, (255, 0, 0), 2)
    for c in pnk[:4]:
        cv2.drawContours(dbg, [np.array(c["points"], dtype=np.int32)],
                         -1, (0, 0, 255), 2)
    cv2.imwrite(args.out_prefix + "_debug.png", dbg)
    print(f"wrote {args.out_prefix}_debug.png")


if __name__ == "__main__":
    main()
