"""Pieces for building a 3D model by script in Blender without a window. Copy this file beside your build script.

A model is a list of parts. Each part has a detailed version and a light one. finish() lays out one texture for all
of them, bakes colour, shine, normals and contact shadow from the detailed version, and writes a .glb.

    import sys; sys.path.insert(0, "the folder of this file")      # Blender and python -I don't look there
    from model_kit import *

    start()
    def body(p):                                    # negative inside, positive outside, in metres
        shape = ball(p, (0, 0, .5), (.30, .26, .40))
        shape = join(shape, limb(p, (0, 0, .8), (0, -.1, 1.0), .16, .13), .08)      # softly joined
        return cut(shape, ball(p, (0, -.3, .5), (.1, .1, .1)), .03)                 # softly cut

    def fur(at, facing, edge):                      # colour, roughness and metal for every corner
        colour = mix((.35, .22, .13), (.75, .62, .45), blend(-.2, .6, facing[:, 2]) + .3 * cloud(at, .05))
        return colour, .8 - .2 * edge, 0

    parts = [sculpted("body", body, (-.5, -.5, 0), (.5, .5, 1.2), step=.012, triangles=4000, paint=fur),
             solid("ring", ring_mesh, paint=brass)]
    finish(parts, "owl.glb", texture=1024)

Colours are linear, not what a colour picker shows: use srgb("#c08a4a"). The front of the model looks along -Y.
"""
import time
from pathlib import Path

import bpy  # first, because the package brings mathutils with it
import numpy as np
from mathutils import Matrix

F = np.float32


def start():
    bpy.ops.wm.read_factory_settings(use_empty=True)


# Shapes as distance fields. p is (x, y, z), each an array.

def _length(*c):
    return np.sqrt(sum(a * a for a in c))


def ball(p, centre, radii):
    q = [p[i] - centre[i] for i in range(3)]
    a = _length(*(q[i] / radii[i] for i in range(3)))
    b = _length(*(q[i] / radii[i] ** 2 for i in range(3)))
    return a * (a - 1) / (b + 1e-9)


def limb(p, a, b, ra, rb):
    """Round piece from a to b whose thickness changes from ra to rb."""
    a, b = np.array(a, F), np.array(b, F)
    ab = b - a
    q = [p[i] - a[i] for i in range(3)]
    t = np.clip(sum(q[i] * ab[i] for i in range(3)) / float(ab @ ab), 0, 1)
    return _length(*(q[i] - ab[i] * t for i in range(3))) - (ra + (rb - ra) * t)


def block(p, centre, half, round_=0.0):
    q = [np.abs(p[i] - centre[i]) - (half[i] - round_) for i in range(3)]
    return _length(*(np.maximum(a, 0) for a in q)) + np.minimum(np.maximum(np.maximum(q[0], q[1]), q[2]), 0) - round_


def join(a, b, soft=0.0):
    if soft <= 0:
        return np.minimum(a, b)
    h = np.maximum(soft - np.abs(a - b), 0) / soft
    return np.minimum(a, b) - h * h * soft / 4


def cut(a, b, soft=0.0):
    return -join(-a, b, soft)


def mirrored(p):
    """Use for arms, legs, ears and eyes: build the side with positive x, get both."""
    return np.abs(p[0]), p[1], p[2]


# Meshes: corners and four-sided faces.

