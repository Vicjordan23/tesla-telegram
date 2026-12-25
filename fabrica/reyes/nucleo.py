"""Muñecos 3D propios (Reyes, camello, Papá Noel) y utilidades de escena, sin modelos de terceros.
Los brazos se calculan con codo dirigido (atrás y abajo) y la mano se orienta sola: el pulgar siempre cae en su lado."""
import bpy, math, numpy as np
from mathutils import Vector as V, Matrix, Euler

S = C = None
FPS = 30


def nueva(fondo=(.01, .013, .025), fuerza=1.):
    global S, C
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; C = S.collection
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (*fondo, 1); b.inputs[1].default_value = fuerza
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); C.objects.link(cam); S.camera = cam; cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_start = .02
    return S


def mat(n, col, ro=.6, em=0, me=0, sss=0, sheen=0, coat=0, bump=0, esc=40, alfa=None, trans=0):
    if n in bpy.data.materials: return bpy.data.materials[n]
    m = bpy.data.materials.new(n); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; i = b.inputs
    i['Base Color'].default_value = (*col, 1); i['Roughness'].default_value = ro; i['Metallic'].default_value = me; i['Coat Weight'].default_value = coat; i['Transmission Weight'].default_value = trans
    if sss: i['Subsurface Weight'].default_value = sss; i['Subsurface Radius'].default_value = (.05, .02, .01); i['Subsurface Scale'].default_value = .6
    if sheen: i['Sheen Weight'].default_value = sheen; i['Sheen Roughness'].default_value = .4
    if em: i['Emission Color'].default_value = (*col, 1); i['Emission Strength'].default_value = em
    if bump:
        tc = nt.nodes.new('ShaderNodeTexCoord'); no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = esc; no.inputs['Detail'].default_value = 4; bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = bump; bu.inputs['Distance'].default_value = .01
        nt.links.new(tc.outputs['Object'], no.inputs['Vector']); nt.links.new(no.outputs[0], bu.inputs['Height']); nt.links.new(bu.outputs[0], i['Normal'])
    return m


def velo(m, a):
    """deja ver a través de un material: 0 invisible, 1 opaco"""
    m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = a; return m


def emision(m, k, col=None):
    i = m.node_tree.nodes['Principled BSDF'].inputs; i['Emission Strength'].default_value = k
    if col: i['Emission Color'].default_value = (*col, 1)


def _fin(o, n, m, par, liso=True):
    o.name = n
    if m: o.data.materials.append(m)
    if par: o.parent = par
    if liso: o.data.shade_smooth()
    return o


def malla(n, vs, fs, m, par=None, liso=True):
    me = bpy.data.meshes.new(n); me.from_pydata([tuple(v) for v in vs], [], fs); o = bpy.data.objects.new(n, me); C.objects.link(o); return _fin(o, n, m, par, liso)


def vacio(n, par=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(n, None); C.objects.link(o); o.parent = par; o.location = loc; return o


def esf(n, c, r, m, par=None, seg=28):
    r = (r, r, r) if np.isscalar(r) else r
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=seg, ring_count=seg // 2 + 1); o = bpy.context.object; o.data.transform(Matrix.Diagonal((*r, 1))); _fin(o, n, m, par); o.location = c; return o


def caja(n, c, s, m, par=None, bis=.01, giro=0):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.data.transform(Matrix.Diagonal((*s, 1))); _fin(o, n, m, par, False); o.location = c; o.rotation_euler.z = math.radians(giro)
    if bis: b = o.modifiers.new('b', 'BEVEL'); b.width = min(bis, min(s) * .45); b.segments = 3; o.data.shade_smooth(); b.harden_normals = True
    return o


def cil(n, a, b, r, m, par=None, r2=None, seg=24, tapa=True):
    a, b = V(a), V(b); d = b - a; bpy.ops.mesh.primitive_cone_add(vertices=seg, radius1=r, radius2=r if r2 is None else r2, depth=d.length, end_fill_type='NGON' if tapa else 'NOTHING'); o = bpy.context.object; _fin(o, n, m, par)
    o.data.set_sharp_from_angle(angle=math.radians(40)); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); o.location = (a + b) / 2; return o


def aro(n, c, R, r, m, par=None, rot=(0, 0, 0), seg=40):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=seg, minor_segments=12); o = bpy.context.object; _fin(o, n, m, par); o.location = c; o.rotation_euler = rot; return o


def torno(n, perfil, m, par=None, seg=64, ondas=None, arco=(0, 2 * math.pi), grosor=0):
    """perfil [(radio, z)]; ondas(theta, z)->factor"""
    cer = arco[1] - arco[0] > 6.28; ns = seg if cer else seg + 1; vs = []; fs = []
    for r, z in perfil:
        for i in range(ns):
            t = arco[0] + (arco[1] - arco[0]) * i / seg; k = ondas(t, z) if ondas else 1; vs.append((r * k * math.cos(t), r * k * math.sin(t), z))
    for j in range(len(perfil) - 1):
        for i in range(seg): a = j * ns + i; b = j * ns + (i + 1) % ns; fs.append((a, b, b + ns, a + ns))
    o = malla(n, vs, fs, m, par)
    if grosor: s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = grosor
    return o


