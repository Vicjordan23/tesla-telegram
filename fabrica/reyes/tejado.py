"""Decorado reutilizable: el tejado nevado con el trineo eléctrico, su pantalla y la nevada."""
from types import SimpleNamespace
from nucleo import *
from salon import rotulo
import nucleo as N


def tejado():
    rn = np.random.default_rng(6)
    nie = mat('nieve', (.80, .85, .93), .75, sss=.15, bump=.35, esc=14); neg = mat('negro', (.012, .012, .014), .25, coat=.6); oro = mat('orot', (1, .62, .18), .25, me=1); rojo = mat('rojot', (.60, .015, .025), .22, coat=1); bla = mat('bla', (.86, .86, .84), .3, coat=.4)
    # tejado plano nevado, murete, chimenea con humo y pueblo al fondo
    caja('tej', (0, 1.0, -.10), (9, 4.6, .2), nie, bis=.05); caja('mur', (0, 2.9, .16), (9, .3, .42), mat('ladr', (.26, .085, .05), .9, bump=.6, esc=22), bis=.02); fundir('murn', [((-4.4 + .55 * i, 2.9, .39), (.42, .20, .07 + .03 * (i % 3))) for i in range(17)], nie, None, .03, 5)
    caja('chi', (-1.55, 2.15, .60), (.62, .50, 1.2), bpy.data.materials['ladr'], bis=.02); caja('chi2', (-1.55, 2.15, 1.24), (.74, .62, .10), mat('hormi', (.30, .29, .29), .9), bis=.02); fundir('chin', [((-1.55 + .2 * a, 2.15 + .15 * b_, 1.31), (.22, .18, .07)) for a in (-1, 0, 1) for b_ in (-1, 1)], nie, None, .02, 6)
    for i in range(12): esf('monton', (-4 + .75 * i, 2.35 + .2 * (i % 3), .0), (.6, .35, .10 + .05 * (i % 4)), nie, seg=20)
    ven = mat('ventanas', (1, .66, .28), .6, em=5)
    for i in range(22):
        x = -7 + .66 * i; h = .3 + 1.0 * rn.random(); y = 9 + (i % 3) * 1.6; caja('casa', (x, y, h / 2 - 1.4), (.72, .8, h + 2.2), mat('casan', (.030, .045, .10), .9), bis=0); cil('tejc', (x, y, h - .3), (x, y, h + .22), .62, mat('tejn', (.36, .42, .58), .8), None, .02, 4)
        for k in range(3):
            if rn.random() < .7: caja('vent', (x + rn.uniform(-.2, .2), y - .42, h - .55 - .3 * k), (.09, .02, .12), ven, bis=0)
    esf('luna', (2.6, 17, 5.2), .85, mat('luna', (1, .95, .82), 1, em=3.4))
    for i in range(120): esf('est', (-11 + rn.random() * 22, 18, 2 + rn.random() * 12), .016 + .03 * rn.random() ** 3, mat('est', (.9, .94, 1), 1, em=9), seg=6)
    CO = [esf('copo', (0, 0, 0), .009 + .008 * rn.random(), mat('copo', (.95, .97, 1), .8, em=.5), seg=8) for _ in range(130)]; cq = rn.random((130, 4))
    # trineo eléctrico visto de lado, con pantalla en el salpicadero
    TR = vacio('trineo', None, (0, 0, 0)); pe_ = [(-.78, .28), (-.92, .62), (-.98, 1.02), (-.86, 1.10), (-.70, .92), (-.52, .70), (-.05, .56), (.40, .56), (.68, .70), (.80, .86), (.94, .84), (.93, .66), (.80, .42), (.60, .28)]
    def curva(q, k=5): q = q[-1:] + q + q[:2]; f = lambda a, b, c, d, t: .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3); return [tuple(f(*[q[i + j][n] for j in range(4)], t / k) for n in (0, 1)) for i in range(len(q) - 3) for t in range(k)]
    cu = curva(pe_); n_ = len(cu); led = mat('ledt', (.35, .85, 1), .4, em=6)
    for y in (-.40, .40):
        o = malla('costado', [(x, y + s_ * .025, z) for s_ in (-1, 1) for x, z in cu], [tuple(range(n_)), tuple(range(2 * n_ - 1, n_ - 1, -1))] + [(i, n_ + i, n_ + (i + 1) % n_, (i + 1) % n_) for i in range(n_)], rojo, TR, False); b_ = o.modifiers.new('b', 'BEVEL'); b_.width = .01; b_.segments = 2
        t_ = Tubo('ribete', oro, 90, 10); t_.o.parent = TR; t_.pon([(x, y + math.copysign(.03, y), z) for x, z in cu[8:62:3]], [.014]); q = Tubo('patin', oro, 60, 12); q.o.parent = TR; q.pon([(-1.0, y, .06), (-.6, y, .035), (.2, y, .035), (.8, y, .05), (1.10, y, .16), (1.18, y, .34), (1.05, y, .42), (.98, y, .33)], [.022])
        for x in (-.55, .1, .62): cil('pat', (x, y, .04), (x, y, .32), .016, oro, TR)
        t_ = Tubo('tled', led, 40, 8); t_.o.parent = TR; t_.pon([(-.72, y + math.copysign(.03, y), .40), (-.2, y + math.copysign(.034, y), .36), (.4, y + math.copysign(.034, y), .37), (.74, y + math.copysign(.03, y), .50)], [.010])
    caja('fondo', (-.05, 0, .32), (1.5, .78, .06), rojo, TR, .01); caja('resp', (-.80, 0, .66), (.10, .76, .66), rojo, TR, .04).rotation_euler.y = -.16; caja('fren', (.80, 0, .54), (.08, .76, .42), rojo, TR, .03).rotation_euler.y = .22; caja('asi', (-.40, 0, .42), (.60, .72, .14), mat('asiento', (.70, .68, .64), .6, sheen=.3), TR, .05)
    sa = mat('saco', (.33, .19, .085), .95, bump=1, esc=70); fundir('sacom', [((-1.25, .55, .30), (.36, .34, .34)), ((-1.22, .55, .62), (.26, .26, .20)), ((-1.20, .55, .84), (.11, .11, .11))], sa, None, .02, 6); aro('cuerda', (-1.20, .55, .78), .115, .016, oro)
    for i, (x, y, z, c, c2) in enumerate(((-1.0, .22, .11, (.05, .28, .55), (.85, .85, .85)), (-1.30, .10, .13, (.12, .42, .18), (1, .75, .2)), (-1.12, .12, .33, (.65, .05, .06), (1, .75, .3)))): m_ = mat(f'rg{i}', c, .4, coat=.4); l_ = mat(f'rl{i}', c2, .4); w = .24 if i < 2 else .19; caja('reg', (x, y, z), (w, w, w), m_, bis=.01, giro=12 * i); caja('rgl', (x, y, z), (w + .006, .04, w + .006), l_, bis=.003, giro=12 * i); caja('rgl', (x, y, z), (.04, w + .006, w + .006), l_, bis=.003, giro=12 * i)
    # pantalla: mira hacia -X y un poco a cámara
    PA = vacio('pantalla', None, (.56, -.02, 1.02)); caja('pm', (0, 0, 0), (.50, .022, .33), neg, PA, .012); fon = mat('pfon', (.010, .018, .035), .25, em=.6, coat=.6); caja('pf', (0, -.012, 0), (.47, .004, .30), fon, PA, .003); cil('pb', (0, .02, -.14), (.05, .05, -.46), .018, neg, PA); tw = mat('ptx', (1, 1, 1), .5, em=2.4); ta = mat('ptaz', (.30, .72, 1), .5, em=4); tr = mat('ptro', (1, .35, .22), .5, em=3.5)
    X1 = rotulo('', .034, (0, -.018, .105), PA, tw); X2 = rotulo('', .078, (0, -.018, .030), PA, tw); X3 = rotulo('', .026, (0, -.018, -.070), PA, tw); X4 = rotulo('', .022, (0, -.018, -.110), PA, tr); caja('ba0', (0, -.015, -.030), (.40, .003, .016), mat('barra0', (.10, .13, .18), .5, em=.4), PA, .001); BR = caja('ba1', (0, -.017, 0), (1, .003, .016), ta, PA, 0)
    VO = vacio('volante', None, (.42, -.02, .86)); aro('vo', (0, 0, 0), .135, .016, neg, VO, seg=40); cil('vo2', (-.13, 0, 0), (.13, 0, 0), .012, neg, VO); esf('vo3', (0, 0, 0), (.045, .045, .018), neg, VO); cil('voc', (0, 0, 0), (.0, 0, -.34), .020, neg, VO); VO.rotation_euler = (math.radians(24), math.radians(-16), 0)
    # taza de cacao del reno y nieve acumulada (45 minutos después)
    TZ = vacio('taza'); torno('tz', [(.001, 0), (.040, .002), (.044, .09), (.038, .088), (.034, .012), (.001, .010)], bla, TZ, 28); cil('tz2', (0, 0, .07), (0, 0, .074), .038, mat('cacao', (.13, .05, .02), .4), TZ); aro('tz3', (.055, 0, .045), .024, .007, bla, TZ, (math.pi / 2, 0, 0), 20); [esf('nub', (.016 * math.cos(a), .016 * math.sin(a), .080), .012, nie, TZ, 10) for a in (0, 2, 4)]
    # luces: luna, relleno cálido, pantalla y contraluz
    luz('Llun', 'AREA', (4, 5, 6.5), 330, (.55, .70, 1), 2.4, (0, .3, .6)); luz('Lfri', 'AREA', (-4, -4, 5), 130, (.50, .65, 1), 3, (0, .3, .7)); LF = luz('Lcal', 'AREA', (1.6, -3.0, 2.2), 78, (1, .82, .62), 1.4, (0, .4, .9)); LP = luz('Lpan', 'AREA', (.42, -.28, 1.05), 5, (.45, .75, 1), .35, (-.3, .1, 1.1)); luz('Lchi', 'POINT', (-1.0, 1.7, .7), 14, (1, .60, .28), .3)

    def gorra(r, z, w, y=.0): return fundir('acum', [((0, y, z), (w, w * .9, .045)), ((w * .45, y, z + .02), (w * .55, w * .6, .05)), ((-w * .4, y + .01, z + .015), (w * .6, w * .6, .045))], nie, r.c, .010, 5)

    def nieva(T, y=None):
        """coloca los copos; con `y` esconde los que quedan por delante de esa distancia"""
        for i, o in enumerate(CO): p, q, v, f = cq[i]; o.location = (-2.6 + 5.2 * p + .12 * math.sin(T * 1.3 + 9 * f), -.9 + 3.6 * q, 3.0 * ((v - T * (.16 + .08 * f)) % 1)); o.hide_render = y is not None and o.location.y < y

    def barra(k): BR.scale.x = max(.001, .40 * k); BR.location = (-.20 + .20 * k, -.017, -.030)
    return SimpleNamespace(**locals())
