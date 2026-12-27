"""Reel de Recetas (30/12, 17:00): no quiere patatas y se las come todas. Uso: nada.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noely', 8.01, 9.03, 0.4), ('pavoo', 0.01, 1.92, 3.1), ('pavoo', 2.62, 4.07, 8.75), ('noely', 9.56, 11.48, 14.6), ('pavoo', 4.69, 6.14, 17.4), ('pavoj', 1.31, 4.73, 20.5)]
PL = [('A', 0, 2.8), ('B', 2.8, 5.8), ('C', 5.8, 8.6), ('D', 8.6, 10.8), ('E', 10.8, 14.2), ('F', 14.2, 17.2), ('G', 17.2, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_nada.json')); bla, lat = K.bla, K.lat; K.noche(1); K.ltu.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + [K.nota, K.laf] + arbol(A.di) + [o for o in N.C.objects if o.name.startswith('vaso')]: o.hide_render = True
    luz('Lfre2', 'AREA', (-.8, -3.2, 2.0), 32, (1, .86, .70), 1.6, (0, .2, .9)); PX, PY = .16, -.12; K.DG.data.body = '200°'
    # cuenco de patatas fritas
    ora = mat('patata', (.95, .60, .12), .55, bump=.3, esc=60, sss=.05); BO = vacio('cuenco'); torno('cu', [(.001, .004), (.075, .004), (.12, .05), (.145, .10), (.150, .104), (.138, .10), (.11, .055), (.07, .014), (.001, .014)], mat('cuencor', (.70, .06, .05), .25, coat=.7), BO, 48); rn = np.random.default_rng(9); PT = []
    for i in range(44):
        k = i / 44; r = (.085 - .05 * k) * math.sqrt(rn.random()); q = rn.random() * 6.28; o = caja('pt', (r * math.cos(q), r * math.sin(q), .055 + .115 * k), (.018, .018, .105), ora, BO, .003); o.rotation_euler = (rn.uniform(-1.1, 1.1), rn.uniform(-1.1, 1.1), rn.random() * 3); PT.append(o)
    PS = caja('ptm', (0, 0, 0), (.018, .018, .105), ora, None, .003); PB = caja('ptb', (0, 0, 0), (.018, .018, .105), ora, None, .003)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bp = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noely',), ('pavoo', 'pavoj'))); u = lambda x, y: suave(t, x, y)
        ver(P.todo + A.todo, True); ver(arbol(A.di) + [PS, PB], False); hay = 44 if T < 9.9 else (40 if T < 10.8 else 0); BO.location = (PX, PY, Z)
        if pl == 'E': hay = max(0, 40 - int(max(0, t - .5) / .30) * 5)
        if pl == 'H': hay = 44
        ver(arbol(BO), pl != 'A'); [ver([o], pl != 'A' and i < hay) for i, o in enumerate(PT)]
        no = dict(loc=(.22, .60, 0), giro=-4, boca=bn, parp=max(.16, parpadeo(T)), incl=3, L=(.50, .20, Z + .06), R=(-.06, .22, Z + .06), palma=((0, -.2, -1),) * 2); av = dict(loc=(-.44, .02, Z), giro=22, boca=bp, parp=max(.30, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=.6, cejas=(.1, .2))
        if pl == 'A':    # ¿te hago patatas?
            camara((-.08, -2.65 + .16 * u(0, 3), 1.42), (-.08, .3, 1.02), 52); m = V((-.02, .06, .92 + .02 * math.sin(t * 5))); ver([PS], True); PS.location = m + V((.0, -.05, .05)); PS.rotation_euler = (0, .25, 0); no.update(R=m, palma=((0, -.2, -1), (.9, .3, 0)), cierra=(.25, .75), cab=(2, -20, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.9, 0), parp=.2); av.update(cab=(0, 20, 0), cejas=(.2, 0))
        elif pl == 'B':  # no, gracias. no tengo hambre
            camara((-.40, -1.62 + .08 * u(0, 3), 1.42), (-.40, .0, 1.27), 47); ver(P.todo + arbol(BO) + PT, False); av.update(giro=12, cab=(-6, 12 - 26 * u(.1, .5) + 18 * u(1.2, 1.5), 4 * math.sin(t * 5) * (bp > .1)), cejas=(.4, .1), parp=.62, alas=((8, 6), (30 * u(.2, .5), 30)), cola=.3)
        elif pl == 'C':  # el cuello se va acercando
            camara((-.04, -2.35 + .22 * u(0, 2.8), 1.40), (-.04, .3, 1.06), 50); q = u(.4, 2.4); m = V((PX + .06, .0, Z + .22)).lerp(V((.24, .22, 1.10)), .5 - .5 * math.cos(t * 4)); ver([PS], True); PS.location = m + V((-.03, -.04, .04)); PS.rotation_euler = (0, -.4, 0); no.update(L=m, palma=((-.6, .4, -.6), (0, -.2, -1)), cierra=(.7, .3), cab=(6, 6, 0), boca=.4 * abs(math.sin(t * 10)) * (math.cos(t * 4) < 0), cejas=(.6, 0), parp=.3); av.update(giro=34, incl=16 * q, cuello=(0, -.14 * q, -.05 * q), cab=(8 * q, 10 * q, 0), parp=.04, cejas=(.9, -.4), ojos=(8, -8), cola=.35)
        elif pl == 'D':  # una. para probar
            camara((-.22, -1.75 + .08 * u(0, 2), 1.36), (-.22, .1, 1.14), 47); ver(P.todo, False); q = u(1.25, 1.45) * (1 - u(1.75, 1.95)); av.update(giro=40, incl=10 + 40 * q, cuello=(0, -.06 - .06 * q, -.10 * q), cab=(-4 + 44 * q, -26 * (1 - u(1.1, 1.3)), 4 * math.sin(t * 5) * (bp > .1)), parp=.3, cejas=(.5, -.2), boca=max(bp, .7 * q))
            if t > 1.5: ver([PB], True)
        elif pl == 'E':  # Papá Noel mira a otro lado y desaparecen
            camara((-.04, -2.35 + .14 * u(0, 3.4), 1.40), (-.04, .3, 1.04), 50); f = max(0, t - .35); q = .5 - .5 * math.cos(f * 2 * math.pi / .30); q *= t < 3.1; av.update(giro=44, incl=26 + 26 * q, cuello=(0, -.12, -.06 - .08 * q), cab=(20 + 30 * q, 0, 0), parp=.05, cejas=(.6, .5), boca=.8 * (1 - q) * (f > 0), cola=.5 + .3 * q); no.update(giro=28, cab=(-2, 46, 4 * math.sin(t * 3)), cejas=(.4, 0), boca=.10 + .08 * math.sin(t * 9), parp=.24)
        elif pl == 'F':  # ¿pero no decías…?
            camara((.10, -2.15 + .12 * u(0, 3), 1.42), (.10, .3, 1.14), 49); v = u(0, .3); BO.location = (PX + .06, .04, Z + .20 * v); BO.rotation_euler = (math.radians(38 * v), 0, 0); h = V(BO.location) + V((0, .02, .06)); no.update(L=h + V((.17, .02, .0)), R=h + V((-.17, .02, .0)), palma=((-1, 0, .1), (1, 0, .1)), cierra=(.35, .35), cab=(14 * (1 - u(.5, .7)), -26 * u(.5, .7), 4 * math.sin(t * 5) * (bn > .1)), cejas=(.3, .5), parp=.16); av.update(giro=10, cab=(-8, -30, 0), parp=.5, cejas=(.9, 0), ojos=(-6, 6)); ver([PB], True)
        elif pl == 'G':  # es que las tuyas saben mejor
            camara((-.40, -1.62 + .08 * u(0, 3), 1.42), (-.40, .0, 1.27), 47); ver(P.todo + arbol(BO) + PT, False); ver([PB], t > 2.0); av.update(giro=12, cab=(-2, 12, 4 * math.sin(t * 5) * (bp > .1)), cejas=(.5, -.2), parp=.40 if t < 2.0 else .1, cola=.9, boca=bp if t < 2 else .3 * abs(math.sin(t * 16)))
        else:            # ideas para cenar
            camara((-.06, -2.70 + .20 * u(0, 6), 1.42), (-.06, .3, 1.04), 53); av.update(cab=(-2 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * math.sin(t * 2.4)), cejas=(.5, 0), alas=((40, 40 + 10 * math.sin(t * 5)), (20, 10)), cola=.95); no.update(L=(PX + .26, .0, Z + .10), R=(PX - .20, .02, Z + .10), palma=((-1, 0, 0), (1, 0, 0)), cab=(3, -10, 3 * math.sin(t * 2)), cejas=(.1, .6), parp=.26)
        if pl != 'F': BO.rotation_euler = (0, 0, 0)
        P.pon(**no); A.pon(**av)
        if not PB.hide_render: bpy.context.view_layer.update(); q = A.c.matrix_world; PB.location = q @ V((.0, -.165, .0)); PB.rotation_euler = (A.c.matrix_world.to_euler().x, math.pi / 2 - .15, A.c.matrix_world.to_euler().z)
        return pl

    def cajas():
        d = {}
        if not P.todo[1].hide_render: q = P.c.matrix_world; d['hnoel'] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        q = V(BO.location); d['cuenco'] = [q + V((x, y, z)) for x in (-.16, .16) for y in (-.1, .1) for z in (0, .20)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