def fundir(n, bolas, m, par=None, vox=.012, suave=8, ruido=0, fr=30):
    """une elipsoides en una sola pieza orgánica: [(centro, radios)]"""
    obs = [esf('t', c, r, None) for c, r in bolas]; bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]; bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = vox; s = o.modifiers.new('s', 'SMOOTH'); s.iterations = suave; s.factor = .6
    bpy.ops.object.modifier_apply(modifier='r'); bpy.ops.object.modifier_apply(modifier='s'); o.data.materials.clear()
    if ruido:
        me = o.data; me.update(); co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); no = np.empty(len(co) * 3, np.float32); me.vertices.foreach_get('normal', no); no = no.reshape(-1, 3)
        a = np.arctan2(co[:, 0], -co[:, 1] + .001); h = np.sin(a * fr + 9 * np.sin(co[:, 2] * 14)) * .5 + np.sin(a * fr * .47 + co[:, 2] * 22 + 1) * .5; co += no * (h * ruido)[:, None]; me.vertices.foreach_set('co', co.ravel()); me.update()
    return _fin(o, n, m, par)


def luz(n, t, c, e, col=(1, 1, 1), tam=.2, a=None, cono=60, vis=False):
    d = bpy.data.lights.new(n, t); d.energy = e; d.color = col
    if t == 'AREA': d.size = tam
    else: d.shadow_soft_size = tam
    if t == 'SPOT': d.spot_size = math.radians(cono); d.spot_blend = .5
    o = bpy.data.objects.new(n, d); o.location = c; C.objects.link(o); o.visible_camera = vis
    if a: o.rotation_euler = (V(a) - V(c)).to_track_quat('-Z', 'Y').to_euler()
    return o


def camara(p, a, fov, rol=0):
    c = S.camera; c.location = p; c.rotation_euler = ((V(a) - V(p)).to_track_quat('-Z', 'Y') @ Euler((0, 0, math.radians(rol))).to_quaternion()).to_euler(); c.data.angle = math.radians(fov)


def ver(obs, v):
    for o in obs: o.hide_render = not v; o.hide_viewport = False


def arbol(o): return [o] + list(o.children_recursive)


def suave(t, a, b): k = min(1, max(0, (t - a) / (b - a))); return k * k * (3 - 2 * k)
def mez(a, b, k): return a + (b - a) * k
def salto(t, a, d=.25): k = (t - a) / d; return 0 if k <= 0 else 1 - math.exp(-4.5 * k) * math.cos(5 * k)


class Tubo:
    """manga, cuello o cable: tubo que sigue una curva y se recalcula en cada fotograma"""
    def __init__(s, n, m, na=26, ns=20, tapas=True):
        s.na, s.ns = na, ns; fs = [(j * ns + i, j * ns + (i + 1) % ns, (j + 1) * ns + (i + 1) % ns, (j + 1) * ns + i) for j in range(na - 1) for i in range(ns)]
        if tapas: fs += [tuple(range(ns))[::-1], tuple((na - 1) * ns + i for i in range(ns))]
        s.o = malla(n, np.zeros((na * ns, 3)), fs, m)

    def pon(s, pts, radios, sec=(1, 1), ref=(0, 0, 1)):
        P = np.array([tuple(p) for p in pts], float); k = np.linspace(0, len(P) - 1, s.na); i = np.clip(k.astype(int), 0, len(P) - 2); f = (k - i)[:, None]
        g = lambda a: P[np.clip(a, 0, len(P) - 1)]; p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        Q = .5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)
        T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; n = np.array(ref, float); vs = []; R = np.interp(np.linspace(0, 1, s.na), np.linspace(0, 1, len(radios)), radios); an = np.linspace(0, 2 * np.pi, s.ns, endpoint=False)
        if abs(n @ T[0]) > .95: n = np.array((1., 0, 0))
        for q, t, r in zip(Q, T, R):
            n = n - t * (n @ t); n /= np.linalg.norm(n) + 1e-9; b = np.cross(t, n); vs.append(q + r * (np.cos(an)[:, None] * n * sec[0] + np.sin(an)[:, None] * b * sec[1]))
        s.o.data.vertices.foreach_set('co', np.concatenate(vs).astype(np.float32).ravel()); s.o.data.update()


