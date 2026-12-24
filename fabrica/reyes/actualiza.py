"""Reel de Chollesla (25/12): Papá Noel pulsa «Actualizar ahora» con cien casas por repartir. Uso: actualiza.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.5
LINEAS = [('elfo', 0, 1.7, 3.35), ('noel', 0, 1.95, 5.2), ('elfo', 2.08, 4.72, 7.3), ('noel', 2.68, 5.15, 10.15), ('elfo', 5.28, 5.85, 15.05), ('noel', 5.72, 7.26, 16.05), ('noel2', .02, 1.0, 18.05), ('reno', 4.97, 6.45, 19.75), ('noel', 8.92, 12.85, 21.75)]
PL = [('A', 0, 3.2), ('B', 3.2, 5.05), ('C', 5.05, 7.15), ('D', 7.15, 10.0), ('E', 10.0, 12.7), ('F', 12.7, 14.9), ('G', 14.9, 17.75), ('H', 17.75, 19.45), ('I', 19.45, 21.5), ('J', 21.5, 27.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.55, .03, .05), (.85, .02, .02), brilla=1.2); ENV = json.load(open(AQUI + '/bocas_actualiza.json')); rn = np.random.default_rng(6)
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
    def gorra(r, z, w, y=.0): return fundir('acum', [((0, y, z), (w, w * .9, .045)), ((w * .45, y, z + .02), (w * .55, w * .6, .05)), ((-w * .4, y + .01, z + .015), (w * .6, w * .6, .045))], nie, r.c, .010, 5)
    AC = [gorra(P, .355, .13, .02), gorra(E, .335, .125, .01), gorra(R, .315, .10)] + [fundir('acumh', [((s_ * .16, .0, .425), (.10, .10, .05)), ((s_ * .20, -.02, .40), (.07, .09, .045))], nie, r.t, .012, 5) for r in (P, E, R) for s_ in (-1, 1)] + [fundir('acumt', [((-.86, y, 1.12), (.10, .10, .05)) for y in (-.3, -.1, .1, .3)] + [((.90, y, .90), (.09, .10, .05)) for y in (-.3, -.1, .1, .3)], nie, TR, .015, 5)]
    # luces: luna, relleno cálido, pantalla y contraluz
    luz('Llun', 'AREA', (4, 5, 6.5), 330, (.55, .70, 1), 2.4, (0, .3, .6)); luz('Lfri', 'AREA', (-4, -4, 5), 130, (.50, .65, 1), 3, (0, .3, .7)); LF = luz('Lcal', 'AREA', (1.6, -3.0, 2.2), 78, (1, .82, .62), 1.4, (0, .4, .9)); LP = luz('Lpan', 'AREA', (.42, -.28, 1.05), 5, (.45, .75, 1), .35, (-.3, .1, 1.1)); luz('Lchi', 'POINT', (-1.0, 1.7, .7), 14, (1, .60, .28), .3)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, br = (boca_de(ENV.get(k, []), T) for k in ('noel', 'elfo', 'reno'))
        for r in (P, E, R): ver(r.todo, True)
        ver(arbol(PA), pl != 'I')
        nev = pl in 'F' ; ver(AC, T >= 12.7 and T < 19.45); on = T < 1.55 or T >= 14.0
        for i, o in enumerate(CO): o.hide_render = False; p, q, v, f = cq[i]; o.location = (-2.6 + 5.2 * p + .12 * math.sin(T * 1.3 + 9 * f), -.9 + 3.6 * q, 3.0 * ((v - T * (.16 + .08 * f)) % 1))
        # avance de la actualización
        pr = 0 if T < 1.6 else min(4, 1 + int((T - 1.6) / 2.6)) if T < 12.7 else 99 if T < 13.95 else 100
        if T < 1.55: X1.data.body = 'Actualización disponible'; X2.data.body = 'v25.12'; X3.data.body = 'Novedades de Navidad'; X4.data.body = ''; pb = 0
        elif pr < 100: X1.data.body = 'Actualizando el trineo'; X2.data.body = f'{pr} %'; X3.data.body = 'Quedan 45 minutos' if pr < 99 else 'Queda 1 minuto'; X4.data.body = 'No se puede conducir'; pb = pr / 100
        else: X1.data.body = 'Actualización completa'; X2.data.body = '100 %'; X3.data.body = 'Novedad: claxon nuevo'; X4.data.body = ''; pb = 1
        BR.scale.x = max(.001, .40 * pb); BR.location = (-.20 + .20 * pb, -.017, -.030); emision(led, 6 if on else .05); LP.data.energy = 5 if T < 1.55 or T >= 14 else 3
        PA.location = (.76, -.02, 1.05); PA.rotation_euler = (math.radians(-8), 0, math.radians(-22))
        no = dict(loc=(-.16, .10, .08), giro=12, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(.41, -.09, .93), R=(-.38, -.24, .72), palma=((0, 0, -1), None), cierra=(.6, .3)); el = dict(loc=(-.60, -.72, 0), giro=20, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); re = dict(loc=(.92, .80, 0), giro=-14, boca=br, parp=max(.40, parpadeo(T, .7)), incl=1. * math.sin(T * 1.4 + 2), L=(1.13, .40, .76), R=(.79, .38, .80), palma=((-1, 0, 0), None))
        if pl == 'A':   # le da
            k = suave(t, .75, 1.35) * (1 - suave(t, 1.75, 2.1)); camara((.20, -2.75 + .20 * suave(t, 0, 3), 1.52), (.20, .3, 1.06), 50); no.update(cab=(8 * k, 22 - 10 * suave(t, 2.2, 2.5), 0), ojos=(8, -6), cejas=(.6 + .8 * suave(t, 1.7, 1.9), -.3), L=V((.41, -.09, .93)).lerp(V((.50, -.13, 1.05)), k), palma=((0, 0, -1), None), cierra=(.6 - .5 * k, .3), parp=.12); re.update(cab=(6, -26 * suave(t, 1.9, 2.3), 0)); ver(E.todo, False)
        elif pl == 'B':  # jefe, ¿qué ha tocado?
            s_ = salto(t, .0, .3); camara((-.24, -2.45 + .12 * suave(t, 0, 1.8), 1.40), (-.26, .3, 1.04), 50); el.update(loc=(-.60, -.72, -.9 * (1 - s_)), cab=(-12, 26, 0), cejas=(1.2, -.5), parp=0, L=(-.36, -.92, .74), R=(-.84, -.90, .74), palma=((0, -1, .3), (0, -1, .3)), cierra=(.1, .1)); no.update(cab=(8, -4 - 26 * suave(t, .9, 1.2), 0), cejas=(1.2, -.4), parp=.05, L=(.40, -.09, .92))
        elif pl == 'C':  # actualizar ahora
            camara((-.10, -1.25 + .10 * suave(t, 0, 2), 1.38), (-.13, .1, 1.22), 40); no.update(giro=6, cab=(3 + 4 * suave(t, .9, 1.2), -8 + 6 * math.sin(t * 2), 0), ojos=(-16 * suave(t, 1.7, 1.9), 0), cejas=(1.0, -.7), parp=.08); ver(E.todo, False)
        elif pl == 'D':  # ¿ahora? ¡quedan cien casas!
            camara((-.52, -2.05 + .12 * suave(t, 0, 2.6), 1.10), (-.52, -.5, .92), 44); v = suave(t, .9, 1.1); el.update(giro=8, cab=(-8, 10 * math.sin(t * 6), 4 * math.sin(t * 9)), cejas=(1.5, -.6), parp=0, L=(-.29, -.86, .74 + .26 * v + .04 * math.sin(t * 14)), R=(-.90, -.86, .74 + .26 * v - .04 * math.sin(t * 14)), palma=((0, -1, .1), (0, -1, .1)), cierra=(.05, .05)); no.update(cab=(10, -30, 0), cejas=(.5, -.4))
        elif pl == 'E':  # la pantalla
            PA.rotation_euler = (math.radians(-6), 0, math.radians(-10)); camara((.74, -1.36 + .10 * suave(t, 0, 2.7), 1.14), (.77, .0, 1.05), 40); no.update(loc=(-.04, .16, .08), giro=24, cab=(6, 22, 0), ojos=(8, -4), cejas=(.8, -.5), L=(.28, -.06, .86)); ver(E.todo, False); re.update(loc=(1.05, .9, 0))
            for o in CO: o.hide_render = o.location.y < -.1
        elif pl == 'F':  # 45 minutos después
            camara((.14, -3.15 + .10 * suave(t, 0, 2), 1.50), (.14, .3, 1.02), 50); d_ = T > 14.0; x_ = salto(t, 1.32, .25) if d_ else 0; no.update(giro=4, cab=(4 - 6 * x_, 0, 0), cejas=(-.4 + 1.5 * x_, .3 - .5 * x_), parp=.42 * (1 - x_), incl=0, L=(.08, -.26, .72)); el.update(giro=6, cab=(4 - 6 * x_, 16 * x_, 0), cejas=(-.4 + 1.6 * x_, 0), parp=.42 * (1 - x_), incl=0); re.update(giro=-6, cab=(16 * (1 - x_) - 2, -14 * x_, 8 * (1 - x_)), parp=1 - .55 * x_, incl=0)
        elif pl == 'G':  # ¿y qué trae? El claxon nuevo
            camara((-.20, -2.45 + .14 * suave(t, 0, 2.8), 1.40), (-.20, .2, 1.04), 50); i_ = suave(t, 2.35, 2.7); el.update(giro=26, cab=(-12, 24, 0), cejas=(1.1, 0), parp=.05); no.update(cab=(3 - 3 * i_, -22 * (1 - suave(t, .95, 1.2)) + 14 * i_, 0), cejas=(.9, .1), parp=.12, L=V((.40, -.09, .93)).lerp(V((.42, -.11, 1.02)), i_), palma=((0, 0, -1), None), cierra=(.15, .3))
        elif pl == 'H':  # ¡jo, jo, jo!
            k = suave(t, .16, .26) * (1 - suave(t, 1.25, 1.4)); vi = k * math.sin(t * 95); camara((.14, -3.05, 1.50), (.14 + .012 * vi, .3, 1.04 + .010 * math.sin(t * 80) * k), 52, 1.2 * vi); no.update(giro=8, cab=(0, 0, 0), cejas=(.9, .4), parp=.25, L=(.41, -.10, .94 - .02 * k), palma=((0, 0, -1), None), cierra=(.05, .3), boca=.1); el.update(giro=10, cab=(-6 * k, 10, 0), cejas=(1.5, -.6), parp=0, L=(-.42, -.82, .98), R=(-.78, -.82, .98), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.05, .05), boca=.5 * k); re.update(giro=-10, cab=(-4 + 3 * vi, 0, 3 * vi), cejas=(1.4 * k, 0), parp=.4 * (1 - k))
        elif pl == 'I':  # yo no me actualizo nunca
            s_ = suave(t, 1.75, 1.95) * .6; camara((1.0, -1.10 + .08 * suave(t, 0, 2), 1.36), (1.06, .5, 1.22), 42); re.update(loc=(1.06, .55, 0), giro=-2, cab=(-2, 4 * math.sin(t * 2), -5), cejas=(-.3, .6), parp=.46, L=(1.26, .16, .74)); tz = V((.90, .10, .84)); re['R'] = tz; ver(P.todo, False); ver(E.todo, False)
        else:            # todo para tu Tesla
            camara((.14, -3.15 + .18 * suave(t, 0, 5.5), 1.50), (.14, .3, 1.02), 50); no.update(giro=4, cab=(-2 + 3 * math.sin(t * 3) * (bn > .1), 0, 4 * math.sin(t * 2)), cejas=(.6, 0), parp=.14, R=(-.42, -.16, 1.04 + .03 * math.sin(t * 5)), L=(.41, -.09, .93), palma=((0, 0, -1), (0, -1, .1)), cierra=(.6, .15)); el.update(giro=10, cab=(-4, 4, 5 * math.sin(t * 2.5)), cejas=(.7, 0), L=(-.30, -.84, .72 + .24 * suave(t, .3, .6)), R=None, palma=((0, -1, .1), None), cierra=(.1, .2)); re.update(giro=-8, cab=(0, 8, -4))
        if pl in 'FHJ':
            dx = V((.20, 0, 0)); el['loc'] = tuple(V(el['loc']) + dx)
            for k_ in 'LR':
                if el.get(k_) is not None: el[k_] = V(el[k_]) + dx
        P.pon(**no); E.pon(**el); R.pon(**re); bpy.context.view_layer.update(); m = R.ma['R'].o.matrix_world; TZ.location = m @ V((0, .045, 0)) + V((0, -.075, -.03)); TZ.rotation_euler = (0, 0, 2.4); ver(arbol(TZ), pl not in 'BCDG'); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; d['trineo'] = [V((x, -.42, z)) for x in (-1.0, 1.15) for z in (0, 1.1)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
