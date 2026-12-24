"""Reel de Voltio (26/12): el trineo eléctrico vuela con un 1 % y hay que apagarlo todo, también la nariz del reno. Uso: uno.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.5
LINEAS = [('elfob', .02, 2.14, .75), ('noelb', 8.36, 9.87, 3.2), ('elfob', 2.71, 3.15, 5.4), ('noelb', 10.5, 11.29, 6.5), ('noelb', 11.73, 12.71, 8.4), ('elfob', 3.76, 4.39, 10.45), ('renoc', 0, .30, 12.75), ('renoc', .34, 1.34, 13.35), ('noelb', 12.92, 13.76, 14.75), ('renoc', 2.01, 3.04, 16.6), ('noelb', 14.47, 15.54, 19.2), ('noelb', 16.06, 20.26, 21.2)]
PL = [('A', 0, 3.05), ('B', 3.05, 5.0), ('C', 5.0, 6.35), ('D', 6.35, 8.25), ('E', 8.25, 10.2), ('F', 10.2, 12.3), ('G', 12.3, 14.6), ('H', 14.6, 15.9), ('I', 15.9, 18.7), ('J', 18.7, 20.9), ('K', 20.9, 27.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=2); ENV = json.load(open(AQUI + '/bocas_uno.json')); K = tejado(); globals().update(vars(K)); nar = bpy.data.materials['renonariz']; ojb = bpy.data.materials['ojo']
    # lo que se esconde en vuelo y el pueblo que pasa por debajo
    SU = [o for o in N.C.objects if o.name.split('.')[0] in ('tej', 'mur', 'murn', 'chi', 'chi2', 'chin', 'monton')]; PB = vacio('pueblo')
    for o in list(N.C.objects):
        if o.name.split('.')[0] in ('casa', 'tejc', 'vent'): o.parent = PB
    nb = mat('nubev', (.22, .27, .42), .9, sss=.1); NB = []
    for i in range(7):
        r_ = np.random.default_rng(20 + i); e = vacio('nubev'); fundir('nv', [((r_.uniform(-.7, .7), r_.uniform(-.2, .2), r_.uniform(-.08, .14)), (r_.uniform(.25, .45), .28, r_.uniform(.14, .24))) for _ in range(6)], nb, e, .05, 8); NB.append(e)
    # cargador de casa y cable
    CG = vacio('carg', None, (.30, 1.25, 0)); CG.scale = (1.25, 1, 1.42); caja('cg1', (0, 0, .62), (.30, .18, 1.24), bla, CG, .05); caja('cg2', (0, -.093, .98), (.22, .010, .28), neg, CG, .02); lv = mat('ledv', (.12, 1, .35), .4, em=6); aro('cg3', (0, -.10, .52), .055, .010, lv, CG, (math.pi / 2, 0, 0), 30); C1 = rotulo('CASA', .052, (0, -.102, 1.05), CG, tw); C2 = rotulo('Cargando', .036, (0, -.102, .96), CG, mat('cgv', (.3, 1, .45), .5, em=3)); caja('cgn', (0, 0, 1.27), (.34, .22, .07), nie, CG, .03); CB = Tubo('cable', neg, 40, 12); CB.pon([(.30, 1.12, .75), (.32, .95, .35), (.30, .75, .25), (.26, .55, .50), (.24, .40, .60)], [.014])
    GR = [gorra(P, .355, .13, .02), gorra(E, .335, .125, .01), gorra(R, .315, .10)]; MT = fundir('montf', [((.95 + .22 * i, -.25 + .22 * j, .10 + .08 * (i == 1)), (.26, .24, .22)) for i in range(3) for j in range(3)], nie, None, .03, 8, .01, 9)
    LN = luz('Lnar', 'POINT', (0, 0, 1), 0, (1, .10, .06), .05); LU = {o: o.data.energy for o in N.C.objects if o.type == 'LIGHT' and o != LN}; LUN = bpy.data.materials['luna']; X4.data.size = .026

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, br = (boca_de(ENV.get(k, []), T) for k in ('noelb', 'elfob', 'renoc'))
        vu = T < 18.7; lz = T < 9.75 or not vu; na = 1 - suave(T, 15.45, 15.55) if vu else 1; osc = suave(T, 9.7, 9.85) * vu; neg_ = osc * (1 - na)
        for r in (P, E, R): ver(r.todo, True)
        ver(SU, not vu); ver(P.pie + E.pie + R.pie, not vu); ver([x for e in NB for x in arbol(e)], vu and pl not in 'I'); ver(arbol(CG) + [CB.o, MT], not vu); ver(GR, not vu)
        PB.location = (3.0 - .30 * T, 0, -1.3) if vu else (0, 0, 0)
        for i, e in enumerate(NB): e.location = (4.6 - (T * (.75 + .08 * (i % 3)) + i * 1.63) % 9.2, 3.2 + .8 * (i % 4), .1 + .62 * (i % 3) + .25 * (i % 2)); e.scale = (1 + .2 * (i % 3),) * 3
        for i, o in enumerate(CO):
            p, q, v, f = cq[i]; o.location = (-2.6 + 5.2 * ((p - T * (.42 + .1 * f)) % 1), -.9 + 3.6 * q, 3.0 * ((v - T * .10) % 1)) if vu else (-2.6 + 5.2 * p + .12 * math.sin(T * 1.3 + 9 * f), -.9 + 3.6 * q, 3.0 * ((v - T * (.16 + .08 * f)) % 1)); o.hide_render = neg_ > .5 or (pl in 'BCDEGH' and o.location.y < .1)
        k = mez(1, .30, osc) * mez(1, .11, neg_)
        for o, e in LU.items(): o.data.energy = e * k * (1 if o != LP else (0 if not lz else 1))
        emision(led, 6 if T < 9.75 else .0 if vu else 4, (.12, 1, .35) if not vu else (.35, .85, 1)); emision(LUN, 3.4 * (1 - neg_) + .02); emision(nar, 5 * na * osc + 1.2 * na * (1 - osc) if vu else 2); emision(ojb, .55 * neg_, (.9, .9, .9)); emision(ven, 5 * (1 - neg_)); emision(bpy.data.materials['est'], 9 * (1 - .9 * neg_)); emision(fon, .6 if lz else 0); N.S.world.node_tree.nodes['Background'].inputs[1].default_value = mez(1, .18, neg_)
        ap = T >= 9.75 and vu; par = (t * 2.4) % 1 < .62
        X1.data.body = 'Batería' if not ap else ''; X2.data.body = '1 %' if vu and not ap else '' if ap else '0 %'; X3.data.body = 'Autonomía: un rato' if vu and not ap else '' if ap else 'Cargando'; X4.data.body = 'Busca un cargador' if (vu and not ap and par) else ''; pb = .02 if vu else .03 + .05 * suave(T, 21, 27); barra(pb if not ap else .001); ver([BR, bpy.data.objects['ba0']], not ap); emision(ta, 4, (1, .25, .15) if vu else (.12, 1, .35))
        PA.location = (.66, -.02, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-20)); by = .035 * math.sin(T * 2.1) * vu; rl = 1.6 * math.sin(T * 1.7) * vu; fr = vu * suave(T, 5.0, 5.3); ti = .006 * math.sin(T * 60) * fr
        cam = lambda p, a_, f, rr=0: camara((p[0], p[1], p[2] + by), (a_[0], a_[1], a_[2] + by), f, rl + rr)
        no = dict(loc=(-.10, .10, .08), giro=12, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(.41, -.09, .93), R=(-.32, -.24, .74), palma=((0, 0, -1), None), cierra=(.6, .3)); el = dict(loc=(-.62 + ti, .22, .12), giro=4, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(-.50, -.10, .82), R=(-.74, -.10, .82), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.6, .6)); re = dict(loc=(.76, .46, .10 + .15 * vu), giro=-14, boca=br, parp=max(.36, parpadeo(T, .7)), incl=1. * math.sin(T * 1.4 + 2), L=(.96, .14, .80 + .15 * vu), R=(.60, .14, .80 + .15 * vu))
        if pl == 'A':   # queda un uno por ciento
            g_ = suave(t, .55, .8); cam((.16, -3.95 + .25 * suave(t, 0, 3), 1.42), (.16, .3, 1.08), 52); no.update(cab=(-2 * (1 - g_), 24 * suave(t, 1.4, 1.7), 5 * math.sin(t * 4) * (1 - g_)), cejas=(.7 + .7 * suave(t, 1.9, 2.1), -.2), parp=.12); el.update(cab=(0, 28 * g_, 0), cejas=(1.3 * g_, -.6 * g_), parp=0, R=V((-.74, -.10, .82)).lerp(V((-.44, -.16, 1.02)), g_), palma=((-1, 0, 0), (0, -.2, -1)), cierra=(.6, .2)); re.update(cab=(0, -10, 4 * math.sin(t * 4)))
        elif pl == 'B':  # apaga la calefacción
            cam((-.02, -1.35 + .10 * suave(t, 0, 2), 1.42), (-.06, .1, 1.29), 40); no.update(giro=6, cab=(4, 8 * suave(t, .2, .5), 0), ojos=(4, 0), cejas=(-.4, .9), parp=.24); ver(E.todo, False)
        elif pl == 'C':  # hecho (y a temblar)
            cam((-.58, -1.30, 1.12), (-.60, .2, 1.06), 42); el.update(giro=0, cab=(4, 8 * math.sin(t * 45) * .25, 0), cejas=(1.1, -.6), parp=.12, incl=5, L=(-.54, -.06, .80), R=(-.68, -.06, .80), tw=0); ver(P.todo, False)
        elif pl == 'D':  # la radio
            cam((-.02, -1.35 + .08 * suave(t, 0, 2), 1.42), (-.06, .1, 1.29), 40); no.update(giro=6, cab=(4 + 3 * math.sin(T * 9) * (T < 7.4), 0, 5 * math.sin(T * 4.5) * (T < 7.4)), cejas=(-.5, .9), parp=.26); ver(E.todo, False)
        elif pl == 'E':  # las luces
            cam((.16, -3.7, 1.42), (.16, .3, 1.08), 52); no.update(cab=(3, 6, 0), cejas=(-.4, .8), parp=.2); el.update(cab=(0, 20, 0), cejas=(1.0, -.5)); re.update(cab=(0, -16, 0))
        elif pl == 'F':  # ¿algo más? y los dos lo miran
            g_ = suave(t, 1.15, 1.7); cam((.18, -3.75 + .25 * suave(t, .8, 2.1), 1.42), (.18, .3, 1.09), 51); no.update(cab=(2, -24 + 58 * g_, 0), ojos=(10 * g_, 0), cejas=(.2, .5), parp=.18); el.update(cab=(0, 24 + 20 * g_, 0), ojos=(10 * g_, 0), cejas=(1.1, -.3), parp=.02); re.update(giro=-20, cab=(-6, 14 * math.sin(t * .8), 5), ojos=(0, 10), cejas=(.4, .2))
        elif pl == 'G':  # ¿qué? A mí no me mires
            cam((.70, -1.14 + .08 * suave(t, 0, 2), 1.56), (.76, .4, 1.47), 42); g_ = suave(t, .2, .4); PA.location = (.1, -.02, -.4); re.update(giro=-6, cab=(4, -20 * g_, 0), ojos=(-10 * g_, 0), cejas=(.3 + .9 * g_, .3 - .7 * g_), parp=.30 - .15 * g_)
        elif pl == 'H':  # apágala
            cam((-.02, -1.18, 1.40), (-.06, .1, 1.31), 38); no.update(giro=8, cab=(5, 14, 0), ojos=(8, 0), cejas=(-.7, 1), parp=.30); ver(E.todo, False)
        elif pl == 'I':  # a oscuras
            q = suave(t, 1.75, 2.05); sh = (T > 18.35) * math.sin(T * 90) * .05; cam((.17 + sh, -3.6, 1.42 + sh), (.17, .3, 1.10), 51, 14 * q); no.update(cab=(0, 24 * math.sin(t * 2.6) * (1 - q), 0), cejas=(1.2, -.5), parp=0); el.update(cab=(0, -26 * math.sin(t * 2.2) * (1 - q), 0), cejas=(1.4, -.7), parp=0, boca=max(be, .8 * q)); re.update(cab=(0, -20, 0), cejas=(1.2, -.5), parp=0, boca=max(br, .5 * q)); no['boca'] = max(bn, .8 * q)
        elif pl == 'J':  # hemos llegado
            cam((.04, -3.95 + .15 * suave(t, 0, 2), 1.42), (.04, .3, 1.0), 53); no.update(cab=(8 - 8 * suave(t, .3, .5), 0, 0), cejas=(.1, .2), parp=.38, incl=5); el.update(cab=(-4, 0, 14), cejas=(1.2, -.6), parp=.05, incl=-4); re.update(cab=(-8, 0, -14), cejas=(1.0, 0), parp=.2)
        else:            # carga en casa
            cam((.04, -3.95 + .16 * suave(t, 0, 6), 1.42), (.04, .3, 1.0), 53); no.update(giro=6, cab=(-2 + 3 * math.sin(t * 3) * (bn > .1), 0, 4 * math.sin(t * 2)), cejas=(.6, 0), parp=.14, R=(-.30, -.32, .98 + .03 * math.sin(t * 5)), palma=((0, 0, -1), (0, -1, .1)), cierra=(.6, .15)); el.update(cab=(0, 10, 5 * math.sin(t * 2.5)), cejas=(.7, 0)); re.update(cab=(0, 6, -4), cejas=(-.2, .5), parp=.42)
        P.pon(**no); E.pon(**el); R.pon(**re); bpy.context.view_layer.update(); LN.location = R.c.matrix_world @ V((0, -.46, .14)); LN.data.energy = 6 * na * osc; return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        q = R.c.matrix_world; d['nariz'] = [q @ V((x, -.35, z)) for x in (-.07, .07) for z in (.07, .20)]; d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; d['carg'] = [CG.matrix_world @ V((x, -.1, z)) for x in (-.16, .16) for z in (.4, 1.3)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
