"""Reel de Recetas (29/12): «¿Qué quieres cenar?» «Me da igual». Uso: igual.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('pavoh', 0, 1.14, 0.4), ('noelh', 14.14, 14.8, 1.95), ('pavoh', 1.69, 2.45, 4.0), ('noelh', 15.45, 15.73, 5.1), ('pavoh', 3.11, 3.82, 6.6), ('noelh', 16.37, 16.76, 7.8), ('pavoh', 4.19, 4.85, 9.2), ('noelh', 17.15, 17.93, 10.4), ('pavoh', 5.51, 6.92, 12.3), ('noelh', 18.33, 19.09, 14.3), ('noelh', 19.5, 20.0, 18.2), ('noelh', 20.17, 21.09, 19.1), ('pavoh', 7.42, 11.09, 20.9)]
PL = [('A', 0, 3.3), ('B', 3.3, 6.0), ('C', 6.0, 8.6), ('D', 8.6, 11.8), ('E', 11.8, 14.0), ('F', 14.0, 15.7), ('G', 15.7, 17.5), ('H', 17.5, 20.5), ('I', 20.5, 26.5)]
CAMP = (3.55, 6.25, 8.85, 17.9)   # cuándo se levanta la campana con cada plato
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_igual.json')); bla, dor = K.bla, K.dor; K.noche(1); K.ltu.data.energy = 0; K.laf.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + [K.nota] + arbol(A.di): o.hide_render = True
    for o in N.C.objects:
        if o.name.startswith('vaso'): o.hide_render = True
    PX, PY = .16, -.13; rn = np.random.default_rng(4)
    def plato(n, r=1.):
        e = vacio(n, None, (PX, PY, Z)); torno('pl', [(.001 * r, .006), (.12 * r, .006), (.175 * r, .028), (.18 * r, .031), (.17 * r, .022), (.11 * r, .0), (.001, .0)], bla, e, 48); return e
    # pescado a la plancha con limón
    P1 = plato('pez', 1.15); es = mat('escama', (.12, .24, .38), .25, me=.15, coat=.6, bump=.5, esc=70); q = vacio('pezc', P1, (0, 0, .045)); q.rotation_euler.z = -.12; fundir('pz1', [((-.10, 0, 0), (.055, .040, .032)), ((-.03, 0, .004), (.075, .055, .036)), ((.05, 0, 0), (.065, .042, .030)), ((.11, 0, 0), (.035, .022, .020))], es, q, .006, 5)
    [setattr(esf('pz2', (.155, y, .0), (.036, .016, .010), es, q, 16), 'rotation_euler', (0, 0, a)) for y, a in ((.022, .7), (-.022, -.7))]; esf('pz3', (-.125, -.026, .016), (.010, .005, .010), mat('ojop', (.95, .95, .9), .2), q, 12); esf('pz4', (-.125, -.031, .016), (.005, .003, .005), mat('negro', (0, 0, 0)), q, 10); lm = mat('limon', (1, .78, .05), .35, sss=.2)
    for x, y in ((-.02, -.105), (.06, -.10), (.12, -.07)): cil('lim', (x, y, .030), (x, y - .008, .038), .030, lm, P1); cil('lim2', (x, y - .008, .038), (x, y - .009, .039), .024, mat('limonc', (1, .90, .45), .3, sss=.3), P1)
    # ensalada
    P2 = plato('ensa'); ve = [mat(f'hoja{i}', c, .45, sss=.15, coat=.3) for i, c in enumerate(((.14, .42, .05), (.30, .55, .10), (.08, .28, .05)))]
    for i in range(46):
        a = i * 2.4; r = .105 * math.sqrt((i % 23) / 23); h = .035 + .075 * (1 - r / .12) * (.4 + .6 * (i // 23)); o = esf('hj', (r * math.cos(a), r * math.sin(a), h), (.040, .026, .006), ve[i % 3], P2, 14); o.rotation_euler = (rn.uniform(-.8, .8), rn.uniform(-.8, .8), a)
    for i in range(7): a = i * .9 + .3; esf('tom', (.075 * math.cos(a), .075 * math.sin(a), .085), (.022,) * 3, mat('tomate', (.75, .04, .02), .15, sss=.1, coat=1), P2, 18)
    # tortilla con un trozo de menos
    P3 = plato('torti', 1.05); to = mat('tort', (.86, .50, .08), .45, sss=.1, bump=.6, esc=26, coat=.2); vs = [(.001, .012), (.10, .012), (.135, .025), (.143, .045), (.135, .066), (.10, .078), (.001, .080)]; torno('to', vs, to, P3, 64, None, (math.radians(-60), math.radians(255)))
    pa_ = mat('patat', (.90, .72, .30), .6, bump=.7, esc=40)
    for a in (math.radians(-60), math.radians(255)): w = [(r_ * math.cos(a), r_ * math.sin(a), z) for r_, z in vs]; malla('toc', w, [tuple(range(len(w)))], pa_, P3, False)
    for i in range(9): a = math.radians(-40 + 34 * i); r = .05 + .05 * (i % 2); esf('tq', (r * math.cos(a), r * math.sin(a), .079 - .012 * (i % 2)), (.022, .016, .003), mat('tostado', (.42, .19, .03), .6), P3, 12)
    # croquetas
    P4 = plato('croq')
    for i in range(14): a = i * 2.4; r = .040 * math.sqrt(i % 9); o = esf('cr', (r * math.cos(a), r * math.sin(a), .034 + .036 * (i // 9)), (.028, .046, .027), dor, P4, 20); o.rotation_euler.z = a * 1.7
    PLA = (P1, P2, P3, P4)
    CM = vacio('campana'); pc = mat('platac', (.80, .80, .82), .12, me=1); torno('cm', [(.190, 0), (.188, .04), (.168, .10), (.120, .150), (.06, .176), (.001, .180)], pc, CM, 48, grosor=.004); esf('cm2', (0, 0, .193), (.018, .018, .018), pc, CM)
    GO = vacio('toque', A.c, (0, .012, .085)); tela = mat('tela', (.88, .88, .86), .85, sheen=.4); torno('to1', [(.082, -.02), (.086, .055)], tela, GO, 40, grosor=.006); fundir('to2', [((.055 * math.cos(a), .055 * math.sin(a), .085), (.052, .052, .045)) for a in np.linspace(0, 6.28, 8)[:-1]] + [((0, 0, .10), (.07, .07, .05))], tela, GO, .008, 3)
    CQ = esf('croqn', (0, 0, 0), (.028, .046, .027), dor); luz('Lfre2', 'AREA', (-.8, -3.2, 2.0), 34, (1, .86, .70), 1.6, (0, .2, .9))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bp = (boca_de(ENV.get(k, []), T) for k in ('noelh', 'pavoh')); di = {'B': 0, 'C': 1, 'D': 2}.get(pl, 3)
        ver(P.todo + A.todo, True); ver(arbol(A.di), False); ver(arbol(GO), True); K.AF.location = (1.0, .06, Z); K.tc_.body = '200°' if T > 15.7 else '--'; emision(K.vent, 1.0 * (T > 15.7)); ver([CQ], False)
        h = 0 if pl in 'AEFG' else suave(T, CAMP[di], CAMP[di] + .28); CM.location = (PX - .16 * h, PY - .02 * h, Z + .012 + .30 * h); CM.rotation_euler = (0, -.5 * h, 0); ver(arbol(CM), pl in 'ABCDG' or (pl == 'H' and t < 1.6))
        for i, p in enumerate(PLA): ver(arbol(p), i == di and pl not in 'EF')
        av = dict(loc=(-.30, .14, Z), giro=14, boca=bp, parp=max(.12, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=.8, cejas=(.5, 0), alas=((14 + 40 * h, 20 + 60 * h), (18, 0))); no = dict(loc=(.44, .74, 0), giro=-14, boca=bn, parp=max(.24, parpadeo(T)), incl=3 + 1.2 * math.sin(T * 1.6), L=(.68, .36, Z + .05), R=(.22, .36, Z + .05), palma=((0, -.2, -1),) * 2)
        if pl == 'A':    # ¿qué quieres cenar?
            camara((.0, -2.62 + .12 * suave(t, 0, 3.2), 1.36), (.0, .3, 1.02), 52); g_ = suave(t, 1.35, 1.6); av.update(cab=(0, 24, 5 * math.sin(t * 5) * (bp > .1))); no.update(cab=(3, -20 * (1 - .7 * g_), 6 * g_), cejas=(.2 + .5 * g_, 0), lad=2 * g_)
        elif pl in 'BCD':   # tres platos y tres veces que no, cada vez más cerca
            i = di; camara((.03 * i, -2.45 + .12 * i, 1.34), (.02 * i, .3, 1.02), 50 - 2 * i); n0 = (1.55, 1.6, 1.5)[i]; ne_ = suave(t, n0 - .1, n0) * (1 - suave(t, n0 + .7, n0 + .9)); av.update(cab=(0, 20 * (t < 1.2) - 8 * (t >= 1.2), 4 * math.sin(t * 6) * (bp > .1)), cejas=(.7 - .4 * i, .1 + .2 * i), parp=.10 + .10 * i); mira = suave(t, .35, .55)
            no.update(cab=(4 + 9 * mira * (1 - ne_), -16 + 13 * math.sin(t * 13) * ne_ * (i != 1), (0, -9 * ne_, 0)[i]), ojos=(-6, -9 * mira * (1 - ne_)), cejas=((.6, .1, -.2)[i], (-.1, .2, .5)[i] * (.3 + .7 * ne_)), parp=(.16, .30, .30)[i] + .2 * ne_)
        elif pl == 'E':  # ¿entonces qué quieres?
            camara((-.28, -1.10 + .10 * suave(t, 0, 2.2), 1.50), (-.30, .1, 1.43), 42); av.update(giro=0, cab=(2 + 3 * math.sin(t * 6) * (bp > .1), 14, 5 * math.sin(t * 5) * (bp > .1)), ojos=(8, 0), cejas=(-.5, 1), parp=.24, cuello=(0, -.02, .05), alas=((62, 60), (62, 60))); ver(P.todo, False)
        elif pl == 'F':  # me da igual
            camara((.40, -1.02 + .06 * suave(t, 0, 1.7), 1.26), (.44, .5, 1.16), 40); g_ = suave(t, .1, .35) * (1 - suave(t, 1.1, 1.4)); no.update(giro=-4, incl=0, lad=3 * g_, cab=(2, -12, 9 * g_), cejas=(.9 * g_, -.1), parp=.34, L=(.72, .28, .82 + .16 * g_), R=(.18, .28, .82 + .16 * g_), palma=((0, -.5, 1), (0, -.5, 1)), cierra=(.1, .1)); ver(A.todo + arbol(GO), False)
        elif pl == 'G':  # el pavo mira a cámara
            q = suave(t, .55, .7); camara((-.28, -1.02 + .12 * suave(t, 0, 1.8), 1.50), (-.30, .1, 1.45), 40); av.update(giro=0, cab=(0, 18 * (1 - q), 0), ojos=(10 * (1 - q), 0), cejas=(-.4, .7), parp=.44, cuello=(0, 0, .04), alas=((16, 0), (16, 0))); ver(P.todo + arbol(CM) + arbol(P4), False)
        elif pl == 'H':  # ¡eso quería yo!
            camara((.12, -2.42 + .22 * suave(t, .5, 1.2), 1.34), (.12, .3, 1.02), 49); g_ = suave(t, .55, .75); k = abs(math.sin(t * 9)) * g_ * (t < 2.4); no.update(loc=(.44, .74, .03 * k), incl=3 * (1 - g_), cab=(4 - 12 * g_, -12, 5 * math.sin(t * 9) * g_), cejas=(.2 + 1.2 * g_, .1 - .7 * g_), parp=.30 - .26 * g_, L=(mez(.68, .72, g_), mez(.36, .40, g_), mez(Z + .05, 1.10 + .05 * k, g_)), R=(mez(.22, .16, g_), mez(.36, .40, g_), mez(Z + .05, 1.10 + .05 * k, g_)), palma=((0, -1, .1),) * 2 if g_ > .4 else ((0, -.2, -1),) * 2, cierra=(.05, .05)); av.update(cab=(0, 14, -6 * g_), cejas=(-.3, .5), parp=.42)
        else:            # las ideas, en la web
            camara((.0, -2.68 + .20 * suave(t, 0, 6), 1.38), (.0, .3, 1.02), 53); ma = .32 * abs(math.sin(t * 8)); w = suave(t, .2, .5); av.update(giro=8, cola=1, cab=(-3 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * math.sin(t * 2.4)), cejas=(.3, .2), alas=((40 + 10 * math.sin(t * 5), 50), (30, 10)), cuello=(0, 0, .03), parp=.22); mu = V((.36, .40, 1.02)); no.update(cab=(6, -8, 4 * math.sin(t * 2)), cejas=(.8, -.2), parp=max(.34, parpadeo(T)), boca=ma, R=(.27, .33, .94), palma=((0, -.2, -1), (.9, .3, .5)), cierra=(.3, .6)); CQ.location = (.345, .310, .985); CQ.rotation_euler = (0, 0, 1.2); ver([CQ], True)
        P.pon(**no); A.pon(**av); return pl

    def cajas():
        d = {}
        if not P.todo[1].hide_render: q = P.c.matrix_world; d['hnoel'] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[1].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.17, .17) for z in (-.15, .28)]
        d['plato'] = [V((PX + x, PY, Z + z)) for x in (-.21, .21) for z in (0, .14)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
