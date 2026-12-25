"""Reel de Recetas (7/1): decir «Pamplona» con un polvorón en la boca. Uso: pamplona.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('elfol', 13.47, 14.74, 0.6), ('noelv', 8.18, 9.03, 6.75), ('pavol', 4.33, 5.08, 9.2), ('noelv', 9.65, 10.53, 14.2), ('pavoj', 1.31, 4.73, 20.5)]
PL = [('A', 0, 3.2), ('B', 3.2, 6.0), ('C', 6.0, 8.2), ('D', 8.2, 10.8), ('E', 10.8, 13.2), ('F', 13.2, 16.0), ('G', 16.0, 20.2), ('H', 20.2, 26.5)]
P1, P2 = 6.75, 14.2
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); E = duende(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_pamplona.json')); bla, lat = K.bla, K.lat; K.noche(1); K.ltu.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.tup) + arbol(K.AF) + arbol(K.plato) + [K.nota, K.laf] + arbol(A.di) + [o for o in N.C.objects if o.name.startswith('vaso')]: o.hide_render = True
    ver(K.CC, False)
    # bandeja con montaña de polvorones y polvo por todas partes
    pv = mat('polvm', (.80, .62, .40), .95, bump=.8, esc=90); az = mat('azucarp', (.96, .95, .92), .95); BJ = vacio('bandejap', None, (.10, -.14, Z)); torno('bj', [(.001, .004), (.24, .004), (.27, .022), (.27, .015), (.24, .0), (.001, .0)], mat('platab', (.8, .8, .82), .2, me=1), BJ, 60); PV = []
    for i, (n_, r_, z_) in enumerate(((9, .175, 0), (5, .085, 0), (6, .115, .042), (1, 0, .042), (3, .050, .084), (1, 0, .126))):
        for j in range(n_): q = j * 6.283 / n_ + i; g = vacio('pvg', BJ, (r_ * math.cos(q), r_ * math.sin(q), .014 + z_)); cil('pv', (0, 0, 0), (0, 0, .036), .044, pv, g, .040); esf('pva', (0, 0, .036), (.038, .038, .007), az, g, 16); PV.append(g)
    PM = vacio('polvmano'); cil('pm', (0, 0, -.018), (0, 0, .018), .044, pv, PM, .040); esf('pma', (0, 0, .018), (.038, .038, .007), az, PM, 16)
    rn = np.random.default_rng(3); NB = [esf('nube', (0, 0, 0), 1, az if i % 3 else pv, None, 14) for i in range(90)]; nr = rn.random((90, 5))
    # capa de azúcar sobre el pavo, el duende y la mesa
    TA = fundir('tapaz', [((0, .0, .075), (.090, .095, .050)), ((.03, -.03, .095), (.05, .05, .03)), ((-.04, .02, .092), (.05, .05, .03))], az, A.c, .007, 4); TB = [fundir('tapaz2', [((0, -.10, .66), (.17, .15, .05)), ((.05, .02, .70), (.17, .15, .05)), ((-.08, .06, .69), (.14, .14, .05))], az, A.r, .010, 4)]; TE = [fundir('tapaz3', [((0, -.03, .35), (.20, .20, .05)), ((.08, -.08, .39), (.10, .10, .05)), ((-.08, -.06, .38), (.10, .10, .04))], az, E.c, .009, 4), fundir('tapaz4', [((x, -.02, .49), (.13, .14, .05)) for x in (-.17, .17)] + [((0, -.13, .48), (.14, .08, .05))], az, E.t, .010, 4)]; TM = fundir('tapaz5', [((-.55 + .16 * i, -.08 + .10 * (i % 3), Z), (.13, .10, .016)) for i in range(8)], az, None, .010, 5); luz('Lfre2', 'AREA', (-.8, -3.2, 2.0), 32, (1, .86, .70), 1.6, (0, .2, .9))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, bp = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelv',), ('elfol',), ('pavol', 'pavoj'))); u = lambda x, y: suave(t, x, y); w1, w2 = T >= P1 + .35, T >= P2 + .35
        ver(P.todo + E.todo + A.todo, True); ver(arbol(A.di), False); ver([TA] + TB, w1); ver(TE, w2); ver([TM], w1); [setattr(o, 'scale', (1.25, 1.25, 1.6) if w2 else (1, 1, 1)) for o in [TA]]; ver([q for g in PV for q in arbol(g)], True); ver(arbol(PV[-1]), T < 3.6); ver(arbol(PV[-2]), T < 11.6); ver(arbol(PM), pl in 'BE' and t < 1.75)
        # nubes: salen de la boca hacia el pavo (1) y hacia el duende (2)
        for i, o in enumerate(NB):
            d = T - (P1 if T < 12 else P2); si = 1 if T < 12 else -1; r0, r1, r2, r3, r4 = nr[i]; on = d > r0 * .35 and d < 1.7 + r1; ver([o], on)
            if on: e = d - r0 * .35; av_ = 1 - math.exp(-3.2 * e); o.location = (.10 + si * (.10 + (.25 + .75 * r2) * av_), .34 - .55 * av_ * r3, 1.10 + (r4 - .45) * .75 * av_ - .16 * e * e); k = (.030 + .085 * r1) * (.4 + av_) * max(0, 1 - e / (1.7 + r1 - r0 * .35)) ** .5; o.scale = (k, k, k)
        no = dict(loc=(.08, .60, 0), giro=0, boca=bn, parp=max(.16, parpadeo(T)), incl=3, L=(.38, .20, Z + .05), R=(-.22, .20, Z + .05), palma=((0, -.2, -1),) * 2); el = dict(loc=(-.58, .46, .14), giro=18, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); av = dict(loc=(.66, .10, Z), giro=-22, boca=bp, parp=max(.34, parpadeo(T, .3)), incl=1.0 * math.sin(T * 2), cola=.8, cejas=(.1, .3)); bo = V((.09, .26, 1.10)); ca = lambda f: .28 * abs(math.sin(T * 9)) * f
        if pl == 'A':    # ¡a que no dices Pamplona!
            camara((.04, -2.85 + .16 * u(0, 3), 1.40), (.04, .3, 1.0), 53); el.update(cab=(-3, 24, 5 * math.sin(t * 6) * (be > .1)), cejas=(.9, 0), L=(-.30, .14, Z + .34 + .04 * math.sin(t * 6)), palma=((0, -.4, 1), None), cierra=(.4, .3)); no.update(cab=(4, -24, 0), cejas=(.2, .4), parp=.3); av.update(cab=(0, 24, 0))
        elif pl == 'B':  # se mete uno entero
            camara((.10, -1.95 + .1 * u(0, 2.6), 1.36), (.10, .3, 1.10), 48); ver(E.todo, False); ver(A.todo, False); ver([TA] + TB + TE, False); f = u(.4, 1.3); h = V((.14, .02, Z + .20)).lerp(bo + V((.08, -.10, -.02)), f); q = u(1.75, 2.1); no.update(L=h.lerp(V((.38, .20, Z + .05)), q), palma=((-.6, 0, -.3), (0, -.2, -1)) if q < .5 else ((0, -.2, -1),) * 2, cierra=(.6, .2), cab=(4 * (1 - f), 0, 0), boca=.95 * u(1.0, 1.3) * (1 - u(1.7, 1.8)) + ca(t > 1.85), cejas=(.6, 0) if t < 1.9 else (-.1, .5), parp=.2 if t < 1.9 else .4); PM.location = h + V((-.055, -.01, .03)); PM.rotation_euler = (math.radians(60), 0, 0)
        elif pl == 'C':  # ¡Pamplona! (nube)
            camara((.26, -2.45 + .10 * u(.7, 1.0), 1.36), (.28, .3, 1.06), 50); ver(E.todo, False); f = suave(T, P1 - .45, P1 - .05) * (1 - suave(T, P1, P1 + .15)); no.update(giro=14, cab=(-10 * f + 6 * suave(T, P1, P1 + .15), 20, 0), boca=max(bn, .9 * (P1 < T < P1 + .3)), cejas=(.9, .2), parp=.4 * (T > P1) + .1); av.update(cab=(0, 24, 0), cejas=(.9, -.4) if T > P1 - .2 else (.1, .4), parp=1 if T > P1 + .1 else .2)
        elif pl == 'D':  # el pavo, blanco
            camara((.64, -1.62 + .10 * u(0, 2.4), 1.40), (.64, .2, 1.24), 48); ver(E.todo, False); ver(P.todo, False); av.update(giro=-8, cab=(-2, 0 + 18 * u(.7, .9), 0), cejas=(-.4, .9), parp=1 if t < .55 else .44, boca=bp)
        elif pl == 'E':  # se mete otro
            camara((.10, -1.95 + .1 * u(0, 2.2), 1.36), (.10, .3, 1.10), 48); ver(E.todo, False); ver(A.todo, False); ver([TA] + TB + TE, False); f = u(.2, .9); h = V((.14, .02, Z + .20)).lerp(bo + V((.08, -.10, -.02)), f); q = u(1.75, 2.0); no.update(L=h.lerp(V((.38, .20, Z + .05)), q), palma=((-.6, 0, -.3), (0, -.2, -1)) if q < .5 else ((0, -.2, -1),) * 2, cierra=(.6, .2), cab=(4 * (1 - f), 0, 0), boca=.95 * u(.6, .9) * (1 - u(1.5, 1.65)) + ca(t > 1.7), cejas=(.8, -.1), parp=.24); PM.location = h + V((-.055, -.01, .03)); PM.rotation_euler = (math.radians(60), 0, 0); ver(arbol(PM), t < 1.6)
        elif pl == 'F':  # ¡Burgos! (a la cara del duende)
            camara((-.10, -2.55 + .10 * u(1.0, 1.3), 1.36), (-.10, .3, 1.04), 51); ver(A.todo, False); ver([TA] + TB, False); f = suave(T, P2 - .45, P2 - .05) * (1 - suave(T, P2, P2 + .15)); no.update(giro=-14, cab=(-10 * f + 6 * suave(T, P2, P2 + .15), -22, 0), boca=max(bn, .9 * (P2 < T < P2 + .3)), cejas=(.9, .2), parp=.4 * (T > P2) + .1); el.update(cab=(0, 24, 0), cejas=(.7, -.2), parp=1 if P2 + .1 < T < P2 + 1.2 else .1, boca=.4 * (T < P2 - .1))
        elif pl == 'G':  # los tres, nevados
            camara((.04, -2.85 + .22 * u(0, 4), 1.40), (.04, .3, 1.02), 53); no.update(cab=(2, 24 * math.sin(t * 1.5) * (t < 3.0), 0), cejas=(1, -.3), parp=.2, boca=ca(t < 1.6)); el.update(cab=(0, 16, 0), cejas=(-.4, -.3), parp=1 if t < .8 else .3 + .7 * (2.4 < t < 2.55)); av.update(cab=(0, 20, 0), cejas=(-.4, .9), parp=.46)
        else:            # ideas para cenar, en la web
            camara((.04, -2.85 + .20 * u(0, 6), 1.40), (.04, .3, 1.02), 53); av.update(cab=(-2 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * math.sin(t * 2.4)), cejas=(.5, 0), alas=((20, 10), (40, 40 + 10 * math.sin(t * 5))), cola=.95); no.update(cab=(4, 12, 0), cejas=(.8, -.2), boca=ca(t < 4)); el.update(cab=(0, 12, 5 * math.sin(t * 2.6)), cejas=(.9, -.2), parp=.1, boca=.2)
        P.pon(**no); E.pon(**el); A.pon(**av); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
