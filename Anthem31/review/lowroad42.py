"""Read-only audit of the south-gate lower carriageways in an open .blend.

blender -b Huguo.blend -t 5 --python-exit-code 1 -P review/lowroad42.py -- 42a
The only written file is review/low42a.json. No frame change, save or render.
"""
import sys
sys.dont_write_bytecode = True
import json
import math
import re
import time
from collections import Counter
from pathlib import Path

import bpy
import numpy as np
from mathutils.bvhtree import BVHTree

PREFIX = '南门下层'
PITCH = .10
HEADROOM = 4.5
UPPER = 65.
ENTRY = 15.
TOL = .045
OFFSETS = (.057, .36, 1.12, 1.97, 2.85, 3.75, 4.495)
UP, DOWN = (0., 0., 1.), (0., 0., -1.)
PAINT = {'white', 'yellow', '朱红线', '浅蓝线', '浅绿线', '白线', '黄线', '道路标线'}


def f(v):
    return round(float(v), 5)


def xyz(v):
    return [f(a) for a in v]


def simple(s):
    return re.sub(r'\.\d{3,}$', '', s)


def asphalt(mat):
    return 'asphalt' in mat.lower() or '沥青' in mat


def routes(scene):
    result, sources, owners = {}, [], set()
    for c in scene.collection.children_recursive:
        if not c.name.startswith(PREFIX):
            continue
        owners.update(o.name for o in c.all_objects)
        raw = c.get('low_paths')
        if raw is None:
            continue
        parts = json.loads(raw)
        if not isinstance(parts, dict):
            raise ValueError(c.name + ': expected a JSON object in low_paths')
        sources.append(c.name)
        for name, path in parts.items():
            if name in result and result[name] != path:
                raise ValueError('Contradictory low_paths for ' + name)
            result[name] = path
    if not result:
        raise ValueError('No low_paths found on collections starting with ' + PREFIX)
    return result, sources, owners


def sections(path):
    """Equal station spacing within each chord. Keep vertices and both ends."""
    a = np.asarray(path, dtype=float)
    if (a.ndim != 2 or a.shape[1] != 4 or len(a) < 2 or not np.isfinite(a).all()
            or (a[:, 3] <= 0).any()):
        raise ValueError('Expected two or more valid [x,y,z,halfWidth] rows')
    a = a[np.r_[True, (np.diff(a, axis=0) != 0).any(axis=1)]]
    lengths = np.linalg.norm(np.diff(a[:, :2], axis=0), axis=1)
    if not len(lengths) or (lengths < 1e-7).any():
        raise ValueError('Undefined route tangent: coincident XY coordinates')
    d = np.gradient(a[:, :2], axis=0)
    if len(a) > 3 and np.linalg.norm(a[0, :2] - a[-1, :2]) < 1e-5:
        d[0] = d[-1] = a[1, :2] - a[-2, :2]
    mag = np.linalg.norm(d, axis=1)
    if (mag < 1e-8).any():
        raise ValueError('Route reverses direction at a vertex')
    n = np.stack((-d[:, 1], d[:, 0], np.zeros(len(d))), axis=1)
    n *= (a[:, 3] / mag)[:, None]
    # Lanes 0 / 4 / 8 are right edge / axis / left edge in travel direction.
    rows = a[:, None, :3] + np.linspace(-1., 1., 9)[None, :, None] * n[:, None, :]
    distances = np.r_[0., lengths.cumsum()]
    chords = np.linalg.norm(np.diff(rows, axis=0), axis=2).max(axis=1)
    count = np.maximum(1, np.ceil(chords / PITCH).astype(int))
    i = np.repeat(np.arange(len(count)), count)
    t = (np.arange(len(i)) - (count.cumsum() - count)[i]) / count[i]
    stations = distances[i] + t * lengths[i]
    points = rows[i] + t[:, None, None] * (rows[i+1] - rows[i])
    return np.r_[stations, distances[-1]], np.concatenate((points, rows[-1:]))


