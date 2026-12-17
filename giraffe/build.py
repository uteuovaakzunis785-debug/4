"""Cartoon 3D giraffe dance for YouTube Shorts (1080x1920, 30 fps, 10 s).

Run with the Blender Python module (pip install bpy):
    python build.py [--out frames_dir] [--scale 100] [--samples 32] [--frames a-b]
"""
import math
import sys
import argparse

import bpy
import bmesh
import numpy as np
from mathutils import Vector, Matrix, Quaternion, Euler

FPS = 30
DURATION = 10.0
NFRAMES = int(FPS * DURATION)

# ---------------------------------------------------------------- helpers

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ss(e0, e1, x):
    t = clamp((x - e0) / (e1 - e0))
    return t * t * (3 - 2 * t)


def env(t, a, b, c, d):
    return ss(a, b, t) * (1 - ss(c, d, t))


def bump(t, a, b):
    if t <= a or t >= b:
        return 0.0
    return math.sin(math.pi * (t - a) / (b - a))


def link(obj):
    bpy.context.scene.collection.objects.link(obj)
    return obj


def mesh_obj(name, bm, mat=None, smooth=True):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        me.shade_smooth()
    ob = link(bpy.data.objects.new(name, me))
    if mat:
        me.materials.append(mat)
    return ob


def sphere(name, center, scale, mat, seg=48, rings=24, rot=(0, 0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=1.0)
    ob = mesh_obj(name, bm, mat)
    ob.location = center
    ob.scale = scale
    ob.rotation_euler = rot
    return ob


def cone(name, p0, p1, r0, r1, mat, seg=32):
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r0,
                          radius2=r1, depth=d.length)
    ob = mesh_obj(name, bm, mat)
    ob.location = (p0 + p1) / 2
    ob.rotation_mode = 'QUATERNION'
    ob.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    return ob


def add_rest_attr(ob):
    """Store world-space rest positions so procedural spots stick to the skin."""
    bpy.context.view_layer.update()
    me = ob.data
    mw = ob.matrix_world
    co = [c for v in me.vertices for c in (mw @ v.co)]
    a = me.attributes.new("rest", 'FLOAT_VECTOR', 'POINT')
    a.data.foreach_set("vector", co)


# ---------------------------------------------------------------- materials

def principled(name, color, rough=0.5, **kw):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    for k, v in kw.items():
        b.inputs[k].default_value = v
    return m


def giraffe_skin():
    m = bpy.data.materials.new("GiraffeSkin")
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]
    attr = N.new("ShaderNodeAttribute")
    attr.attribute_name = "rest"
    # warp coordinates a little for irregular patches
    noise = N.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 1.6
    noise.inputs["Detail"].default_value = 2.0
    L.new(attr.outputs["Vector"], noise.inputs["Vector"])
    warp = N.new("ShaderNodeVectorMath")
    warp.operation = 'MULTIPLY_ADD'
    warp.inputs[1].default_value = (0.22, 0.22, 0.22)
    L.new(noise.outputs["Color"], warp.inputs[0])
    L.new(attr.outputs["Vector"], warp.inputs[2])
    vor = N.new("ShaderNodeTexVoronoi")
    vor.feature = 'DISTANCE_TO_EDGE'
    vor.inputs["Scale"].default_value = 3.0
    L.new(warp.outputs["Vector"], vor.inputs["Vector"])
    ramp = N.new("ShaderNodeValToRGB")
    cr = ramp.color_ramp
    cr.elements[0].position = 0.028
    cr.elements[0].color = (0.88, 0.66, 0.36, 1)   # cream lines
    cr.elements[1].position = 0.055
    cr.elements[1].color = (0.36, 0.11, 0.02, 1)   # chestnut patches
    L.new(vor.outputs["Distance"], ramp.inputs["Fac"])
    # lower legs fade to cream
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(attr.outputs["Vector"], sep.inputs[0])
    mr = N.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = 0.3
    mr.inputs["From Max"].default_value = 0.85
    L.new(sep.outputs["Z"], mr.inputs["Value"])
    mix = N.new("ShaderNodeMix")
    mix.data_type = 'RGBA'
    mix.inputs[6].default_value = (0.85, 0.66, 0.42, 1)
    L.new(mr.outputs["Result"], mix.inputs["Factor"])
    L.new(ramp.outputs["Color"], mix.inputs[7])
    L.new(mix.outputs[2], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.55
    b.inputs["Sheen Weight"].default_value = 0.6
    b.inputs["Sheen Roughness"].default_value = 0.4
    b.inputs["Sheen Tint"].default_value = (1.0, 0.85, 0.6, 1)
    b.inputs["Subsurface Weight"].default_value = 0.08
    b.inputs["Subsurface Radius"].default_value = (0.3, 0.12, 0.06)
    b.inputs["Subsurface Scale"].default_value = 0.1
    # tiny bump from the patches
    bump_n = N.new("ShaderNodeBump")
    bump_n.inputs["Strength"].default_value = 0.08
    L.new(ramp.outputs["Alpha"], bump_n.inputs["Height"])
    return m


def emission(name, color, strength):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        if n.type == 'BSDF_PRINCIPLED':
            nt.nodes.remove(n)
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*color, 1)
    e.inputs["Strength"].default_value = strength
    nt.links.new(e.outputs[0], nt.nodes["Material Output"].inputs[0])
    return m