class Mano:
    def __init__(s, n, lado, piel):
        s.lado = lado; s.o = vacio(n); s.de = []
        # ejes propios: X = pulgar, Y = dedos, Z = dorso (la palma mira a -Z)
        esf(n + 'palma', (0, .045, 0), (.04, .05, .022), piel, s.o, 18)
        for i, (x, l) in enumerate(((.027, .052), (.009, .058), (-.010, .054), (-.028, .043))):
            a = vacio(f'{n}d{i}', s.o, (x, .082, 0)); esf(n + 'f1', (0, l * .32, 0), (.0135, l * .58, .0135), piel, a, 12); b = vacio(f'{n}e{i}', a, (0, l * .62, 0)); esf(n + 'f2', (0, l * .30, 0), (.0128, l * .56, .0128), piel, b, 12); s.de.append((a, b))
        s.pu = vacio(n + 'p', s.o, (.028, .022, -.004)); esf(n + 'p1', (.012, .024, 0), (.0135, .034, .0135), piel, s.pu, 12)

    def pon(s, p, dedos, palma, cierre=.25, pulgar=0):
        f = V(dedos).normalized(); q = V(palma); q = (q - f * q.dot(f)); q = q.normalized() if q.length > 1e-4 else f.orthogonal().normalized()
        th = f.cross(q) if s.lado == 'R' else q.cross(f)
        M = Matrix((th, f, -q)).transposed(); esp = M.determinant() < 0  # la izquierda es el reflejo de la derecha
        s.o.matrix_world = Matrix.Translation(p) @ M.to_4x4()
        for a, b in s.de: a.rotation_euler.x = -1.25 * cierre - .08; b.rotation_euler.x = -1.6 * cierre - .12
        s.pu.rotation_euler = (-.7 * cierre, 0, -.62 + .5 * cierre + pulgar); return esp