def mask_for(paths):
    # Conservative 1 m occupancy grid. No dependence on a particular campus origin.
    edge = np.concatenate([pts[:, [0, 8], :] for _, pts in paths.values()])
    low, high = edge.min((0, 1)), edge.max((0, 1))
    origin = np.floor(low[:2]) - 3
    dim = (np.ceil(high[:2]) + 3 - origin).astype(int)
    mask = np.zeros(tuple(dim), dtype='i')
    for a, b in edge[:, :, :2] - origin:
        i, j = np.floor(np.minimum(a, b)).astype(int) - 1
        k, l = np.ceil(np.maximum(a, b)).astype(int) + 2
        mask[i:k, j:l] = 1
    A = np.pad(mask, ((1, 0), (1, 0))).cumsum(0).cumsum(1)

    def inside(mn, mx):
        i, j = np.floor(mn[..., :2] - origin).astype(int).clip(0, dim).T
        k, l = (np.floor(mx[..., :2] - origin).astype(int) + 1).clip(0, dim).T
        return ((A[k, l] - A[i, l] - A[k, j] + A[i, j]) > 0) & (
            mn[..., 2] <= high[2] + UPPER + 1) & (mx[..., 2] >= low[2] - 2)
    return inside


def geometry(paths, owners):
    """Keep scene triangles in the corridors, including evaluated instances."""
    inside = mask_for(paths)
    verts, tris, labels, tags = [], [], [], []
    nv = 0
    dg = bpy.context.evaluated_depsgraph_get()
    for instance in dg.object_instances:
        ob = instance.object
        if (ob.type not in {'MESH', 'CURVE', 'SURFACE', 'FONT', 'META'}
                or ob.hide_render or not instance.show_self):
            continue
        m = np.asarray(instance.matrix_world)
        bounds = np.asarray([tuple(p) for p in ob.bound_box]) @ m[:3, :3].T + m[:3, 3]
        if not inside(bounds.min(0), bounds.max(0)):
            continue
        converted = ob.type != 'MESH'
        mesh = ob.to_mesh() if converted else ob.data
        try:
            if not mesh or not len(mesh.polygons):
                continue
            v = np.empty((len(mesh.vertices), 3), dtype='f')
            mesh.vertices.foreach_get('co', v.ravel())
            v = v @ m[:3, :3].T + m[:3, 3]
            t = np.empty((len(mesh.loop_triangles), 3), dtype=np.int32)
            idx = np.empty(len(t), dtype=np.int32)
            if not len(t):
                continue
            mesh.loop_triangles.foreach_get('vertices', t.ravel())
            mesh.loop_triangles.foreach_get('material_index', idx)
            keep = []
            for start in range(0, len(t), 65536):
                w = v[t[start:start+65536]]
                keep.append(inside(w.min(1), w.max(1)))
            keep = np.concatenate(keep)
            if not keep.any():
                continue
            ids, inv = np.unique(t[keep].ravel(), return_inverse=True)
            verts.append(v[ids])
            tris.append(inv.reshape(-1, 3).astype('i') + nv)
            nv += len(ids)
            idx = idx[keep]
            lookup = np.zeros(int(idx.max()) + 1, dtype='i')
            col = tuple(sorted(c.name for c in ob.original.users_collection))
            for j in np.unique(idx):
                mat = ob.material_slots[int(j)].name if j < len(ob.material_slots) else ''
                lookup[j] = len(tags)
                tags.append((ob.name, mat, col, ob.name in owners))
            labels.append(lookup[idx])
        finally:
            if converted:
                ob.to_mesh_clear()
    if not tris:
        raise RuntimeError('No evaluated faces intersect the sampled corridors.')
    v, t, idx = np.concatenate(verts), np.concatenate(tris), np.concatenate(labels)
    del verts, tris, labels
    full = BVHTree.FromPolygons(v.tolist(), t.tolist(), all_triangles=True)
    sel = np.asarray([asphalt(a[1]) for a in tags])[idx]
    road = None
    if sel.any():
        ids, inv = np.unique(t[sel].ravel(), return_inverse=True)
        road = BVHTree.FromPolygons(v[ids].tolist(), inv.reshape(-1, 3).tolist(), all_triangles=True)
    stats = dict(triangles=len(t), asphalt_triangles=int(sel.sum()),
                 objects=len(set(a[0] for a in tags)))
    return full, road, tags, idx, idx[sel], stats