# ---------------------------------------------------------------- scene

def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scn = bpy.context.scene
    scn.render.fps = FPS
    scn.frame_start = 1
    scn.frame_end = NFRAMES

    SKIN = giraffe_skin()
    CREAM = principled("Cream", (0.56, 0.34, 0.16), 0.6, **{"Sheen Weight": 0.5})
    TAN = principled("Tan", (0.5, 0.2, 0.05), 0.55, **{"Sheen Weight": 0.5})
    DARK = principled("DarkBrown", (0.09, 0.035, 0.015), 0.5, **{"Sheen Weight": 0.6})
    HOOF = principled("Hoof", (0.05, 0.035, 0.03), 0.35)
    EYEW = principled("EyeWhite", (0.95, 0.95, 0.93), 0.08, **{"Coat Weight": 1.0})
    IRIS = principled("Iris", (0.32, 0.14, 0.03), 0.15, **{"Coat Weight": 1.0})
    PUPIL = principled("Pupil", (0.005, 0.005, 0.005), 0.05, **{"Coat Weight": 1.0})
    MOUTH = principled("Mouth", (0.08, 0.015, 0.01), 0.4)
    TONGUE = principled("Tongue", (0.75, 0.18, 0.2), 0.3)
    SPARK = emission("Sparkle", (1, 1, 1), 6.0)
    BG = principled("Backdrop", (0.002, 0.009, 0.075), 0.8)

    # ---------------- skeleton nodes (giraffe faces -Y, camera at -Y)
    P = {
        'hip': ((0, 0.65, 2.38), 0.42),
        'mid': ((0, 0.0, 2.48), 0.45),
        'chest': ((0, -0.55, 2.56), 0.42),
        'n0': ((0, -0.95, 3.15), 0.44),
        'n1': ((0, -1.1, 3.8), 0.32),
        'n2': ((0, -1.2, 4.45), 0.28),
        'n3': ((0, -1.27, 5.05), 0.26),
        'n4': ((0, -1.32, 5.6), 0.26),
        't0': ((0, 1.3, 2.45), 0.08),
        't1': ((0, 1.55, 1.85), 0.05),
    }
    for s, x in (('L', 0.36), ('R', -0.36)):
        P['f0' + s] = ((x, -0.62, 2.1), 0.25)
        P['f1' + s] = ((x * 1.05, -0.7, 1.15), 0.165)
        P['f2' + s] = ((x * 1.05, -0.64, 0.2), 0.13)
        P['b0' + s] = ((x, 0.78, 1.95), 0.29)
        P['b1' + s] = ((x * 1.05, 0.9, 1.1), 0.165)
        P['b2' + s] = ((x * 1.05, 0.8, 0.2), 0.13)
    # edges -> deforming bone
    E = [('hip', 'mid', 'body'), ('mid', 'chest', 'body'), ('chest', 'n0', 'body'),
         ('n0', 'n1', 'neck1'), ('n1', 'n2', 'neck2'), ('n2', 'n3', 'neck3'),
         ('n3', 'n4', 'neck4'), ('hip', 't0', 'tail'), ('t0', 't1', 'tail')]
    for s in 'LR':
        E += [('chest', 'f0' + s, 'body'), ('f0' + s, 'f1' + s, 'fu' + s),
              ('f1' + s, 'f2' + s, 'fd' + s), ('hip', 'b0' + s, 'body'),
              ('b0' + s, 'b1' + s, 'bu' + s), ('b1' + s, 'b2' + s, 'bd' + s)]

    names = list(P.keys())
    idx = {n: i for i, n in enumerate(names)}
    me = bpy.data.meshes.new("skel")
    me.from_pydata([P[n][0] for n in names], [(idx[a], idx[b]) for a, b, _ in E], [])
    sk = link(bpy.data.objects.new("skel", me))
    mod = sk.modifiers.new("skin", 'SKIN')
    mod.branch_smoothing = 0.6
    for n in names:
        r = P[n][1]
        d = me.skin_vertices[0].data[idx[n]]
        d.radius = (r, r)
    me.skin_vertices[0].data[idx['mid']].use_root = True
    sub = sk.modifiers.new("sub", 'SUBSURF')
    sub.levels = 3
    sub.render_levels = 3
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    body_me = bpy.data.meshes.new_from_object(sk.evaluated_get(dg))
    bpy.data.objects.remove(sk)
    body_me.name = "GiraffeBody"
    body = link(bpy.data.objects.new("GiraffeBody", body_me))
    body_me.shade_smooth()
    body_me.materials.append(SKIN)
    add_rest_attr(body)
    torso = sphere("Torso", (0, 0.04, 2.47), (0.64, 1.18, 0.64), SKIN, seg=64, rings=32,
                   rot=(math.radians(-7), 0, 0))
    add_rest_attr(torso)

    # ---------------- armature
    arm_d = bpy.data.armatures.new("Rig")
    arm = link(bpy.data.objects.new("Rig", arm_d))
    bpy.context.view_layer.objects.active = arm
    arm.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm_d.edit_bones

    def bone(name, h, t, parent=None, deform=True):
        b = eb.new(name)
        b.head, b.tail = Vector(h), Vector(t)
        if parent:
            b.parent = eb[parent]
        b.use_deform = deform
        return b

    pt = lambda n: P[n][0]
    bone('root', (0, 0, 0), (0, 0.8, 0), deform=False)
    bone('body', (0, 0.05, 2.45), (0, -0.55, 2.5), 'root')
    bone('neck1', pt('n0'), pt('n1'), 'body')
    bone('neck2', pt('n1'), pt('n2'), 'neck1').use_connect = True
    bone('neck3', pt('n2'), pt('n3'), 'neck2').use_connect = True
    bone('neck4', pt('n3'), pt('n4'), 'neck3').use_connect = True
    bone('head', pt('n4'), (0, -1.45, 6.1), 'neck4').use_connect = True
    bone('tail', (0, 1.0, 2.5), pt('t1'), 'body')
    for s in 'LR':
        bone('fu' + s, pt('f0' + s), pt('f1' + s), 'body')
        bone('fd' + s, pt('f1' + s), pt('f2' + s), 'fu' + s).use_connect = True
        bone('bu' + s, pt('b0' + s), pt('b1' + s), 'body')
        bone('bd' + s, pt('b1' + s), pt('b2' + s), 'bu' + s).use_connect = True
        for k in 'fb':
            p = Vector(pt(k + '2' + s))
            bone('ik' + k + s, p, p + Vector((0, 0.3, 0)), 'root', deform=False)
    for n in ('neck1', 'neck2', 'neck3', 'neck4', 'head'):
        eb[n].inherit_scale = 'NONE'
    bpy.ops.object.mode_set(mode='OBJECT')

    for s in 'LR':
        for k in 'fb':
            c = arm.pose.bones[k + 'd' + s].constraints.new('IK')
            c.target = arm
            c.subtarget = 'ik' + k + s
            c.chain_count = 2

    # ---------------- skin weights: distance to skeleton segments
    co = np.array([v.co[:] for v in body_me.vertices])
    bones_used = sorted({e[2] for e in E})
    dist = np.full((len(co), len(bones_used)), 1e9)
    for a, b, bn in E:
        A, B = np.array(pt(a)), np.array(pt(b))
        ab = B - A
        tt = np.clip(((co - A) @ ab) / (ab @ ab), 0, 1)
        d = np.linalg.norm(co - (A + tt[:, None] * ab), axis=1)
        # normalise by local radius so thin limbs win near their surface
        r = P[a][1] + tt * (P[b][1] - P[a][1])
        d = d - r
        j = bones_used.index(bn)
        dist[:, j] = np.minimum(dist[:, j], d)
    dmin = dist.min(axis=1, keepdims=True)
    w = np.exp(-(dist - dmin) / 0.06)
    w[w < 0.02] = 0
    w /= w.sum(axis=1, keepdims=True)
    for j, bn in enumerate(bones_used):
        vg = body.vertex_groups.new(name=bn)
        nz = np.nonzero(w[:, j])[0]
        for i in nz:
            vg.add([int(i)], float(w[i, j]), 'REPLACE')
    am = body.modifiers.new("arm", 'ARMATURE')
    am.object = arm
    body.parent = arm

    # ---------------- parts parented to bones
    def to_bone(ob, bname):
        bpy.context.view_layer.update()
        mw = ob.matrix_world.copy()
        bn = arm_d.bones[bname]
        M = bn.matrix_local.copy()
        M.translation = bn.tail_local
        ob.parent = arm
        ob.parent_type = 'BONE'
        ob.parent_bone = bname
        ob.matrix_parent_inverse = M.inverted()
        ob.matrix_basis = mw
        return ob

    def empty(name, loc, bname):
        e = link(bpy.data.objects.new(name, None))
        e.location = loc
        e.empty_display_size = 0.1
        return to_bone(e, bname)

    to_bone(torso, 'body')
    H = 'head'
    cran = sphere("Cranium", (0, -1.47, 5.93), (0.46, 0.52, 0.45), SKIN)
    add_rest_attr(cran)
    to_bone(cran, H)
    muz = sphere("Muzzle", (0, -1.97, 5.7), (0.33, 0.44, 0.29), CREAM, rot=(math.radians(-8), 0, 0))
    to_bone(muz, H)
    # nostrils
    for s in (1, -1):
        n = sphere("Nostril", (0.13 * s, -2.34, 5.8), (0.055, 0.03, 0.04), DARK,
                   rot=(math.radians(-30), 0, math.radians(-20 * s)))
        to_bone(n, H)
    # smile: a bevelled curve on the muzzle surface
    cu = bpy.data.curves.new("Smile", 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = 0.022
    cu.bevel_resolution = 4
    sp = cu.splines.new('POLY')
    pts = []
    c0 = Vector((0, -1.97, 5.7))
    for i in range(15):
        x = -0.2 + 0.4 * i / 14
        z = 5.52 + 1.2 * x * x
        q = 1 - (x / 0.33) ** 2 - ((z - c0.z) / 0.29) ** 2
        y = c0.y - 0.44 * math.sqrt(max(q, 0)) - 0.01
        pts.append((x, y, z))
    sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts):
        p.co = (*c, 1)
    smile = link(bpy.data.objects.new("Smile", cu))
    cu.materials.append(MOUTH)
    to_bone(smile, H)
    tongue = sphere("Tongue", (0.05, -2.33, 5.47), (0.08, 0.05, 0.05), TONGUE)
    to_bone(tongue, H)

    eyes, lids, brows = {}, {}, {}
    for s, x in (('L', 0.25), ('R', -0.25)):
        c = Vector((x, -1.8, 6.04))
        r = 0.2
        ew = sphere("EyeWhite" + s, c, (r, r, r), EYEW)
        to_bone(ew, H)
        piv = empty("EyePivot" + s, c, H)
        iris = sphere("Iris" + s, c + Vector((0, -r * 0.93, 0)), (0.115, 0.03, 0.115), IRIS)
        pup = sphere("Pupil" + s, c + Vector((0, -r * 0.99, 0)), (0.065, 0.02, 0.065), PUPIL)
        spk = sphere("Spark" + s, c + Vector((0.035, -r * 1.03, 0.045)), (0.022, 0.01, 0.022), SPARK, seg=16, rings=8)
        for o in (iris, pup, spk):
            o.parent = piv
            o.matrix_parent_inverse = piv.matrix_world.inverted()
        eyes[s] = piv
        # upper lid: hemisphere around the eye
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=1.0)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.02], context='VERTS')
        lid = mesh_obj("Lid" + s, bm, TAN)
        lid.location = c
        lid.scale = (r * 1.07,) * 3
        sol = lid.modifiers.new("sol", 'SOLIDIFY')
        sol.thickness = 0.04
        to_bone(lid, H)
        lid.rotation_mode = 'XYZ'
        lids[s] = lid
        br = sphere("Brow" + s, (x * 1.05, -1.86, 6.3), (0.15, 0.045, 0.035), DARK,
                    rot=(0, math.radians(-12 if s == 'L' else 12), 0))
        to_bone(br, H)
        brows[s] = br

    ears = {}
    for s, x in (('L', 1), ('R', -1)):
        # ossicones
        o = cone("Ossicone" + s, (0.15 * x, -1.38, 6.15), (0.19 * x, -1.33, 6.62), 0.065, 0.05, CREAM)
        to_bone(o, H)
        k = sphere("Knob" + s, (0.19 * x, -1.33, 6.66), (0.085,) * 3, DARK)
        to_bone(k, H)
        # ears (pivot at base)
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=1.0)
        for v in bm.verts:
            v.co = Vector((v.co.x * 0.24 + 0.22, v.co.y * 0.06, v.co.z * 0.1))
            if x < 0:
                v.co.x = -v.co.x
        bmesh.ops.reverse_faces(bm, faces=bm.faces) if x < 0 else None
        ear = mesh_obj("Ear" + s, bm, TAN)
        ear.location = (0.36 * x, -1.38, 6.12)
        ear.rotation_mode = 'XYZ'
        ear.rotation_euler = (0, math.radians(25 * x), 0)
        to_bone(ear, H)
        ears[s] = ear
    # messy hair tuft
    tufts = [((0.0, -1.5, 6.25), (0.02, -1.75, 6.55)), ((0.07, -1.45, 6.27), (0.16, -1.68, 6.5)),
             ((-0.07, -1.45, 6.27), (-0.15, -1.7, 6.52)), ((0.0, -1.3, 6.3), (0.05, -1.45, 6.62)),
             ((0.04, -1.38, 6.3), (-0.06, -1.62, 6.6))]
    for i, (a, b) in enumerate(tufts):
        to_bone(cone("Tuft%d" % i, a, b, 0.07, 0.01, DARK, seg=12), H)
    # mane along the back of the neck
    for i, bn in enumerate(('neck1', 'neck2', 'neck3', 'neck4')):
        h = Vector(pt('n%d' % i))
        t = Vector(pt('n%d' % (i + 1)))
        for j in range(3):
            f = (j + 0.5) / 3
            p = h.lerp(t, f)
            r = P['n%d' % i][1] * (1 - f) + P['n%d' % (i + 1)][1] * f
            m = sphere("Mane", p + Vector((0, r * 0.92, 0.02)), (0.045, 0.11, 0.13), DARK, seg=16, rings=8,
                       rot=(math.radians(-15), 0, 0))
            to_bone(m, bn)
    # hooves
    for s in 'LR':
        for k in 'fb':
            p = Vector(pt(k + '2' + s))
            hf = cone("Hoof", p + Vector((0, 0, -0.2)), p + Vector((0, 0, 0.02)), 0.16, 0.135, HOOF)
            to_bone(hf, k + 'd' + s)
    tuft = sphere("TailTuft", Vector(pt('t1')) + Vector((0, 0.03, -0.12)), (0.09, 0.09, 0.2), DARK, seg=16, rings=10)
    to_bone(tuft, 'tail')
    focus = empty("Focus", (0, -1.85, 6.0), H)

    # ---------------- studio: deep blue cyclorama
    bm = bmesh.new()
    prof = []
    for i in range(41):
        prof.append((-30 + 36 * i / 40, 0.0))
    R = 6.0
    for i in range(1, 25):
        a = math.pi / 2 * i / 24
        prof.append((6 + R * math.sin(a), R - R * math.cos(a)))
    for i in range(1, 11):
        prof.append((12, R + 2.5 * i))
    W = 40
    rows = []
    for (y, z) in prof:
        rows.append([bm.verts.new((x, y, z)) for x in (-W, W)])
    for a, b in zip(rows, rows[1:]):
        bm.faces.new((a[0], a[1], b[1], b[0]))
    cyc = mesh_obj("Cyclorama", bm, BG)

    world = bpy.data.worlds.new("World")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.002, 0.008, 0.04, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    scn.world = world

    def light(name, kind, loc, target, energy, color=(1, 1, 1), size=1.0, spot=None):
        ld = bpy.data.lights.new(name, kind)
        ld.energy = energy
        ld.color = color
        if kind == 'AREA':
            ld.size = size
        if kind == 'SPOT':
            ld.spot_size = math.radians(spot)
            ld.spot_blend = 0.6
            ld.shadow_soft_size = size
        lo = link(bpy.data.objects.new(name, ld))
        lo.location = loc
        d = Vector(target) - Vector(loc)
        lo.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        return lo

    light("Key", 'AREA', (-5, -8, 8), (0, -1, 3.5), 1800, (1.0, 0.95, 0.88), 5)
    light("Fill", 'AREA', (7, -7, 4), (0, -1, 3.5), 700, (0.75, 0.85, 1.0), 6)
    light("RimL", 'AREA', (-5, 5, 6), (0, -0.5, 4), 1400, (0.6, 0.75, 1.0), 3)
    light("RimR", 'AREA', (5, 5, 6), (0, -0.5, 4), 1400, (0.6, 0.75, 1.0), 3)
    light("Pool", 'SPOT', (0, -1, 14), (0, 0.5, 0), 6000, (0.7, 0.8, 1.0), 2, spot=42)
    light("WallGlow", 'AREA', (0, -6, 1.0), (0, 12, 7), 900, (0.35, 0.5, 1.0), 8)

    # ---------------- camera rig
    rig = link(bpy.data.objects.new("CamRig", None))
    cl = rig.constraints.new('COPY_LOCATION')
    cl.target = arm
    cl.subtarget = 'head'
    cl.head_tail = 1.0
    cl.influence = 0
    camd = bpy.data.cameras.new("Cam")
    camd.lens = 50
    camd.sensor_fit = 'VERTICAL'
    camd.sensor_height = 36
    camd.dof.use_dof = True
    camd.dof.focus_object = focus
    camd.dof.aperture_fstop = 4
    cam = link(bpy.data.objects.new("Cam", camd))
    cam.parent = rig
    tgt = link(bpy.data.objects.new("CamTarget", None))
    tgt.parent = rig
    tc = cam.constraints.new('TRACK_TO')
    tc.target = tgt
    tc.track_axis = 'TRACK_NEGATIVE_Z'
    tc.up_axis = 'UP_Y'
    scn.camera = cam

    animate(arm, eyes, lids, brows, ears, rig, cam, tgt, camd)
    return scn


