"""Reel de Recetas (28/12, Inocentes): el menú de dieta es un guisante. Uso: guisante.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.0
LINEAS = [('pavoe', 0, 1, .4)]
PL = [('A', 0, 3.0), ('B', 3.0, 5.4), ('C', 5.4, 8.4), ('D', 8.4, 12.0), ('E', 12.0, 14.4), ('F', 14.4, 17.2), ('G', 17.2, 19.4), ('H', 19.4, 26.0)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    from salon import rotulo
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_guisante.json')); bla, dor = K.bla, K.dor; K.noche(1); K.ltu.data.energy = 0; K.laf.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + [K.nota] + arbol(A.di): o.hide_render = True
    for o in N.C.objects:
        if o.name.startswith('vaso'): o.hide_render = True
    PX, PY = .30, -.14; vj = torno; perfil = [(.001, .006), (.12, .006), (.175, .028), (.18, .031), (.17, .022), (.11, .0), (.001, .0)]
    PP = vacio('platog', None, (PX, PY, Z)); torno('pl', perfil, bla, PP, 48); gu = mat('guis', (.16, .42, .05), .35, sss=.1, coat=.5); G1 = esf('gu1', (0, 0, 0), (.017,) * 3, gu); G2 = esf('gu2', (0, 0, 0), (.017,) * 3, gu)
    CM = vacio('campana'); pc = mat('platac', (.80, .80, .82), .12, me=1); torno('cm', [(.165, 0), (.163, .04), (.145, .10), (.105, .145), (.05, .168), (.001, .172)], pc, CM, 48, grosor=.004); esf('cm2', (0, 0, .185), (.018, .018, .018), pc, CM)
    TE = vacio('tened'); cil('t1', (0, 0, 0), (0, 0, -.15), .006, pc, TE, .004); caja('t2', (0, 0, .015), (.026, .006, .03), pc, TE, .003); [cil('t3', (x, 0, .03), (x, 0, .072), .0024, pc, TE, seg=8) for x in (-.010, -.0033, .0033, .010)]
    P2 = vacio('platoc', None, (-.02, -.17, Z)); torno('pl', perfil, bla, P2, 48)
    for i in range(16): a = i * 2.4; r = .036 * math.sqrt(i % 9); o = esf('cr', (r * math.cos(a), r * math.sin(a), .034 + .038 * (i // 9)), (.028, .046, .027), dor, P2, 20); o.rotation_euler.z = a * 1.7
    GO = vacio('toque', A.c, (0, .012, .085)); tela = mat('tela', (.88, .88, .86), .85, sheen=.4); torno('to1', [(.082, -.02), (.086, .055)], tela, GO, 40, grosor=.006); fundir('to2', [((.055 * math.cos(a), .055 * math.sin(a), .085), (.052, .052, .045)) for a in np.linspace(0, 6.28, 8)[:-1]] + [((0, 0, .10), (.07, .07, .05))], tela, GO, .008, 3)
    # monigote de los Inocentes: un muñeco de papel pegado en la espalda
    MO = vacio('moni', P.t, (0, .262, .20)); pa = mat('papelm', (.95, .95, .92), .8, em=.08); pts = [(-.035, .15), (-.045, .20), (-.02, .24), (.02, .24), (.045, .20), (.035, .15), (.13, .13), (.13, .08), (.045, .08), (.045, .0), (.08, -.14), (.025, -.14), (0, -.03), (-.025, -.14), (-.08, -.14), (-.045, .0), (-.045, .08), (-.13, .08), (-.13, .13)]
    o = malla('mon', [(x, 0, z) for x, z in pts], [tuple(range(len(pts)))], pa, MO, False); m_ = o.modifiers.new('s', 'SOLIDIFY'); m_.thickness = .004
    tn = mat('tintam', (.03, .03, .035), .6)
    for x in (-.017, .017): esf('mo', (x, .004, .205), (.006, .003, .008), tn, MO, 10)
    b_ = Tubo('mob', tn, 12, 8); b_.o.parent = MO; b_.pon([(-.02, .005, .182), (0, .005, .172), (.02, .005, .182)], [.003])
    luz('Lfre2', 'AREA', (-.8, -3.2, 2.0), 34, (1, .86, .70), 1.6, (0, .2, .9))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bp = (boca_de(ENV.get(k, []), T) for k in ('noele', 'pavoe'))
        ver(P.todo + A.todo, True); ver(arbol(A.di), False); ver(arbol(GO), True); K.AF.location = (1.02, .08, Z); K.tc_.body = '200°' if T > 14.4 else '--'; emision(K.vent, 1.0 * (T > 14.4)); ver(arbol(MO), T > 17.2); ver(arbol(TE), False); ver(arbol(P2), T >= 14.4)
        h = suave(T, 1.7, 2.05); CM.location = (PX - .20 * h, PY - .02 * h, Z + .012 + .30 * h); CM.rotation_euler = (0, -.5 * h, 0); ver(arbol(CM), pl == 'A'); G1.location = (PX, PY, Z + .024); G2.location = (PX + .05, PY - .02, Z + .024); ver([G1], T < 10.1); ver([G2], 6.9 < T < 14.4); ver(arbol(PP), T < 14.4)
        av = dict(loc=(-.30, .14, Z), giro=14, boca=bp, parp=max(.14, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=.8, cejas=(-.2, .1), alas=((14 + 50 * h * (pl == 'A'), 20 + 60 * h * (pl == 'A')), (18, 0))); no = dict(loc=(.44, .74, 0), giro=-14, boca=bn, parp=max(.14, parpadeo(T)), incl=3 + 1.2 * math.sin(T * 1.6), L=(.68, .36, Z + .05), R=(.18, .36, Z + .05), palma=((0, -.2, -1),) * 2)
        if pl == 'A':    # hoy, menú de dieta
            camara((.0, -2.60 + .12 * suave(t, 0, 3), 1.36), (.0, .3, 1.02), 52); c_ = suave(t, 2.0, 2.2); no.update(cab=(4 + 12 * c_, -18 + 10 * c_, 0), ojos=(-4, -8 * c_), cejas=(1.1 - .9 * c_, .3 * c_)); av.update(cab=(0, 14 - 18 * c_, 4 * math.sin(t * 4) * (bp > .1)))
        elif pl == 'B':  # ¿esto es todo?
            z_ = t < 1.0; ver(A.todo + arbol(GO), False)
            if z_: camara((PX, -.62 + .05 * t, Z + .20), (PX, PY, Z + .025), 30)
            else: camara((.42, -1.06, 1.26), (.44, .5, 1.17), 42); no.update(giro=-6, incl=5, cab=(14 - 14 * suave(t, 1.25, 1.45), 0 - 22 * suave(t, 1.25, 1.45), 0), cejas=(.5, .5), parp=.10)
            ver(P.todo, not z_); ver(arbol(MO), False)
        elif pl == 'C':  # viene con guarnición
            camara((-.12, -1.42 + .08 * suave(t, 0, 3), 1.42), (-.10, .1, 1.24), 46); k_ = suave(t, .9, 1.4); av.update(giro=10, cab=(6 * k_, 18 * k_, 0), alas=((14 + 48 * k_, 30 + 45 * k_), (18, 0)), cejas=(.3, .3), parp=.30); no.update(cab=(10 * k_, -22, 0), cejas=(.8, .2)); G2.location = (PX + .05, PY - .02, Z + .024 + .30 * (1 - suave(t, 1.35, 1.6))); ver([G2], t > 1.35)
        elif pl == 'D':  # lo pincha y lo mastica muy serio
            camara((.40, -1.02 + .06 * suave(t, 0, 3.4), 1.24), (.44, .5, 1.12), 40); ver(A.todo + arbol(GO), False); m_ = suave(t, .55, 1.25); s_ = suave(t, 1.75, 2.05); mu = V((.44, .43, 1.045)); pr = V((.24, .16, .74)).lerp(mu + V((-.13, -.10, -.10)), m_ * (1 - s_)); ma = .22 * abs(math.sin(t * 7)) * (1.85 < t < 2.7); no.update(giro=-4, incl=2, cab=(8 - 8 * m_, 0, 0), cejas=(-.2 + .9 * suave(t, 2.6, 2.8), .4), parp=max(.32, parpadeo(T)), boca=max(bn, ma, .7 * (1.35 < t < 1.72)), R=pr, L=(.66, .38, .70), palma=((0, -.2, -1), (.9, .3, .5)), cierra=(.3, .85))
            ver(arbol(TE), True); d_ = V((.55, .45, .62)).normalized(); TE.location = pr + V((.045, .02, .035)); TE.rotation_euler = d_.to_track_quat('Z', 'Y').to_euler(); G1.location = TE.location + d_ * .078; ver([G1], .3 < t < 1.70)
        elif pl == 'E':  # el pavo aguanta la risa
            camara((-.28, -1.08 + .08 * suave(t, 0, 2.4), 1.50), (-.30, .1, 1.44), 42); ver(P.todo, False); tb = math.sin(T * 38) * suave(t, .1, 1.0); av.update(giro=0, cab=(2 * tb, 16 * (1 - suave(t, 1.05, 1.2)), 2 * tb), cejas=(.7, -.2), parp=.40, cola=.8 + .1 * tb, alas=((16 + 3 * tb, 0), (16 - 3 * tb, 0)))
        elif pl == 'F':  # ¡inocente! y aparecen las croquetas
            k_ = salto(t, .15, .35); camara((.04, -2.35 + .12 * suave(t, 0, 2.8), 1.34), (.04, .3, 1.04), 50); P2.location = (.12 + .10 * k_, -.17, Z + .10 * math.sin(math.pi * suave(t, .1, .5))); av.update(cola=1, cab=(-6, 6, 6 * math.sin(t * 9)), cejas=(1, -.2), alas=((60 + 14 * math.sin(t * 12), 40), (60 - 14 * math.sin(t * 12), 20)), cuello=(0, 0, .04)); g_ = suave(t, .5, .8); no.update(cab=(12 * g_, -10, 0), cejas=(1.4 * g_, -.4 * g_), parp=.14 - .12 * g_, boca=max(bn, .4 * g_ * (t < 1.6)))
        elif pl == 'G':  # el monigote en la espalda
            camara((.46, -1.9, 1.34), (.46, .3, 1.10), 44); g_ = suave(t, .1, .7); no.update(loc=(.46, .66, 0), giro=-14 - 166 * g_, incl=2, cab=(0, 0, 0), L=None, R=None, palma=(None, None)); av.update(loc=(-.42, .14, Z), cab=(0, 24, 0), cejas=(.6, 0)); ver(arbol(P2) + arbol(PP), False)
        else:            # las de verdad, en la web
            camara((.0, -2.68 + .20 * suave(t, 0, 6), 1.38), (.0, .3, 1.02), 53); P2.location = (.14, -.17, Z); av.update(giro=8, cola=1, cab=(-3 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * math.sin(t * 2.4)), cejas=(.3, 0), alas=((40 + 10 * math.sin(t * 5), 50), (30, 10)), cuello=(0, 0, .03)); no.update(cab=(8, -10, 4 * math.sin(t * 2)), cejas=(.6, 0), parp=max(.30, parpadeo(T)), boca=.3 * abs(math.sin(t * 8)), R=(.24, .36, .80), cierra=(.25, .5))
        P.pon(**no); A.pon(**av); return pl

    def cajas():
        d = {}
        if not P.todo[1].hide_render: q = P.c.matrix_world; d['hnoel'] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[1].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.17, .17) for z in (-.15, .28)]
        d['guis'] = [V((PX + x, PY, Z + z)) for x in (-.05, .05) for z in (0, .06)]; d['moni'] = [MO.matrix_world @ V((x, .01, z)) for x in (-.14, .14) for z in (-.15, .25)]; d['crok'] = [P2.location + V((x, 0, z)) for x in (-.18, .18) for z in (0, .12)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