def ranges(indices, s):
    out = []
    for i in sorted(indices):
        if out and out[-1][1] == i-1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [[f(s[a]), f(s[b])] for a, b in out]


def grade(points):
    """Peak absolute slope over ~1 m horizontal runs, skipping unsupported spans."""
    xy = points[:, :2]
    dist = np.r_[0., np.linalg.norm(np.diff(xy, axis=0), axis=1).cumsum()]
    run = min(1., dist[-1])
    starts = np.flatnonzero(dist <= dist[-1] - run + 1.e-8)
    ends = np.minimum(len(dist)-1, np.searchsorted(dist, dist[starts] + run))
    dz = points[ends, 2] - points[starts, 2]
    dx = dist[ends] - dist[starts]
    bad = np.r_[0, np.isnan(points[:, 2]).cumsum()]
    ok = (dx > 1.e-6) & (bad[ends+1] == bad[starts])
    if not ok.any():
        return None
    h = np.flatnonzero(ok)[np.argmax(np.abs(dz[ok] / dx[ok]))]
    return dict(percent=f(100 * abs(dz[h]) / dx[h]), start=xyz(points[starts[h]]),
                end=xyz(points[ends[h]]), run_m=f(dx[h]))


def inspect(s, points, geo):
    full, road, tags, idx, road_idx, _ = geo
    actual = points.copy()
    actual[:, :, 2] = np.nan
    faults, overhead = {}, {}
    entry = {'start': ({}, {}), 'end': ({}, {})}
    bad, seen = set(), Counter()
    kinds, support, rays = Counter(), Counter(), Counter()
    maxstep = (0., None)
    min_up = None
    clipped = 0

    def mark(kind, label, lane, pos, height):
        nonlocal min_up
        upper = kind == 'upper_crossing'
        if not upper:
            bad.add(i)
            kinds[kind] += 1
        elif min_up is None or height < min_up:
            min_up = height
        obj, mat, cols, _ = tags[label] if label is not None else ('', '', (), False)
        key = (kind, obj, mat, cols)
        value = dict(at_m=f(s[i]), lane=lane, xyz=xyz(pos),
                     delta_m=None if height is None else f(height))
        groups = [overhead if upper else faults]
        if s[i] <= ENTRY:
            groups.append(entry['start'][int(upper)])
        if s[-1] - s[i] <= ENTRY:
            groups.append(entry['end'][int(upper)])
        for group in groups:
            if key not in group:
                group[key] = dict(kind=kind, object=obj, material=mat, collections=list(cols),
                                  hits=0, lanes=set(), sections=set(), first=value, min=value, max=value)
            d = group[key]
            d['hits'] += 1
            d['lanes'].add(round(lane))
            d['sections'].add(i)
            d['last'] = value
            if height is not None:
                if height < d['min']['delta_m']:
                    d['min'] = value
                if height > d['max']['delta_m']:
                    d['max'] = value

    def finish(group):
        for d in group.values():
            d['lanes'] = sorted(d['lanes'])
            d['ranges_m'] = ranges(d.pop('sections'), s)
        return sorted(group.values(), key=lambda d: d['first']['at_m'])

    def sweep(a, b, j, k):
        delta = tuple(y-x for x, y in zip(a, b))
        length = math.hypot(*delta)
        if length < 1.e-6:
            return
        direction = tuple(x/length for x in delta)
        kind = 'along_lane' if j == k else 'across_lane'
        rays[kind] += len(OFFSETS)
        for h in OFFSETS:
            hit, _, face, dist = full.ray_cast((a[0], a[1], a[2]+h), direction, length)
            if hit is not None:
                mark(kind, idx[face], round(j+(k-j)*dist/length, 2), hit, h)

    prev = None
    for i, row in enumerate(points.tolist()):
        here = []
        for j, (x, y, ref) in enumerate(row):
            hit = None
            if road is not None:
                # Only retry to within 0.7 mm at coincident triangle edges.
                for dx, dy in ((0., 0.), (.0006, .0003), (-.0006, -.0003)):
                    rays['asphalt'] += 1
                    hit, _, face, _ = road.ray_cast((x+dx, y+dy, ref+.35), DOWN, .7)
                    if hit is not None:
                        break
            if hit is None:
                surface, _, face, _ = full.ray_cast((x, y, ref+.35), DOWN, 2.)
                if surface is None:
                    mark('missing_surface', None, j, (x, y, ref), None)
                else:
                    mark('missing_surface', idx[face], j, surface, surface.z-ref)
                z = ref
            else:
                label = road_idx[face]
                z = float(hit.z)
                actual[i, j, 2] = z
                seen[j] += 1
                support['new' if tags[label][3] else 'existing'] += 1
                if abs(z-ref) > TOL:
                    mark('surface_off_design', label, j, hit, z-ref)
                if i and np.isfinite(actual[i-1, j, 2]):
                    step = (z-actual[i-1, j, 2]) - (ref-points[i-1, j, 2])
                    if abs(step) > maxstep[0]:
                        maxstep = (abs(step), xyz(hit))
                    if abs(step) > TOL:
                        mark('level_jump', label, j, hit, step)
            here.append((x, y, z))
            # A grass or concrete face above asphalt invalidates the lane.
            # Check again above the headroom limit even after a blockage.
            start = .002
            for trial in range(24):
                rays['clearance'] += 1
                pos, _, face, _ = full.ray_cast((x, y, z+start), UP, HEADROOM-start)
                if pos is None:
                    break
                h = pos.z-z
                label = idx[face]
                mat = simple(tags[label][1])
                if (mat in PAINT and h < .032) or (asphalt(mat) and h < .013):
                    start = h + .00045
                    continue
                mark('surface_cover' if h <= TOL else 'vertical_obstacle', label, j, pos, h)
                break
            else:
                clipped += 1
            # Keep the lowest face of each distinct object/material above
            # each sample. A low soffit does not hide a higher bridge deck.
            start = HEADROOM
            reported = set()
            for trial in range(96):
                rays['upper'] += 1
                pos, _, face, _ = full.ray_cast((x, y, z+start), UP, UPPER-start)
                if pos is None:
                    break
                h = pos.z-z
                label = idx[face]
                if label not in reported:
                    mark('upper_crossing', label, j, pos, h)
                    reported.add(label)
                start = h + .00065
                if start >= UPPER:
                    break
            else:
                clipped += 1
            if prev is not None:
                sweep(prev[j], here[j], j, j)
        # Detect blade-thin walls and posts between lane samples.
        error = max(abs(p[2]-here[0][2]-(here[8][2]-here[0][2])*j/8)
                    for j, p in enumerate(here))
        spans = [(0, 8)] if error < .015 else [(k, k+1) for k in range(8)]
        for j, k in spans:
            sweep(here[j], here[k], j, k)
            sweep(here[k], here[j], k, j)
        prev = here

    lines = []
    for j in range(9):
        lanes = actual[:, j]
        missing = np.flatnonzero(np.isnan(lanes[:, 2]))
        lines.append(dict(lane=j, asphalt_hits=seen[j], missing_m=ranges(missing, s),
                          grade_design=grade(points[:, j]), grade_actual=grade(lanes)))
    rise = np.abs(actual[:, -1, 2] - actual[:, 0, 2])
    width = np.linalg.norm(points[:, 8, :2]-points[:, 0, :2], axis=1)
    cross = 100. * rise / width
    z = actual[:, :, 2]
    z_range = [f(np.nanmin(z)), f(np.nanmax(z))] if np.isfinite(z).any() else None
    profile = []
    for i in np.unique(np.r_[np.searchsorted(s, np.arange(0., s[-1], 5.)), len(s)-1]):
        profile.append(dict(at_m=f(s[i]), design=xyz(points[i, 4]), width_m=f(width[i]),
                            surface_z=f(z[i, 4]) if np.isfinite(z[i, 4]) else None))
    entries = {}
    for key, (issues, upper) in entry.items():
        a, b = (0., min(s[-1], ENTRY)) if key == 'start' else (max(0., s[-1]-ENTRY), s[-1])
        entries[key] = dict(range_m=[f(a), f(b)], clear=not issues,
                            issues=finish(issues), overhead=finish(upper))
    return dict(status='check' if faults else 'clear', sections=len(s), stations=len(s)*9,
                axis_m=f(s[-1]), lines=9, lanes=lines, headroom_check_m=HEADROOM,
                support=support, z_range=z_range, grade_peak_percent=max(
                    (d['grade_actual']['percent'] for d in lines if d['grade_actual']), default=None),
                cross_slope_peak_percent=f(np.nanmax(cross)) if np.isfinite(cross).any() else None,
                largest_unexpected_step_m=f(maxstep[0]), largest_step_xyz=maxstep[1],
                flagged_sections=len(bad), hits_by_kind=kinds, issues=finish(faults),
                overhead=finish(overhead), overhead_min_m=f(min_up) if min_up is not None else None,
                entrances=entries, center_samples=profile, rays=rays, ray_limits_reached=clipped)