def surface(field, low, high, step):
    """The skin of a distance field as a closed mesh of quads (surface nets)."""
    axes = [np.arange(low[i], high[i] + step, step, dtype=F) for i in range(3)]
    p = (axes[0][:, None, None], axes[1][None, :, None], axes[2][None, None, :])
    d = np.broadcast_to(field(p), [len(a) for a in axes]).astype(F).copy()
    if min(d[0].min(), d[-1].min(), d[:, 0].min(), d[:, -1].min(), d[..., 0].min(), d[..., -1].min()) < 0:
        print("  the shape touches the edge of its box and is cut off there")
        for side in (0, -1):
            d[side], d[:, side], d[..., side] = (np.maximum(a, step) for a in (d[side], d[:, side], d[..., side]))
    _untangled(d, step)
    inside, n = d < 0, d.shape
    corners = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    count = sum(inside[a:n[0] - 1 + a, b:n[1] - 1 + b, c:n[2] - 1 + c].astype(np.int8) for a, b, c in corners)
    cells = np.argwhere((count > 0) & (count < 8))
    number = np.full(count.shape, -1, np.int64)
    number[tuple(cells.T)] = np.arange(len(cells))
    value = np.stack([d[tuple((cells + c).T)] for c in corners], 1)
    total, hits = np.zeros((len(cells), 3), F), np.zeros(len(cells), F)
    for i, corner in enumerate(corners):
        for axis in range(3):
            if corner[axis]:
                continue
            other = list(corner)
            other[axis] = 1
            a, b = value[:, i], value[:, corners.index(tuple(other))]
            hit = (a < 0) != (b < 0)
            at = np.tile(np.array(corner, F), (len(cells), 1))
            at[:, axis] = np.where(hit, a / np.where(hit, a - b, 1), 0)
            total[hit] += at[hit]
            hits += hit
    points = (cells + total / hits[:, None]) * step + np.array([a[0] for a in axes])
    faces, unit = [], np.eye(3, dtype=int)
    for axis in range(3):
        u, w = unit[(axis + 1) % 3], unit[(axis + 2) % 3]
        near, far = [slice(None)] * 3, [slice(None)] * 3
        near[axis], far[axis] = slice(0, -1), slice(1, None)
        a, b = inside[tuple(near)], inside[tuple(far)]
        for change, turned in ((a & ~b, False), (~a & b, True)):
            e = np.argwhere(change)
            quad = np.stack([number[tuple(k.T)] for k in (e - u - w, e - w, e, e - u)], 1)
            faces.append(quad[:, ::-1] if turned else quad)
    return points.astype(F), np.concatenate(faces)


def _untangled(d, step):
    """Where two bits of skin meet only along a grid edge, four faces would share it. Fill those spots."""
    for _ in range(20):
        found = 0
        for u, w in ((0, 1), (1, 2), (0, 2)):
            def at(i, j):
                s = [slice(None)] * 3
                s[u], s[w] = slice(i, d.shape[u] - 1 + i), slice(j, d.shape[w] - 1 + j)
                return tuple(s)
            a, b, c, e = (d[at(*k)] for k in ((0, 0), (1, 0), (1, 1), (0, 1)))
            one = (a < 0) & (c < 0) & (b >= 0) & (e >= 0)
            two = (a >= 0) & (c >= 0) & (b < 0) & (e < 0)
            found += int(one.sum() + two.sum())
            b[one] = -step * .05
            a[two] = -step * .05
        if not found:
            return


def curve(points, n):
    """n even points on a smooth curve through the given ones."""
    p = np.asarray(points, float)
    p = np.concatenate([2 * p[:1] - p[1:2], p, 2 * p[-1:] - p[-2:-1]])
    t = np.linspace(0, 1, 40, endpoint=False)[:, None]
    out = [0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
           for a, b, c, d in zip(p, p[1:], p[2:], p[3:])]
    out = np.concatenate(out + [p[-2:-1]])
    way = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(out, axis=0), axis=1))])
    return np.stack([np.interp(np.linspace(0, way[-1], n), way, out[:, k]) for k in range(3)], 1)


def tube(points, wide, thick=None, sides=12, closed=False, facing=None):
    """A strap, cable, horn or tail along points. wide and thick are numbers or one value per point.
    closed=True joins the end to the start, for belts and rings. Don't repeat the first point then.
    facing: for a flat strap, the direction its flat side looks, one for each point."""
    p = np.asarray(points, float)
    n = len(p)
    wide = np.broadcast_to(wide, n)
    thick = wide if thick is None else np.broadcast_to(thick, n)
    along = np.roll(p, -1, 0) - np.roll(p, 1, 0) if closed else np.gradient(p, axis=0)
    along /= np.linalg.norm(along, axis=1, keepdims=True)
    up = np.cross(along[0], (0, 0, 1) if abs(along[0][2]) < 0.9 else (1, 0, 0))
    ups = []
    for t in along:
        up = up - t * (up @ t)
        up = up / np.linalg.norm(up)
        ups.append(up)
    ups = np.array(ups)
    if facing is not None:
        ups = np.asarray(facing, float) - along * (np.asarray(facing, float) * along).sum(1, keepdims=True)
        ups /= np.linalg.norm(ups, axis=1, keepdims=True)
    across = np.cross(along, ups)
    a = np.arange(sides) / sides * 2 * np.pi
    rings = p[:, None] + across[:, None] * (wide[:, None] * np.cos(a))[..., None] + ups[:, None] * (thick[:, None] * np.sin(a))[..., None]
    if closed:
        i, j = np.meshgrid(np.arange(n), np.arange(sides), indexing="ij")
        k, m = (j + 1) % sides, (i + 1) % n
        return rings.reshape(-1, 3).astype(F), np.stack([i * sides + j, i * sides + k, m * sides + k, m * sides + j], -1).reshape(-1, 4)
    return _capped(rings, p[0], p[-1])