class Rey:
    """Mira hacia -Y. Su derecha es -X."""
    H = 1.0

    def __init__(s, n, piel, pelo, ropa, capa, oro=(1, .62, .18), tipo='corona', gema=(.8, .02, .05), barba='larga', forro=None, joven=False, esc=1., gordo=1., pelaje=False):
        s.esc = esc; s.n = n; P = lambda k, *a, **kw: mat(n + k, *a, **kw)
        pi = P('piel', piel, .45, sss=.12, coat=.05); cl = P('ropa', ropa, .8, sheen=.6, bump=.25, esc=90); ca = P('capa', capa, .85, sheen=.8, bump=.2, esc=70); pe = P('pelo', pelo, .75, bump=.6, esc=60)
        au = P('oro', oro, .22, me=1); bl = mat('armiño', (.86, .82, .76), .95, sheen=.5, bump=.9, esc=55); ne = mat('negro', (.012, .012, .014), .25, coat=.6); au = bl if pelaje else au; ge = P('gema', gema, .08, coat=1, em=.25); oj = mat('ojo', (.92, .92, .9), .18, coat=1); bo = mat('boca', (.10, .012, .012), .6)
        labio = P('labio', tuple(c * .72 for c in piel), .5)
        s.r = vacio(n); s.r.scale = (esc,) * 3; s.t = vacio(n + 'T', s.r, (0, 0, .42)); s.c = vacio(n + 'C', s.t, (0, 0, .57))
        # túnica: la falda queda en el suelo y el torso se inclina
        per = [(.30, .035), (.315, .05), (.30, .12), (.275, .24), (.25, .36), (.232, .46), (.235, .54), (.235, .64), (.225, .74), (.200, .83), (.150, .91), (.085, .965)]
        pl = lambda t, z: 1 + .055 * math.sin(11 * t) * max(0, 1 - z / .5) + .02 * math.sin(5 * t + 1) * max(0, 1 - z / .5)
        den = []
        for (r0, z0), (r1, z1) in zip(per, per[1:]): den += [(mez(r0, r1, k / 4), mez(z0, z1, k / 4)) for k in range(4)]
        den.append(per[-1]); s.tun = torno(n + 'tunica', den, cl, s.r, 72, pl); s.tun.scale = (gordo, .86 * gordo, 1)
        s.tr = [torno(n + 'orla', [(.318, .035), (.326, .045), (.318, .10), (.306, .115)], au, s.r, 72, pl)]
        s.tr[0].scale = (gordo, .86 * gordo, 1); s.def_ = [(s.tun, s._co(s.tun))]
        s.faja = aro(n + 'faja', (0, 0, 0), .228, .026, P('faja', gema, .7, sheen=.5), s.r); s.faja.data.transform(Matrix.Diagonal((1, .87, 1.5, 1)) ); s.faja.data.transform(Matrix.Diagonal((gordo, gordo, 1, 1))); s.faja.data.transform(Matrix.Translation((0, 0, .50))); s.def_.append((s.faja, s._co(s.faja)))
        s.fr = malla(n + 'frente', [], [], None, s.r)
        vs = []; fs = []
        for k in range(30):
            z = mez(.06, .92, k / 29); rr = np.interp(z, [p[1] for p in per], [p[0] for p in per]) * .86 * gordo * pl(-math.pi / 2, z) + .007
            vs += [(-.028, -rr + .003, z), (0, -rr - .003, z), (.028, -rr + .003, z)]
            if k: a = 3 * k; fs += [(a - 3, a - 2, a + 1, a), (a - 2, a - 1, a + 2, a + 1)]
        bpy.data.objects.remove(s.fr); s.fr = malla(n + 'frente', vs, fs, au, s.r); s.def_.append((s.fr, s._co(s.fr)))
        # capa y cuello
        pc = [(.44, .03), (.42, .10), (.38, .25), (.335, .45), (.30, .62), (.275, .76), (.235, .86), (.17, .925), (.11, .96)]; dc = []
        for (r0, z0), (r1, z1) in zip(pc, pc[1:]): dc += [(mez(r0, r1, k / 4), mez(z0, z1, k / 4)) for k in range(4)]
        dc.append(pc[-1]); s.capa = torno(n + 'capa', dc, ca, s.r, 60, lambda t, z: 1 + .05 * math.sin(13 * t) * max(.12, 1 - z / .8), (math.radians(-22), math.radians(202)), .014); s.capa.scale = (.98 * gordo, .86 * gordo, 1); s.def_.append((s.capa, s._co(s.capa)))
        cu = fundir(n + 'cuello', [((.165 * math.cos(a), .135 * math.sin(a) - .005, .925 + .02 * math.sin(a)), (.058, .058, .042)) for a in np.linspace(0, 2 * math.pi, 15)[:-1]], bl, s.t, .012, 4, .004, 40); cu.location = (0, 0, -.42)
        # cabeza
        c = s.c; esf(n + 'cab', (0, 0, .145), (.150, .142, .165), pi, c, 40)
        for x in (-1, 1): esf(n + 'oreja', (x * .150, .01, .14), (.022, .03, .04), pi, c, 16)
        esf(n + 'nariz', (0, -.155, .125), (.034, .036, .032) if not joven else (.036, .032, .027), pi, c, 20)
        for x in (-1, 1): esf(n + 'mejilla', (x * .074, -.106, .106), (.038, .030, .030), pi, c, 18)
        s.oj = []; s.par = []; s.ce = []
        for x in (-1, 1):
            e = vacio(n + f'ojo{x}', c, (x * .056, -.112, .172)); esf(n + 'gl', (0, 0, 0), (.036, .034, .040), oj, e, 24); q = vacio(n + f'pup{x}', e); esf(n + 'iris', (0, -.0245, 0), (.0195, .0125, .0215), mat(n + 'iris', (.09, .045, .02), .2, coat=1), q, 18); esf(n + 'pu', (0, -.0335, 0), (.0115, .006, .013), ne, q, 14); esf(n + 'br', (.007, -.0385, .009), (.0036, .002, .004), mat('brillo', (1, 1, 1), .2, em=2.2), q, 8); s.oj.append(q)
            pa = vacio(n + f'par{x}', e); o = torno(n + 'parp', [(.0405 * math.cos(a), .0435 * math.sin(a)) for a in np.linspace(0, math.pi / 2, 9)], pi, pa, 24); o.scale = (1, .97, 1); s.par.append(pa)
            w = vacio(n + f'ceja{x}', c, (x * .058, -.137, .232)); s.ce.append(w); fundir(n + 'ceja', [((x * k * .034, abs(k) * .010 + .004 * k * k, -.009 * k * k), (.017, .010, .0105)) for k in (-1, -.5, 0, .5, 1)], pe, w, .004, 4)
        # barba (se mueve al hablar), bigote y pelo
        s.ba = vacio(n + 'barba', c, (0, -.02, .10))
        if barba == 'larga': bb = [((0, -.095, -.045), (.075, .05, .05)), ((-.07, -.07, -.02), (.05, .055, .065)), ((.07, -.07, -.02), (.05, .055, .065)), ((0, -.10, -.11), (.08, .05, .07)), ((0, -.105, -.175), (.055, .04, .06)), ((0, -.105, -.225), (.028, .025, .04)), ((-.115, -.02, .03), (.032, .05, .06)), ((.115, -.02, .03), (.032, .05, .06))]
        elif barba == 'media': bb = [((0, -.095, -.045), (.075, .048, .045)), ((-.07, -.07, -.02), (.05, .055, .06)), ((.07, -.07, -.02), (.05, .055, .06)), ((0, -.10, -.09), (.062, .042, .05)), ((-.115, -.02, .03), (.030, .05, .06)), ((.115, -.02, .03), (.030, .05, .06))]
        elif barba == 'no': bb = [((0, -.068, -.036), (.062, .050, .034)), ((0, -.092, -.040), (.032, .030, .024))]
        else: bb = [((0, -.095, -.052), (.058, .040, .032)), ((-.068, -.068, -.03), (.044, .046, .042)), ((.068, -.068, -.03), (.044, .046, .042)), ((-.118, -.025, .02), (.022, .04, .055)), ((.118, -.025, .02), (.022, .04, .055))]
        fundir(n + 'barbam', bb if barba != 'no' else [((x, y, z - .02), t) for (x, y, z), t in bb], pe if barba != 'no' else pi, s.ba, .008, 5, 0 if barba == 'no' else .0035 if barba != 'corta' else .001, 34)
        s.bo = esf(n + 'boca', (0, -.133, .078), (.036, .018, .013), bo, c, 20); s.le = esf(n + 'lengua', (0, -.137, .070), (.02, .012, .006), mat('lengua', (.55, .10, .10), .4), c, 14)
        for x in (-1, 1) if barba != 'no' else (): fundir(n + 'bigote', [((x * (.012 + .068 * k), -.158 + .034 * k * k, .100 - .010 * math.sin(k * 3) - (.022 if barba == 'larga' else .008) * k * k), (.021 * (1 - .55 * k), .015, .0145 * (1 - .5 * k))) for k in np.linspace(0, 1, 7)], pe, c, .004, 4)
        fundir(n + 'pelom', [((0, .035, .165), (.158, .135, .158)), ((-.105, .05, .06), (.052, .07, .075)), ((.105, .05, .06), (.052, .07, .075)), ((0, .09, .05), (.10, .06, .075))], pe, c, .011, 5, .003 if tipo != 'turbante' else 0, 40)
        co = vacio(n + 'corona', c, (0, .012, .278 if tipo in ('turbante', 'elfo') else .258)); co.rotation_euler.x = math.radians(-5); s.co = co
        def corona(R, h, z=0, k=8):
            vs = []; fs = []; N = k * 8
            for i in range(N + 1):
                a = 2 * math.pi * i / N; f = abs(((i / 8) % 1) - .5) * 2; al = h * (.42 + .58 * f ** 1.4); vs += [(R * math.cos(a), R * math.sin(a), z), (R * 1.04 * math.cos(a), R * 1.04 * math.sin(a), z + h * .35), (R * (1.05 + .10 * al / h) * math.cos(a), R * (1.05 + .10 * al / h) * math.sin(a), z + al)]
                if i: q = 3 * i; fs += [(q - 3, q, q + 1, q - 2), (q - 2, q + 1, q + 2, q - 1)]
            o = malla(n + 'cor', vs, fs, au, co); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .009
            aro(n + 'corb', (0, 0, z + .006), R + .003, .0095, au, co)
            for i in range(k): a = 2 * math.pi * i / k; esf(n + 'corp', (R * 1.15 * math.cos(a), R * 1.15 * math.sin(a), z + h + .008), .0125, au, co, 12); b = a + math.pi / k; esf(n + 'corg', (R * 1.045 * math.cos(b), R * 1.045 * math.sin(b), z + h * .22), (.012, .012, .014), ge, co, 12)
        if tipo == 'corona': corona(.142, .125); esf(n + 'gorro', (0, 0, .03), (.132, .132, .085), ca, co, 28)
        elif tipo == 'turbante':
            for i, (R, r, z) in enumerate(((.128, .040, -.012), (.122, .042, .030), (.095, .042, .070))): o = aro(n + 'tur', (0, 0, z), R, r, mat(n + 'turb', (.88, .80, .62), .85, sheen=.5, bump=.3, esc=80), co, (math.radians(7 * (-1) ** i), math.radians(5 * (-1) ** i), 0))
            esf(n + 'turt', (0, 0, .085), (.09, .09, .05), mat(n + 'turb', (1, 1, 1)), co); corona(.105, .085, .095, 7); esf(n + 'joya', (0, -.172, .035), (.022, .012, .028), ge, co, 18); aro(n + 'joyar', (0, -.168, .035), .025, .005, au, co, (math.pi / 2, 0, 0), 20)
        elif tipo == 'noel':
            aro(n + 'gb', (0, 0, -.01), .145, .036, bl, co); s.gorro = Tubo(n + 'gorro', ca, 20, 24); s.gorro.o.parent = co; s.gorro.pon([(0, 0, 0), (0, .01, .09), (.05, .03, .17), (.13, .04, .17), (.19, .04, .10)], [.140, .125, .08, .05, .03]); esf(n + 'pom', (.2, .04, .075), .038, bl, co)
        elif tipo == 'elfo':
            aro(n + 'gb', (0, 0, -.012), .140, .030, P('banda', (.80, .04, .05), .8, sheen=.6), co); g_ = Tubo(n + 'gorro', ca, 24, 24); g_.o.parent = co; g_.pon([(0, 0, 0), (0, .01, .10), (-.02, .04, .22), (-.09, .07, .32), (-.17, .06, .30)], [.138, .118, .075, .045, .016]); esf(n + 'cas', (-.185, .055, .275), .032, mat('cascabel', (1, .62, .18), .2, me=1), co, 18)
            for x in (-1, 1): o = torno(n + 'orejap', [(.001, .0), (.030, .02), (.036, .06), (.022, .12), (.001, .175)], pi, c, 18); o.scale = (1, .45, 1); o.location = (x * .135, .015, .135); o.rotation_euler = (0, x * 1.15, 0)
        # pies, mangas y manos
        s.pie = [esf(n + 'pie', (0, 0, 0), (.062, .105, .048), P('zap', tuple(v * .5 for v in capa), .5, coat=.3), None, 20) for _ in 'LR']
        s.man = {k: Tubo(n + 'manga' + k, cl, 26, 24) for k in 'LR'}; s.puno = {k: aro(n + 'puno' + k, (0, 0, 0), .060, .019, au) for k in 'LR'}; s.ma = {k: Mano(n + 'mano' + k, k, pi) for k in 'LR'}
        s.todo = arbol(s.r) + s.pie + [x.o for x in s.man.values()] + list(s.puno.values()) + [q for k in 'LR' for q in arbol(s.ma[k].o)]

    def _co(s, o): c = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', c); return c.reshape(-1, 3).copy()

    def pon(s, loc=(0, 0, 0), giro=0, incl=0, lad=0, cab=(0, 0, 0), L=None, R=None, boca=0, parp=0, cejas=(0, 0), ojos=(0, 0), paso=None, tw=0, cierra=(.25, .25), palma=(None, None), corona=0):
        """L/R: punto del mundo para la muñeca (None = brazo caído). cab=(inclina, gira, ladea). ojos=(gira, sube). cejas=(sube, enfado)"""
        g = math.radians; E_ = s.esc; bo = 0 if paso is None else .022 * abs(math.sin(paso)); s.r.location = V(loc) + V((0, 0, bo)); s.r.rotation_euler = (0, 0 if paso is None else g(2.2 * math.sin(paso)), g(giro)); s.t.rotation_euler = (g(incl), g(lad), g(tw))
        s.c.rotation_euler = (g(cab[0]), g(cab[2]), g(cab[1])); M = Euler((g(incl), g(lad), g(tw))).to_matrix()
        # la túnica y la capa siguen al torso
        for o, co in s.def_:
            z = co[:, 2]; k = np.clip((z - .22) / .34, 0, 1); k = (k * k * (3 - 2 * k))[:, None]; sc = np.array(o.scale); w = co * sc - np.array((0, 0, .42)); q = w @ np.array(M).T; n = (w * (1 - k) + q * k) + np.array((0, 0, .42))
            if paso is not None: n[:, 1] += .035 * np.sin(paso + n[:, 0] * 4) * np.clip(1 - z / .5, 0, 1)
            o.data.vertices.foreach_set('co', (n / sc).astype(np.float32).ravel()); o.data.update()
        for q in s.oj: q.rotation_euler = (g(-ojos[1]), 0, g(ojos[0]))
        for q in s.par: q.rotation_euler.x = g(mez(-26, 62, parp))
        for x, q in zip((-1, 1), s.ce): q.location.z = .232 + .022 * cejas[0]; q.rotation_euler = (0, g(-x * 24 * cejas[1] + x * 6 * cejas[0]), 0)
        s.ba.rotation_euler.x = g(13 * boca); s.ba.location.z = .10 - .012 * boca; s.bo.scale = (1 - .18 * boca, 1, .35 + 2.0 * boca); s.bo.location.z = .078 - .012 * boca; s.le.location.z = .070 - .022 * boca; s.co.rotation_euler = (g(-5 + corona), g(corona * .8), 0)
        bpy.context.view_layer.update(); W = s.r.matrix_world; WT = s.t.matrix_world; R3 = WT.to_3x3()
        for i, x in enumerate((1, -1)):
            f = 0 if paso is None else math.sin(paso + (0 if x > 0 else math.pi)); s.pie[i].scale = (E_,) * 3; s.pie[i].location = W @ V((x * .11, -.235 - .13 * f, .042 + (0 if paso is None else .05 * max(0, math.cos(paso + (0 if x > 0 else math.pi)))) - bo)); s.pie[i].rotation_euler = (0, 0, g(giro + x * 9))
        for i, (k, x, p) in enumerate((('L', 1, L), ('R', -1, R))):
            h = WT @ V((x * .185, .0, .415)); br = 0 if paso is None or p is not None else .10 * math.sin(paso + (math.pi if x > 0 else 0))
            w = V(p) if p is not None else W.to_3x3() @ V((x * .335, -.05 + br, 0)) + V((W.translation.x, W.translation.y, 0)) + V((0, 0, W.translation.z + .47 * E_))
            a, b = .30 * E_, .27 * E_; d = w - h; D = d.length; mx = (a + b) * .985
            if D > mx: w = h + d * (mx / D); d = w - h; D = mx
            D = max(D, .10 * E_); u = d.normalized(); po = R3 @ V((x * .75, .55, -.85)); po = (po - u * po.dot(u)); po = po.normalized() if po.length > 1e-3 else R3 @ V((x, 0, 0))
            ca = max(-1, min(1, (a * a + D * D - b * b) / (2 * a * D))); codo = h + u * (a * ca) + po * (a * math.sqrt(1 - ca * ca)); an = (w - codo).normalized()
            den = WT @ V((x * .10, 0, .40)); s.man[k].pon([den, h, (h + codo) / 2 + po * .012 * E_, codo, (codo + w) / 2, w], [v * E_ for v in (.070, .082, .072, .064, .062, .062)], ref=tuple(R3 @ V((0, -1, 0))))
            s.puno[k].matrix_world = Matrix.Translation(w - an * .004) @ an.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Scale(E_, 4)
            pa = V(palma[i]) if palma[i] is not None else (R3 @ V((-x, 0, 0)) if abs(an.dot(R3 @ V((x, 0, 0)))) < .8 else V((0, 0, -1)))
            s.ma[k].pon(w + an * .008 * E_, an, pa, cierra[i])
            if E_ != 1: s.ma[k].o.matrix_world = s.ma[k].o.matrix_world @ Matrix.Scale(E_, 4)
        return s


