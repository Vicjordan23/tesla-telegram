"""Reel de Chollesla (3/1): el trineo le riñe por no mirar a la carretera. Uso: atento.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.0
LINEAS = [('cochej', 0.0, 1.76, 0.4), ('noelq', 6.84, 7.33, 3.7), ('cochej', 0.0, 1.76, 4.95), ('noelq', 7.74, 8.91, 7.4), ('cochej', 2.59, 3.51, 9.35), ('cochej', 4.29, 5.05, 15.2), ('noelq', 12.2, 15.43, 21.1)]
PL = [('A', 0, 3.0), ('B', 3.0, 4.6), ('C', 4.6, 7.0), ('D', 7.0, 9.0), ('E', 9.0, 11.0), ('F', 11.0, 13.8), ('G', 13.8, 17.0), ('H', 17.0, 20.8), ('I', 20.8, 27.0)]
AV = ((.35, 2.9), (4.6, 7.0), (9.0, 10.9), (13.1, 13.7), (15.0, 16.6)); ALT = 3.2   # tramos con el aviso en rojo
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=2); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_atento.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); PA.parent = TR; VO.parent = TR; [setattr(o, 'hide_render', True) for o in arbol(A.di)]
    for o in N.C.objects:
        if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl') and o.parent is None: o.hide_render = True
    # aviso de atención en la pantalla: ojo grande que lo mira todo
    rj = mat('avr', (1, .10, .05), .5, em=3); AO = [aro('ao', (0, -.018, .055), .046, .006, rj, PA, (math.pi / 2, 0, 0), 36)]; [AO.append(caja('ao2', c, s, rj, PA, .002)) for c, s in (((0, -.018, .066), (.012, .003, .042)), ((0, -.018, .032), (.012, .003, .012)))]; BO = [caja('bor', c, s, rj, PA, 0) for c, s in (((0, -.0165, .146), (.47, .002, .008)), ((0, -.0165, -.146), (.47, .002, .008)), ((.231, -.0165, 0), (.008, .002, .30)), ((-.231, -.0165, 0), (.008, .002, .30)))]; LR = luz('Lrojo', 'AREA', (.45, -.30, ALT + 1.1), 0, (1, .08, .04), .4, (-.1, 0, ALT + 1.25))
    NU = [fundir('nube', [((.32 * j - .5, .05 * (j % 2), .06 * (j % 2)), (.30, .20, .13 + .05 * ((j + i) % 3))) for j in range(4)], mat('nubem', (.34, .42, .60), 1, em=.05), None, .04, 6) for i in range(5)]; nq = np.random.default_rng(3).random((5, 3))
    SU = [esf('sud', (0, 0, 0), (.011, .009, .016), mat('sudor', (.55, .80, 1), .08, coat=1, em=.25), P.c, 12) for _ in range(3)]
    # Antonio pasa volando con su globo
    GL = vacio('globo'); esf('g1', (0, 0, 0), (.30, .30, .36), mat('globom', (.85, .10, .12), .25, coat=.8), GL, 40); cil('g2', (0, 0, -.36), (0, 0, -.40), .02, bpy.data.materials['globom'], GL, .035); cil('g3', (0, 0, -.38), (0, 0, -1.0), .004, bla, GL)
    base = {n: bpy.data.objects[n].data.energy for n in ('Llun', 'Lfri', 'Lcal')}; pos = {n: V(bpy.data.objects[n].location) for n in base}
    for n in base: bpy.data.objects[n].location = pos[n] + V((0, 0, ALT))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn = boca_de(ENV.get('noelq', []), T); u = lambda x, y: suave(t, x, y); av_ = any(x <= T < y for x, y in AV); bl_ = av_ and (T * 3.2) % 1 < .62
        fz = ALT + .05 * math.sin(T * 1.7); TR.location = (0, 0, fz); TR.rotation_euler = (0, math.radians(-3 + 1.2 * math.sin(T * 1.3)), 0); W = lambda x, y, z: V((x, y, z + fz))
        for i, o in enumerate(CO): p, q, v, f = cq[i]; o.location = (2.8 - 5.6 * ((p + T * (.35 + .2 * f)) % 1), -.9 + 3.6 * q, fz - .6 + 3.2 * ((v - T * (.10 + .05 * f)) % 1)); o.hide_render = bool(o.location.y < (-.3 if pl not in 'AHI' else -9))
        for i, o in enumerate(NU): p, q, r = nq[i]; o.location = (3.6 - 7.2 * ((p + i / 5 + T * .11) % 1), 3.2 + 1.8 * q, fz - .5 + 1.6 * ((i * .37 + r * .2) % 1))
        emision(led, 6, (1, .10, .05) if bl_ else (.35, .85, 1)); LR.data.energy = 26 * bl_; X1.data.body = '' if av_ else 'Trineo'; X2.data.body = 'ATENCIÓN' if av_ else 'EN RUTA'; X2.data.size = .062; X2.location.z = -.035 if av_ else .02; X3.data.body = 'Mira a la carretera' if av_ else ''; X3.data.size = .030; X3.location.z = -.095; X4.data.body = ''; ver(AO, av_); ver(BO, bl_); ver([BR, bpy.data.objects['ba0']], False); PA.location = (.60, -.10, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14)); LP.data.energy = 0
        X0 = -.05; vo = dict(L=W(.46, -.20, .92), R=W(.24, -.22, .90), palma=((-.4, 0, -1), (.4, 0, -1)), cierra=(.8, .8)); no = dict(loc=W(X0, .0, .14), giro=6, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), **vo); re = dict(loc=W(-.58, .04, .12), giro=8, parp=.42, incl=1.0 * math.sin(T * 1.4), L=W(-.40, -.24, .80), R=W(-.78, -.24, .80), cierra=(.5, .5)); ver(A.todo + arbol(GL), pl == 'H'); ver(arbol(A.di), False); ver(SU, pl in 'FGH'); av = dict(loc=(0, 9, 0))
        for i, o in enumerate(SU): f = (T * .28 + i / 3) % 1; o.location = ((.10, -.105, .125)[i], (-.118, -.115, -.09)[i], .235 - .16 * f)
        if pl == 'A':    # mirando las luces del pueblo
            camara((.0, -3.9 + .2 * u(0, 2.6), ALT + 1.42), (.0, .1, ALT + 1.0), 53); no.update(cab=(8, -34 + 50 * u(2.3, 2.55), 0), ojos=(-6 * (1 - u(2.3, 2.5)), -4), cejas=(.8, 0), parp=.2); re.update(cab=(8, -20, 0))
        elif pl == 'B':  # ¿qué dice?
            camara((.16, -2.15 + .1 * u(0, 1.6), ALT + 1.40), (.18, .0, ALT + 1.18), 48); no.update(giro=14, cab=(6, 22, 5), ojos=(6, -4), cejas=(.4, .5), parp=.30, incl=6)
        elif pl == 'C':  # la pantalla, otra vez
            camara((.50, -1.55 + .14 * u(0, 2.4), ALT + 1.21), (.54, .0, ALT + 1.03), 42); no.update(L=W(.32, -.24, .78), cab=(8, 34, 4), ojos=(8, -4), cejas=(.6 - .8 * u(1.4, 1.7), .1 + .7 * u(1.4, 1.7)), parp=.2)
        elif pl == 'D':  # ¡si la estaba mirando!
            camara((.10, -2.0 + .10 * u(0, 2), ALT + 1.44), (.14, .0, ALT + 1.22), 47); no.update(giro=16, cab=(4, 24, 5 * math.sin(t * 8) * (bn > .1)), cejas=(-.5, 1), parp=.12, L=W(.36, -.36, 1.08 + .06 * math.sin(t * 9) * (bn > .1)), palma=((-.2, -.3, 1), (.4, 0, -1)), cierra=(.1, .8))
        elif pl == 'E':  # no me mires a mí
            camara((.46, -1.62 + .10 * u(0, 2), ALT + 1.24), (.48, .0, ALT + 1.05), 45); g_ = u(1.35, 1.5); no.update(L=W(.32, -.24, .78), cab=(6 * (1 - g_), 34 - 40 * g_, 0), ojos=(8 * (1 - g_), -4 * (1 - g_)), cejas=(1.1, -.5), parp=.04)
        elif pl == 'F':  # aguanta, aguanta…
            camara((-.02, -1.75 + .22 * u(0, 2), ALT + 1.45), (-.04, .0, ALT + 1.27), 42); g_ = u(.8, 1.9) * (1 - u(2.15, 2.25)); no.update(giro=2, incl=0, cab=(0, 4 * g_, 0), ojos=(30 * g_, -6 * g_), cejas=(1.1, -.4), parp=0)
        elif pl == 'G':  # tú tampoco
            camara((-.12, -2.55 + .14 * u(0, 3), ALT + 1.44), (-.12, .0, ALT + 1.16), 50); g_ = u(.2, .8) * (1 - u(2.25, 2.4)); no.update(cab=(0, -4, 0), ojos=(0, 0), cejas=(1.1, -.4), parp=0, incl=0); re.update(loc=W(-.56 + .10 * g_, -.10 * g_, .12), giro=8 + 24 * g_, incl=8 * g_, cab=(4 * g_, 34 * g_, 0), ojos=(8 * g_, -3 * g_), cejas=(.4 + .7 * u(2.25, 2.4), 0), parp=.34 - .32 * u(2.25, 2.4))
        elif pl == 'H':  # ni parpadean
            camara((.0, -3.9 + .35 * u(0, 3.8), ALT + 1.42), (.0, .1, ALT + 1.0), 53); no.update(cab=(0, -6, 0), ojos=(0, 0), cejas=(1.1, -.4), parp=0, incl=0); re.update(cab=(0, -8, 0), cejas=(1.1, 0), parp=.02, incl=0); x = 1.9 - 1.05 * t; av = dict(loc=(x, 1.35, fz + .62 + .06 * math.sin(t * 3)), giro=-8, cab=(0, 0, 6 * math.sin(t * 5)), cejas=(.5, .3), parp=.34, cola=.9, alas=((16, 0), (100 + 26 * math.sin(t * 9), 60))); GL.location = (x + .02, 1.40, fz + 2.12 + .06 * math.sin(t * 3))
        else:            # todo para tu Tesla
            camara((.0, -3.9 + .22 * u(0, 6), ALT + 1.42), (.0, .1, ALT + 1.0), 53); no.update(cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), -8, 0), ojos=(0, 0), giro=2, cejas=(1, -.2), parp=max(.04, parpadeo(T))); re.update(cab=(0, -8, 4 * math.sin(t * 2.5)), cejas=(1, 0), parp=.04)
        P.pon(**no); R.pon(**re); A.pon(**av); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('reno', R)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        q = P.c.matrix_world; d['ojos'] = [q @ V((x, -.18, z)) for x in (-.12, .12) for z in (.12, .22)]; d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