def main():
    started = time.monotonic()
    arg = sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else '42a'
    if not re.fullmatch(r'\d+[a-zA-Z0-9_-]*', arg):
        raise ValueError('Expected a version such as -- 42a')
    output = Path(__file__).resolve().with_name('low' + arg + '.json')
    scene = bpy.context.scene
    raw, sources, owners = routes(scene)
    paths = {name: sections(a) for name, a in raw.items()}
    print('Lower road sections:', {k: len(s) for k, (s, _) in paths.items()}, flush=True)
    geo = geometry(paths, owners)
    print('Geometry:', geo[-1], flush=True)
    report = dict(source=bpy.data.filepath, version=arg, frame=scene.frame_current,
                  route_collections=sources, unit='m', scale=scene.unit_settings.scale_length,
                  geometry=geo[-1], pitch_max_m=PITCH, probe_heights_m=OFFSETS,
                  upper_limit_m=UPPER, entry_length_m=ENTRY, design_tolerance_m=TOL,
                  method='世界坐标三角面 BVH。沿行进方向由右至左 0–8 线，第 4 线为中轴。桩号按水平中心线累计米数。两端分别检查，短线两端范围可重叠。',
                  criteria='无有效沥青、偏离设计或意外断阶超过 45 mm、2 mm 以上覆盖或 4.5 m 内障碍记为异常。忽略低于 32 mm 的道路漆及低于 13 mm 的重叠沥青。坡度为约 1 m 水平长度的绝对值峰值，仅列数据。',
                  limits='仅检查当前帧可见几何。上方记录各采样线每物体材质首次命中，非专指桥梁。悬空跨越不判错。多次命中可属同一障碍。离散采样不能排除所有细小障碍。',
                  paths={})
    for name, (s, pts) in paths.items():
        data = inspect(s, pts, geo)
        report['paths'][name] = data
        cols = sorted({c for d in data['overhead'] for c in d['collections']})
        print(name, data['status'], data['stations'], 'rays clipped', data['ray_limits_reached'],
              'peak grade %', data['grade_peak_percent'], 'overhead', cols, flush=True)
        for issue in data['issues'][:10]:
            print(' ', issue['kind'], issue['object'], issue['material'], issue['hits'],
                  issue['first'], flush=True)
    report['clear'] = all(d['status'] == 'clear' for d in report['paths'].values())
    report['elapsed_s'] = f(time.monotonic()-started)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=1, allow_nan=False), encoding='utf-8')
    print('Saved', output, 'in', report['elapsed_s'], 's', flush=True)


if __name__ == '__main__':
    main()