class Camello:
    """Mira hacia -Y. Un dromedario con mucha pachorra."""
    def __init__(s, n='cam', col=(.50, .30, .14)):
        pi = mat(n + 'pelo', col, .9, sheen=.7, bump=.5, esc=45); os = mat(n + 'osc', tuple(v * .45 for v in col), .9); cl = mat(n + 'hoc', tuple(min(1, v * 1.35) for v in col), .8, sss=.05); ne = mat('negro', (.012, .012, .014), .25, coat=.6)
        s.r = vacio(n); fundir(n + 'cuerpo', [((0, .0, 1.12), (.33, .62, .34)), ((0, .05, 1.48), (.20, .28, .26)), ((0, .08, 1.68), (.10, .15, .12)), ((0, -.55, 1.12), (.22, .24, .27)), ((0, .55, 1.10), (.25, .22, .28))] + [((x * .19, y, .86), (.115, .15, .24)) for x in (-1, 1) for y in (-.46, .5)], pi, s.r, .03, 8)
        s.pa = []; s.oj = []; s.par = []; s.ore = []
        for x in (-1, 1):
            for y in (-.46, .5):
                a = vacio(n + 'pata', s.r, (x * .19, y, .80)); cil(n + 'p1', (0, 0, .1), (0, .01, -.38), .085, pi, a, .055); esf(n + 'rod', (0, 0, -.38), (.066, .07, .066), pi, a); cil(n + 'p2', (0, 0, -.38), (0, 0, -.74), .048, pi, a, .043); esf(n + 'pez', (0, -.02, -.755), (.085, .105, .048), os, a); s.pa.append(a)
        s.cu = Tubo(n + 'cuello', pi, 30, 26); s.cu.o.parent = s.r
        c = s.c = vacio(n + 'C', s.r, (0, -1.05, 1.95)); fundir(n + 'cabm', [((0, 0, 0), (.135, .17, .135)), ((0, -.20, -.045), (.095, .15, .085)), ((0, -.33, -.06), (.088, .085, .075)), ((0, .08, .04), (.11, .10, .11))], pi, c, .013, 7); esf(n + 'flequillo', (0, .06, .13), (.09, .08, .05), os, c)
        s.mo = vacio(n + 'M', c, (0, -.12, -.09)); fundir(n + 'mand', [((0, -.08, -.02), (.065, .13, .042)), ((0, -.19, -.018), (.072, .06, .042))], cl, s.mo, .010, 6)
        fundir(n + 'morro', [((-.045, -.375, -.068), (.052, .05, .056)), ((.045, -.375, -.068), (.052, .05, .056))], cl, c, .008, 5)
        for x in (-1, 1):
            esf(n + 'nar', (x * .034, -.415, -.028), (.013, .010, .007), ne, c, 12).rotation_euler = (0, x * .6, 0); e = vacio(n + 'e', c, (x * .112, -.075, .045)); esf(n + 'gl', (0, 0, 0), (.040, .046, .046), mat('ojo', (1, 1, 1)), e, 24); q = vacio(n + f'pup{x}', e); esf(n + 'iris', (x * .016, -.022, 0), (.028, .028, .030), mat(n + 'iris', (.05, .022, .01), .15, coat=1), q, 20)
            esf(n + 'br', (x * .028, -.046, .012), (.006, .005, .006), mat('brillo', (1, 1, 1), .2, em=2.2), q, 8); s.oj.append(q)
            p = vacio(n + 'par', e); p.scale = (1.10,) * 3; o = torno(n + 'parp', [(.0475 * math.cos(a), .052 * math.sin(a)) for a in np.linspace(0, math.pi / 2, 9)], pi, p, 24); s.par.append(p)
            for k in range(6): a = math.radians(200 + k * 28) if x < 0 else math.radians(340 - k * 28); cil(n + 'pest', (.046 * math.cos(a), .046 * math.sin(a), .004), (.078 * math.cos(a), .078 * math.sin(a), .012), .0035, ne, p, .001, 6)
            o = esf(n + 'orej', (x * .125, .10, .115), (.032, .026, .068), pi, c, 16); o.rotation_euler = (0, x * .8, 0); s.ore.append(o)
        # silla con borlas
        t = mat(n + 'manta', (.55, .03, .06), .85, sheen=.7, bump=.3); au = mat('orocam', (1, .62, .18), .25, me=1); m = torno(n + 'mantam', [(.36, -.62), (.372, -.35), (.366, 0), (.372, .35), (.36, .62)], t, s.r, 40, None, (math.radians(-8), math.radians(188)), .015); m.rotation_euler.x = math.pi / 2; m.scale = (1, 1.42, .55); m.location = (0, .05, 1.10); m.rotation_euler = (math.radians(90), 0, 0)
        s.ma = m; s.todo = arbol(s.r)

    def pon(s, loc=(0, 0, 0), giro=0, cab=(0, 0, 0), mast=0, cuello=(0, 0), parp=.35, ojos=(0, 0), orej=0, paso=None, boca=0):
        g = math.radians; s.r.location = loc; s.r.rotation_euler = (0, 0, g(giro)); p = V((cuello[0], -1.02, 1.92 + cuello[1])); s.c.location = p; s.c.rotation_euler = (g(cab[0]), g(cab[2]), g(cab[1])); R = Euler((g(cab[0]), g(cab[2]), g(cab[1]))).to_matrix()
        s.cu.pon([(0, -.42, 1.12), (0, -.74, 1.08), (cuello[0] * .5, -.93, 1.38 + cuello[1] * .5), p + R @ V((0, .10, -.10)), p + R @ V((0, .02, .0))], [.24, .185, .125, .115, .10], ref=(1, 0, 0))
        s.mo.location = (.026 * math.sin(mast), -.12, -.09 - .010 * (1 + math.cos(mast)) * (mast != 0)); s.mo.rotation_euler = (g(3 + 18 * boca), 0, g(7 * math.sin(mast)))
        for q in s.par: q.rotation_euler.x = g(mez(-30, 58, parp))
        for q in s.oj: q.rotation_euler = (g(-ojos[1]), 0, g(ojos[0]))
        for x, q in zip((-1, 1), s.ore): q.rotation_euler = (0, x * (.8 + orej), 0)
        for i, a in enumerate(s.pa): a.rotation_euler.x = 0 if paso is None else .35 * math.sin(paso + (0, 2.2, 3.1, 5.3)[i])


