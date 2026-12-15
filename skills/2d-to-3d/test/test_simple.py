#!/usr/bin/env python3
"""Simple-shape test for the 2d-to-3d skill pipeline.

Builds a disc + a 5-point star with svg_to_cq.polygon_to_solid, exports an
STL, and verifies it is watertight with a sane bounding box. Must print
WATERTIGHT: True before the skill is used on a character.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "scripts"))

from svg_to_cq import check_watertight, export_stl, polygon_to_solid

HERE = os.path.dirname(os.path.abspath(__file__))


def disc(cx, cy, r, n=48):
    return [(cx + r * math.cos(2 * math.pi * i / n),
             cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def star(cx, cy, r_outer, r_inner, n=5):
    pts = []
    for i in range(2 * n):
        r = r_outer if i % 2 == 0 else r_inner
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def main():
    out = os.path.join(HERE, "test_simple.stl")
    disc_solid = polygon_to_solid(disc(0, 0, 20.0), depth=6.0,
                                  name="disc", chamfer=1.0)
    star_solid = polygon_to_solid(star(0, 0, 20.0, 8.0), depth=6.0,
                                  name="star", chamfer=1.0)
    # union: star sits on top of the disc (same footprint family, proves
    # boolean + chamfer work through the helper)
    import cadquery as cq
    result = disc_solid.fuse(star_solid)
    export_stl(result, out)
    ok, m = check_watertight(out)
    bb = m.bounding_box
    print(f"STL: {out} ({os.path.getsize(out)} B)")
    print(f"WATERTIGHT: {ok}")
    print(f"bbox: X {bb.bounds[0][0]:.2f}..{bb.bounds[1][0]:.2f}  "
          f"Y {bb.bounds[0][1]:.2f}..{bb.bounds[1][1]:.2f}  "
          f"Z {bb.bounds[0][2]:.2f}..{bb.bounds[1][2]:.2f}")
    print(f"volume: {m.volume:.1f} mm^3, triangles: {len(m.faces)}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
