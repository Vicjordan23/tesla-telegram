"""Reel de Voltio (31/12, 12:00): a esta velocidad, llegamos. Uso: tortuga.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelz', 8.56, 11.11, 0.4), ('elfoo', 4.75, 5.73, 5.5), ('pavoo', 11.24, 11.79, 11.6), ('noelq', 9.47, 12.1, 20.5)]
PL = [('A', 0, 3.4), ('B', 3.4, 5.2), ('C', 5.2, 7.4), ('D', 7.4, 11.2), ('E', 11.2, 13.2), ('F', 13.2, 15.8), ('G', 15.8, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_tortuga.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); PA.parent = TR; VO.parent = TR; ver(arbol(TZ) + arbol(A.di), False)
    for o in N.C.objects:
        if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl') and o.parent is None: o.hide_render = True
    # estacas de nieve para ver lo despacio que van, y la cuerda del remolque
    rj = bpy.data.materials['rojot']
    for i in range(9): x = -3.6 + .9 * i; cil('est1', (x, 1.15, 0), (x, 1.15, .62), .022, rj); cil('est2', (x, 1.15, .40), (x, 1.15, .50), .024, bla); esf('est3', (x, 1.15, .64), .035, nie)
    CU = Tubo('remolque', mat('soga', (.62, .42, .18), .9, bump=.6, esc=80), 36, 10); PO = [esf('polvo', (0, 0, 0), .05, nie, None, 12) for _ in range(26)]; pq = np.random.default_rng(3).random((26, 4)); GN = [gorra(P, .47, .13), gorra(E, .44, .12)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, bp = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelz', 'noelq'), ('elfoo',), ('pavoo',))); u = lambda x, y: suave(t, x, y)
        nieva(T, -9 if pl in 'ADGH' else -.35); emision(led, 6); ver(P.todo + E.todo, True); ver(A.todo, pl in 'DEGH'); ver(arbol(A.di), False); ver([CU.o], pl == 'G'); ver(PO, pl == 'G' and t > .8); ver(GN, pl in 'CDEF')
        rem = pl == 'G'; vx = mez(-.90, .30, u(.3, 4.2)) if rem else 0; TR.location = ({'A': -.30 + .05 * t, 'D': -.12 + .05 * t, 'H': 0}.get(pl, 0) + vx, .10, .006 * abs(math.sin(T * 21)) if rem and t > .5 else 0); TR.rotation_euler = (0, 0, 0)
        X1.data.body = 'Velocidad'; X2.data.body = '3 km/h' if not (rem and t > 1.2) else '12 km/h'; X2.data.size = .078; X3.data.body = 'Batería: 100 %'; X3.data.size = .030; X4.data.body = ''; barra(1); PA.location = (.58, -.10, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14)); LP.data.energy = 0
        bpy.context.view_layer.update(); M = Matrix.Translation(TR.location); W = lambda x, y, z: M @ V((x, y, z)); an = {'D': 1, 'G': 1}.get(pl, 0)
        no = dict(loc=W(-.05, 0, .12), giro=6, boca=bn, parp=max(.18, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=W(.46, -.20, .92), R=W(.24, -.22, .90), palma=((-.4, 0, -1), (.4, 0, -1)), cierra=(.8, .8)); el = dict(loc=W(-.60, -.04, .22), giro=8, boca=be, parp=max(.06, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2), L=W(-.46, -.24, .82), R=W(-.74, -.24, .82), palma=((0, 0, -1),) * 2); av = dict(loc=(0, -.75, 0), giro=70, cola=.4, parp=max(.3, parpadeo(T, .3)))
        if pl == 'A':    # a esta velocidad, llegamos con batería
            camara((.0, -4.05 + .18 * u(0, 3.4), 1.42), (.0, .1, .98), 55); no.update(cab=(-2, -8 + 14 * u(1.6, 2.0), 4 * math.sin(t * 5) * (bn > .1)), cejas=(.8, 0), parp=.26); el.update(cab=(4, 14, 0), cejas=(-.1, .1), parp=.42)
        elif pl == 'B':  # la pantalla
            camara((.58, -1.90 + .1 * u(0, 1.8), 1.10), (.60, -.1, 1.04), 34); ver(E.todo, False); no.update(cab=(6, 20, 0), cejas=(.9, 0), parp=.34, L=W(.38, -.20, .66), R=W(.20, -.22, .66))
        elif pl == 'C':  # ¿y a qué hora?
            camara((-.60, -1.95 + .1 * u(0, 2), 1.38), (-.60, .1, 1.22), 47); ver(P.todo, False); el.update(cab=(0, 16 - 16 * u(1.3, 1.6), 4 * math.sin(t * 5) * (be > .1)), cejas=(.1, .3), parp=.40)
        elif pl == 'D':  # les adelanta un pavo andando
            camara((.0, -4.25, 1.36), (.0, .1, .94), 55); q = t / 3.8; x = mez(-1.55, .95, q); mi = 60 * math.sin(math.pi * suave(q, .15, .85)); av.update(loc=(x, -.62, 0), giro=80, paso=t * 11, cab=(0, -mi * .9, 0), cejas=(.5, 0), alas=((10 + 8 * math.sin(t * 11), 6), (10 + 8 * math.sin(t * 11 + 3), 6))); h = V((x, -.6, 1.0)); g_ = lambda o: math.degrees(math.atan2(h.x - o, .75)); no.update(cab=(12, max(-50, min(50, g_(TR.location.x - .05))), 0), cejas=(.9, -.4), parp=.06); el.update(cab=(10, max(-50, min(50, g_(TR.location.x - .60))), 0), cejas=(1, -.6), parp=.04, boca=.2)
        elif pl == 'E':  # ¿os llevo?
            camara((.42, -2.35 + .08 * u(0, 2), 1.02), (.42, -.4, .86), 45); av.update(loc=(.42, -.62, 0), giro=-20, paso=t * 9, cab=(-2, -6, 4 * math.sin(t * 5) * (bp > .1)), cejas=(.6, -.2), parp=.36, cola=.8, alas=((36 * u(.2, .5), 20), (8, 4)))
        elif pl == 'F':  # se miran
            camara((-.32, -2.35 + .12 * u(0, 2.6), 1.44), (-.32, .1, 1.24), 50); no.update(cab=(0, 24 - 24 * u(.3, .6) - 34 * u(.9, 1.2) + 34 * u(2.0, 2.3), 0), cejas=(.2, .3 - .8 * u(2.0, 2.3)), parp=.34); el.update(cab=(0, 24 + 6 * u(.3, .6), 0), cejas=(.8, -.4), parp=.12 if t < 2.0 else .3)
        elif pl == 'G':  # a remolque
            cx = TR.location.x + .56; camara((cx, -5.50, 1.42), (cx, .1, .92), 57); go = u(.5, 1.1); av.update(loc=(TR.location.x + 1.74 - .14 * (1 - go), -.35, 0), giro=84, incl=16 * go, paso=t * 15 if t > .4 else None, cab=(-6, -10, 0), cejas=(.2, .7), parp=.1, boca=.25 * go, cola=.35, alas=((30 + 16 * math.sin(t * 15), 10), (30 + 16 * math.sin(t * 15 + 3), 10))); no.update(L=W(.22, -.36, 1.34), R=W(-.34, -.36, 1.34), palma=((-.3, -1, .2), (.3, -1, .2)), cierra=(.05, .05), cab=(-6 - 6 * salto(t, .5, .5) + 3 * math.sin(t * 9) * go, 0, 0), cejas=(1, 0), parp=.10, boca=.5 * go); el.update(L=W(-.46, -.34, 1.30), R=W(-.78, -.34, 1.30), palma=((-1, 0, .2), (1, 0, .2)), cierra=(.05, .05), cab=(-8 + 3 * math.sin(t * 9 + 1) * go, 0, 0), cejas=(1.2, -.2), parp=.02, boca=.7 * go)
            c = V((av['loc'][0] + .0, -.35, .52)); r_ = W(1.02, -.38, .38); CU.pon([r_, (r_ + c) / 2 + V((0, 0, -.12 * (1 - go))), c + V((-.22, 0, 0)), c + V((-.05, -.21, .02)), c + V((.18, -.16, .04)), c + V((.20, .14, .04)), c + V((-.05, .22, .02)), c + V((-.22, .02, 0))], [.018])
            for o, (q, r1, r2, v) in zip(PO, pq): f = (t * (1.3 + v) + q) % 1; o.location = (TR.location.x + (1.35 if r1 > .5 else -.9) - 1.0 * f, -.45 + .5 * r2, .04 + .5 * f * (1 - f) * (1 + v)); o.scale = (.4 + 1.1 * f * (1 - f) * 4,) * 3
        else:            # todo para tu eléctrico
            camara((.05, -4.10 + .20 * u(0, 6), 1.44), (.05, .1, 1.00), 56); no.update(cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, -.1), R=W(-.34, -.42, 1.20) + V((0, 0, .03 * math.sin(t * 5))), palma=((-.4, 0, -1), (0, -1, .1)), cierra=(.8, .15)); el.update(cab=(2, 0, 4 * math.sin(t * 2.4)), cejas=(.7, -.3)); av.update(loc=(.62, -.95, 0), giro=-8, cola=.9, cab=(0, 0, 5 * math.sin(t * 2.4)), cejas=(.5, 0))
        P.pon(**no); E.pon(**el); A.pon(**av); ver(P.pie + E.pie, False); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.r.matrix_world; d['pavo'] = [q @ V((x, y, z)) for x in (-.22, .22) for y in (-.25, .3) for z in (0, 1.1)]
        q = PA.matrix_world; d['pant'] = [q @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