def turned(profile, sides=32):
    """Bottles, lamps, bells, wheels: a profile of (radius, height) from bottom to top, turned round the z axis.
    Give a round shape ten points or more, because every bend in the profile counts as an edge that wears."""
    a = np.arange(sides) / sides * 2 * np.pi
    r, z = np.asarray(profile, float).T
    ends = z[0], z[-1]
    r, z = r[r > 0], z[r > 0]  # a point on the axis is the middle of the cap, not a ring
    rings = np.stack([r[:, None] * np.cos(a), r[:, None] * np.sin(a), np.broadcast_to(z[:, None], (len(r), sides))], -1)
    return _capped(rings, (0, 0, ends[0]), (0, 0, ends[1]))


def _capped(rings, first, last):
    n, sides = rings.shape[:2]
    i, j = np.meshgrid(np.arange(n - 1), np.arange(sides), indexing="ij")
    k = (j + 1) % sides
    faces = np.stack([i * sides + j, i * sides + k, (i + 1) * sides + k, (i + 1) * sides + j], -1).reshape(-1, 4)
    j = np.arange(sides)
    k, end = (j + 1) % sides, (n - 1) * sides
    bottom = np.stack([np.full(sides, n * sides), k, j, j], 1)
    top = np.stack([np.full(sides, n * sides + 1), end + j, end + k, end + k], 1)
    return np.concatenate([rings.reshape(-1, 3), [first, last]]).astype(F), np.concatenate([faces, bottom, top])


def moved(mesh, to=(0, 0, 0), turn=(0, 0, 0), scale=1):
    """turn in degrees round x, then y, then z."""
    x, y, z = np.radians(turn)
    rx = np.array([[1, 0, 0], [0, np.cos(x), -np.sin(x)], [0, np.sin(x), np.cos(x)]])
    ry = np.array([[np.cos(y), 0, np.sin(y)], [0, 1, 0], [-np.sin(y), 0, np.cos(y)]])
    rz = np.array([[np.cos(z), -np.sin(z), 0], [np.sin(z), np.cos(z), 0], [0, 0, 1]])
    return (mesh[0] * scale) @ (rz @ ry @ rx).T + np.array(to), mesh[1]


def together(*meshes):
    points, faces, n = [], [], 0
    for p, f in meshes:
        points.append(p)
        faces.append(f + n)
        n += len(p)
    return np.concatenate(points), np.concatenate(faces)


# Colour

