"""Look at a 3D model from all sides and measure it, in Blender without a window.

python model-sheet.py model.glb                       with the bpy package (pip install bpy)
blender -b --factory-startup -P model-sheet.py -- model.glb      with an installed Blender

--out sheet.png     where the picture goes (default: beside the model)
--size 420          pixels of one view
--samples 24        more is cleaner and slower
--drawing front.png compare the outline with a drawing on a plain or transparent background
--view front        the side the drawing shows: front, side or back
--close .7,1        a row of close-ups of this part of the height, here the top 30 percent, usually the head
--clip NAME         also film this clip, from the side and from the front ("list" names all clips)
--budget 20000      triangles this model may have

The sheet: row 1 as it is, row 2 as grey clay in low light, which shows the form, row 3 the black outline.
The small pictures at the end of row 3 show it at the size it has in play.
Works with glb, gltf, fbx, obj and blend. The front of the model looks along -Y in Blender, +Z in glTF.
"""
import argparse
import math
import sys
import tempfile
from pathlib import Path

import bpy  # first, because the package brings bmesh and mathutils with it
import bmesh
import numpy as np
from mathutils import Vector

VIEWS = {"front": 0, "three-quarter": 40, "side": 90, "back": 180}
PLAY_SIZES = (128, 64, 32)
PAPER = (0.86, 0.86, 0.84)


def options():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("model", type=Path)
    p.add_argument("--out", type=Path)
    p.add_argument("--size", type=int, default=420)
    p.add_argument("--samples", type=int, default=24)
    p.add_argument("--drawing", type=Path)
    p.add_argument("--view", choices=["front", "side", "back"], default="front")
    p.add_argument("--close")
    p.add_argument("--clip")
    p.add_argument("--budget", type=int)
    return p.parse_args(args)


def load(path):
    kind = path.suffix.lower()
    if kind == ".blend":
        bpy.ops.wm.open_mainfile(filepath=str(path))
        for thing in list(bpy.data.objects):
            if thing.type in {"CAMERA", "LIGHT"}:
                bpy.data.objects.remove(thing)
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if kind in {".glb", ".gltf"}:
        # Guessing the bind pose tears some skeletons apart as soon as a clip plays.
        bpy.ops.import_scene.gltf(filepath=str(path), guess_original_bind_pose=False)
    elif kind == ".fbx":
        bpy.ops.import_scene.fbx(filepath=str(path))
    elif kind == ".obj":
        bpy.ops.wm.obj_import(filepath=str(path))
    else:
        sys.exit(f"{kind} is not supported")


def shown_meshes():
    # The glTF importer adds a small sphere as the shape of bones. It is not part of the model.
    shapes = {b.custom_shape for o in bpy.data.objects if o.type == "ARMATURE" for b in o.pose.bones if b.custom_shape}
    return [o for o in bpy.context.scene.objects if o.type == "MESH" and o not in shapes and not o.hide_render]


def points(meshes):
    """All corners as they are drawn, with skeleton and modifiers applied."""
    graph, found = bpy.context.evaluated_depsgraph_get(), []
    for o in meshes:
        shape = o.evaluated_get(graph)
        mesh = shape.to_mesh()
        co = np.empty(len(mesh.vertices) * 3, np.float32)
        mesh.vertices.foreach_get("co", co)
        turn = np.array(shape.matrix_world)
        found.append(co.reshape(-1, 3) @ turn[:3, :3].T + turn[:3, 3])
        shape.to_mesh_clear()
    return np.concatenate(found)


