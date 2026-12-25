"""Reel de Recetas (6/1): la dieta de enero cabe en una hoja. Uso: hoja.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('pavol', 0.0, 1.47, 0.4), ('noelu', 3.2, 4.04, 5.5), ('pavol', 1.91, 3.06, 7.6), ('noelu', 4.61, 5.88, 13.2), ('pavol', 3.52, 3.84, 14.85), ('pavoj', 1.31, 4.73, 20.5)]
PL = [('A', 0, 3.0), ('B', 3.0, 5.0), ('C', 5.0, 7.2), ('D', 7.2, 9.4), ('E', 9.4, 12.6), ('F', 12.6, 16.0), ('G', 16.0, 20.2), ('H', 20.2, 26.5)]
CRAC = 17.0
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_hoja.json')); bla, lat = K.bla, K.lat; K.noche(1); K.ltu.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + arbol(K.AF) + [K.nota, K.laf] + arbol(A.di) + [o for o in N.C.objects if o.name.startswith('vaso')]: o.hide_render = True
    ver(K.CC, False); GO = vacio('toque', A.c, (0, .012, .085)); tela = mat('tela', (.88, .88, .86), .85, sheen=.4); torno('to1', [(.082, -.02), (.086, .055)], tela, GO, 40, grosor=.006); fundir('to2', [((.055 * math.cos(a), .055 * math.sin(a), .085), (.052, .052, .045)) for a in np.linspace(0, 6.28, 8)[:-1]] + [((0, 0, .10), (.07, .07, .05))], tela, GO, .008, 3)
    pf = [(.001, .008), (.15, .008), (.225, .034), (.232, .038), (.222, .026), (.145, .0), (.001, .0)]; azp = mat('azulp', (.05, .16, .50), .25, coat=1); D1 = vacio('plato1'); torno('d1', pf, bla, D1, 60); aro('d1a', (0, 0, .033), .218, .004, azp, D1, seg=60); D2 = vacio('plato2'); torno('d2', pf, bla, D2, 60, None, (.52 + math.pi / 2, 5.76 + math.pi / 2)); [cil('d2b', (.206 * math.cos(q), .206 * math.sin(q), .012), (.206 * math.cos(q), .206 * math.sin(q), .030), .016, bla, D2, seg=10) for q in (math.pi / 2 + .50, math.pi / 2 - .50)]
    ho = mat('lechuga', (.22, .56, .07), .5, coat=.3, sss=.25, bump=.5, esc=40); HO = vacio('hojal'); fundir('ho1', [((.030 * math.cos(q) * 1.3, .030 * math.sin(q), .012 + .006 * math.sin(q * 5)), (.022, .020, .009)) for q in np.linspace(0, 6.28, 12)[:-1]] + [((0, 0, .008), (.040, .028, .008))], ho, HO, .004, 2); cil('ho2', (-.075, 0, .012), (.035, 0, .018), .005, mat('nervio', (.62, .80, .42), .5), HO, .002)
    CM = vacio('campana'); torno('cm', [(.255, 0), (.25, .06), (.21, .15), (.12, .215), (.001, .235)], mat('platac', (.85, .85, .87), .1, me=1), CM, 64, grosor=.006); esf('cm2', (0, 0, .255), .022, bpy.data.materials['platac'], CM, 20); TE = vacio('tenedor'); cil('te1', (0, 0, -.16), (0, 0, .04), .006, bpy.data.materials['platac'], TE); caja('te2', (0, 0, .05), (.034, .006, .03), bpy.data.materials['platac'], TE, .004); [caja('te3', (x, 0, .085), (.005, .005, .05), bpy.data.materials['platac'], TE, .002) for x in (-.014, -.005, .005, .014)]
    TR_ = [caja('tr', (0, 0, 0), (.018 + .012 * (i % 3), .006, .014), bla, None, .002) for i in range(10)]; luz('Lfre2', 'AREA', (-.8, -3.2, 2.0), 32, (1, .86, .70), 1.6, (0, .2, .9))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bp = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelu',), ('pavol', 'pavoj'))); u = lambda x, y: suave(t, x, y); PX, PY = .12, -.10
        ver(P.todo + A.todo, True); ver(arbol(A.di), False); ver(arbol(GO), True); ver(arbol(D1), T < CRAC); ver(arbol(D2), T >= CRAC); [setattr(o, 'location', (PX, PY, Z + .004)) for o in (D1, D2)]; [setattr(o, 'rotation_euler', (0, 0, 0)) for o in (D1, D2)]; ver(arbol(HO), T < 10.7); HO.location = (PX, PY, Z + .014); HO.rotation_euler = (0, 0, .5); HO.scale = (1, 1, 1); ver(arbol(CM), pl == 'A'); ver(arbol(TE), pl in 'E' and t < 2.0); ver(TR_, False)
        no = dict(loc=(.14, .60, 0), giro=-2, boca=bn, parp=max(.16, parpadeo(T)), incl=3, L=(.42, .20, Z + .05), R=(-.14, .22, Z + .05), palma=((0, -.2, -1),) * 2); av = dict(loc=(-.52, .10, Z), giro=18, boca=bp, parp=max(.34, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=.8, cejas=(.1, .3))
        if pl == 'A':    # hoy, dieta
            camara((-.08, -2.65 + .16 * u(0, 3), 1.42), (-.08, .3, 1.02), 52); q = u(1.7, 2.1); CM.location = (PX - .10 * q, PY, Z + .012 + .42 * q); CM.rotation_euler = (0, math.radians(-24 * q), 0); no.update(cab=(8, -14 * (1 - q), 0), ojos=(0, -6), cejas=(1 - 1.4 * u(2.2, 2.5), -.2 + .3 * q), parp=.08); av.update(cab=(0, 18, 4 * math.sin(t * 5) * (bp > .1)), cejas=(.8, -.1), alas=((20 + 60 * q, 70), (10, 0)))
        elif pl == 'B':  # una hoja
            camara((PX, -.98 + .22 * u(0, 2), Z + .62), (PX, PY + .04, Z + .03), 42); ver(A.todo, False)
        elif pl == 'C':  # ¿y el resto?
            camara((.12, -1.85 + .1 * u(0, 2), 1.32), (.12, .4, 1.10), 47); ver(A.todo, False); no.update(cab=(10 * (1 - u(.4, .6)), -26 * u(.4, .7), 4 * math.sin(t * 5) * (bn > .1)), ojos=(0, -6 * (1 - u(.4, .6))), cejas=(-.1, -.4), parp=.24)
        elif pl == 'D':  # eso es el resto
            camara((-.50, -1.50 + .08 * u(0, 2), 1.40), (-.50, .1, 1.24), 47); ver(P.todo, False); av.update(giro=10, cab=(-2, 12, 4 * math.sin(t * 5) * (bp > .1)), cejas=(-.3, .6), parp=.46)
        elif pl == 'E':  # se la come: medio segundo de cena
            camara((.12, -2.05 + .1 * u(0, 3), 1.36), (.12, .3, 1.06), 49); ver(A.todo, False); f = u(.55, 1.15); bo = V((.13, .28, 1.10)); h = V((PX + .10, .02, Z + .20)).lerp(bo + V((.10, -.10, -.04)), f); no.update(L=h, palma=((-.5, 0, -.4), (0, -.2, -1)), cierra=(.75, .2), cab=(6 * (1 - f), 0, 0), boca=.7 * u(.9, 1.1) * (1 - u(1.28, 1.36)) + .35 * abs(math.sin(t * 13)) * (1.36 < t < 1.8), cejas=(.6, 0) if t < 2.1 else (-.4, -.5), parp=.14 if t < 2.1 else .34, ojos=(0, 0 if t < 2.1 else -7)); TE.location = h + V((-.03, -.03, .02)); TE.rotation_euler = (0, math.radians(-60 - 20 * f), math.radians(20)); TE.rotation_euler = (math.radians(200 - 110 * f), 0, math.radians(20)); ver(arbol(HO), T < 10.72); m = TE.rotation_euler.to_matrix(); HO.location = TE.location + m @ V((0, 0, .11)) if t > .3 else HO.location
            if t > 1.9: no.update(L=(.42, .20, Z + .05), palma=((0, -.2, -1),) * 2)
        elif pl == 'F':  # ¿el plato se come? — no
            camara((-.12, -2.45 + .12 * u(0, 3), 1.38), (-.12, .3, 1.06), 51); no.update(L=(PX + .24, .02, Z + .08), R=(PX - .24, .02, Z + .08), palma=((-1, 0, .2), (1, 0, .2)), cierra=(.35, .35), cab=(4, -28 * u(.2, .5) * (1 - u(2.7, 3.0)), 4 * math.sin(t * 5) * (bn > .1)), cejas=(.5, -.5), parp=.2); av.update(loc=(-.56, .10, Z), cab=(0, 20 + 12 * math.sin((t - 2.0) * 9) * (2.0 < t < 2.9), 0), cejas=(-.3, .8), parp=.44)
        elif pl == 'G':  # crac
            camara((-.06, -2.30 + .16 * u(.9, 1.2), 1.38), (-.06, .3, 1.08), 50); f = u(.2, .8); c = T >= CRAC; bj = u(1.5, 1.9); pc = V((PX, PY, Z + .02)).lerp(V((.13, .10, 1.10)), f * (1 - bj) + .42 * bj); no.update(L=pc + V((.23, .02, -.03)), R=pc + V((-.23, .02, -.03)), palma=((-1, 0, .1), (1, 0, .1)), cierra=(.4, .4), cab=(4, 0 - 30 * u(2.7, 3.0), 0), boca=.95 * u(.5, .8) * (not c) + .45 * abs(math.sin(T * 11)) * c * (t < 3.4), cejas=(.2, .3) if not c else (.9, -.2), parp=.2)
            for o in (D1, D2): o.location = pc; o.rotation_euler = (math.radians(52 * f * (1 - bj) + 24 * bj), 0, 0)
            ver(TR_, c and T < CRAC + .8)
            for i, o in enumerate(TR_): d = T - CRAC; q = i * 2.4; o.location = (pc.x + .5 * d * math.cos(q), pc.y - .1 - .3 * d * abs(math.sin(q)), max(Z + .01, 1.16 + .5 * d - 3.2 * d * d)); o.rotation_euler = (d * 9 + i, d * 7, i)
            k = T >= CRAC + .1; av.update(cab=(0, 24, 0), cejas=(1.2, -.4) if k else (-.2, .6), parp=.02 if k else .44, boca=.7 if k and t < 3.4 else 0)
        else:            # ideas para cenar, en la web
            camara((-.06, -2.65 + .20 * u(0, 6), 1.40), (-.06, .3, 1.04), 53); av.update(cab=(-2 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * math.sin(t * 2.4)), cejas=(.5, 0), alas=((40, 40 + 10 * math.sin(t * 5)), (20, 10)), cola=.95); pc = V((PX, .02, Z + .20)); no.update(L=pc + V((.23, .02, -.03)), R=pc + V((-.23, .02, -.03)), palma=((-1, 0, .1), (1, 0, .1)), cierra=(.4, .4), cab=(4, 0, 3 * math.sin(t * 2)), boca=.35 * abs(math.sin(T * 10)) * (t < 4), cejas=(.7, -.2), parp=.24); D2.location = pc; D2.rotation_euler = (math.radians(34), 0, 0)
        P.pon(**no); A.pon(**av); return pl

    def cajas():
        d = {}
        if not P.todo[1].hide_render: q = P.c.matrix_world; d['hnoel'] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        d['hojal'] = [V((.12 + x, -.10 + y, Z + .02)) for x in (-.08, .08) for y in (-.06, .06)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
