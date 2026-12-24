"""Reel de Chollobrico (1/1): «hoy ordeno el trastero». Uso: trastero.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelm', 4.75, 6.47, 0.4), ('elfoi', 7.93, 8.54, 10.4), ('elfoi', 9.01, 9.92, 11.1), ('noelm', 6.85, 7.95, 15.4), ('noell', 5.2, 8.09, 20.5)]
PL = [('A', 0, 3.2), ('B', 3.2, 5.0), ('C', 5.0, 7.0), ('D', 7.0, 9.6), ('E', 9.6, 12.4), ('F', 12.4, 14.9), ('G', 14.9, 17.3), ('H', 17.3, 20.2), ('I', 20.2, 26.5)]
ABRE = 6.1; CAE = 7.15
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_trastero.json')); bla, mad, neg, acero, lat = K.bla, K.mad, K.neg, K.acero, K.lat
    # tabique con la puerta del trastero (hueco x -.55...55, hasta 2.05)
    pv = mat('tabique', (.62, .42, .16), .9, bump=.1, esc=30); YP = .62
    for c, s in (((-1.85, YP, 1.8), (2.6, .12, 3.6)), ((1.85, YP, 1.8), (2.6, .12, 3.6)), ((0, YP, 2.85), (1.1, .12, 1.6))): caja('tab', c, s, pv, bis=0)
    for c, s in (((-.58, YP - .07, 1.03), (.08, .05, 2.10)), ((.58, YP - .07, 1.03), (.08, .05, 2.10)), ((0, YP - .07, 2.09), (1.24, .05, .08))): caja('marc', c, s, bla, bis=.006)
    for x in (-1.9, 1.9): caja('tabr', (x, YP - .07, .08), (2.56, .03, .16), bla, bis=.006)
    DO = vacio('puerta', None, (-.53, YP - .04, 0)); pu = mat('puertam', (.10, .30, .36), .5, bump=.08, esc=10, coat=.2); pu2 = mat('puertam2', (.07, .23, .28), .5, coat=.2); caja('d1', (.53, 0, 1.02), (1.05, .045, 2.03), pu, DO, .008)
    for z, h in ((.52, .72), (1.45, .84)): caja('d2', (.53, -.024, z), (.78, .012, h), pu2, DO, .010)
    cil('d3', (.95, -.02, .98), (.95, -.075, .98), .014, lat, DO); esf('d4', (.95, -.09, .98), (.036, .030, .036), lat, DO); caja('car', (.53, -.034, 1.72), (.40, .010, .13), bla, DO, .004); rotulo('TRASTERO', .068, (.53, -.047, 1.72), DO, neg)
    caja('fondo', (0, 1.75, 1.2), (1.6, .05, 2.6), mat('oscuro', (.05, .035, .02), .95), bis=0); [caja('lado', (x, 1.2, 1.2), (.05, 1.1, 2.6), bpy.data.materials['oscuro'], bis=0) for x in (-.72, .72)]
    luz('Lfre', 'AREA', (-.3, -2.8, 2.1), 62, (1, .86, .70), 1.6, (0, .5, 1)); luz('Lla', 'AREA', (1.7, -.6, 2.4), 26, (1, .72, .42), .7, (.2, .5, 1.4)); luz('Ltra', 'POINT', (0, .95, 2.1), 6, (1, .8, .5), .1)
    # los trastos: cajas de cartón, balones, botes de pintura, lámpara, esquí, raqueta…
    rn = np.random.default_rng(7); car = mat('carton', (.42, .25, .12), .9, bump=.2, esc=20); cin = mat('cinta', (.62, .46, .22), .4); co = [mat(f'tr{i}', c, .4, coat=.4) for i, c in enumerate(((.65, .05, .06), (.06, .28, .55), (.85, .55, .06), (.12, .42, .18), (.50, .14, .45)))]; TT = []
    def trasto(k):
        e = vacio('trasto')
        if k in (0, 1, 2): w, h, p = ((.34, .26, .28), (.26, .20, .24), (.42, .22, .30))[k]; caja('t', (0, 0, 0), (w, p, h), car, e, .006); caja('t', (0, 0, h / 2), (.05, p + .004, .004), cin, e, 0); caja('t', (0, -p / 2 - .001, h / 2 - .03), (.05, .004, .06), cin, e, 0); r = h / 2
        elif k == 3: esf('t', (0, 0, 0), (.12,) * 3, co[0], e, 24); [aro('t', (0, 0, 0), .1205, .004, bla, e, q, 30) for q in ((0, 0, 0), (math.pi / 2, 0, 0))]; r = .12
        elif k == 4: cil('t', (0, 0, -.09), (0, 0, .09), .08, acero, e); cil('t', (0, 0, -.05), (0, 0, .05), .0815, co[int(rn.integers(5))], e); cil('t', (0, 0, .088), (0, 0, .096), .084, bla, e); r = .085
        elif k == 5: aro('t', (0, 0, 0), .24, .028, neg, e, (math.pi / 2, 0, 0), 44); aro('t', (0, 0, 0), .21, .010, acero, e, (math.pi / 2, 0, 0), 40); [cil('t', (0, 0, 0), (.21 * math.cos(a), 0, .21 * math.sin(a)), .003, acero, e, seg=6) for a in np.linspace(0, 6.28, 13)[:-1]]; r = .10
        elif k == 6: caja('t', (0, 0, 0), (.95, .075, .02), co[1], e, .008); caja('t', (.05, 0, .025), (.14, .06, .035), neg, e, .006); r = .04
        elif k == 7: cil('t', (0, 0, -.55), (0, 0, .45), .013, mad, e); caja('t', (0, 0, -.60), (.26, .05, .11), co[2], e, .01); r = .05
        else: aro('t', (0, 0, .10), .11, .010, co[3], e, (math.pi / 2, 0, 0), 32); [cil('t', (x, 0, .10 - .1), (x, 0, .10 + .1), .0015, bla, e, seg=5) for x in np.linspace(-.07, .07, 6)]; [cil('t', (-.1, 0, .10 + z), (.1, 0, .10 + z), .0015, bla, e, seg=5) for z in np.linspace(-.07, .07, 6)]; cil('t', (0, 0, -.02), (0, 0, -.20), .014, mad, e); r = .04
        return e, r
    KI = [0, 1, 2, 3, 0, 4, 1, 2, 5, 0, 4, 1, 3, 2, 6, 0, 1, 4, 7, 2, 0, 8, 1, 3, 4, 0, 2, 1, 6, 0, 4, 1, 5, 2, 0, 3, 8, 1, 4, 0, 2, 1, 7, 0, 1, 2]
    for i, k in enumerate(KI):   # sitio apilado dentro y sitio final en el montón
        e, r = trasto(k); u = i / len(KI); A0 = V((rn.uniform(-.36, .36), rn.uniform(.80, 1.15), .16 + 1.75 * u)); R0 = (rn.uniform(-.2, .2), rn.uniform(-.2, .2), rn.uniform(-.4, .4))
        a = i * 2.4; q = .92 * math.sqrt((i % 23 + .5) / 23); hz = max(.12, 1.02 * (1 - q / 1.05) ** 1.1) * (.55 + .45 * (i >= 23)); B0 = V((q * math.cos(a) * 1.02, -.42 + q * math.sin(a) * .62, r + hz * (.35 + .65 * (i / len(KI))) * (q < .8) * .95)); R1 = (rn.uniform(-.5, .5), rn.uniform(-.5, .5), rn.uniform(-2, 2))
        if k in (6, 7): R1 = (rn.uniform(-.3, .3), rn.uniform(-.9, .9) + (1.2 if k == 7 else 0), rn.uniform(-.6, .6))
        TT.append((e, A0, R0, B0, R1, .55 * (1 - u) + rn.uniform(0, .25)))
    # la pantalla de lámpara que se le queda puesta y una pelota que remata
    LA = vacio('pantallo', P.c, (0, .02, .365)); torno('la', [(.30, -.05), (.200, .14)], mat('pant2', (.86, .62, .30), .9, em=.10), LA, 40, grosor=.006); PE = vacio('pelota'); esf('pe', (0, 0, 0), (.095,) * 3, co[2], PE, 28); aro('pe2', (0, 0, 0), .0955, .004, bla, PE, (.4, .3, 0), 30)
    PO = [(esf('pol', (0, 0, 0), .06, mat('polvo', (.75, .66, .52), 1, alfa=.10), seg=12), *rn.random(4)) for _ in range(26)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelm', 'noell'), ('elfoi',)))
        ver(P.todo + E.todo, True); ver(arbol(LA), False); ver(arbol(PE), False); LA.rotation_euler = (.10, -.12, 0); cerr = pl in 'AB' or pl in 'HI'
        # la puerta: empuja desde dentro, se abre de golpe
        em = (.5 + .5 * math.sin(T * 9)) * (pl == 'B' or (pl in 'HI')) * .6 + .3 * max(0, math.sin(T * 5)) * (pl == 'A' and t > 1.8); ap = suave(T, ABRE, ABRE + .22) if not cerr else 0; DO.rotation_euler = (0, 0, math.radians(-2.2 * em - 118 * ap)); DO.scale = (1, 1 + .8 * em, 1); ver([o for o in arbol(DO)], True)
        dentro = pl == 'C' or cerr
        for i, (e, A0, R0, B0, R1, d) in enumerate(TT):
            if T < CAE or cerr: e.location = A0 + V((.006 * math.sin(T * 31 + i), 0, 0)) * (pl == 'C' and T > ABRE + .3); e.rotation_euler = R0; ver(arbol(e), not cerr); continue
            u = min(1, max(0, (T - CAE - d) / .55)); p = A0.lerp(B0, u); p.z = mez(A0.z, B0.z, u * u) + .42 * u * (1 - u); q = max(0, T - CAE - d - .55); p.z += .06 * abs(math.sin(q * 16)) * math.exp(-7 * q); e.location = p; e.rotation_euler = tuple(mez(x, y, u) + 2.5 * math.sin(math.pi * u) * (.5 if i % 2 else -.5) for x, y in zip(R0, R1)); ver(arbol(e), True)
        no = dict(loc=(.0, -.42, 0), giro=0, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(.24, -.72, .80), R=(-.24, -.72, .80)); el = dict(loc=(.82, -.52, 0), giro=-22, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(.96, -.84, .66), R=(.66, -.84, .66))
        if pl == 'A':    # hoy ordeno el trastero
            camara((.20, -3.55 + .18 * suave(t, 0, 3), 1.36), (.20, .1, 1.02), 57); no.update(loc=(-.22, -.42, 0), giro=4, cab=(-3, 6, 4 * math.sin(t * 4) * (bn > .1)), cejas=(.8, 0), L=(.06, -.70, .84), R=(-.52, -.74, 1.06 + .03 * math.sin(t * 6)), palma=(None, (0, -1, .2)), cierra=(.3, .1)); g_ = suave(t, 1.9, 2.1); el.update(cab=(0, 26 + 20 * g_, 0), cejas=(.6 + .5 * g_, -.5 * g_), parp=.02)
        elif pl == 'B':  # la puerta no puede más
            camara((.30, -1.95 + .10 * suave(t, 0, 1.8), 1.34), (.28, .5, 1.22), 50); no.update(loc=(-.9, -1.9, 0)); ver(P.todo, False); el.update(loc=(.62, -.10, 0), giro=-40, cab=(0, 40, 6 * math.sin(T * 9)), cejas=(1.2, -.6), parp=0, L=(.72, -.44, .66), R=(.44, -.40, .70))
        elif pl == 'C':  # abre… y un segundo de silencio
            camara((.22, -3.55 + .1 * t, 1.36), (.22, .1, 1.04), 57); g_ = suave(T, ABRE - .5, ABRE - .15); no.update(loc=(-.02, -.62, 0), giro=mez(150, 0, suave(T, ABRE + .45, ABRE + .8)) if T > ABRE - 9 else 0, R=None, L=None, cab=(0, 0, 0), cejas=(.7, 0)); el.update(cab=(0, 34, 0), cejas=(1.2, -.6), parp=0)
            if T < ABRE + .45: h = V((.42, .38, .98)); no.update(L=None, R=h if T < ABRE + .1 else None, cierra=(.3, .7), giro=165)
        elif pl == 'D':  # avalancha
            tb = .035 * math.exp(-2 * abs(T - CAE - .8)); camara((.10 + tb * math.sin(T * 61), -3.55, 1.36 + tb * math.sin(T * 47)), (.20, .0, .98), 58); q = suave(T, CAE + .35, CAE + .8); no.update(loc=(0, -.62, -.95 * q), incl=14 * q, cab=(-8, 0, 12 * math.sin(T * 14) * (1 - q)), cejas=(1.2, -.6), parp=0, boca=.7 * (1 - q), L=(.36, -.92, 1.22 - .9 * q), R=(-.36, -.92, 1.22 - .9 * q), palma=((0, -1, 0),) * 2, cierra=(.05, .05)); ver(P.todo, q < .97); g_ = suave(T, CAE + .1, CAE + .5); el.update(loc=(.82 + .16 * g_, -.62, 0), cab=(0, 30, 0), cejas=(1.2, -.6), parp=0, L=(1.08, -.92, 1.0), R=(.78, -.92, 1.02), palma=((0, -1, 0),) * 2, cierra=(.05, .05), boca=.6)
        elif pl == 'E':  # ¡jefe! ¿está bien?
            camara((.38, -3.25 + .16 * suave(t, 0, 2.6), 1.30), (.38, .0, .88), 56); ver(P.todo, False); el.update(loc=(.98, -.66, 0), giro=-34, cab=(12, 14, 4 * math.sin(t * 6) * (be > .1)), ojos=(0, -6), cejas=(1.1, -.6), parp=.02, L=(.92, -.98, .84), R=(.66, -.90, .84), cierra=(.1, .1)); f = (T - 9.75) / .4; pz = 1.05 + (1.6 * (1 - f) ** 2 if f < 1 else .10 * abs(math.sin((T - 10.15) * 8)) * math.exp(-3 * (T - 10.15))); ver(arbol(PE), True); PE.location = (-.02 - .10 * max(0, T - 10.15), -.40, pz if T < 11.2 else pz); PE.rotation_euler = (0, -2 * T, 0)
        elif pl in 'FG':  # asoma la cabeza, con la lámpara puesta
            camara((.0, -2.05 + .16 * suave(T, 12.4, 17.3), 1.40), (.0, -.3, 1.18), 45); q = salto(T, 12.75, .45); ver(arbol(LA), True); no.update(loc=(0, -.46, mez(-.75, .0, min(1.05, q))), cab=(4, 0, 6), cejas=(-.2, .1), parp=.40, L=None, R=None); ver(E.todo, False)
            if pl == 'G': no.update(cab=(3 + 4 * math.sin(t * 5) * (bn > .1), 0, 6), parp=.44, cejas=(-.3, .3))
        elif pl == 'H':  # todo dentro otra vez, y los dos sujetando la puerta
            camara((.10, -3.05 + .10 * suave(t, 0, 2.8), 1.36), (.10, .1, 1.02), 52); w = math.sin(T * 9); no.update(loc=(-.24, -.02 - .02 * w, 0), giro=2, incl=-6, cab=(-4, 0, 3 * w), cejas=(.5, -.4), parp=.30, L=(.14, .30, .84), R=(-.62, .30, .84), palma=((0, 1, 0),) * 2, cierra=(.05, .05)); el.update(loc=(.42, .0 - .02 * w, 0), giro=-4, incl=-6, cab=(-3, 0, -5 * w), cejas=(1.1, -.6), parp=0, L=(.70, .22, .84), R=(.18, .22, .84), palma=((0, 1, 0),) * 2, cierra=(.05, .05))
        else:            # todo para empezar, en la web
            camara((.12, -3.25 + .18 * suave(t, 0, 6), 1.36), (.12, .1, 1.02), 52); w = math.sin(T * 9) * .5; no.update(loc=(-.30, -.36, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, 0), L=(-.04, -.66, 1.02 + .03 * math.sin(t * 5)), R=(-.56, -.64, .80), palma=((0, -1, .1), None), cierra=(.15, .3)); el.update(loc=(.46, .0 - .02 * w, 0), giro=-6, incl=-5, cab=(-3, 0, -6 * w), cejas=(1.1, -.6), parp=.02, L=(.74, .22, .84), R=(.22, .22, .84), palma=((0, 1, 0),) * 2, cierra=(.05, .05))
        for o, p, q_, r, v in PO:
            f = (T - CAE - .5 - .5 * v) / 2.2; k = 0 <= f <= 1; ver([o], k)
            ver([o], False)
            if k: o.location = (-1.1 + 2.2 * p, -1.0 + .8 * q_, .15 + 1.0 * r * f ** .5); o.scale = (.8 + 3.2 * f,) * 3
        P.pon(**no); E.pon(**el); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['puerta'] = [V((x, YP - .1, z)) for x in (-.55, .55) for z in (.02, 2.05)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
