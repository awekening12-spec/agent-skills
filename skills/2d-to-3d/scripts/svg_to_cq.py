#!/usr/bin/env python3
"""SVG/JSON polygon -> CadQuery extruded solid -> STL (2d-to-3d skill).

Core helper for the 2d-to-3d skill: take a closed polygon (list of (x, y)
points, mm, Y up) and extrude it into a watertight solid with an optional
front-rim chamfer. Uses CadQuery/OCC so the result is a true solid, not a
hand-built triangle soup (the upstream skill's numpy-stl approach).

Also provides the shapely split helper used to divide a traced silhouette
into colour regions that share a boundary curve (touching, zero overlap).
"""
import json

import cadquery as cq


def polygon_to_solid(points, depth, name="part", chamfer=0.0):
    """Extrude a closed 2D polygon into a solid.

    points: iterable of (x, y) in mm, ordered (CW or CCW), Y up.
    depth: extrusion depth in mm (along +Z).
    chamfer: chamfer size (mm) applied to the front (+Z) rim edges; 0 = none.
    Returns a cq.Solid.
    """
    pts = [(float(x), float(y)) for x, y in points]
    if len(pts) < 3:
        raise ValueError(f"{name}: need >= 3 points, got {len(pts)}")
    if pts[0] != pts[-1]:
        pts.append(pts[0])
    wp = cq.Workplane("XY").polyline(pts).close()
    solid = wp.extrude(depth)
    if chamfer and chamfer > 0:
        try:
            solid = solid.edges(">Z").chamfer(chamfer)
        except Exception as e:  # noqa: BLE001 - report, keep un-chamfered solid
            print(f"{name}: front chamfer {chamfer} failed ({e}); "
                  "continuing without chamfer")
    return solid.val()


def load_polygons_json(path):
    """Load {name: {"points": [[x, y], ...], ...}} from JSON."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def export_stl(solid, path, tolerance=0.01, angularTolerance=0.1):
    cq.exporters.export(cq.Workplane(obj=solid), path,
                        tolerance=tolerance, angularTolerance=angularTolerance)
    return path


def check_watertight(stl_path):
    """Return (is_watertight, trimesh_mesh)."""
    import trimesh
    m = trimesh.load(stl_path, force="mesh")
    return bool(m.is_watertight), m


def split_polygon_by_curve(poly, curve_points):
    """Split a shapely Polygon by an open curve (list of (x, y)).

    The curve must span the polygon (its endpoints on/near the boundary).
    Returns a list of shapely Polygons (usually 2).
    """
    from shapely.geometry import LineString
    from shapely.ops import split

    line = LineString(curve_points)
    result = split(poly, line)
    return [g for g in result.geoms if g.geom_type == "Polygon"]


def flip_y_points(points, height):
    """Image coords (y down) -> model coords (y up)."""
    return [(x, height - y) for x, y in points]


def scale_points(points, scale, dx=0.0, dy=0.0):
    """Scale + translate a point list."""
    return [(x * scale + dx, y * scale + dy) for x, y in points]