def trio():
    return (Rey('melchor', (.78, .50, .37), (.80, .78, .74), (.16, .045, .30), (.42, .02, .06), gema=(.75, .02, .06)),
            Rey('gaspar', (.76, .46, .32), (.30, .10, .03), (.03, .19, .10), (.05, .11, .32), oro=(1, .58, .20), gema=(.02, .45, .20), barba='media'),
            Rey('baltasar', (.165, .075, .042), (.012, .010, .010), (.60, .24, .02), (.02, .23, .27), tipo='turbante', gema=(.02, .22, .75), barba='corta', joven=True))


def boca_de(env, t):
    """apertura de la boca según el volumen de su voz (env: 100 valores por segundo)"""
    i = int(t * 100); return float(env[i]) if 0 <= i < len(env) else 0.


def parpadeo(t, f=0): k = (t * .37 + f) % 1; return math.sin(k / .045 * math.pi) if k < .045 else 0


def motor(esc, mu, hil):
    r = S.render; r.engine = 'CYCLES'; c = S.cycles; c.samples = mu; c.use_adaptive_sampling = True; c.adaptive_threshold = .05; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_prefilter = 'FAST'; c.max_bounces = 5; c.diffuse_bounces = 3; c.glossy_bounces = 2; c.transmission_bounces = 4
    c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, esc; r.threads_mode = 'FIXED'; r.threads = hil; r.use_persistent_data = True; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95; S.view_settings.view_transform = 'AgX'


