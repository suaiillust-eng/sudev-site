# 入口の絵の部品（scenes.py から使う）
import bpy, math, random, os
from mathutils import Vector
C = bpy.context
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(7)
def col(h, a=1):
    h = h.lstrip('#'); f = lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
    return tuple(f(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (a,)
def mat(c='#ffffff', rough=.5, metal=0, coat=0, emit=0, trans=0, sss=0, bump=0, bscale=200, noise=None, nscale=6, stretch=(1, 1, 1), sheen=0):
    m = bpy.data.materials.new('m'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; L = nt.links.new
    b.inputs['Base Color'].default_value = col(c); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .1; b.inputs['Transmission Weight'].default_value = trans
    b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.06, .03, .02); b.inputs['Sheen Weight'].default_value = sheen
    if emit: b.inputs['Emission Color'].default_value = col(c); b.inputs['Emission Strength'].default_value = emit
    if noise or bump:
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch; L(tc.outputs['Object'], mp.inputs[0])
    if noise:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = nscale; n.inputs['Detail'].default_value = 8; n.inputs['Distortion'].default_value = .5; L(mp.outputs[0], n.inputs['Vector'])
        r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .32; r.color_ramp.elements[1].position = .7
        r.color_ramp.elements[0].color = col(c); r.color_ramp.elements[1].color = col(noise); L(n.outputs[0], r.inputs[0]); L(r.outputs[0], b.inputs['Base Color'])
    if bump:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bscale; n.inputs['Detail'].default_value = 5; L(mp.outputs[0], n.inputs['Vector'])
        q = nt.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value = bump; q.inputs['Distance'].default_value = .02; L(n.outputs[0], q.inputs['Height']); L(q.outputs[0], b.inputs['Normal'])
    return m
def imat(path, emit=0, rough=.4, alpha=False):
    m = mat('#000000' if emit else '#ffffff', rough); nt = m.node_tree; b = nt.nodes['Principled BSDF']; i = nt.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(path); i.extension = 'EXTEND'
    if emit:
        e = nt.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value = emit; nt.links.new(i.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], nt.nodes['Material Output'].inputs[0])
    else:
        nt.links.new(i.outputs[0], b.inputs['Base Color'])
        if alpha: nt.links.new(i.outputs['Alpha'], b.inputs['Alpha'])
    return m
def put(o, loc=(0, 0, 0), rot=(0, 0, 0), m=None, smooth=True, parent=None):
    o.location = loc; o.rotation_euler = tuple(math.radians(r) for r in rot)
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if smooth and o.type == 'MESH':
        for p in o.data.polygons: p.use_smooth = True
    if parent: o.parent = parent
    return o
def obj(me, **k):
    o = bpy.data.objects.new('o', me); C.scene.collection.objects.link(o); return put(o, **k)
def bev(o, w, s=4):
    q = o.modifiers.new('b', 'BEVEL'); q.width = w; q.segments = s; q.limit_method = 'ANGLE'
    n = o.modifiers.new('n', 'WEIGHTED_NORMAL'); return o
def box(sx, sy, sz, r=.02, **k):
    x, y, z = sx / 2, sy / 2, sz / 2; me = bpy.data.meshes.new('b')
    me.from_pydata([(a * x, b * y, c * z) for c in (-1, 1) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    return bev(obj(me, **k), r)
def cyl(r, h, r2=None, n=64, b=0, **k):
    r2 = r if r2 is None else r2; me = bpy.data.meshes.new('c'); v = [(q * math.cos(i * math.tau / n), q * math.sin(i * math.tau / n), z) for q, z in ((r, -h / 2), (r2, h / 2)) for i in range(n)]
    me.from_pydata(v, [], [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)])
    o = obj(me, **k); return bev(o, b or .004, 3)
def ball(r, sc=(1, 1, 1), **k):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=48, ring_count=24); o = C.object; o.scale = sc; return put(o, **k)
def lathe(prof, n=96, **k):
    v = [(r * math.cos(i * math.tau / n), r * math.sin(i * math.tau / n), z) for r, z in prof for i in range(n)]; f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)]
    me = bpy.data.meshes.new('l'); me.from_pydata(v, [], f); return obj(me, **k)
def curve(polys, h, b=0, res=16, **k):
    """平らな形（点の並び）に厚みを付ける"""
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = h / 2; cu.bevel_depth = b; cu.bevel_resolution = 3
    for p in polys:
        s = cu.splines.new('POLY'); s.points.add(len(p) - 1); s.use_cyclic_u = True
        for i, (x, y) in enumerate(p): s.points[i].co = (x, y, 0, 1)
    o = bpy.data.objects.new('c', cu); C.scene.collection.objects.link(o); return put(o, **k)