def measure(meshes, budget):
    graph = bpy.context.evaluated_depsgraph_get()
    total, faults = 0, []
    for o in meshes:
        shape = o.evaluated_get(graph)
        mesh = shape.to_mesh()
        bm = bmesh.new()
        bm.from_mesh(mesh)
        shape.to_mesh_clear()
        triangles = sum(len(f.verts) - 2 for f in bm.faces)
        total += triangles
        # Files split corners at seams. Join them again, or every seam looks like a hole.
        longest = max(o.dimensions) or 1
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=longest * 1e-5)
        open_edges = sum(e.is_boundary for e in bm.edges)
        crowded = sum(len(e.link_faces) > 2 for e in bm.edges)
        loose = sum(not v.link_faces for v in bm.verts)
        flat = sum(f.calc_area() < (longest * 1e-6) ** 2 for f in bm.faces)
        bm.free()
        print(f"  {o.name}: {triangles} triangles, {len(o.material_slots)} materials, open edges {open_edges}")
        if crowded:
            faults.append(f"{o.name}: {crowded} edges with more than two faces, usually parts pushed into each other")
        if loose:
            faults.append(f"{o.name}: {loose} corners without a face")
        if flat:
            faults.append(f"{o.name}: {flat} faces without area")
        if not o.material_slots or not all(s.material for s in o.material_slots):
            faults.append(f"{o.name}: no material on some or all faces")
        if not o.data.uv_layers:
            faults.append(f"{o.name}: no UV map, so it can't carry a texture")
        if o.parent is None and any(abs(s - 1) > 1e-3 for s in o.scale):
            faults.append(f"{o.name}: scale {tuple(round(s, 3) for s in o.scale)} is not applied")
        rig = next((m.object for m in o.modifiers if m.type == "ARMATURE" and m.object), None)
        if rig:
            bones = {g.index for g in o.vertex_groups if g.name in rig.data.bones}
            counts = [sum(g.group in bones and g.weight > 1e-4 for g in v.groups) for v in o.data.vertices]
            if counts.count(0):
                faults.append(f"{o.name}: {counts.count(0)} corners follow no bone")
            if max(counts, default=0) > 4:
                faults.append(f"{o.name}: up to {max(counts)} bones on one corner, most engines keep 4")
    p = points(meshes)
    size = p.max(0) - p.min(0)
    print(f"all: {total} triangles, {len(meshes)} meshes, {len({s.material for o in meshes for s in o.material_slots if s.material})} materials")
    print(f"size: {size[0]:.2f} wide, {size[1]:.2f} deep, {size[2]:.2f} high (metres), lowest point at {p[:, 2].min():.3f}")
    pictures = [i for i in bpy.data.images if i.size[0] and i.users and i.type == "IMAGE"]
    if pictures:
        print("textures: " + ", ".join(f"{i.name} {i.size[0]}x{i.size[1]}" for i in pictures))
    for rig in (o for o in bpy.context.scene.objects if o.type == "ARMATURE"):
        print(f"skeleton: {rig.name}, {len(rig.data.bones)} bones")
    if bpy.data.actions:
        print("clips: " + ", ".join(clips()))
    if budget and total > budget:
        faults.append(f"{total} triangles, {total - budget} over the budget")
    print("look at: " + ("\n         ".join(faults) if faults else "no faults measured, now look at the picture"))


def stage(size, samples):
    scene = bpy.context.scene
    # Cycles is the only renderer that also works without a graphics card and a display.
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.resolution_x = scene.render.resolution_y = size
    scene.render.resolution_percentage = 100
    scene.render.film_transparent = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.view_settings.view_transform = "Standard"
    scene.world = bpy.data.worlds.new("sheet")
    camera = bpy.data.objects.new("sheet camera", bpy.data.cameras.new("sheet camera"))
    camera.data.type = "ORTHO"
    sun = bpy.data.objects.new("sheet sun", bpy.data.lights.new("sheet sun", "SUN"))
    sun.data.angle = 0.15
    scene.collection.objects.link(camera)
    scene.collection.objects.link(sun)
    scene.camera = camera
    clay = bpy.data.materials.new("sheet clay")
    clay.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.55, 0.55, 0.55, 1)
    clay.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.7
    return camera, sun, clay


def light(sun, camera, low):
    """The light travels with the camera, so that every view is lit alike."""
    turn = camera.rotation_euler.z
    sun.rotation_euler = (math.radians(78 if low else 48), 0, turn + math.radians(-62 if low else -35))
    sun.data.energy = 3.2 if low else 3.0
    background = bpy.context.scene.world.node_tree.nodes["Background"]
    background.inputs["Color"].default_value = (1, 1, 1, 1)
    background.inputs["Strength"].default_value = 0.18 if low else 0.7