# ---------------------------------------------------------------- animation

def animate(arm, eyes, lids, brows, ears, rig, cam, tgt, camd):
    pb = arm.pose.bones
    for p in pb:
        p.rotation_mode = 'QUATERNION'
    rest3 = {p.name: p.bone.matrix_local.to_3x3() for p in pb}
    parent_rest = {p.name: (p.parent.bone.matrix_local.to_3x3() if p.parent else Matrix.Identity(3)) for p in pb}

    def lax(name, w):
        return (rest3[name].inverted() @ Vector(w)).normalized()

    def qrot(name, *rots):
        q = Quaternion()
        for axis, ang in rots:
            q = Quaternion(lax(name, axis), math.radians(ang)) @ q
        return q

    def lvec(name, w):
        return rest3[name].inverted() @ Vector(w)

    X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    blinks = [1.75, 2.9, 4.55, 5.95, 8.35]

    def lid_close(t, extra=()):
        v = 0.0
        for b in blinks + list(extra):
            v = max(v, bump(t, b - 0.08, b + 0.1))
        return v

    for f in range(1, NFRAMES + 1):
        t = (f - 1) / FPS
        beat = t * 2.0  # 120 BPM
        bnc = 1 - abs(math.sin(math.pi * beat))       # 1 on the beat
        sway = math.sin(math.pi * beat / 2)
        cu1 = env(t, 2.0, 2.45, 3.25, 3.65)
        cu2 = env(t, 6.0, 6.45, 7.25, 7.65)
        cu3 = ss(9.0, 9.45, t)
        cu = max(cu1, cu2, cu3)
        dance = 1 - 0.85 * cu
        hop = env(t, 3.7, 3.85, 5.05, 5.2)
        big = env(t, 7.6, 7.9, 8.8, 9.05)

        # ---- root: hops and turning
        jz = hop * 0.6 * abs(math.sin(2 * math.pi * t))
        yaw = hop * 30 * math.sin(math.pi * t) + big * 12 * math.sin(math.pi * beat / 2)
        pb['root'].location = lvec('root', (0, 0, jz))
        pb['root'].rotation_quaternion = qrot('root', (Z, yaw))

        # ---- kicks
        kFL = bump(t, 0.9, 1.4)
        kFR = bump(t, 1.4, 1.9)
        kBL = bump(t, 5.25, 5.9)
        stompL = big * max(0, math.sin(math.pi * beat)) * (1 if int(beat) % 2 == 0 else 0)
        stompR = big * max(0, math.sin(math.pi * beat)) * (1 if int(beat) % 2 == 1 else 0)
        tuck = hop * 0.35 * abs(math.sin(2 * math.pi * t))
        pb['ikfL'].location = lvec('ikfL', (0.05 * kFL, -0.55 * kFL, 0.95 * kFL + tuck + 0.35 * stompL))
        pb['ikfR'].location = lvec('ikfR', (-0.05 * kFR, -0.55 * kFR, 0.95 * kFR + tuck + 0.35 * stompR))
        pb['ikbL'].location = lvec('ikbL', (0.1 * kBL, 0.95 * kBL, 0.8 * kBL + tuck))
        pb['ikbR'].location = lvec('ikbR', (0, 0, tuck))

        # ---- body
        down = -0.22 * bnc * dance - 0.12 * kBL
        sx = 0.14 * sway * dance
        lean = 9 * cu + 10 * kBL - 4 * (kFL + kFR)
        roll = 7 * sway * dance + big * 4 * sway
        pb['body'].location = lvec('body', (sx, 0, down))
        pb['body'].rotation_quaternion = qrot('body', (X, lean), (Y, roll), (Z, -6 * kFL + 6 * kFR))

        # ---- neck
        neckP = [25, 22, 18, 10]
        side_amp = 9 * dance + 10 * big
        stretch = 1 + 1.05 * cu
        side_cu2 = cu2 * 10  # neck comes in from screen-right for close-up 2
        tot_pitch = lean
        tot_side = roll
        for i in range(4):
            n = 'neck%d' % (i + 1)
            ph = math.pi * beat / 2 - 0.7 * (i + 1)
            s_bend = side_amp * math.sin(ph) + side_cu2 * (1 if i < 2 else -0.5)
            p_bend = neckP[i] * cu + 3 * dance * math.sin(math.pi * beat - 0.6 * i) - 4 * kBL
            tot_pitch += p_bend
            tot_side += s_bend
            pb[n].rotation_quaternion = qrot(n, (X, p_bend), (Y, -s_bend))
            th = 1 / math.sqrt(stretch) ** 0.6
            pb[n].scale = (th, stretch, th)
        # ---- head: counter-rotate so the face looks at camera in close-ups
        nod = 10 * bnc * dance
        hp = -tot_pitch * (0.35 + 0.65 * cu) + nod - 6 * cu
        hroll = tot_side * 0.6 - 14 * cu1 * math.sin(math.pi * (t - 2.4)) + 18 * cu2 + 10 * cu3 * math.sin(math.pi * (t - 9.2))
        hyaw = -22 * cu2 + 6 * math.sin(1.7 * t) * dance
        pb['head'].rotation_quaternion = qrot('head', (X, hp), (Y, hroll), (Z, hyaw))
        pb['head'].scale = (1 + 0.04 * bnc * dance,) * 3

        pb['tail'].rotation_quaternion = qrot('tail', (Y, 28 * math.sin(math.pi * beat)), (X, -20 * kBL))

        for p in pb:
            p.keyframe_insert('rotation_quaternion', frame=f)
            p.keyframe_insert('location', frame=f)
            p.keyframe_insert('scale', frame=f)

        # ---- eyes
        dart_x = 22 * math.sin(1.3 * t + 0.5) * (1 if math.sin(2.1 * t) > -0.3 else -1)
        dart_y = 10 * math.sin(0.9 * t)
        lx, ly = dart_x * dance, dart_y * dance
        cross = cu2
        for s in 'LR':
            sgn = 1 if s == 'L' else -1
            ex = lx - 28 * cross * sgn
            ey = ly - 6 * cu
            eyes[s].rotation_euler = (math.radians(ey), 0, math.radians(ex))
            eyes[s].scale = (1 + 0.15 * cu,) * 3
            eyes[s].keyframe_insert('rotation_euler', frame=f)
            eyes[s].keyframe_insert('scale', frame=f)
            close = lid_close(t)
            if s == 'L':
                close = max(close, bump(t, 9.55, 9.95) * 1.0)  # wink at the end
            droop = 0.45 * cu2 if s == 'R' else 0.0
            droop += 0.25 * dance * (1 - cu) * (s == 'R')
            ang = -58 + 116 * clamp(max(close, droop))
            lids[s].rotation_euler = (math.radians(ang), 0, 0)
            lids[s].keyframe_insert('rotation_euler', frame=f)
            raise_ = 0.07 * cu + 0.04 * bnc * dance + (0.05 * cu2 if s == 'L' else -0.02 * cu2)
            br_rest = brows[s].get('rest_z')
            if br_rest is None:
                brows[s]['rest_z'] = brows[s].location.z
                br_rest = brows[s].location.z
            brows[s].location.z = br_rest + raise_
            brows[s].keyframe_insert('location', frame=f)
            flap = 18 * math.sin(math.pi * beat + (0 if s == 'L' else 1.2)) * dance
            ears[s].rotation_euler = (0, math.radians((25 + flap) * sgn), math.radians(10 * sgn * cu))
            ears[s].keyframe_insert('rotation_euler', frame=f)

        # ---- camera
        drift = Vector((0.06 * math.sin(0.7 * t), 0.04 * math.sin(0.5 * t), 0.05 * math.sin(0.9 * t)))
        wide = Vector((0, -13.2, 3.5)) + drift
        wide_t = Vector((0, -0.4, 3.4))
        off = Vector((0, -2.75, 0.1))
        off = off.lerp(Vector((1.25, -2.5, 0.15)), cu2 / max(cu, 1e-6) if cu > 0 else 0)
        rig.constraints[0].influence = cu
        rig.constraints[0].keyframe_insert('influence', frame=f)
        cam.location = wide.lerp(off, cu)
        tgt.location = wide_t.lerp(Vector((0, 0, -0.05)), cu)
        cam.keyframe_insert('location', frame=f)
        tgt.keyframe_insert('location', frame=f)
        camd.lens = 50 - 16 * cu
        camd.dof.aperture_fstop = 5.6 - 3.4 * cu
        camd.keyframe_insert('lens', frame=f)
        camd.dof.keyframe_insert('aperture_fstop', frame=f)