def tube(pts, r, cyclic=False, **k):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1); s.use_cyclic_u = cyclic
    for q, p in zip(s.bezier_points, pts): q.co = p; q.handle_left_type = q.handle_right_type = 'AUTO'
    o = bpy.data.objects.new('t', cu); C.scene.collection.objects.link(o); return put(o, **k)
FONTS = {}
def text(t, size, h, font, b=.006, **k):
    if font not in FONTS: FONTS[font] = bpy.data.fonts.load(font)
    cu = bpy.data.curves.new('x', 'FONT'); cu.body = t; cu.size = size; cu.extrude = h / 2; cu.bevel_depth = b; cu.bevel_resolution = 3; cu.font = FONTS[font]; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    o = bpy.data.objects.new('x', cu); C.scene.collection.objects.link(o); return put(o, **k)
def rr(w, h, r, n=14):
    return [(cx + r * math.cos(math.radians(a + 90 * i / n)), cy + r * math.sin(math.radians(a + 90 * i / n))) for cx, cy, a in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)) for i in range(n + 1)]
def sheet(w, h, r, m, **k):
    """角の丸い 1 枚の面に絵を貼る"""
    v = rr(w, h, r); me = bpy.data.meshes.new('s'); me.from_pydata([(x, y, 0) for x, y in v], [], [tuple(range(len(v)))]); uv = me.uv_layers.new()
    for i, l in enumerate(me.loops): x, y, _ = me.vertices[l.vertex_index].co; uv.data[i].uv = (x / w + .5, y / h + .5)
    return obj(me, m=m, smooth=False, **k)
def phone(shot, loc=(0, 0, 0), rot=(0, 0, 0), emit=.9, scale=1, frame='#1a1c20', rad=.125):
    im = bpy.data.images.load(shot); q = im.size[1] / im.size[0]; w = .89; h = w * q
    e = bpy.data.objects.new('e', None); C.scene.collection.objects.link(e); e.location = loc; e.rotation_euler = tuple(math.radians(r) for r in rot); e.scale = (scale,) * 3
    curve([rr(w + .055, h + .055, rad + .02)], .075, .012, loc=(0, 0, .05), m=mat(frame, .25, .85), parent=e)
    curve([rr(w + .035, h + .035, rad + .012)], .002, 0, loc=(0, 0, .1005), m=mat('#050506', .15), parent=e)
    sheet(w, h, rad, imat(shot, emit), loc=(0, 0, .1035), parent=e); return e
def area(loc, size, e, c='#ffffff', tgt=(0, 0, 0)):
    l = bpy.data.lights.new('a', 'AREA'); l.size = size; l.energy = e; l.color = col(c)[:3]; o = bpy.data.objects.new('a', l); C.scene.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def world(c, s=1):
    w = bpy.data.worlds.new('w'); C.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = col(c); b.inputs[1].default_value = s
def floor(m, z=0): return obj((lambda me: (me.from_pydata([(-30, -30, 0), (30, -30, 0), (30, 30, 0), (-30, 30, 0)], [], [(0, 1, 2, 3)]), me)[1])(bpy.data.meshes.new('f')), loc=(0, 0, z), m=m, smooth=False)
def render(out, view, w, h, sp, cams, focus=(0, 0, .1), fstop=.9, exposure=.3, look='AgX - Medium High Contrast', transform='AgX'):
    sc = C.scene; p, t, lens = cams[view]; cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co
    co.location = p; co.rotation_euler = (Vector(t) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); cam.lens = lens; cam.sensor_fit = 'HORIZONTAL'; cam.dof.use_dof = True; cam.dof.focus_distance = (Vector(focus) - Vector(p)).length; cam.dof.aperture_fstop = fstop
    sc.render.engine = 'CYCLES'; pr = C.preferences.addons['cycles'].preferences; pr.compute_device_type = 'METAL'; pr.get_devices()
    for d in pr.devices: d.use = True
    sc.cycles.device = 'GPU'; sc.cycles.samples = sp; sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'; sc.render.resolution_x = w; sc.render.resolution_y = h
    sc.view_settings.view_transform = transform; sc.view_settings.exposure = exposure
    if transform == 'AgX': sc.view_settings.look = look
    sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = out; bpy.ops.render.render(write_still=True)