def srgb(text):
    c = np.array([int(text.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)])
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def blend(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def mix(a, b, t):
    t = np.clip(np.asarray(t, float), 0, 1)[..., None]
    return np.asarray(a) * (1 - t) + np.asarray(b) * t


def cloud(points, size, seed=0, layers=3):
    """Soft irregular change between about -1 and 1. size is the width of a patch in metres."""
    out, weight = 0, 0
    for layer in range(layers):
        q = np.asarray(points, float) * 2 ** layer / size + 17.3 * layer
        cell = np.floor(q).astype(np.int64)
        t = q - cell
        t = t * t * (3 - 2 * t)
        value = 0
        for corner in np.ndindex(2, 2, 2):
            i, j, k = (cell + corner).T
            h = (i * 374761393 + j * 668265263 + k * 1440662683 + (seed + layer) * 1274126177) & 0xFFFFFFFF
            h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
            value = value + ((h >> 8) & 0xFFFF) / 65535 * np.prod(np.where(corner, t, 1 - t), 1)
        out = out + (value * 2 - 1) / 2 ** layer
        weight += 1 / 2 ** layer
    return out / weight


# Parts

def _object(name, mesh):
    me = bpy.data.meshes.new(name)
    me.from_pydata(mesh[0].tolist(), [], [list(dict.fromkeys(f)) for f in mesh[1].tolist()])
    me.validate()
    me.shade_smooth()
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def _only(objects, active):
    for o in bpy.context.view_layer.objects:
        o.select_set(o in objects)
    bpy.context.view_layer.objects.active = active


def _applied(o):
    """Turns the modifiers into the mesh. The convert operator finds nothing to work on when it is the first one."""
    done = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    o.modifiers.clear()
    o.data = done


def _count(o):
    return sum(len(f.vertices) - 2 for f in o.data.polygons)


def _numbers(items, name, width, kind=F):
    a = np.empty(len(items) * width, kind)
    items.foreach_get(name, a)
    return a.reshape(-1, width) if width > 1 else a


def _edges(me, points, normals):
    """1 on worn edges, -1 in hollows."""
    e = _numbers(me.edges, "vertices", 2, np.int32)
    way = points[e[:, 1]] - points[e[:, 0]]
    bend = ((normals[e[:, 1]] - normals[e[:, 0]]) * way).sum(1) / ((way ** 2).sum(1) + 1e-12)
    out, n = np.zeros(len(points)), np.zeros(len(points))
    for side in (0, 1):
        np.add.at(out, e[:, side], bend)
        np.add.at(n, e[:, side], 1)
    out /= np.maximum(n, 1)
    return np.clip(out / (2.5 * np.abs(out).mean() + 1e-9), -1, 1)


def _painted(o, paint):
    me = o.data
    at, facing = _numbers(me.vertices, "co", 3), _numbers(me.vertex_normals, "vector", 3)
    colour, rough, metal = paint(at, facing, _edges(me, at, facing))
    n = len(at)
    for name, rgb in (("colour", np.broadcast_to(colour, (n, 3))),
                      ("shine", np.stack([np.broadcast_to(np.asarray(v, float), n) for v in (0, rough, metal)], 1))):
        layer = me.color_attributes.new(name, "FLOAT_COLOR", "POINT")
        layer.data.foreach_set("color", np.concatenate([np.clip(rgb, 0, 1), np.ones((n, 1))], 1).astype(F).ravel())


def sculpted(name, field, low, high, step, triangles, paint, detail=None, even=True):
    """A living or soft part from a distance field. detail is the field with folds and seams, if it differs.
    even=True lays regular quads that follow the form, which bend well at joints. False keeps thin ends better."""
    fine = _object(name + " detailed", surface(detail or field, low, high, step))
    light = _object(name, surface(field, low, high, step * (1.5 if even else 1)))
    _only([light], light)
    if even:
        # Edges shorter than a tenth of a millimetre make it refuse, so it works on an enlarged copy.
        big = 100 / max(light.dimensions)
        light.data.transform(Matrix.Scale(big, 4))
        done = bpy.ops.object.quadriflow_remesh(mode="FACES", target_faces=max(triangles // 2, 20), seed=1)
        if done != {"FINISHED"}:
            print(f"  {name}: no even quads possible, taking fewer triangles instead")
            even = False
        light.data.transform(Matrix.Scale(1 / big, 4))
        light.data.update()
    if not even and _count(light) > triangles:
        light.modifiers.new("fewer", "DECIMATE").ratio = triangles / _count(light)
        _applied(light)
    _onto_skin(light, field, step)
    light.data.shade_smooth()
    return _part(name, fine, light, paint)


def _onto_skin(o, field, step):
    """Fewer faces cut corners and leave the skin. Put every corner back on it, at most three steps away."""
    old = _numbers(o.data.vertices, "co", 3)
    at = old.copy()
    for _ in range(4):
        slope = np.zeros_like(at)
        for i in range(3):
            side = np.zeros(3, F)
            side[i] = step / 2
            slope[:, i] = (field(tuple((at + side).T)) - field(tuple((at - side).T))) / step
        at -= slope * (field(tuple(at.T)) / np.maximum((slope ** 2).sum(1), .2))[:, None]
    far = np.linalg.norm(at - old, axis=1) > 3 * step
    at[far] = old[far]
    o.data.vertices.foreach_set("co", at.astype(F).ravel())
    o.data.update()


def solid(name, mesh, paint, bevel=0.0, detail=None):
    """A made thing: parts with real thickness from tube, turned or your own corners. bevel in metres."""
    light = _object(name, mesh)
    if bevel:
        m = light.modifiers.new("edges", "BEVEL")
        m.width, m.segments, m.limit_method = bevel, 2, "ANGLE"
        light.modifiers.new("flat faces stay flat", "WEIGHTED_NORMAL").keep_sharp = True
        _applied(light)
    fine = _object(name + " detailed", detail or mesh)
    m = fine.modifiers
    if bevel and not detail:
        b = m.new("edges", "BEVEL")
        b.width, b.segments, b.limit_method = bevel, 4, "ANGLE"
    if len(fine.data.polygons) < 20000:
        m.new("finer", "SUBSURF").levels = 2
        if not detail:
            m["finer"].subdivision_type = "SIMPLE"
    _applied(fine)
    return _part(name, fine, light, paint)


def _part(name, fine, light, paint):
    for o in (fine, light):
        # Faces that look inwards bake black. Turn them all outwards.
        _only([o], o)
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.mesh.normals_make_consistent(inside=False)
        bpy.ops.object.mode_set(mode="OBJECT")
    _painted(fine, paint)
    print(f"  {name}: {_count(fine)} triangles in detail, {_count(light)} in the light version", flush=True)
    return fine, light


# Baking and export

def _glowing(kind):
    m = bpy.data.materials.new("bake " + kind)
    t = m.node_tree
    source, glow = t.nodes.new("ShaderNodeAttribute"), t.nodes.new("ShaderNodeEmission")
    source.attribute_name = kind
    t.links.new(source.outputs["Color"], glow.inputs["Color"])
    t.links.new(glow.outputs[0], t.nodes["Material Output"].inputs["Surface"])
    return m


def _filled(a, known):
    """Fill the gaps between islands, and spots where the bake found nothing, from what lies nearest. Blender's
    own margin would paint over neighbours, because the parts are baked one after the other into one picture."""
    if known.all() or len(a) == 1:
        return a
    n = len(a) // 2
    k = known.astype(F)[..., None]
    weight = k.reshape(n, 2, n, 2, 1).sum((1, 3))
    small = (a * k).reshape(n, 2, n, 2, -1).sum((1, 3)) / np.maximum(weight, 1)
    small = _filled(small, weight[..., 0] > 0)
    return np.where(known[..., None], a, small.repeat(2, 0).repeat(2, 1))


def _picture(name, data, colour):
    size = len(data)
    if colour:
        data = np.where(data <= 0.0031308, data * 12.92, 1.055 * np.maximum(data, 1e-7) ** (1 / 2.4) - 0.055)
    image = bpy.data.images.new(name, size, size, alpha=False)
    image.colorspace_settings.name = "sRGB" if colour else "Non-Color"
    image.pixels.foreach_set(np.concatenate([np.clip(data, 0, 1), np.ones((size, size, 1))], 2).astype(F).ravel())
    image.pack()
    return image


def _spread(objects, name, gap):
    """One object from copies of many, each moved gap further along x."""
    copies = []
    for i, o in enumerate(objects):
        copy = bpy.data.objects.new(name, o.data.copy())
        copy.data.transform(Matrix.Translation((i * gap, 0, 0)))
        bpy.context.scene.collection.objects.link(copy)
        copies.append(copy)
    _only(copies, copies[0])
    bpy.ops.object.join()
    return copies[0]


def finish(parts, path, texture=2048, reach=None, shadow=0.45, joined=True):
    """texture is a power of two. reach: how far the bake looks for detail, in metres. Smeared spots: larger.
    Detail of a neighbour showing up: smaller."""
    began = time.time()
    fines, lights = [p[0] for p in parts], [p[1] for p in parts]
    low = np.min([_numbers(o.data.vertices, "co", 3).min(0) for o in lights], 0)
    tall = float((np.max([_numbers(o.data.vertices, "co", 3).max(0) for o in lights], 0) - low).max())
    reach = reach or tall * 0.008
    _only(lights, lights[0])
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=np.radians(66), island_margin=0)
    bpy.ops.uv.select_all(action="SELECT")
    bpy.ops.uv.average_islands_scale()
    bpy.ops.uv.pack_islands(margin_method="FRACTION", margin=4 / texture, rotate=True)
    bpy.ops.object.mode_set(mode="OBJECT")

    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.world = bpy.data.worlds.new("sky")
    scene.world.light_settings.distance = tall * 0.12
    name = Path(path).stem
    material = bpy.data.materials.new(name)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    target = nodes.new("ShaderNodeTexImage")
    nodes.active = target
    for o in lights:
        o.data.materials.clear()
        o.data.materials.append(material)
    # Each part stands alone, far from its neighbours, so that one bake serves all and none paints over another.
    fine_all = _spread(fines, "all detailed", tall * 3)
    light_all = _spread(lights, "all light", tall * 3)
    in_place = _spread(lights, "all in place", 0)
    maps = {}
    for kind, how, samples in (("colour", "EMIT", 1), ("shine", "EMIT", 1), ("normal", "NORMAL", 4), ("shadow", "AO", 32), ("near", "AO", 32)):
        image = bpy.data.images.new("bake", texture, texture, alpha=True, float_buffer=True, is_data=True)
        image.generated_color = (0, 0, 0, 0)
        target.image = image
        scene.cycles.samples = samples
        fine_all.data.materials.clear()
        fine_all.data.materials.append(_glowing(kind) if how == "EMIT" else bpy.data.materials.new("plain"))
        alone = kind == "near"
        shown = [in_place] if alone else [fine_all, light_all]
        for o in bpy.context.view_layer.objects:
            o.hide_render = o not in shown
        _only(shown, shown[-1])
        bpy.ops.object.bake(type=how, use_selected_to_active=not alone, cage_extrusion=0 if alone else reach,
                            max_ray_distance=0 if alone else reach * 1.7, margin=0, use_clear=False)
        maps[kind] = np.array(image.pixels[:], F).reshape(texture, texture, 4)
        print(f"  {kind}: {time.time() - began:.0f} s", flush=True)
    for o in (fine_all, light_all, in_place):
        bpy.data.objects.remove(o)
    known = (maps["normal"][..., 3] > 0.5) & (maps["normal"][..., :3].sum(2) > 0.05)
    maps = {k: _filled(a[..., :3], known) for k, a in maps.items()}
    dark = maps["shadow"].mean(2) * maps["near"].mean(2)
    # A little contact shadow in the colour, slightly cool, so that it also shows in simple light.
    colour = maps["colour"] * (1 - shadow * np.clip(1 - dark, 0, 1)[..., None] * np.array([1, 0.96, 0.88], F))
    base, normal = _picture(name + " colour", colour, True), _picture(name + " normal", maps["normal"], False)
    shine = _picture(name + " shine", np.stack([dark, maps["shine"][..., 1], maps["shine"][..., 2]], -1), False)

    for o in fines:
        bpy.data.objects.remove(o)
    bpy.context.view_layer.update()
    for o in lights:
        o.hide_render = False
    shader = nodes["Principled BSDF"]
    target.image = base
    links.new(target.outputs[0], shader.inputs["Base Color"])
    shine_node, normal_node = nodes.new("ShaderNodeTexImage"), nodes.new("ShaderNodeTexImage")
    shine_node.image, normal_node.image = shine, normal
    split, bump = nodes.new("ShaderNodeSeparateColor"), nodes.new("ShaderNodeNormalMap")
    links.new(shine_node.outputs[0], split.inputs[0])
    links.new(split.outputs[1], shader.inputs["Roughness"])
    links.new(split.outputs[2], shader.inputs["Metallic"])
    links.new(normal_node.outputs[0], bump.inputs["Color"])
    links.new(bump.outputs[0], shader.inputs["Normal"])
    # glTF keeps contact shadow in a slot that Blender's material doesn't have. The exporter looks for this name.
    extra = bpy.data.node_groups.new("glTF Material Output", "ShaderNodeTree")
    extra.interface.new_socket("Occlusion", in_out="INPUT", socket_type="NodeSocketFloat")
    slot = nodes.new("ShaderNodeGroup")
    slot.node_tree = extra
    links.new(split.outputs[0], slot.inputs[0])

    _only(lights, lights[0])
    if joined and len(lights) > 1:
        bpy.ops.object.join()
        lights = [bpy.context.view_layer.objects.active]
        lights[0].name = lights[0].data.name = name
    bpy.ops.export_scene.gltf(filepath=str(Path(path).resolve()), export_format="GLB", use_selection=True, export_animations=False,
                              export_image_format="JPEG", export_image_quality=90)
    print(f"{path}: {sum(map(_count, lights))} triangles, {Path(path).stat().st_size // 1024} KB, {time.time() - began:.0f} s")
    return lights