def recuadros(d):
    """{nombre: objetos} -> cajas en pantalla (0-1)"""
    from bpy_extras.object_utils import world_to_camera_view as w2c
    sal = {}
    for k, obs in d.items():
        q = [w2c(S, S.camera, p) for p in obs]; q = [(p.x, 1 - p.y) for p in q if p.z > .05]
        if q: xs, ys = zip(*q); sal[k] = [round(float(v), 4) for v in (min(xs), min(ys), max(xs), max(ys))]
    return sal


def puntos_rey(r): W = r.r.matrix_world; q = r.c.matrix_world; return [W @ V((x, y, z)) for x in (-.33, .33) for y in (-.28, .28) for z in (0, .9)] + [q @ V((x, 0, z)) for x in (-.17, .17) for z in (0, .40)]


def dibuja(aplica, cajas, arg):
    """arg: <salida> <escala%> <muestras> <hilos> f1,f2 | a:b:paso:resto/n"""
    import os, json, time
    sal, esc, mu, hil, q = arg; motor(int(esc), int(mu), int(hil)); os.makedirs(sal, exist_ok=True)
    if ':' in q: a, b, p, rn = q.split(':'); re, n = map(int, rn.split('/')); fs = list(range(int(a), int(b), int(p)))[re::n]
    else: fs = [int(x) for x in q.split(',')]
    for f in fs:
        t0 = time.time(); aplica(f / FPS); bpy.context.view_layer.update(); json.dump(cajas(), open(f'{sal}/{f:04d}.json', 'w')); S.render.filepath = f'{sal}/{f:04d}.jpg'; bpy.ops.render.render(write_still=True); print('INFO', f, round(time.time() - t0, 1), flush=True)
