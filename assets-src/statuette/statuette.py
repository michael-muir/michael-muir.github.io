"""Stylized golden award statuette on a black base, rendered as a transparent 48-frame turntable."""
import bpy, math, os, sys
from mathutils import Vector

OUT = os.path.join(os.path.dirname(bpy.data.filepath) if bpy.data.filepath else os.path.dirname(__file__), "frames")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
FRAMES = int(argv[0]) if argv else 48
STILL = "still" in argv

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------- materials ----------
def principled(name, color, metal, rough, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    if coat:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.05
    return m

GOLD = principled("Gold", (1.0, 0.80, 0.16), 1.0, 0.16)
PLAQUE = principled("PlaqueGold", (1.0, 0.85, 0.22), 1.0, 0.28)
BLACK = principled("Base", (0.012, 0.012, 0.014), 0.0, 0.22, coat=1.0)

root = bpy.data.objects.new("Turntable", None); sc.collection.objects.link(root)

def finish(o, mat, smooth=True):
    o.data.materials.append(mat)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    o.parent = root
    return o

def lathe(name, prof, mat, sy=1.0, segs=64):
    """Revolve (radius, z) profile around Z."""
    import bmesh
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    rings = []
    for r, z in prof:
        ring = []
        for i in range(segs):
            a = 2 * math.pi * i / segs
            ring.append(bm.verts.new((r * math.cos(a), r * math.sin(a) * sy, z)))
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        for i in range(segs):
            j = (i + 1) % segs
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    return finish(o, mat)

def capsule(name, p1, p2, r, mat):
    p1, p2 = Vector(p1), Vector(p2)
    d = p2 - p1
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=r, depth=d.length, location=(p1 + p2) / 2)
    o = bpy.context.object; o.name = name
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y')
    mod = o.modifiers.new("b", 'BEVEL'); mod.width = r * 0.9; mod.segments = 6
    return finish(o, mat)

# ---------- base: two stacked black drums ----------
lathe("BaseLow", [(0.0, 0.0), (0.56, 0.0), (0.58, 0.02), (0.58, 0.40), (0.56, 0.42), (0.0, 0.42)], BLACK, segs=96)
lathe("BaseTop", [(0.0, 0.42), (0.46, 0.42), (0.48, 0.44), (0.48, 0.70), (0.46, 0.72), (0.0, 0.72)], BLACK, segs=96)
# gold trim ring between the drums and a reel disc under the feet
lathe("Trim", [(0.0, 0.415), (0.53, 0.415), (0.535, 0.425), (0.0, 0.425)], GOLD, segs=96)
Z0 = 0.72
lathe("Reel", [(0.0, Z0), (0.24, Z0), (0.25, Z0 + 0.02), (0.25, Z0 + 0.10), (0.24, Z0 + 0.12), (0.0, Z0 + 0.12)], GOLD)
for k in range(5):  # spoke dimples on the reel rim
    a = 2 * math.pi * k / 5
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035, location=(0.245 * math.cos(a), 0.245 * math.sin(a), Z0 + 0.06))
    finish(bpy.context.object, BLACK)
F = Z0 + 0.12

# ---------- plaque on the front (-Y faces camera) ----------
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -0.575, 0.21))
pl = bpy.context.object; pl.name = "Plaque"; pl.scale = (0.46, 0.03, 0.2)
bv = pl.modifiers.new("b", 'BEVEL'); bv.width = 0.012; bv.segments = 3
finish(pl, PLAQUE, smooth=False)
for i, dz in enumerate((0.05, 0.0, -0.05)):  # engraved lines
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -0.592, 0.21 + dz))
    ln = bpy.context.object; ln.scale = (0.30 if i != 1 else 0.36, 0.004, 0.012)
    finish(ln, BLACK, smooth=False)

# ---------- stylized figure (revolved, slightly flattened front-to-back) ----------
H = 1.9  # figure height above reel
prof = [(0.0, 0), (0.13, 0), (0.12, .05), (0.075, .22), (0.10, .45), (0.085, .70), (0.12, .95), (0.145, 1.08),
        (0.12, 1.24), (0.16, 1.42), (0.205, 1.55), (0.19, 1.61), (0.10, 1.65), (0.055, 1.68), (0.06, 1.71),
        (0.095, 1.75), (0.105, 1.81), (0.09, 1.87), (0.05, 1.90), (0.0, 1.905)]
