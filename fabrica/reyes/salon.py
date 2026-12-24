"""Decorado reutilizable: el salón con árbol, sofá y ventana."""
from types import SimpleNamespace
from nucleo import *
import nucleo as N


def salon():
    neg = mat('negro', (.012, .012, .014), .25, coat=.6); lat = mat('laton', (1, .66, .28), .25, me=1); bla = mat('loza', (.86, .85, .82), .3, coat=.3); mad = mat('mad', (.34, .17, .075), .45, bump=.15, esc=12, coat=.2); acero = mat('acero', (.62, .64, .68), .25, me=1)
    pared = mat('pared', (.46, .20, .13), .9, bump=.1, esc=30); suelo = mat('suelo', (.30, .17, .085), .45, bump=.1, esc=8, coat=.2)
    caja('suelo', (0, 1, -.05), (8, 8, .1), suelo, bis=0)
    for i in range(-16, 17): caja('junta', (i * .24, 1, .001), (.006, 8, .002), mat('junta', (.06, .03, .015), .9), bis=0)
    WX, WZ, YW = -.24, 1.46, 2.5   # ventana
    caja('p1', (WX - 1.85, YW, 1.5), (2.6, .2, 3), pared, bis=0); caja('p2', (WX + 2.6, YW, 1.5), (4.1, .2, 3), pared, bis=0); caja('p3', (WX, YW + .004, .5), (1.1, .2, 1.04), pared, bis=0); caja('p4', (WX, YW + .004, 2.45), (1.1, .2, 1.18), pared, bis=0); caja('pi', (-3.2, 1, 1.5), (.2, 5, 3), pared, bis=0); caja('pd', (3.2, 1, 1.5), (.2, 5, 3), pared, bis=0); caja('rod', (0, 2.38, .08), (6.4, .04, .16), bla, bis=.01)
    for z in (1.02, 1.88): caja('mv', (WX, 2.42, z), (1.14, .16, .05), bla)
    for x in (WX - .53, WX + .53): caja('mv', (x, 2.42, 1.45), (.05, .16, .88), bla)
    co = mat('cortina', (.10, .22, .24), .9, sheen=.5, bump=.2)
    for x in (WX - .72, WX + .72): o = torno('cort', [(.13, .55), (.12, 1.2), (.13, 2.05)], co, None, 48, lambda t, z: 1 + .22 * math.sin(9 * t)); o.location = (x, 2.32, 0); o.scale = (1.15, .45, 1)
    cil('barra', (WX - .95, 2.30, 2.08), (WX + .95, 2.30, 2.08), .014, lat)
    caja('noche', (WX, 7, 2), (9, .05, 7), mat('noche', (.02, .045, .14), 1, em=1.1), bis=0); esf('luna', (.1, 6.8, 2.5), .2, mat('luna', (1, .93, .75), 1, em=5))
    for i in range(26): esf('est', (-3 + (i * 1.37) % 6, 6.9, 1.4 + (i * .83) % 2.4), .012 + .008 * (i % 3), mat('est', (1, .95, .8), 1, em=9), seg=8)
    # alfombra, sofá, lámpara y cuadros
    cil('alf', (0, .25, .0), (0, .25, .018), 1.45, mat('alf', (.62, .55, .42), .95, sheen=.6, bump=.8, esc=80), seg=64); aro('alfo', (0, .25, .016), 1.36, .022, mat('alfo', (.55, .10, .07), .95), seg=64)
    so = mat('sofa', (.05, .16, .19), .85, sheen=.8, bump=.25, esc=90)
    for c, s_ in (((1.45, 1.95, .30), (1.5, .75, .36)), ((1.45, 2.22, .66), (1.5, .26, .62)), ((.66, 1.95, .46), (.22, .78, .52)), ((2.24, 1.95, .46), (.22, .78, .52))): caja('sofa', c, s_, so, bis=.09)
    for x in (1.12, 1.78): caja('coj', (x, 1.90, .52), (.64, .60, .16), so, bis=.07)
    o = caja('cojin', (1.95, 1.98, .74), (.34, .13, .34), mat('coj', (.80, .48, .10), .9, sheen=.6), bis=.06); o.rotation_euler = (-.3, .25, 0)
    for x, z, w, h, c in ((1.18, 1.62, .34, .44, (.75, .45, .15)), (1.62, 1.70, .30, .30, (.12, .30, .32)), (2.02, 1.60, .32, .42, (.55, .12, .08))): caja('cu', (x, 2.385, z), (w, .03, h), mad, bis=.006); caja('cu2', (x, 2.368, z), (w - .06, .01, h - .06), bla, bis=0); esf('cu3', (x, 2.36, z), (w * .22, .004, h * .24), mat(f'cu{x}', c, .8))
    # árbol con luces y regalos
    pin = mat('pino', (.018, .085, .035), .9, bump=.6, esc=40); AX, AY = -1.02, 1.72; cil('tro', (AX, AY, 0), (AX, AY, .3), .06, mad); cols = [(1, .10, .05), (1, .62, .12), (.12, .9, .25), (.15, .35, 1)]; lz = [mat(f'lz{i}', c, .4, em=9) for i, c in enumerate(cols)]
    for i in range(6): o = torno('rama', [(.60 * (1 - i / 6.6), 0), (.50 * (1 - i / 6.6), .06), (.10, .38)], pin, None, 60, lambda t, z: 1 + .10 * math.sin(15 * t + i) * (z < .1)); o.location = (AX, AY, .24 + i * .27)
    for i in range(60): u = i / 60; a = u * 44; r = .60 * (1 - u * .95); esf('lz', (AX + r * math.cos(a), AY + r * math.sin(a), .27 + u * 1.70), .024, lz[i % 4], seg=10)
    for i in range(18): u = i / 18; a = u * 31 + 1; r = .57 * (1 - u * .95); esf('bola', (AX + r * math.cos(a), AY + r * math.sin(a), .24 + u * 1.6), .045, [lat, mat('br', (.7, .03, .04), .15, me=.6, coat=1), bla][i % 3], seg=16)
    esf('estr', (AX, AY, 2.1), .075, mat('estr', (1, .78, .25), .3, em=12))
    for x, y, w, h, c, c2 in ((-1.36, .98, .36, .26, (.65, .05, .06), (1, .75, .3)), (-1.02, 1.02, .28, .34, (.06, .25, .42), (.85, .85, .85)), (-1.62, 1.30, .30, .18, (.10, .38, .16), (.8, .05, .05))): m_ = mat(f'reg{x}', c, .4, coat=.4); l_ = mat(f'laz{x}', c2, .4); caja('reg', (x, y, h / 2), (w, w, h), m_, bis=.012); caja('rl', (x, y, h / 2), (w + .006, .05, h + .006), l_, bis=.004); caja('rl', (x, y, h / 2), (.05, w + .006, h + .006), l_, bis=.004); [esf('lz2', (x + s * .05, y, h + .035), (.055, .03, .035), l_) for s in (-1, 1)]
    cil('lp', (.74, 2.12, 0), (.74, 2.12, 1.42), .014, lat); cil('lpb', (.74, 2.12, 0), (.74, 2.12, .03), .13, lat); pan = mat('pantl', (1, .78, .48), .8, em=2.6); torno('lpp', [(.20, 1.36), (.13, 1.64)], pan, vacio('lpv', None, (.74, 2.12, 0)), 32)
    luz('Lnoche', 'AREA', (WX, 2.9, 1.6), 30, (.35, .52, 1), 1.0, (-.3, 0, .6)); LC = luz('Lcam', 'AREA', (-1.2, -2.6, 2.6), 85, (1, .84, .68), 1.6, (0, .4, .6)); luz('Lpie', 'POINT', (.74, 2.02, 1.5), 42, (1, .66, .34), .15); luz('Larb', 'POINT', (AX + .6, 1.0, 1.0), 14, (1, .55, .25), .4); luz('Lrim', 'AREA', (1.9, 1.7, 2.1), 46, (1, .70, .42), .8, (0, .4, .8)); luz('Lsu', 'AREA', (.8, -1.6, 1.4), 10, (.6, .75, 1), 1.2, (0, 0, .3))
    return SimpleNamespace(**locals())


def de_dia(s):
    """la ventana pasa a mediodía"""
    m = bpy.data.materials['noche'].node_tree.nodes['Principled BSDF'].inputs; m['Base Color'].default_value = m['Emission Color'].default_value = (.42, .66, 1, 1); m['Emission Strength'].default_value = 1.0
    for o in N.C.objects:
        if o.name.startswith(('luna', 'est.')) or o.name == 'est': o.hide_render = True


def rotulo(s, tam, p, par, m, gi=0, ancho='CENTER'):
    """texto en relieve plano que mira a -Y"""
    c = bpy.data.curves.new('txt', 'FONT'); c.font = bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', check_existing=True); c.size = tam; c.align_x = ancho; c.align_y = 'CENTER'; c.body = s; c.materials.append(m); o = bpy.data.objects.new('txt', c); N.C.objects.link(o); o.parent = par; o.location = p; o.rotation_euler = (math.pi / 2, 0, gi); return o