def aim(camera, middle, reach, angle):
    a = math.radians(angle)
    way = Vector((math.sin(a), -math.cos(a), 0))
    camera.location = Vector(middle) + way * reach * 4
    camera.rotation_euler = (math.radians(90), 0, a)
    camera.data.ortho_scale = reach * 1.08
    camera.data.clip_end = reach * 10


def shoot(folder):
    path = str(Path(folder) / "view.png")
    bpy.context.scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    return read(path)


def read(path):
    image = bpy.data.images.load(str(path), check_existing=False)
    image.colorspace_settings.name = "Non-Color"
    w, h = image.size
    data = np.empty(w * h * 4, np.float32)
    image.pixels.foreach_get(data)
    bpy.data.images.remove(image)
    return data.reshape(h, w, 4)[::-1]


def on_paper(picture):
    a = picture[..., 3:]
    return picture[..., :3] * a + np.array(PAPER, np.float32) * (1 - a)


def outline(picture):
    a = picture[..., 3:]
    return 0.05 * a + np.array(PAPER, np.float32) * (1 - a)


def smaller(picture, size):
    grid = (np.arange(size + 1) * picture.shape[0] / size).astype(int)
    rows = np.add.reduceat(picture, grid[:-1], 0) / np.diff(grid)[:, None, None]
    return np.add.reduceat(rows, grid[:-1], 1) / np.diff(grid)[None, :, None]


def save(rows, path):
    width = max(sum(p.shape[1] for p in row) for row in rows)
    sheet = []
    for row in rows:
        strip = np.concatenate(row, 1)
        rest = np.full((strip.shape[0], width - strip.shape[1], 3), PAPER, np.float32)
        sheet.append(np.concatenate([strip, rest], 1))
    data = np.concatenate(sheet)[::-1]
    data = np.concatenate([data, np.ones((*data.shape[:2], 1), np.float32)], 2)
    image = bpy.data.images.new("sheet", data.shape[1], data.shape[0])
    image.colorspace_settings.name = "Non-Color"
    image.pixels.foreach_set(data.astype(np.float32).ravel())
    image.filepath_raw = str(path)
    image.file_format = "PNG"
    image.save()
    print(f"sheet: {path}")


def cropped(mask):
    rows, columns = np.where(mask.any(1))[0], np.where(mask.any(0))[0]
    if not len(rows):
        sys.exit("The drawing has no shape on it. Use a plain or transparent background.")
    return mask[rows[0]:rows[-1] + 1, columns[0]:columns[-1] + 1]