lathe("Figure", [(r, F + z) for r, z in prof], GOLD, sy=0.72)
# leg split groove (subtle): a thin dark sliver in front
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -0.085, F + 0.42))
g = bpy.context.object; g.scale = (0.012, 0.03, 0.75); finish(g, BLACK, smooth=False)
# arms folded over the chest, hands meeting at the sword hilt
for s in (-1, 1):
    capsule("UpperArm", (0.19 * s, 0.0, F + 1.56), (0.17 * s, -0.08, F + 1.30), 0.048, GOLD)
    capsule("Forearm", (0.17 * s, -0.08, F + 1.30), (0.03 * s, -0.16, F + 1.33), 0.042, GOLD)
# sword held vertically in front of the body
capsule("Blade", (0, -0.17, F + 0.12), (0, -0.17, F + 1.30), 0.018, GOLD)
capsule("Guard", (-0.09, -0.17, F + 1.27), (0.09, -0.17, F + 1.27), 0.016, GOLD)
capsule("Hilt", (0, -0.17, F + 1.29), (0, -0.17, F + 1.42), 0.022, GOLD)

# ---------- lighting ----------
def area(name, loc, size, power, color=(1, 1, 1)):
    d = bpy.data.lights.new(name, 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = size; d.energy = power; d.color = color
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc
    t = o.constraints.new('TRACK_TO'); tgt = bpy.data.objects.get("Aim")
    t.target = tgt; t.track_axis = 'TRACK_NEGATIVE_Z'; t.up_axis = 'UP_Y'
aim = bpy.data.objects.new("Aim", None); sc.collection.objects.link(aim); aim.location = (0, 0, 1.4)
area("Key", (-2.6, -3.0, 3.6), (1.6, 3.0), 900, (1.0, 0.93, 0.82))
area("Fill", (3.2, -2.2, 1.6), (2.0, 3.0), 250, (0.80, 0.88, 1.0))
area("RimL", (-2.0, 2.8, 2.6), (0.6, 3.5), 700)
area("RimR", (2.2, 2.6, 2.4), (0.6, 3.5), 600, (0.75, 0.85, 1.0))
area("Top", (0, 0, 5.0), (1.5, 1.5), 300)

w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
nt = w.node_tree; bg = nt.nodes["Background"]
tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
ramp = nt.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].position = 0.45; ramp.color_ramp.elements[0].color = (0.015, 0.012, 0.01, 1)
ramp.color_ramp.elements[1].position = 0.75; ramp.color_ramp.elements[1].color = (0.35, 0.33, 0.30, 1)
mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = -1
nt.links.new(tc.outputs["Generated"], sep.inputs[0]); nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
nt.links.new(mr.outputs["Result"], ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = 1.0

# ---------- camera ----------
cd = bpy.data.cameras.new("Cam"); cd.lens = 120
cam = bpy.data.objects.new("Cam", cd); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (0, -11.5, 2.75)
ct = cam.constraints.new('TRACK_TO'); ct.target = aim; ct.track_axis = 'TRACK_NEGATIVE_Z'; ct.up_axis = 'UP_Y'
aim.location = (0, 0, 1.33)

# ---------- render ----------
r = sc.render
r.engine = 'CYCLES'; r.film_transparent = True
r.resolution_x, r.resolution_y, r.resolution_percentage = 240, 400, 100
r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
sc.cycles.samples = 160; sc.cycles.use_denoising = True
try:
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'OPTIX'; prefs.get_devices()
    for d in prefs.devices: d.use = True
    sc.cycles.device = 'GPU'
except Exception as e:
    print("GPU setup failed:", e)

os.makedirs(OUT, exist_ok=True)
if STILL:
    root.rotation_euler = (0, 0, math.radians(-25))
    r.filepath = os.path.join(OUT, "..", "still.png"); bpy.ops.render.render(write_still=True)
else:
    for f in range(FRAMES):
        root.rotation_euler = (0, 0, 2 * math.pi * f / FRAMES)
        r.filepath = os.path.join(OUT, f"f{f:02d}.png")
        bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "..", "statuette.blend"))
