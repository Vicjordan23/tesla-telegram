"""Reel de Recetas (1/1): «este año, nada de fritos»… y llegan los churros. Uso: churros.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelm', 8.5, 9.25, 0.4), ('noelm', 9.73, 10.79, 1.15), ('pavoi', 8.59, 9.15, 4.2), ('noelm', 12.2, 13.12, 7.5), ('pavoi', 9.61, 10.73, 9.6), ('noelm', 14.16, 14.73, 12.6), ('noelm', 15.64, 16.46, 14.1), ('noelm', 17.08, 17.89, 15.1), ('pavoi', 11.38, 14.51, 20.6)]
PL = [('A', 0, 3.4), ('B', 3.4, 6.2), ('C', 6.2, 9.2), ('D', 9.2, 11.5), ('E', 11.5, 13.8), ('F', 13.8, 17.0), ('G', 17.0, 20.2), ('H', 20.2, 26.5)]
ABRE = 3.75
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_churros.json')); bla = K.bla; K.noche(1); K.ltu.data.energy = 0; K.laf.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + [K.nota] + arbol(A.di) + K.CC + [o for o in N.C.objects if o.name.startswith('vaso')]: o.hide_render = True
    # churro: lazo con estrías y azúcar por encima
    chu = mat('churro', (.62, .29, .065), .7, bump=.7, esc=90, sss=.05); az = mat('azucar', (.95, .92, .86), .5, em=.12); r_ = np.random.default_rng(3)
    def churro(par, loc=(0, 0, 0), rot=(0, 0, 0), k=1., lazo=True):
        e = vacio('chur', par, loc); e.rotation_euler = rot; n = 40; ns = 24; vs = []; ce = []
        for j in range(n):
            u = j / (n - 1)
            if lazo: a = mez(-.80, math.pi + .80, u); c = np.array((.058 * math.cos(a) * (1 if 0 < a < math.pi else .55 + .45 * math.cos(min(abs(a), abs(a - math.pi)) * 1.9)), .075 * math.sin(a) + .010, 0))
            else: c = np.array((mez(-.085, .085, u), .010 * math.sin(u * math.pi), 0))
            ce.append(c)
        ce = np.array(ce); tg = np.gradient(ce, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]
        for j in range(n):
            q = np.array((-tg[j][1], tg[j][0], 0)); r = .0155 * min(1, .55 + 6 * min(j, n - 1 - j) / n)
            for i in range(ns): a = i * 2 * math.pi / ns; w = r * (1 + .17 * math.cos(6 * a)); vs.append(tuple(ce[j] + w * (math.cos(a) * q + math.sin(a) * np.array((0, 0, 1)))))
        fs = [(j * ns + i, j * ns + (i + 1) % ns, (j + 1) * ns + (i + 1) % ns, (j + 1) * ns + i) for j in range(n - 1) for i in range(ns)] + [tuple(range(ns))[::-1], tuple((n - 1) * ns + i for i in range(ns))]
        malla('chm', vs, fs, chu, e)
        for _ in range(26): j = r_.integers(2, n - 2); a = r_.uniform(.3, 2.8); esf('azu', tuple(ce[j] + .0175 * (math.cos(a) * np.array((-tg[j][1], tg[j][0], 0)) + math.sin(a) * np.array((0, 0, 1)))), (.0022,) * 3, az, e, 6)
        e.scale = (k,) * 3; return e
    PX, PY = .10, -.14; PT = vacio('platoch', None, (PX, PY, Z)); torno('pl', [(.001, .006), (.13, .006), (.19, .028), (.196, .031), (.185, .022), (.12, .0), (.001, .0)], bla, PT, 48)
    CH = []
    for i in range(12): p = i % 5; h = i // 5; a = p * 1.257 + h * .6; q = (.085, .062, .02)[h]; CH.append(churro(PT, (q * math.cos(a), q * math.sin(a), .034 + .031 * h), (.10 * math.cos(a), .10 * math.sin(a), a + .7), 1.0))
    # taza de chocolate
    TZ = vacio('choco', None, (.50, -.17, Z)); torno('tz', [(.001, 0), (.040, .002), (.056, .085), (.050, .083), (.036, .012), (.001, .010)], bla, TZ, 36); aro('tz2', (.064, 0, .045), .024, .008, bla, TZ, (math.pi / 2, 0, 0), 20); cho = mat('chocol', (.060, .018, .006), .12, coat=1); cil('tz3', (0, 0, .068), (0, 0, .072), .049, cho, TZ, seg=36)
    MA = churro(None, (0, 0, 0), (0, 0, 0), 1.15); MO = [esf('manch', (x, -.236, z), (.016, .007, .010), cho, P.c, 12) for x, z in ((-.045, .100), (.040, .108), (.004, .050), (.062, .085))]
    CM = vacio('campana'); pc = mat('platac', (.80, .80, .82), .12, me=1); torno('cm', [(.205, 0), (.203, .04), (.180, .10), (.128, .150), (.06, .176), (.001, .180)], pc, CM, 48, grosor=.004); esf('cm2', (0, 0, .193), (.018, .018, .018), pc, CM)
    GO = vacio('toque', A.c, (0, .012, .085)); tela = mat('tela', (.88, .88, .86), .85, sheen=.4); torno('to1', [(.082, -.02), (.086, .055)], tela, GO, 40, grosor=.006); fundir('to2', [((.055 * math.cos(a), .055 * math.sin(a), .085), (.052, .052, .045)) for a in np.linspace(0, 6.28, 8)[:-1]] + [((0, 0, .10), (.07, .07, .05))], tela, GO, .008, 3)
    hu = mat('humo', (.85, .88, .95), 1, alfa=.07); HU = [esf('hum', (0, 0, 0), .03, hu, seg=12) for _ in range(7)]; luz('Lfre2', 'AREA', (-.8, -3.2, 2.0), 34, (1, .86, .70), 1.6, (0, .2, .9))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bp = (boca_de(ENV.get(k, []), T) for k in ('noelm', 'pavoi'))
        ver(P.todo + A.todo, True); ver(arbol(A.di), False); ver(arbol(GO), True); K.AF.location = {'D': (.16, .02, Z)}.get(pl, (.06, 1.98, .81) if pl in 'ABFH' else (4, 0, 0)); K.tc_.body = '200°'; emision(K.vent, .8); h = suave(T, ABRE, ABRE + .28); CM.location = (PX - .20 * h, PY - .02 * h, Z + .012 + .30 * h); CM.rotation_euler = (0, -.5 * h, 0); ver(arbol(CM), pl in 'AB'); ver(arbol(PT), True); ver(arbol(TZ), T >= 13.8)
        qued = 12 if pl != 'G' and pl != 'H' else (max(3, 9 - int(t / .55)) if pl == 'G' else 2); [ver(arbol(e), i < qued) for i, e in enumerate(CH)]; ver(MO, pl in 'GH'); ma = None
        for i, o in enumerate(HU): v = (T * .45 + i / 7) % 1; o.location = (PX + .06 * math.sin(i * 2.4 + v * 4), PY + .03 * math.cos(i * 3), Z + .10 + .34 * v); o.scale = (.6 + 1.6 * v,) * 3; ver([o], False)
        av = dict(loc=(-.34, .14, Z), giro=14, boca=bp, parp=max(.12, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=.8, cejas=(.5, 0), alas=((14 + 40 * h * (pl == 'B'), 20 + 60 * h * (pl == 'B')), (18, 0))); no = dict(loc=(.40, .74, 0), giro=-12, boca=bn, parp=max(.20, parpadeo(T)), incl=3 + 1.2 * math.sin(T * 1.6), L=(.64, .36, Z + .05), R=(.18, .36, Z + .05), palma=((0, -.2, -1),) * 2)
        if pl == 'A':    # este año, nada de fritos
            camara((.02, -2.62 + .14 * suave(t, 0, 3.2), 1.36), (.02, .3, 1.02), 52); g_ = suave(t, .3, .55); sw = math.sin(t * 7) * .05 * (t > 1.1) * (t < 2.4); no.update(L=(.62 + sw, .24, mez(Z + .05, 1.20, g_)), palma=((0, -1, .1), (0, -.2, -1)), cierra=(.08, .25), cab=(-3, -8 + 8 * math.sin(t * 7) * (1.1 < t < 2.4), 0), cejas=(.4, .5), parp=.26); av.update(cab=(0, 24, 0), cejas=(-.1, .5), parp=.36)
        elif pl == 'B':  # churros
            camara((.05, -2.36 + .16 * suave(t, .4, 1.0), 1.34), (.05, .3, 1.02), 49); m_ = suave(t, .45, .7); av.update(cab=(0, 20, 5 * math.sin(t * 6) * (bp > .1)), cejas=(.8, 0)); no.update(cab=(4 + 9 * m_, -16, 0), ojos=(-6, -9 * m_), cejas=(.2 + .9 * m_, -.4 * m_), parp=.26 - .22 * m_)
        elif pl == 'C':  # la tentación, y «eso es frito»
            camara((.36, -1.02 + .08 * suave(t, 0, 3), 1.26), (.40, .5, 1.17), 41); ver(A.todo + arbol(GO), False); vis = max(suave(t, .35, .5) * (1 - suave(t, .75, .85)), suave(t, 1.0, 1.08) * (1 - suave(t, 1.18, 1.28))); fi = suave(t, 1.28, 1.42); no.update(giro=-4, incl=0, cab=(2 + 6 * vis, -6 * vis, 6 * math.sin((t - 1.3) * 9) * (1.3 < t < 2.4) * .5), ojos=(-8 * vis, -12 * vis), cejas=(.8 * vis + .1, .2 + .6 * fi), parp=.06 + .22 * fi, L=(.68, .30, .86), palma=((0, -1, .2), None), cierra=(.1, .3))
        elif pl == 'D':  # es freidora de aire
            camara((-.02, -1.86 + .10 * suave(t, 0, 2.3), 1.40), (-.05, .1, 1.16), 49); av.update(giro=2, loc=(-.32, .10, Z), cab=(0, 10, 5 * math.sin(t * 5) * (bp > .1)), ojos=(6, 0), cejas=(-.2, .6), parp=.40, alas=((20, 0), (62, 50))); ver(P.todo + arbol(PT), False)
        elif pl == 'E':  # ah
            camara((.38, -1.0 + .14 * suave(t, 0, 2.2), 1.26), (.40, .5, 1.18), 39); ver(A.todo + arbol(GO), False); g_ = suave(t, .75, .95); no.update(giro=-3, incl=0, cab=(-2 * g_, 0, 5 * g_), ojos=(0, 0), cejas=(-.1 + 1.2 * g_, .5 * (1 - g_)), parp=.36 - .30 * g_)
        elif pl == 'F':  # entonces, ponme doce
            camara((.05, -2.40 + .16 * suave(t, 0, 3), 1.34), (.05, .3, 1.02), 49); q = suave(t, .5, .75); no.update(cab=(2, -18, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.6, 0), parp=.30, L=(.60, .22, mez(Z + .05, 1.0, q)), palma=((0, -.3, 1), (0, -.2, -1)), cierra=(.05, .25)); av.update(cab=(0, 24 * (1 - suave(t, 2.5, 2.7)), 0), cejas=(-.4, .8), parp=.44)
        elif pl == 'G':  # mojando
            f = (t / 1.07) % 1; camara((.40, -1.36 + .10 * suave(t, 0, 3), 1.24), (.40, .4, 1.03), 45); ver(A.todo + arbol(GO), False); cu = V((.50, -.16, Z + .15)); bo_ = V((.40, .42, 1.085)); k = suave(f, .30, .52) * (1 - suave(f, .84, 1.0)); h = (cu + V((.03, .06, .07))).lerp(bo_ + V((.10, -.04, -.03)), k); mo = (cu).lerp(bo_ + V((.02, -.03, .015)), k); ma = (mo, (math.radians(90 - 60 * k), 0, math.radians(-20 - 60 * k))); no.update(giro=-2, incl=8 * (1 - k), L=h, palma=((-.4, .3, -1), (0, -.2, -1)), cierra=(.7, .25), cab=(12 * (1 - k), 6 * (1 - k), 4 * math.sin(T * 9) * k), ojos=(0, -8 * (1 - k)), cejas=(.8, 0), parp=.10 + .4 * k, boca=.55 * suave(f, .38, .5) * (1 - suave(f, .54, .6)) + .3 * abs(math.sin(T * 11)) * (f > .62)); ver(arbol(MA), f < .56 or f > .92)
        else:            # los churros, en la web
            camara((.0, -2.62 + .20 * suave(t, 0, 6), 1.36), (.0, .3, 1.02), 52); w = math.sin(t * 2.4); av.update(cab=(-2 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * w), alas=((40, 40 + 10 * math.sin(t * 5)), (20, 10)), cola=.9); no.update(cab=(3, -10, 4 * w), cejas=(.7, -.1), parp=.38, boca=.25 * abs(math.sin(T * 9)) * (t < 4))
        ver(arbol(MA), ma is not None and not MA.children[0].hide_render if pl == 'G' else False)
        if ma: MA.location, MA.rotation_euler = ma
        P.pon(**no); A.pon(**av); return pl

    def cajas():
        d = {}
        if not P.todo[1].hide_render: q = P.c.matrix_world; d['hnoel'] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        d['plato'] = [V((PX + x, PY - .15, Z + z)) for x in (-.21, .21) for z in (0, .14)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