def setup_render(scn, scale, samples, out):
    r = scn.render
    r.engine = 'CYCLES'
    scn.cycles.device = 'CPU'
    scn.cycles.samples = samples
    scn.cycles.use_adaptive_sampling = True
    scn.cycles.adaptive_threshold = 0.05
    scn.cycles.use_denoising = True
    scn.cycles.denoiser = 'OPENIMAGEDENOISE'
    scn.cycles.max_bounces = 6
    scn.cycles.diffuse_bounces = 3
    scn.cycles.glossy_bounces = 3
    scn.cycles.transmission_bounces = 2
    scn.cycles.volume_bounces = 0
    scn.cycles.caustics_reflective = False
    scn.cycles.caustics_refractive = False
    r.resolution_x = 1080
    r.resolution_y = 1920
    r.resolution_percentage = scale
    r.use_motion_blur = True
    r.motion_blur_shutter = 0.4
    r.use_persistent_data = True
    r.image_settings.file_format = 'PNG'
    r.image_settings.color_mode = 'RGB'
    r.filepath = out
    vs = scn.view_settings
    vs.view_transform = 'AgX'
    try:
        vs.look = 'AgX - Punchy'
    except TypeError:
        pass
    vs.exposure = 0.0


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/tmp/giraffe_frames/f_")
    ap.add_argument("--scale", type=int, default=100)
    ap.add_argument("--samples", type=int, default=32)
    ap.add_argument("--frames", default="")
    ap.add_argument("--save", default="")
    a = ap.parse_args(argv)
    scn = build()
    setup_render(scn, a.scale, a.samples, a.out)
    if a.save:
        bpy.ops.wm.save_as_mainfile(filepath=a.save)
    if a.frames:
        sel = []
        for part in a.frames.split(","):
            if "-" in part:
                x, y = part.split("-")
                sel += list(range(int(x), int(y) + 1))
            else:
                sel.append(int(part))
        for fr in sel:
            scn.frame_set(fr)
            scn.render.filepath = "%s%04d.png" % (a.out, fr)
            bpy.ops.render.render(write_still=True)
            print("rendered", fr, flush=True)
