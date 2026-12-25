"""Reel de Recetas (8/1): ninguna tapa es la del táper. Uso: tapa.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('pavon', 0.01, 0.79, 0.7), ('noelx', 5.2, 5.82, 6.2), ('noelx', 6.67, 7.34, 8.5), ('pavon', 1.07, 2.38, 13.4), ('pavoj', 1.31, 4.73, 20.5)]
PL = [('A', 0, 3.0), ('B', 3.0, 5.6), ('C', 5.6, 7.8), ('D', 7.8, 10.0), ('E', 10.0, 13.0), ('F', 13.0, 15.4), ('G', 15.4, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_tapa.json')); bla, lat = K.bla, K.lat; K.noche(1); K.ltu.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + arbol(K.AF) + [K.nota, K.laf] + arbol(A.di) + [o for o in N.C.objects if o.name.startswith('vaso')]: o.hide_render = True
    luz('Lfre2', 'AREA', (-.8, -3.2, 2.0), 32, (1, .86, .70), 1.6, (0, .2, .9)); PX, PY = .14, -.10
    # el táper cuadrado con sus croquetas
    pl_ = mat('plast', (.10, .42, .62), .25, coat=.6); TU = vacio('taper'); [caja('tp', c, s_, pl_, TU, .008) for c, s_ in (((0, 0, .008), (.30, .22, .016)), ((-.147, 0, .055), (.012, .22, .11)), ((.147, 0, .055), (.012, .22, .11)), ((0, -.107, .055), (.30, .012, .11)), ((0, .107, .055), (.30, .012, .11)), ((0, -.114, .106), (.322, .014, .012)), ((0, .114, .106), (.322, .014, .012)), ((-.156, 0, .106), (.014, .24, .012)), ((.156, 0, .106), (.014, .24, .012)))]
    dor = bpy.data.materials['croq']; CR = []
    for i in range(18): o = esf('crq', (-.105 + .052 * (i % 5) + .02 * (i // 10), -.062 + .062 * ((i // 5) % 3), .040 + .040 * (i // 10)), (.026, .036, .025), dor, TU, 16); o.rotation_euler.z = i * 1.3; CR.append(o)
    # tapas de todas las formas menos la buena
    cols = [(.80, .10, .08), (.95, .60, .06), (.12, .50, .22), (.45, .12, .55), (.90, .90, .86), (.95, .40, .55), (.08, .20, .55), (.55, .75, .20)]; TP = []; rn = np.random.default_rng(5)
    for i in range(34):
        g = vacio('tapa'); m = mat(f'tpc{i % 8}', cols[i % 8], .35, coat=.5)
        if i % 3 == 0: r = .07 + .012 * (i % 5); cil('td', (0, 0, 0), (0, 0, .012), r, m, g, seg=40); aro('ta', (0, 0, .004), r, .008, m, g, seg=40); h = r
        elif i % 3 == 1: w = .13 + .02 * (i % 4); caja('tc', (0, 0, .006), (w, w, .014), m, g, .02); caja('tc2', (0, 0, .014), (w * .7, w * .7, .006), m, g, .012); h = w * .6
        else: w = .20 + .02 * (i % 3); caja('tr', (0, 0, .006), (w, w * .5, .014), m, g, .02); caja('tr2', (0, 0, .014), (w * .75, w * .3, .006), m, g, .008); h = w * .5
        TP.append((g, h))
    X = rn.random((34, 5)); DES = []
    for i in range(34):   # montón final: a los lados y delante, sin tapar el táper
        s_ = 1 if i % 2 else -1; x = PX + s_ * (.26 + .30 * X[i, 0]) * (1 if i % 5 else .9); y = -.24 + .34 * X[i, 1]; DES.append((x, y, Z + .004 + .016 * (i // 6), 10 * (X[i, 2] - .5), 10 * (X[i, 3] - .5), X[i, 4] * 6.28))
    BX = vacio('cajont'); mc = K.mad; [caja('bx', c, s_, mc, BX, .006) for c, s_ in (((0, 0, .006), (.44, .28, .012)), ((-.214, 0, .09), (.012, .28, .18)), ((.214, 0, .09), (.012, .28, .18)), ((0, -.134, .09), (.44, .012, .18)), ((0, .134, .09), (.44, .012, .18)))]; cil('bxt', (-.05, -.155, .10), (.05, -.155, .10), .008, lat, BX)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bp = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelx',), ('pavon', 'pavoj'))); u = lambda x, y: suave(t, x, y)
        ver(P.todo + A.todo, True); ver(arbol(A.di), False); TU.location = (PX, PY, Z + .001); TU.rotation_euler = (0, 0, 0); ver(CR, T < 17.6); ver(arbol(BX), pl in 'B'); [ver(arbol(g), T >= 3.0) for g, _ in TP]
        for (g, _), (x, y, z, rx, ry, rz) in zip(TP, DES): g.location = (x, y, z); g.rotation_euler = (math.radians(rx), math.radians(ry), rz); g.scale = (1, 1, 1)
        no = dict(loc=(.14, .60, 0), giro=-2, boca=bn, parp=max(.16, parpadeo(T)), incl=3, L=(.46, .20, Z + .06), R=(-.18, .22, Z + .06), palma=((0, -.2, -1),) * 2); av = dict(loc=(-.56, .12, Z), giro=18, boca=bp, parp=max(.34, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=.8, cejas=(.1, .3))
        if pl == 'A':    # ¿y la tapa?
            camara((-.08, -2.65 + .16 * u(0, 3), 1.42), (-.08, .3, 1.02), 52); no.update(cab=(8 * (1 - u(1.7, 1.9)), -16 * u(1.7, 1.9), 0), cejas=(.6, 0), boca=0, parp=.2, L=(PX + .22, -.02, Z + .08), R=(PX - .22, -.02, Z + .08), palma=((-1, 0, 0), (1, 0, 0))); av.update(cab=(4, 14, 4 * math.sin(t * 5) * (bp > .1)), cejas=(.5, .1))
        elif pl == 'B':  # vuelca el cajón de las tapas
            camara((-.02, -2.80, 1.46), (-.02, .3, 1.04), 53); q = u(.15, .7); h = V((PX, -.02, Z + .26 + .34 * q)); BX.location = h + V((0, 0, -.06)); BX.rotation_euler = (math.radians(118 * u(.5, .9)), 0, 0); no.update(L=h + V((.24, .03, .02)), R=h + V((-.24, .03, .02)), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.4, .4), cab=(4, 0, 0), cejas=(.7, .1), parp=.2); av.update(loc=(-.56, .12, Z + .05 * (abs(math.sin(t * 8))) * (.9 < t < 1.8)), cab=(-4, 16, 0), cejas=(1.2, -.4), parp=.03, boca=.6 * (.9 < t < 1.9), alas=((30 * u(.9, 1.1), 40), (10, 0)))
            for i, ((g, _), d) in enumerate(zip(TP, DES)):
                t0 = .75 + 1.1 * i / 34; k = (t - t0) / .38
                if k < 0: ver(arbol(g), False); continue
                k1 = min(1, k); p0 = V((PX + .30 * (X[i, 0] - .5), -.10, Z + .55)); p1 = V(d[:3]); g.location = p0.lerp(p1, k1); g.location.z = p0.z + (p1.z - p0.z) * k1 * k1 + (.05 * math.sin(math.pi * min(1, (k - 1) / .5)) if 1 < k < 1.5 else 0); r_ = (1 - k1) * 7; g.rotation_euler = (math.radians(d[3]) + r_, math.radians(d[4]) + r_ * .6, d[5])
        elif pl in 'CD':  # esta no es / esta tampoco
            camara((PX, -1.95 + .1 * u(0, 2), 1.30), (PX, .3, 1.00), 48); ver(A.todo, False); g, h = TP[3 if pl == 'C' else 1]; g.rotation_euler = (0, 0, 0 if pl == 'C' else .2); g.scale = (1.55, 1.55, 1) if pl == 'C' else (.72, .72, 1); f = u(.1, .5); q = u(1.5, 1.75); p = V((PX, PY - .02, Z + .34)).lerp(V((PX, PY, Z + (.118 if pl == 'C' else .100))), f); r_ = .11 if pl == 'C' else .05
            if pl == 'C': g.rotation_euler = (0, .10 * math.sin(t * 16) * (f > .9) * (t < 1.2), 0); g.location = p
            else: g.location = p
            no.update(L=p + V((r_ + .06, .03, .03)), R=p + V((-r_ - .06, .03, .03)), palma=((-1, 0, -.3), (1, 0, -.3)), cierra=(.3, .3), cab=(12 * (1 - q), 0, 4 * math.sin(t * 4)), cejas=(.3, -.2) if pl == 'C' else (-.1, .4), parp=.24, ojos=(0, -6 * (1 - q)))
        elif pl == 'E':  # prueba, prueba, prueba
            camara((PX, -2.05, 1.32), (PX, .3, 1.02), 49); ver(A.todo, False); k = int(t / .375); f = (t % .375) / .375; g, h = TP[(k * 5 + 2) % 34]; g.rotation_euler = (0, 0, .3 * (k % 3)); s_ = 1 if k % 2 else -1; en = f < .6; p = V((PX, PY, Z + .125 + .10 * (1 - min(1, f / .25)))); g.location = p if en else p + V((s_ * 2.2 * (f - .6), 0, 1.4 * (f - .6))); g.rotation_euler.y = 0 if en else s_ * 9 * (f - .6); v = 0 if en else .20 * math.sin(math.pi * (f - .6) / .4)
            no.update(L=p + V((.17 + v * (s_ > 0), .03, .03 + v)), R=p + V((-.17 - v * (s_ < 0), .03, .03 + v)), palma=((-1, 0, -.3), (1, 0, -.3)), cierra=(.3, .3), cab=(10, 3 * s_, 5 * s_), cejas=(.2, .9), parp=.2, ojos=(0, -6), boca=.25, incl=5)
            for i, o in enumerate(TP):   # las tiradas ya no están en el montón
                if o[0] is not g and any(i == (j * 5 + 2) % 34 for j in range(k)): o[0].location.z += .02
        elif pl == 'F':  # esa tapa no existe
            camara((-.50, -1.50 + .08 * u(0, 2), 1.44), (-.50, .1, 1.26), 47); ver(P.todo, False); av.update(giro=10, cab=(-2, 10, 4 * math.sin(t * 5) * (bp > .1)), cejas=(-.3, .6), parp=.46)
        elif pl == 'G':  # se las come: ya no hace falta
            camara((-.06, -2.45 + .16 * u(0, 4), 1.40), (-.06, .3, 1.06), 51); q = t < 2.2; n_ = int(max(0, (t - .5) / .28)); [ver([o], q and i < 18 - 3 * n_) for i, o in enumerate(CR)]; k = max(0, min(1, (t - .4) / .1)) * (t < 2.2); w = abs(math.sin((t - .5) * math.pi / .28)); bo = V((PX, .28, 1.13)); mi = V((PX + .10, .02, Z + .14)); mj = V((PX - .10, .02, Z + .14)); no.update(L=mi.lerp(bo + V((.12, -.06, -.02)), w * k), R=mj.lerp(bo + V((-.12, -.06, -.02)), (1 - w) * k), palma=((-.5, 0, -.4), (.5, 0, -.4)), cierra=(.6, .6), cab=(6, 4 * math.sin(t * 11) * k, 0), boca=.8 * abs(math.sin(t * 11)) * k if t < 2.3 else .30 * abs(math.sin(t * 12)) * (t < 3.0), cejas=(.8, .2), parp=.12)
            if t > 2.3: v = u(2.3, 2.7); h = V((PX, .02, Z + .06 + .20 * v)); TU.location = h + V((0, -.06, -.05)); TU.rotation_euler = (math.radians(52 * v), 0, 0); no.update(L=h + V((.20, .0, .0)), R=h + V((-.20, .0, .0)), palma=((-1, 0, .1), (1, 0, .1)), cierra=(.35, .35), cab=(0, -12 * u(3.1, 3.3), 4), cejas=(.9, 0), parp=.34)
            av.update(cab=(0, 24, 0), cejas=(1.2, -.4) if t < 3.2 else (-.2, .7), parp=.03 if t < 3.2 else .46, boca=.6 * (.6 < t < 2.6))
        else:            # ideas para cenar
            camara((-.06, -2.70 + .20 * u(0, 6), 1.42), (-.06, .3, 1.04), 53); av.update(cab=(-2 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * math.sin(t * 2.4)), cejas=(.5, 0), alas=((40, 40 + 10 * math.sin(t * 5)), (20, 10)), cola=.95); g, h = TP[0]; p = V((PX, .10, 1.62)); g.location = (PX, .56, 1.515); g.rotation_euler = (0, .15, 0); ver(arbol(g), False); no.update(cab=(3, 0, 3 * math.sin(t * 2)), cejas=(.7, 0), parp=.26, boca=.28 * abs(math.sin(T * 10)) * (t < 3))
        P.pon(**no); A.pon(**av); return pl

    def cajas():
        d = {}
        if not P.todo[1].hide_render: q = P.c.matrix_world; d['hnoel'] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        q = TU.matrix_world; d['taper'] = [q @ V((x, y, z)) for x in (-.17, .17) for y in (-.13, .13) for z in (0, .12)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
