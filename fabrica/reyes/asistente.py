"""Reel de Chollesla (1/1): el asistente de voz del trineo no entiende nada. Uso: asistente.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.0
LINEAS = [('noeln', 7.61, 9.17, 0.4), ('cochei', 0.0, 2.53, 2.5), ('cochei', 2.92, 4.25, 9.55), ('noeln', 11.58, 12.84, 14.3), ('cochei', 4.64, 5.78, 16.4), ('noeln', 13.83, 16.32, 21.0)]
PL = [('A', 0, 2.4), ('B', 2.4, 5.1), ('C', 5.1, 7.6), ('D', 7.6, 9.4), ('E', 9.4, 11.4), ('F', 11.4, 14.1), ('G', 14.1, 16.3), ('H', 16.3, 18.2), ('I', 18.2, 20.8), ('J', 20.8, 27.0)]
METAL = (5.1, 11.4); BPM = 168; ALT = 3.2; CAE = 11.55
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=2); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_asistente.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); PA.parent = TR; VO.parent = TR
    for o in N.C.objects:   # el saco de siempre no vuela con ellos
        if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl') and o.parent is None: o.hide_render = True
    # onda de voz en la pantalla y maletero trasero
    ON = [caja('onda', (-.14 + .035 * i, -.017, -.045), (.018, .003, .02), ta, PA, 0) for i in range(9)]; MA = vacio('malet', TR, (-1.04, 0, .52)); caja('ma1', (-.16, 0, -.12), (.36, .74, .05), rojo, MA, .02); [caja('ma2', (-.16, y, .04), (.36, .03, .30), rojo, MA, .01) for y in (-.36, .36)]; TA = vacio('tapa', MA, (.02, 0, .20)); caja('ma3', (-.18, 0, .012), (.40, .78, .035), rojo, TA, .012); PO = vacio('porton', MA, (-.34, 0, -.12)); caja('ma4', (0, 0, .15), (.03, .74, .30), rojo, PO, .01)
    r_ = np.random.default_rng(11); RG = []; cs = [((.05, .28, .55), (.9, .9, .9)), ((.12, .42, .18), (1, .75, .2)), ((.65, .05, .06), (1, .75, .3)), ((.45, .12, .50), (1, .85, .3)), ((.95, .60, .08), (.7, .05, .06))]
    for i in range(26):
        e = vacio('regalo'); c, l = cs[i % 5]; w = r_.uniform(.13, .22); m_ = mat(f'rga{i % 5}', c, .4, coat=.4); l_ = mat(f'rla{i % 5}', l, .4); caja('rx', (0, 0, 0), (w, w, w), m_, e, .008); caja('ry', (0, 0, 0), (w + .006, .035, w + .006), l_, e, .002); caja('ry', (0, 0, 0), (.035, w + .006, w + .006), l_, e, .002); [esf('rz', (s_ * .03, 0, w / 2 + .02), (.034, .018, .022), l_, e, 10) for s_ in (-1, 1)]; RG.append((e, *r_.random(5)))
    NU = [fundir('nube', [((.32 * j - .5, .05 * (j % 2), .06 * (j % 2)), (.30, .20, .13 + .05 * ((j + i) % 3))) for j in range(4)], mat('nubem', (.34, .42, .60), 1, em=.05), None, .04, 6) for i in range(5)]; nq = r_.random((5, 3))
    CLA = ((1, .06, .05), (1, .32, .04), (.75, .05, 1)); FO = [luz(f'Lrock{i}', 'AREA', ((-1.8, 1.8)[i], -2.2, ALT + 2.4), 0, CLA[i], .8, (0, 0, ALT + 1)) for i in range(2)]
    # melena y muñequeras de rockero, solo mientras suena
    pel = mat('melena', (.05, .025, .015), .8, sheen=.4); ML = [Tubo('mel', pel, 14, 8) for _ in range(12)]
    # Antonio: el pavo, en su ventana, con el teléfono
    VE = vacio('vecino', None, (0, 40, 0)); lad = mat('fach', (.30, .10, .07), .9, bump=.6, esc=22); mar = mat('marco', (.80, .80, .78), .5); den = mat('dentro', (1, .62, .28), .9, em=.55)
    for c, s in (((-1.15, 0, 1.2), (1.3, .2, 3.4)), ((1.15, 0, 1.2), (1.3, .2, 3.4)), ((0, 0, 2.55), (1.1, .2, .9)), ((0, 0, .02), (1.1, .2, 1.1))): caja('fa', c, s, lad, VE, .01)
    for c, s in (((-.52, -.10, 1.34), (.07, .10, 1.60)), ((.52, -.10, 1.34), (.07, .10, 1.60)), ((0, -.10, 2.12), (1.11, .10, .07)), ((0, -.14, .57), (1.24, .24, .07))): caja('ma', c, s, mar, VE, .008)
    caja('de', (0, 1.0, 1.3), (2.4, .02, 2.2), den, VE, 0); fundir('alf', [((-.5 + .125 * i, -.16, .62), (.12, .10, .035)) for i in range(9)], nie, VE, .02, 5)
    for x in (-.40, .40): caja('co', (x, .09, 1.36), (.18, .03, 1.5), mat('cort', (.12, .30, .28), .9), VE, .01)
    LV = luz('Lvec', 'AREA', (0, 38.6, 2.0), 0, (1, .85, .65), .8, (0, 40, 1.4)); GN = mat('gdor', (.30, .45, .80), .8); GN2 = mat('gdor2', (.85, .86, .9), .8)
    GO = [fundir('gdo', [((0, .0, .075), (.085, .085, .06)), ((.025, .01, .13), (.065, .065, .06)), ((.075, .02, .165), (.05, .05, .045)), ((.125, .02, .15), (.035, .035, .035))], GN, A.c, .008, 5), esf('gdb', (.155, .02, .115), (.032,) * 3, GN2, A.c, 14), aro('gda', (0, 0, .055), .078, .016, GN2, A.c, seg=28)]; A.todo += GO
    MV = vacio('movil', None, (.27, 39.80, .74)); caja('m1', (0, 0, 0), (.13, .016, .25), neg, MV, .016); mf = mat('mfon', (.02, .25, .10), .2, em=1.2, coat=.8); caja('m2', (0, -.009, 0), (.116, .001, .23), mf, MV, .008); rotulo('Papá Noel', .019, (0, -.0105, .070), MV, tw); esf('m3', (0, -.010, .005), (.032, .002, .032), rojo, MV, 20); esf('m4', (-.030, -.010, -.080), (.017, .002, .017), mat('mver', (.10, 1, .30), .5, em=3), MV, 16); esf('m5', (.030, -.010, -.080), (.017, .002, .017), mat('mroj', (1, .10, .08), .5, em=3), MV, 16)
    base = {n: bpy.data.objects[n].data.energy for n in ('Llun', 'Lfri', 'Lcal')}; pos = {n: V(bpy.data.objects[n].location) for n in base}

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bc = (boca_de(ENV.get(k, []), T) for k in ('noeln', 'cochei')); ro = METAL[0] <= T < METAL[1]; g = T * BPM / 60; pu = math.exp(-3 * (g % 1)); n = int(g); s1 = math.sin(g * math.pi); vec = pl == 'I'
        # volando: el trineo y los suyos, ALT metros por encima; la ciudad queda abajo
        fz = ALT + .05 * math.sin(T * 1.7); TR.location = (0, 0, fz); TR.rotation_euler = (0, math.radians(-3 + 1.2 * math.sin(T * 1.3) + (2.2 * s1 if ro else 0)), 0); W = lambda x, y, z: V((x, y, z + fz))
        for q in base: o = bpy.data.objects[q]; o.location = pos[q] + V((0, 0, ALT * (not vec))); o.data.energy = base[q] * (.45 if ro else 1)
        for i, l in enumerate(FO): l.data.energy = 170 * (.2 + pu) * ((n + i) % 2 == 0) if ro and not vec else 0; l.data.color = CLA[(n + i) % 3]
        for i, o in enumerate(CO): p, q, v, f = cq[i]; o.location = (2.8 - 5.6 * ((p + T * (.35 + .2 * f)) % 1), -.9 + 3.6 * q, fz - .6 + 3.2 * ((v - T * (.10 + .05 * f)) % 1)); o.hide_render = bool(o.location.y < (-.3 if pl not in 'ACJ' else -9) or vec)
        for i, o in enumerate(NU): p, q, r = nq[i]; o.location = (3.6 - 7.2 * ((p + i / 5 + T * .11) % 1), 3.2 + 1.8 * q, fz - .5 + 1.6 * ((i * .37 + r * .2) % 1)); ver([o], not vec)
        X1.data.body = 'Asistente'; X2.data.size = .050 if T < 9.5 else .046; X2.data.body = ('Te escucho' if T < 2.4 else 'HEAVY METAL' if T < 9.4 else 'MALETERO' if T < 14.2 else 'Te escucho' if T < 16.3 else 'ANTONIO'); X3.data.body = ('' if T < 2.4 else 'Reproduciendo' if T < 9.4 else 'Abierto' if T < 14.2 else '' if T < 16.3 else 'Llamando…'); X3.data.size = .030; X4.data.body = ''; X3.location.z = -.110; ver([BR, bpy.data.objects['ba0']], False); PA.location = (.60, -.10, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14)); LP.data.energy = 0
        am = bc if bc > .05 else (.7 * pu if ro else .12 + .5 * bn * (T < 2.4 or 14.2 < T < 16.3))
        for i, o in enumerate(ON): h = max(.012, .085 * am * abs(math.sin(T * 23 + i * 1.7)) + .012); o.scale = (1, 1, h / .02)
        emision(led, (2 + 16 * pu) if ro else 6, CLA[n % 3] if ro else (.35, .85, 1)); ab = suave(T, 9.75, 10.15) if T < 20.8 else 1; PO.rotation_euler = (0, math.radians(-105 * ab), 0); TA.rotation_euler = (0, math.radians(38 * ab), 0)
        # regalos: dentro del maletero y luego, abajo
        for i, (e, p, q, r, u, v) in enumerate(RG):
            f = T - CAE - .085 * i; ver(arbol(e), pl in 'F' and f > 0)
            if f > 0: e.location = W(-1.22 - .35 * p - .5 * f * (.3 + p), -.28 + .5 * q, .55 - .25 * f - 1.9 * f * f); e.rotation_euler = (4 * f * r, 5 * f * u, 3 * f * v)
        X0 = -.05; no = dict(loc=W(X0, .0, .14), giro=6, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=W(.30, -.20, .92), R=W(X0 - .20, -.32, .86), palma=((-.4, 0, -1), None), cierra=(.6, .3)); re = dict(loc=W(-.58, .04, .12), giro=8, parp=.42, incl=1.0 * math.sin(T * 1.4), L=W(-.40, -.24, .80), R=W(-.78, -.24, .80), cierra=(.5, .5)); ver(P.todo + R.todo, not vec); ver(A.todo, vec); ver(arbol(A.di), False); ver(arbol(MV), vec); LV.data.energy = 30 if vec else 0; av = dict(loc=(0, 40.30, .26), cola=.8); me_ = False
        ver([o for o in arbol(TR)], not vec); ver([BR, bpy.data.objects['ba0']], False)
        if ro:   # cabezazos
            k = .5 + .5 * math.sin(g * math.pi); re.update(cab=(26 * k - 6, 0, 5 * math.sin(g * math.pi / 2)), incl=10 * k, L=W(-.38, -.24, 1.16 + .10 * k), palma=((0, -1, 0), None), parp=.30, cejas=(-.2, .5)); me_ = pl in 'CD'
        if pl == 'A':    # pon música tranquila
            camara((.0, -3.9 + .2 * suave(t, 0, 2.4), ALT + 1.42), (.0, .1, ALT + 1.0), 53); no.update(cab=(-2, 14, 3 * math.sin(t * 4) * (bn > .1)), cejas=(.6, 0), parp=.34); re.update(cab=(0, 14, 0))
        elif pl == 'B':  # reproduciendo: heavy metal
            camara((.50, -1.62 + .16 * suave(t, 0, 2.6), ALT + 1.22), (.52, .0, ALT + 1.04), 43); no.update(cab=(6, 34, 0), ojos=(8, -4), parp=.14, cejas=(.6 + .5 * suave(t, 1.6, 1.9), -.3))
        elif pl in 'CD':  # el reno encantado; él grita y no se le oye
            z_ = .04 * pu
            if pl == 'C': camara((-.12 + z_, -3.55 + .1 * pu, ALT + 1.45), (-.05, .1, ALT + 1.08), 53)
            else: camara((X0 + .02, -1.62 + .05 * pu, ALT + 1.52), (X0, .0, ALT + 1.32), 43)
            gr = abs(math.sin(t * 9)); no.update(cab=(-4, 24 if pl == 'C' else 10, 4 * math.sin(t * 13)), cejas=(-.6, 1), parp=.10, boca=.35 + .6 * gr if pl == 'D' or t > 1.2 else 0, L=W(.24, -.30, 1.10 + .08 * gr) if pl == 'C' else W(.20, -.34, 1.10 + .08 * gr), R=W(X0 - .28, -.32, 1.10 + .08 * gr), palma=((0, -.5, 1),) * 2, cierra=(.1, .1))
        elif pl == 'E':  # abriendo el maletero
            camara((-1.20, -2.15 + .10 * suave(t, 0, 2), ALT + 1.18), (-1.15, .0, ALT + .72), 50); no.update(cab=(0, -40, 0), cejas=(1.2, -.6), parp=0); re.update(loc=W(-.56, .04, .12))
        elif pl == 'F':  # y allá van los regalos
            camara((-.72, -4.3, ALT + 1.05), (-.72, .1, ALT + .45), 57); no.update(cab=(8, -46, 0), giro=-20, cejas=(1.2, -.7), parp=0, boca=.6, L=W(.16, -.32, 1.06), R=W(X0 - .34, -.30, 1.16), palma=((0, -1, 0),) * 2, cierra=(.05, .05)); re.update(cab=(6, -40, 0), cejas=(1, -.4), parp=.1)
        elif pl == 'G':  # ¡pero tú eres tonto!
            camara((.10, -2.0 + .10 * suave(t, 0, 2), ALT + 1.44), (.12, .0, ALT + 1.22), 47); no.update(giro=16, cab=(4, 26, 5 * math.sin(t * 8) * (bn > .1)), cejas=(-.6, 1), parp=.12, L=W(.34, -.34, 1.10 + .06 * math.sin(t * 9) * (bn > .1)), palma=((-.2, -.3, 1), None), cierra=(.1, .3))
        elif pl == 'H':  # llamando a Antonio
            camara((.50, -1.50 + .12 * suave(t, 0, 1.8), ALT + 1.20), (.53, .0, ALT + 1.04), 42); no.update(cab=(4, 34, 0), ojos=(8, -4), parp=.02, cejas=(1.2, -.7))
        elif vec:        # Antonio, en pijama
            camara((.0, 37.95 + .12 * suave(t, 0, 2.6), 1.28), (.0, 40, 1.18), 41); vi_ = .010 * math.sin(T * 70) * (math.sin(T * 5) > -.2); MV.location = (.22 + vi_, 39.80, .765); MV.rotation_euler = (math.radians(-14), math.radians(6), 0); q = suave(t, 1.3, 1.5); av.update(cab=(12 * (1 - q), 22 * (1 - q), 0), ojos=(-6 * (1 - q), -6 * (1 - q)), cejas=(-.3, .8), parp=.40)
        else:            # todo para tu Tesla
            camara((.0, -3.9 + .22 * suave(t, 0, 6), ALT + 1.42), (.0, .1, ALT + 1.0), 53); no.update(cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), giro=2, cejas=(.4, 0), L=W(.20, -.36, 1.10 + .03 * math.sin(t * 5)), palma=((0, -1, .1), None), cierra=(.15, .3)); re.update(cab=(8 * math.sin(t * 5), 0, 4 * math.sin(t * 2.5)))
        P.pon(**no); R.pon(**re); A.pon(**av); ver([m.o for m in ML], me_)
        if me_:   # la melena sigue la cabeza con retraso
            M = R.c.matrix_world; k2 = math.sin(g * math.pi - .9)
            for i, m in enumerate(ML):
                an = math.radians(-70 + 320 * i / 11 + 0); x, y = .15 * math.sin(an), .13 * math.cos(an) * 1.0; p0 = M @ V((x * .5, y * .5 + .02, .27)); p1 = M @ V((x, y + .02, .22)); p2 = p1 + V((x * .5 + .02 * k2, y * .5 - .06 * k2, -.16 + .12 * max(0, k2))); p3 = p2 + V((x * .2 + .03 * k2, -.10 * k2, -.18 + .18 * max(0, k2))); m.pon([p0, p1, p2, p3], [.024, .030, .026, .006])
        return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('reno', R)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['pavo'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
