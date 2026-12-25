"""Reel de Chollobrico (4/1): el vecino que pide el taladro «hasta mañana». Uso: prestar.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('pavok', 0.0, 2.93, 0.5), ('noelr', 0.06, 1.0, 4.0), ('noelr', 1.88, 2.75, 10.6), ('pavok', 3.45, 4.15, 12.3), ('noelr', 3.7, 5.0, 14.6), ('noelo', 7.53, 10.25, 20.5)]
PL = [('A', 0, 3.8), ('B', 3.8, 5.2), ('C', 5.2, 9.6), ('D', 9.6, 11.8), ('E', 11.8, 14.0), ('F', 14.0, 16.4), ('G', 16.4, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_prestar.json')); bla, mad, neg, acero, lat = K.bla, K.mad, K.neg, K.acero, K.lat; caja('altos', (0, 2.47, 3.7), (8, .2, 1.5), bpy.data.materials['pared'], bis=0); [setattr(o, 'hide_render', True) for o in arbol(A.di)]
    # los muebles que se irán, cada uno colgado de su punto para poder llevárselos
    GR = {k: vacio('gr' + k, None, p) for k, p in (('sofa', (1.45, 1.95, 0)), ('lamp', (.74, 2.12, 0)), ('arbol', (-1.02, 1.72, 0)), ('cuad', (1.6, 2.38, 1.6)))}; bpy.context.view_layer.update()
    for o in list(N.C.objects):
        n = o.name.split('.')[0]; g = 'sofa' if n in ('sofa', 'coj', 'cojin') else 'lamp' if n in ('lp', 'lpb', 'lpv') else 'arbol' if n in ('tro', 'rama', 'lz', 'bola', 'estr') else 'cuad' if n in ('cu', 'cu2', 'cu3') else None
        if g and o.parent is None: o.parent = GR[g]; o.matrix_parent_inverse = GR[g].matrix_world.inverted()
    LUZ = {n: bpy.data.objects[n].data.energy for n in ('Lpie', 'Larb')}; PW = bpy.data.materials['pared'].node_tree.nodes['Principled BSDF'].inputs['Base Color']; PC = tuple(PW.default_value)
    # taladro y escalera
    MD = vacio('taladro'); am = mat('tamar', (1, .50, .02), .35, coat=.5); caja('t1', (.02, 0, .10), (.22, .075, .085), am, MD, .025); caja('t2', (0, 0, .0), (.055, .05, .16), neg, MD, .018); caja('t3', (.01, 0, -.10), (.12, .08, .055), am, MD, .014); cil('t4', (.13, 0, .10), (.18, 0, .10), .030, neg, MD, .022); cil('t5', (.18, 0, .10), (.31, 0, .10), .008, acero, MD, .004)
    ES = vacio('escalera'); [cil('e1', (x, 0, -.85), (x, 0, .85), .022, am, ES) for x in (-.18, .18)]; [cil('e2', (-.18, 0, -.70 + .28 * i), (.18, 0, -.70 + .28 * i), .016, acero, ES) for i in range(6)]
    MT = vacio('mesat', None, (-.62, 1.55, 0)); torno('mt', [(.001, 0), (.16, 0), (.03, .03), (.025, .60), (.24, .62), (.24, .65), (.001, .65)], mad, MT, 40)
    # el pavo, vestido de vecino: gorro de lana
    A.todo += [fundir('gor', [((0, .005, .075), (.088, .088, .06)), ((0, .01, .125), (.060, .060, .05))], mat('lana', (.12, .28, .62), .95, sheen=.6, bump=.8, esc=60), A.c, .008, 5), aro('gor2', (0, .003, .060), .080, .018, mat('lana2', (.92, .88, .80), .95, sheen=.6), A.c, seg=30), esf('gor3', (0, .01, .185), .030, bpy.data.materials['lana2'], A.c, 14)]
    GS = vacio('gafas', P.c, (0, -.225, .168)); [esf('gs', (x * .072, 0, 0), (.058, .014, .044), neg, GS, 24) for x in (-1, 1)]; caja('gs2', (0, 0, .012), (.06, .012, .012), neg, GS, .004)
    luz('Lfre', 'AREA', (-.3, -2.9, 2.1), 60, (1, .86, .70), 1.6, (0, .3, .9)); CASA = {k: V(o.location) for k, o in GR.items()}

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bp = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelr', 'noelo'), ('pavok',))); u = lambda x, y: suave(t, x, y); suya = pl in 'EFGH'; i = min(3, int(t / 1.1)) if pl == 'C' else 4 if pl == 'D' else -1; tc = t - 1.1 * i if pl == 'C' else 0
        PW.default_value = (.10, .26, .30, 1) if suya else PC; ver(P.todo + A.todo, True); ver(arbol(A.di), False); ver(arbol(GS), i == 2)
        # quién tiene ya cada cosa
        X = mez(-1.5, 1.75, tc / 1.05); fuera = {'lamp': 1, 'sofa': 2, 'arbol': 3, 'cuad': 0}
        for k, o in GR.items():
            o.location = CASA[k]; o.scale = (1, 1, 1); o.rotation_euler = (0, 0, 0); ver([q for q in arbol(o)], suya or i <= fuera[k])
            if not suya and i == fuera[k] and k != 'cuad': o.location = {'lamp': (X + .12, .55, .22), 'sofa': (X + 1.0, .75, 0), 'arbol': (X + .62, .60, .10)}[k]; o.scale = (1, 1, 1) if k != 'lamp' else (.8,) * 3
        ver(arbol(GR['cuad']), suya or i < 1); on = {'Lpie': suya or i < 1, 'Larb': suya or i < 3}; [setattr(bpy.data.objects[n].data, 'energy', LUZ[n] * on[n]) for n in LUZ]
        ver([o for o in N.C.objects if o.name.split('.')[0] in ('reg', 'rl', 'lz2')], suya or i < 3)
        ver(arbol(ES), i == 0 or suya); ES.location = (X, .55, .78); ES.rotation_euler = (0, math.radians(90), 0)
        if suya: ES.location = (-1.72, 2.05, .92); ES.rotation_euler = (math.radians(-8), 0, 0)
        ver(arbol(MT), suya); ver(arbol(MD), suya or pl in 'AB'); MD.rotation_euler = (0, 0, 0)
        no = dict(loc=(-.42, -.10, 0), giro=20, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); av = dict(loc=(.52, -.16, 0), giro=-26, boca=bp, parp=max(.30, parpadeo(T, .3)), cola=.7, cejas=(.3, .2), incl=1.0 * math.sin(T * 1.9)); el = V((-.10, -.44, .92))
        if pl == 'A':    # ¿me dejas el taladro?
            camara((.05, -3.10 + .16 * u(0, 3.4), 1.36), (.05, .2, .98), 53); no.update(L=el, palma=((1, 0, 0), None), cierra=(.8, .3), cab=(2, 18, 0), cejas=(.6, 0), ojos=(3, -3)); MD.location = el + V((.03, -.05, .02)); MD.rotation_euler = (0, 0, math.radians(-12)); av.update(cab=(-3, -16, 5 * math.sin(t * 5) * (bp > .1)), cejas=(.8, -.3), alas=((10, 0), (34 + 12 * math.sin(t * 5) * (bp > .1), 30)))
        elif pl == 'B':  # claro, hombre
            camara((-.32, -2.15 + .1 * u(0, 1.4), 1.42), (-.32, -.1, 1.18), 46); g_ = u(.2, .7); h = el + V((.20 * g_, -.04, .02)); no.update(L=h, palma=((1, 0, 0), None), cierra=(.8, .3), cab=(-2, 14, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.9, 0), parp=.34); MD.location = h + V((.03, -.05, .02)); MD.rotation_euler = (0, 0, math.radians(-12))
        elif pl == 'C':  # mes a mes, se lo va llevando todo
            camara((.05, -3.55, 1.36), (.05, .2, .98), 55); q = u(1.1 * i + .30, 1.1 * i + .8); av.update(loc=(X, .55, .03 * abs(math.sin(T * 14))), giro=90, paso=None, cab=(0, 0, 0), cola=.3, alas=((20, 60), (20, 60)), cejas=(.4, 0)); av.pop('paso'); no.update(loc=(-.10, -.62, 0), giro=4, cab=(2, mez(-30, 30, tc / 1.05), 0), ojos=(mez(-6, 6, tc / 1.05), 0), cejas=(.5 - .35 * i, .1 + .28 * i), parp=.14 + .08 * i, L=(.10, -.92, .72), R=(-.30, -.92, .72), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.4, .4))
        elif pl == 'D':  # la casa pelada
            camara((.05, -3.55 + .45 * u(.2, 2.2), 1.36), (.02, .2, 1.0), 55); ver(A.todo, False); no.update(loc=(-.02, -.42, 0), giro=0, cab=(2, 34 * math.sin(t * 2.6) * (t < 1.3), 0), cejas=(-.1, .6), parp=.2)
        elif pl == 'E':  # ¿qué taladro?
            camara((.34, -2.95 + .16 * u(0, 2.2), 1.34), (.30, .4, .98), 52); ver(P.todo, False); MD.location = (-.62, 1.52, .78); av.update(loc=(.40, -.10, 0), giro=-6, cab=(-2, -8, 5 * math.sin(t * 5) * (bp > .1)), cejas=(1, -.4), parp=.26, alas=((30 * u(.3, .5), 30), (30 * u(.3, .5), 30)))
        elif pl == 'F':  # ese sofá es mío
            camara((.05, -3.25 + .1 * u(0, 2), 1.36), (.05, .3, 1.0), 54); MD.location = (-.62, 1.52, .78); g_ = u(.25, .5); no.update(giro=60, cab=(0, 14, 4 * math.sin(t * 7) * (bn > .1)), cejas=(-.3, .9), L=V((-.2, -.45, .8)).lerp(V((.02, .02, 1.12)), g_), palma=((0, 0, -1), None), cierra=(.45, .3)); av.update(cab=(0, 30 * u(1.0, 1.3), 0), cejas=(.5, 0), loc=(.62, -.30, 0))
        elif pl == 'G':  # cara de póquer; y ya que está…
            camara((.10, -3.05 + .30 * u(0, 3.4), 1.36), (.08, .3, 1.0), 53); MD.location = (-.62, 1.52, .78); q = u(1.4, 1.9); no.update(giro=34, cab=(0, 22, 0), cejas=(-.3, .8), parp=.3, L=None); x = mez(.62, .02, q) ; av.update(loc=(.56, -.24, 0), cab=(0, -24 * q, 6 * q), ojos=(-6 * q, 4 * q), cejas=(1.1 * q, -.5 * q), parp=.36 - .2 * q, alas=((10, 0), (62 * q, 40 * q)))
        else:            # todo para tus chapuzas
            camara((.05, -3.35 + .20 * u(0, 6), 1.38), (.05, .3, 1.0), 54); no.update(loc=(-.30, -.36, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, 0), R=(-.60, -.68, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); MD.location = (.55, -.60, .74 + .0); av.update(loc=(.52, -.20, 0), giro=-12, cab=(0, 0, 5 * math.sin(t * 2.4)), cola=1, alas=((10, 0), (30, 40))); MD.location = (-.62, 1.52, .78)
        P.pon(**no); A.pon(**av)
        if pl == 'C': A.r.rotation_euler.y = math.radians(5 * math.sin(T * 14))
        else: A.r.rotation_euler.y = 0
        return pl

    def cajas():
        d = {}
        if not P.todo[1].hide_render: q = P.c.matrix_world; d['hnoel'] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        q = MD.matrix_world; d['tal'] = [q @ V((x, 0, z)) for x in (-.12, .34) for z in (-.14, .17)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