def same_outline(model, drawing):
    """Share of the outline that both have, after bringing them to the same height."""
    if drawing[..., 3].min() < 0.5:
        mask = drawing[..., 3] > 0.5
    else:
        border = np.concatenate([drawing[0], drawing[-1], drawing[:, 0], drawing[:, -1]])[:, :3]
        mask = np.abs(drawing[..., :3] - np.median(border, 0)).max(2) > 0.08
    both, high = [], 400
    for m in (cropped(model[..., 3] > 0.5), cropped(mask)):
        wide = max(1, round(m.shape[1] * high / m.shape[0]))
        both.append(m[np.arange(high) * m.shape[0] // high][:, np.arange(wide) * m.shape[1] // wide])
    room = max(m.shape[1] for m in both)
    a, b = (np.pad(m, ((0, 0), ((room - m.shape[1]) // 2, room - m.shape[1] - (room - m.shape[1]) // 2))) for m in both)
    print(f"outline shared with the drawing: {100 * (a & b).sum() / (a | b).sum():.0f} percent, "
          f"width to height {both[0].shape[1] / high:.2f}, in the drawing {both[1].shape[1] / high:.2f}")


def clips():
    """Clip names. Some files name each clip twice, once with the skeleton in front."""
    names = {a.name for a in bpy.data.actions}
    return sorted(n for n in names if "|" not in n or n.split("|")[-1] not in names)


def play(name):
    clip = next((a for a in bpy.data.actions if name in (a.name, a.name.split("|")[-1])), None)
    if not clip:
        sys.exit("No clip of that name. There are: " + ", ".join(clips()))
    rig = next((o for o in bpy.context.scene.objects if o.type == "ARMATURE"), None)
    if not rig:
        sys.exit("The model has no skeleton to play a clip on")
    data = rig.animation_data or rig.animation_data_create()
    for track in data.nla_tracks:
        track.mute = True
    data.action = clip
    if getattr(clip, "slots", None):
        data.action_slot = clip.slots[0]
    first, last = clip.frame_range
    return [first + (last - first) * i / 8 for i in range(8)]


def main():
    o = options()
    if not o.model.exists():
        sys.exit(f"{o.model} does not exist")
    load(o.model.resolve())
    if o.clip == "list":
        return print("\n".join(clips()) or "no clips")
    meshes = shown_meshes()
    if not meshes:
        sys.exit("No mesh in this file")
    for rig in (r for r in bpy.context.scene.objects if r.type == "ARMATURE" and r.animation_data):
        # Show the pose the file was saved in, not the first picture of some clip.
        rig.animation_data.action = None
        for track in rig.animation_data.nla_tracks:
            track.mute = True
    bpy.context.view_layer.update()
    print(o.model.name)
    measure(meshes, o.budget)

    camera, sun, clay = stage(o.size, o.samples)
    layer = bpy.context.view_layer
    p = points(meshes)
    middle, reach = (p.min(0) + p.max(0)) / 2, float((p.max(0) - p.min(0)).max())
    painted, form, black = [], [], []
    with tempfile.TemporaryDirectory() as folder:
        for name, angle in VIEWS.items():
            aim(camera, middle, reach, angle)
            light(sun, camera, low=False)
            picture = shoot(folder)
            painted.append(on_paper(picture))
            black.append(outline(picture))
            if o.drawing and name == o.view:
                same_outline(picture, read(o.drawing.resolve()))
            if name == "three-quarter":
                near = picture
            layer.material_override = clay
            light(sun, camera, low=True)
            form.append(on_paper(shoot(folder)))
            layer.material_override = None
        column = np.full((o.size, max(PLAY_SIZES) + 16, 3), PAPER, np.float32)
        top = 8
        for size in (s for s in PLAY_SIZES if top + s < o.size and s < o.size):
            column[top:top + size, 8:8 + size] = on_paper(smaller(near, size))
            top += size + 8
        rows = [painted, form, black + [column]]
        if o.close:
            low, high = (p[:, 2].min() + float(share) * (p[:, 2].max() - p[:, 2].min()) for share in o.close.split(","))
            part = p[(p[:, 2] >= low) & (p[:, 2] <= high)]
            if not len(part):
                sys.exit("Nothing lies between these heights. --close .7,1 is the top 30 percent.")
            spot = (part.min(0) + part.max(0)) / 2
            row = []
            for angle in VIEWS.values():
                aim(camera, spot, float(high - low) * 1.1, angle)
                camera.location = Vector(spot) + (camera.location - Vector(spot)).normalized() * reach * 4
                camera.data.clip_end = reach * 10
                light(sun, camera, low=False)
                row.append(on_paper(shoot(folder)))
            rows.append(row)
        if o.clip:
            frames = play(o.clip)
            spots = []
            for f in frames:
                bpy.context.scene.frame_set(int(f), subframe=f % 1)
                spots.append(points(meshes))
            all_points = np.concatenate(spots)
            middle, reach = (all_points.min(0) + all_points.max(0)) / 2, float((all_points.max(0) - all_points.min(0)).max())
            bpy.context.scene.render.resolution_x = bpy.context.scene.render.resolution_y = o.size // 2
            for angle in (90, 0):
                aim(camera, middle, reach, angle)
                light(sun, camera, low=False)
                strip = []
                for f in frames:
                    bpy.context.scene.frame_set(int(f), subframe=f % 1)
                    strip.append(on_paper(shoot(folder)))
                rows.append(strip)
        save(rows, (o.out or o.model.with_name(o.model.stem + "-sheet.png")).resolve())


main()
