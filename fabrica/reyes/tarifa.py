"""Reel de Voltio (1/1): un año levantándose a las tres para enchufar el trineo. Uso: tarifa.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.0
LINEAS = [('noeln', 0.07, 1.4, 0.4), ('noeln', 1.4, 2.86, 1.75), ('elfoi', 10.29, 10.75, 10.1), ('elfoi', 10.76, 11.75, 10.75), ('noeln', 3.64, 4.76, 12.8), ('elfoi', 11.8, 13.05, 15.2), ('noeln', 5.25, 6.78, 17.0), ('noell', 16.59, 19.57, 21.0)]
PL = [('A', 0, 3.6), ('B', 3.6, 5.0), ('C', 5.0, 9.8), ('D', 9.8, 12.6), ('E', 12.6, 14.6), ('F', 14.6, 16.6), ('G', 16.6, 19.4), ('H', 19.4, 20.8), ('I', 20.8, 27.0)]
MES = [(5.0, 'ENERO'), (6.2, 'ABRIL'), (7.4, 'AGOSTO'), (8.6, 'DICIEMBRE')]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_tarifa.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); lv = mat('ledv', (.12, 1, .35), .4, em=6)
    # cargador de casa con su pantalla y su botón
    CG = vacio('carg', None, (.98, -.20, 0)); caja('cg1', (0, 0, .62), (.34, .18, 1.24), bla, CG, .05); caja('cg2', (0, -.093, .93), (.28, .010, .36), neg, CG, .02); aro('cg3', (0, -.10, .52), .055, .010, lv, CG, (math.pi / 2, 0, 0), 30); C1 = rotulo('03:00', .078, (0, -.102, 1.03), CG, tw); C2 = rotulo('Cargando', .034, (0, -.102, .945), CG, mat('cgv', (.3, 1, .45), .5, em=3)); BB = caja('cg4', (0, -.102, .845), (.22, .012, .075), mat('cgb', (.03, .25, .70), .4, em=.35), CG, .02); C3 = rotulo('PROGRAMAR', .026, (0, -.110, .845), CG, tw); caja('cgn', (0, 0, 1.27), (.38, .22, .07), nie, CG, .03)
    CB = Tubo('cable', neg, 40, 12); CL = vacio('clav'); cil('clv', (0, .02, 0), (0, -.10, -.02), .040, neg, CL); aro('clv2', (0, .015, 0), .052, .008, lv, CL, (math.pi / 2, 0, 0), 28); aro('tom', (.52, -.448, .52), .058, .010, lv, None, (math.pi / 2, 0, 0), 28); cil('tom2', (.52, -.44, .52), (.52, -.452, .52), .050, neg)
    # gorro de dormir, ojeras, antifaz en la frente y zapatillas de conejo
    GN = mat('gdor', (.22, .36, .75), .85); GN2 = mat('gdor2', (.86, .87, .92), .85); oj_ = mat('ojera', (.50, .27, .30), .7); OJ = []
    for x in (-1, 1): q = esf('ojr', (x * .066, -.196, .152), (.034, .008, .009), oj_, P.c, 16); OJ.append(q)
    AN = vacio('antif', P.c, (0, -.205, .275)); [esf('an', (x * .075, 0, 0), (.070, .016, .042), GN, AN, 20) for x in (-1, 1)]; caja('an2', (0, 0, 0), (.08, .02, .03), GN, AN, .008); ZA = []
    for x in (-1, 1): e = vacio('zap'); esf('z1', (0, 0, .055), (.075, .11, .055), mat('conejo', (.86, .60, .66), .95, sheen=.5), e, 20); [esf('z2', (y * .034, -.045, .115), (.017, .013, .050), bpy.data.materials['conejo'], e, 14) for y in (-1, 1)]; [esf('z3', (y * .028, -.092, .075), (.009, .006, .009), neg, e, 10) for y in (-1, 1)]; esf('z4', (0, -.108, .055), (.012, .008, .009), mat('zana', (1, .35, .03), .5), e, 10); ZA.append(e)
    # cosas de cada época: flores, sombrilla y manguito, nieve en el gorro
    FL = []
    for i in range(16): x = -1.3 + .17 * i; e = vacio('flor', None, (x, -.95 - .16 * ((i * 7) % 3), 0)); cil('f1', (0, 0, 0), (0, 0, .16), .006, mat('tallo', (.10, .42, .10), .7), e); c_ = mat(f'pet{i % 3}', ((1, .35, .55), (1, .80, .12), (.75, .50, 1))[i % 3], .6); [esf('f2', (.030 * math.cos(a), -.004, .165 + .030 * math.sin(a)), (.019, .008, .019), c_, e, 10) for a in np.linspace(0, 6.28, 6)[:-1]]; esf('f3', (0, -.010, .165), (.015, .010, .015), mat('cen', (1, .65, .05), .6), e, 10); FL.append(e)
    GS = vacio('gafas', P.c, (0, -.225, .168)); [esf('gs', (x * .072, 0, 0), (.058, .014, .044), neg, GS, 24) for x in (-1, 1)]; caja('gs2', (0, 0, .012), (.06, .012, .012), neg, GS, .004); FT = vacio('flota', P.t if hasattr(P, 't') else P.r, (0, -.02, .28)); aro('flo', (0, 0, 0), .36, .075, mat('flot', (1, .72, .05), .3, coat=1), FT, seg=60); fundir('flo2', [((0, -.42, .13), (.055, .055, .09)), ((0, -.44, .24), (.070, .070, .065))], bpy.data.materials['flot'], FT, .012, 4); cil('flo3', (0, -.50, .235), (0, -.565, .23), .028, bpy.data.materials['zana'], FT, .012); [esf('flo4', (x, -.495, .265), (.010,) * 3, neg, FT, 10) for x in (-.030, .030)]
    NV = gorra(P, .30, .17); ZZ = [rotulo('Z', .10 + .03 * i, (0, 0, 0), None, tw) for i in range(3)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noeln', 'noell'), ('elfoi',))); m = sum(T >= x for x, _ in MES) - 1 if pl == 'C' else -1; ta_ = T - MES[m][0] if m >= 0 else 0
        en = T >= 4.25 and pl != 'C' or (pl == 'C' and ta_ > .45); pr = T >= 15.75
        nieva(T, None if pl in 'ACI' and m not in (1, 2) else (-9 if m not in (1, 2) else 99)); emision(led, 6); emision(lv, 6 if en else .6); C2.data.body = 'Cargando' if en else 'Listo'; C3.data.body = 'HECHO' if pr else 'PROGRAMAR'; C1.data.body = '03:00'; X1.data.body = 'Batería'; X2.data.body = '62 %' if en else '18 %'; X3.data.body = 'Cargando' if en else 'Sin enchufar'; X4.data.body = ''; barra(.62 if en else .18); PA.location = (.50, .24, 1.06); PA.rotation_euler = (math.radians(-8), 0, math.radians(-10)); LP.data.energy = 0
        can = {-1: 1.0 if T > 9 else .25, 0: .25, 1: .5, 2: .75, 3: 1.0}[m]; ver(P.todo + E.todo, True); ver(E.todo, pl in 'DFI'); ver(OJ, can > .4); [setattr(o, 'scale', (.6 + .55 * can,) * 3) for o in OJ]; ver(arbol(AN), m != 2); ver([o for e in FL for o in arbol(e)], m == 1); ver(arbol(GS) + arbol(FT), m == 2); ver([NV] if not isinstance(NV, (list, tuple)) else NV, m == 3 or pl in 'H'); ver(ZZ, False)
        X0 = .16; no = dict(loc=(X0, -.72, 0), giro=6, boca=bn, parp=max(.20 + .24 * can, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), lad=0, L=(X0 + .24, -1.0, .80), R=(X0 - .24, -1.0, .80)); el = dict(loc=(-.52, -.66, 0), giro=16, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(-.36, -.94, .68), R=(-.66, -.94, .68)); TO = V((.52, -.47, .52)); cl = TO if en else None
        if pl == 'A':    # la luz es más barata
            camara((.22, -3.75 + .22 * suave(t, 0, 3.4), 1.36), (.22, .1, .98), 53); h = V((X0 + .24, -1.0, .92 + .02 * math.sin(t * 5))); no.update(L=h, palma=((-.5, .3, -.3), None), cierra=(.8, .1), cab=(-2, -6, 4 * math.sin(t * 4) * (bn > .1)), cejas=(.7, 0), R=(X0 - .30, -1.0, 1.10 + .03 * math.sin(t * 6))); no['palma'] = ((-.5, .3, -.3), (0, -1, .1)); cl = h + V((-.03, -.03, .06))
        elif pl == 'B':  # lo enchufa, tan listo él
            camara((.34, -2.40 + .10 * suave(t, 0, 1.4), 1.18), (.34, -.3, .94), 54); u = suave(t, .1, .6); h0 = V((X0 + .24, -1.0, .92)); h = h0.lerp(TO + V((.02, -.13, .02)), u); no.update(L=h, palma=((-.5, 0, -1), None), cierra=(.7, .3), cab=(6 * u, 22 * u - 22 * u * suave(t, .8, 1.0), 0), cejas=(.8, 0)); cl = TO.lerp(TO, 1) if u > .95 else h + V((-.02, .10, -.01)) * u + V((-.03, -.03, .06)) * (1 - u)
        elif pl == 'C':  # el mismo gesto, mes a mes, y cada vez peor
            camara((.22, -3.45 + .05 * ta_, 1.34), (.22, .1, .98), 53); u = suave(ta_, .05, .42); c_ = 3 * math.sin(ta_ * 5) * can; h = V((X0 + .24, -1.0, .80)).lerp(TO + V((.02, -.13, .02)), u); no.update(L=h, palma=((-.5, 0, -1), None), cierra=(.7, .3), cab=(6 + 9 * can * abs(math.sin(ta_ * 2.6)), 20 * (1 - suave(ta_, .6, .8)), c_), cejas=(.5 - .8 * can, -.1), lad=-3 * can * math.sin(ta_ * 3)); cl = TO if u > .95 else h + V((-.02, .10, -.01))
        elif pl == 'D':  # jefe, eso se programa
            camara((-.08, -3.05 + .12 * suave(t, 0, 2.6), 1.32), (-.05, .0, 1.02), 54); q = suave(t, .4, .7); no.update(loc=(.26, -.72, 0), giro=-8, L=(.50, -1.0, .80), R=(.02, -1.0, .80), cab=(4, -26 * suave(t, .55, .85), 0), cejas=(-.2 + .4 * q, 0)); el.update(loc=(-.42, -.70, 0), giro=20, cab=(-3, 14, 5 * math.sin(t * 5) * (be > .1)), cejas=(.6, 0), L=(-.24, -.98, .92 + .03 * math.sin(t * 7)), palma=((0, -.4, 1), None), cierra=(.1, .3), R=(-.56, -.98, .68))
        elif pl == 'E':  # ¿cómo que se programa?
            camara((X0, -1.98 + .14 * suave(t, 0, 1.8), 1.46), (X0, -.6, 1.33), 42); no.update(giro=-4, cab=(2, -12 + 12 * suave(t, .9, 1.1), 0), cejas=(.6, .3), parp=.16)
        elif pl == 'F':  # con un botón
            camara((.76, -1.80 + .08 * suave(t, 0, 2), 1.14), (.76, -.2, .98), 47); u = suave(t, .7, 1.05) * (1 - suave(t, 1.3, 1.6)); ver(P.todo, False); el.update(loc=(.56, -.62, 0), giro=38, L=(.80, -.72, .70), R=None, cab=(0, 12, 0), cejas=(.7, 0)); h = V((.80, -.62, .74)).lerp(V((.95, -.42, .835)), u); el.update(L=h, palma=((0, 0, -1), None), cierra=(.55, .3)); BB.scale = (1, 1 - .5 * (u > .95), 1)
        elif pl == 'G':  # llevo un año levantándome
            camara((X0, -1.90 + .16 * suave(t, 0, 2.8), 1.45), (X0, -.6, 1.33), 41); no.update(giro=0, cab=(2, 0, 3 * suave(t, 2.0, 2.5)), cejas=(-.4, -.4), parp=.46 + .05 * math.sin(t * 3))
        elif pl == 'H':  # dormido de pie
            camara((.22, -3.3, 1.34), (.22, .1, .98), 53); no.update(giro=4, cab=(20 + 3 * math.sin(t * 4), 0, 6), parp=1, cejas=(-.4, -.2), incl=5 + 2 * math.sin(t * 4), L=None, R=None, boca=.25 + .25 * math.sin(t * 4)); ver(ZZ, True)
            for i, o in enumerate(ZZ): v = (t * .5 + i / 3) % 1; o.location = (X0 + .16 + .20 * v + .05 * math.sin(v * 6), -.85, 1.40 + .42 * v); o.scale = (.5 + .9 * v,) * 3
        else:            # todo para tu eléctrico
            camara((.12, -3.75 + .20 * suave(t, 0, 6), 1.36), (.12, .1, 1.0), 53); no.update(loc=(.20, -.72, 0), giro=2, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.4, 0), parp=.40, L=(.44, -1.02, 1.02 + .03 * math.sin(t * 5)), R=(-.04, -1.0, .80), palma=((0, -1, .1), None), cierra=(.15, .3)); el.update(cab=(0, 6, 4 * math.sin(t * 2.4)), cejas=(.8, 0))
        CL.location = cl if cl is not None else TO; CL.rotation_euler = (0, 0, 0); c = V(CL.location); s0 = V((.98, -.31, .44)); me_ = (c + s0) / 2; CB.pon([tuple(s0), (.97, -.46, .20), (me_.x + .10, min(me_.y, -.5) - .08, .05 if en else .16), (c.x + .06, c.y - .22, c.z - .22), (c.x, c.y - .11, c.z - .02)], [.014])
        for i, e in enumerate(ZA): e.location = (no['loc'][0] + (.11, -.11)[i], no['loc'][1] - .32, 0); e.rotation_euler = (0, 0, math.radians(no.get('giro', 0) + (9, -9)[i])); ver(arbol(e), not P.todo[1].hide_render)
        ver(P.pie, False) if hasattr(P, 'pie') else None
        ver([o for q in (AN, GS, FT) for o in arbol(q)] + OJ, False) if P.todo[1].hide_render else None
        P.pon(**no); E.pon(**el); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        q = P.c.matrix_world; d['ojos'] = [q @ V((x, -.20, z)) for x in (-.12, .12) for z in (.12, .22)]; d['boton'] = [CG.matrix_world @ V((x, -.11, z)) for x in (-.12, .12) for z in (.80, .89)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
