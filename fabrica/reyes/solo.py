"""Reel de Chollesla (30/12): el trineo viene solo… y se va solo. Uso: solo.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.0
LINEAS = [('noelk', 10.39, 12.73, 0.4), ('elfoh', 17.57, 18.95, 10.6), ('noelk', 13.25, 14.47, 15.4), ('noelk', 15.01, 18.27, 19.9)]
PL = [('A', 0, 3.2), ('B', 3.2, 4.9), ('C', 4.9, 8.0), ('D', 8.0, 9.8), ('E', 9.8, 12.8), ('F', 12.8, 14.8), ('G', 14.8, 17.2), ('H', 17.2, 19.5), ('I', 19.5, 26.0)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.55, .03, .05), (.80, .02, .02), brilla=1.4); ENV = json.load(open(AQUI + '/bocas_solo.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0)
    for o in N.C.objects:   # el saco, los regalos y la pantalla viajan en el trineo
        if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl') and o.parent is None: o.hide_render = True
    PA.parent = TR; VO.parent = TR; GF = mat('faro', (1, .93, .75), .3, em=14); FA = [esf('faro', (.86, y, .74), (.035, .05, .04), GF, TR, 16) for y in (-.30, .30)]; LFA = luz('Lfaro', 'SPOT', (0, 0, 1), 0, (1, .9, .7), .05, (1, 0, 0), 50)
    # móvil con el botón de llamar al trineo
    MV = vacio('movil'); caja('m1', (0, 0, 0), (.088, .012, .176), neg, MV, .012); mf = mat('mfon', (.015, .03, .07), .2, em=1.0, coat=.8); caja('m2', (0, -.0066, 0), (.078, .001, .160), mf, MV, .006); vd = mat('mver', (.15, 1, .40), .5, em=4); M1 = rotulo('Mi trineo', .0135, (0, -.0076, .058), MV, tw); MB = caja('m3', (0, -.0072, -.010), (.066, .0015, .038), vd, MV, .008); M2 = rotulo('VEN AQUÍ', .0125, (0, -.0084, -.010), MV, mat('mneg', (.01, .02, .03), .6)); M3 = rotulo('Aparcado', .0105, (0, -.0076, .030), MV, ta)
    # polvo de nieve que levanta al pasar
    PO = [esf('polvo', (0, 0, 0), .05, nie, seg=10) for _ in range(34)]; r_ = np.random.default_rng(8); pq = r_.random((34, 4))
    XV = lambda T: np.interp(T, (4.9, 5.4, 7.2, 8.0), (-3.4, -3.0, -1.0, -.62)) if T < 8 else -.62

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (boca_de(ENV.get(k, []), T) for k in ('noelk', 'elfoh'))
        nieva(T, None if pl in 'ACEFI' else -.2); emision(led, 6); X1.data.body = 'Mi trineo'; X2.data.body = 'Voy solo'; X2.data.size = .066; X3.data.body = 'Destino: ni idea' if T > 8 else 'Destino: Papá Noel'; X4.data.body = ''; ver([BR, bpy.data.objects['ba0']], False); LP.data.energy = 0; PA.rotation_euler = (math.radians(-8), 0, math.radians(-14)); PA.location = (.56, -.02, 1.02)
        ver(P.todo, True); dentro = pl in 'EFGHI'; ver(E.todo + R.todo, dentro and pl not in 'GH'); ver(arbol(MV), pl in 'AB'); vel = 0
        # dónde está el trineo: aparcado, viene, pasa de largo y se va
        if pl == 'C': u = suave(t, .2, 2.6); X = -3.2 + 2.42 * u; vel = suave(t, .2, .8) * (1 - suave(t, 1.9, 2.6))
        elif pl == 'D': X = -.78
        elif pl == 'E': X = -.78 + (.10 * math.sin(t * 40) * (t < .3) * .2) + 4.6 * suave(t, .35, 2.9) ** 1.4; vel = suave(t, .4, .9)
        elif pl == 'F': X = 2.0 + 3.0 * t; vel = 1
        elif pl == 'I': X = -.10
        else: X = -9
        YT = .10 if pl != 'I' else 0; Zt = 0 if pl != 'F' else .25 + 1.05 * suave(t, 0, 2.0) * 1.6; tr_ = pl not in 'ABGH'; bo = .012 * abs(math.sin(T * 23)) * vel; TR.location = (X, YT, Zt + bo); TR.rotation_euler = (0, -.06 * vel if pl != 'F' else -.30, 0); TR.scale = (1, 1, 1); ver([o for o in arbol(TR)], tr_)
        if tr_: ver([BR, bpy.data.objects['ba0']], False)
        bpy.data.objects['Lchi'].data.energy = 2 if pl == 'F' else 14
        LFA.data.energy = 60 if tr_ and pl in 'CDE' else 0; LFA.location = (X + 1.0, -.2, .78); LFA.rotation_euler = (0, math.radians(-80), 0)
        for i, o in enumerate(PO): p, q, r, f = pq[i]; v = (T * 1.8 + f) % 1; o.location = (X - 1.0 - 1.1 * v * (.4 + p), YT - .5 + 1.0 * q, .04 + .45 * r * v * (1.4 - v)); o.scale = (.3 + 1.1 * v * (1 - v) * 2,) * 3; o.hide_render = bool(vel < .3 or pl == 'F' or v > .9)
        no = dict(loc=(.46, -.70, 0), giro=-20, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(.66, -1.0, .80), R=(.22, -1.02, .82)); bx = X - .36; rx = X + .10; g0 = lambda x, y, z: V((x, y, z + Zt + bo)); el = dict(loc=g0(X + .20, YT + .02, .20), giro=8, boca=be, parp=max(.06, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=g0(X + .42, YT - .20, .92), R=g0(X + .30, YT - .22, .92), palma=((-.4, 0, -1), (.4, 0, -1)), cierra=(.6, .6)); re = dict(loc=g0(X - .36, YT + .04, .14), giro=4, parp=.4, incl=1.0 * math.sin(T * 1.4), L=g0(X - .16, YT - .24, .80), R=g0(X - .58, YT - .24, .80), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.5, .5)); mo = None
        if pl == 'A':    # mirad: mi trineo viene solo
            camara((.0, -3.75 + .30 * suave(t, 0, 3.2), 1.40), (.0, .1, .98), 52); k = suave(t, .3, .7); h = V((-.06, -1.02, .84 + .16 * k)); no.update(loc=(-.02, -.70, 0), giro=-6, L=(.22, -1.0, .80), R=h, palma=(None, (.6, .5, .1)), cierra=(.3, .55), cab=(0, -4, 4 * math.sin(t * 4) * (bn > .1)), cejas=(.8, 0)); mo = h + V((-.030, -.055, .075)); h2 = V((-.30, -1.02, .84 + .16 * k)); no['R'] = h2; mo = h2 + V((.030, -.055, .075))
        elif pl == 'B':  # el botón
            camara((-.26, -1.72 + .14 * suave(t, 0, 1.5), 1.10), (-.26, -1.0, 1.075), 32); h = V((-.30, -1.04, .99)); no.update(loc=(-.02, -.70, 0), giro=0, R=h, palma=(None, (.6, .5, .1)), cierra=(.3, .55)); mo = h + V((.030, -.055, .075)); pu = suave(t, .55, .7) * (1 - suave(t, .85, 1.0)); q = mo + V((.055 + .10 * (1 - pu), -.10 - .02 * (1 - pu), -.075 - .05 * (1 - pu))); no.update(L=q, cierra=(.75, .55)); emision(vd, 4 + 9 * pu)
        elif pl == 'C':  # viene
            camara((-.05, -4.1, 1.42), (-.05, .1, .92), 53); no.update(cab=(0, -36 + 10 * suave(t, 1.6, 2.6), 0), ojos=(-6, 0), cejas=(.9, 0), R=(.16, -.98, .98 + .03 * math.sin(t * 8)), palma=(None, (-.3, -1, 0)), cierra=(.3, .1))
        elif pl == 'D':  # llega a su lado, orgulloso
            camara((.36, -2.25 + .08 * suave(t, 0, 1.8), 1.42), (.34, -.4, 1.22), 43); no.update(giro=-4, cab=(-4, 4, 4 * math.sin(t * 4)), cejas=(.9, .1), parp=.38, L=(.70, -.98, .70), R=(.22, -.98, .70))
        elif pl == 'E':  # arranca con el duende y el reno dentro
            camara((-.05, -4.1, 1.42), (-.05, .1, .92), 53); g_ = suave(t, .4, .8); w = math.sin(t * 13); el.update(R=g0(X + .02, YT - .24, 1.24 + .05 * w), palma=((-.4, 0, -1), (0, -1, 0)), cierra=(.6, .05), cab=(0, -6, 6 * w), cejas=(1.2, -.4)); re.update(L=g0(X - .12, YT - .20, 1.16 - .05 * w), palma=((0, -1, 0), (1, 0, 0)), cierra=(.1, .5), cab=(-4, 8, 5 * w), cejas=(1, 0), parp=.3); mira = min(40, max(-40, (X - .46) * 40)); no.update(cab=(0, mira + 20, 0), cejas=(1.2, -.5), parp=.05, giro=-20)
        elif pl == 'F':  # se va volando, de espaldas
            u = t / 2; camara((.0, -4.1, 1.5), (.0, .1, 1.25), 55); X_ = mez(-1.1, 1.9, u); TR.location = (X_, 1.6 + 2.2 * u, .7 + 1.5 * u); TR.rotation_euler = (0, -.32, .25); no.update(loc=(-.15, -1.0, 0), giro=150, cab=(-14, 0, 0), L=None, R=None, palma=(None, None)); b0 = V(TR.location); w = math.sin(t * 13); el.update(loc=b0 + V((.18, 0, .20)), L=b0 + V((.42, -.20, .98)), R=b0 + V((.0, -.24, 1.22 + .05 * w)), palma=((-.4, 0, -1), (0, -1, 0)), cierra=(.6, .05), incl=0); re.update(loc=b0 + V((-.34, .04, .06)), L=b0 + V((-.12, -.20, 1.10 - .05 * w)), R=b0 + V((-.58, -.24, .76)), palma=((0, -1, 0), (1, 0, 0)))
        elif pl == 'G':  # también se va solo
            camara((.42, -2.05 + .08 * suave(t, 0, 2.4), 1.42), (.43, -.5, 1.24), 42); q = suave(t, .35, .5); no.update(giro=-6, cab=(0, 30 * (1 - q), 0), ojos=(8 * (1 - q), 0), cejas=(-.3, -.2), parp=.32)
        elif pl == 'H':  # solo, con un copo que le cae encima
            camara((.0, -4.1 + .1 * t, 1.42), (.0, .1, .92), 53); no.update(loc=(.0, -.70, 0), giro=0, cab=(8, 0, 0), ojos=(0, 0), cejas=(-.2, -.5), parp=.40, L=None, R=None, incl=3)
        else:            # todo para tu Tesla
            camara((.0, -3.72 + .20 * suave(t, 0, 6), 1.44), (.0, .1, 1.0), 53); w = math.sin(t * 2.4); no.update(loc=(-.56, -.72, 0), giro=8, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, 0), L=(-.32, -1.0, .98 + .03 * math.sin(t * 5)), R=(-.78, -.99, .80), palma=((0, -1, .1), None), cierra=(.15, .3)); el.update(cab=(0, -6, 5 * w), cejas=(.8, 0)); re.update(loc=(X + -.06, YT + .06, .14), L=(X + .14, YT - .24, .80), R=(X - .24, YT - .24, .80), cab=(0, 0, 4 * w)); el.update(loc=(.34, .04, .20), L=(.52, -.20, .92), R=(.40, -.22, .92))
        if mo is not None: MV.location = mo; MV.rotation_euler = (math.radians(-6), 0, 0)
        M3.data.body = 'Aparcado' if T < 4.0 else 'Ya voy'
        P.pon(**no); E.pon(**el); R.pon(**re); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['movil'] = [MV.matrix_world @ V((x, -.01, z)) for x in (-.05, .05) for z in (-.09, .09)]; d['trineo'] = [TR.matrix_world @ V((x, -.43, z)) for x in (-1, 1.1) for z in (0, 1.1)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
