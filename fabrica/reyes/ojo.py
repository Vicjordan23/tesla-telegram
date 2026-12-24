"""Reel de Chollobrico (30/12): Papá Noel pone la balda a ojo. Uso: ojo.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelj', 0.08, 0.67, 0.4), ('noelj', 1.28, 2.63, 1.3), ('elfoh', 10.16, 11.6, 4.0), ('noelj', 3.69, 4.37, 5.7), ('noelj', 5.24, 7.02, 10.1), ('noelj', 7.89, 9.25, 17.0), ('noelj', 9.94, 12.45, 20.6)]
PL = [('A', 0, 3.8), ('B', 3.8, 5.5), ('C', 5.5, 7.4), ('D', 7.4, 10.0), ('E', 10.0, 12.0), ('F', 12.0, 15.4), ('G', 15.4, 20.3), ('H', 20.3, 26.5)]
CAE = 14.2; TILT = 13.0   # grados que se tuerce la balda
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_ojo.json')); bla, mad, neg, acero = K.bla, K.mad, K.neg, K.acero
    # tabique cercano: tapa el fondo del salón
    pv = mat('tabique', (.13, .27, .30), .9, bump=.1, esc=30); caja('tab', (0, .62, 1.7), (6, .10, 3.6), pv, bis=0); caja('tabr', (0, .56, .08), (6, .03, .16), bla, bis=.006); luz('Lfre', 'AREA', (-.3, -2.8, 2.1), 62, (1, .86, .70), 1.6, (0, .5, 1)); luz('Lla', 'AREA', (1.7, -.6, 2.4), 26, (1, .72, .42), .7, (.2, .5, 1.4))
    for x, z, c in ((-.72, 1.86, (.75, .45, .15)), (.74, 1.92, (.55, .12, .08))): caja('cu', (x, .555, z), (.26, .03, .34), mad, bis=.006); caja('cu2', (x, .537, z), (.20, .01, .28), bla, bis=0); esf('cu3', (x, .530, z), (.055, .004, .08), mat(f'cua{x}', c, .8))
    # balda con sus escuadras, y encima un jarrón, tres libros y un muñeco de nieve
    BA = vacio('baldao', None, (0, .56, 1.42)); caja('b1', (0, -.13, 0), (1.10, .26, .035), mat('melam', (.72, .50, .28), .45, bump=.08, esc=10), BA, .006)
    for x in (-.40, .40): caja('b2', (x, -.02, -.09), (.03, .02, .18), acero, BA, .003); caja('b2', (x, -.11, -.026), (.03, .20, .014), acero, BA, .003); o = cil('b3', (x, -.03, -.15), (x, -.18, -.035), .008, acero, BA)
    por = mat('porc', (.10, .24, .62), .16, coat=1); COS = []
    def cosa(n, x, w): e = vacio(n); COS.append((e, x, w)); return e
    e = cosa('jarr', -.30, .11); torno('j1', [(float(np.interp(z, (0, .010, .05, .10, .14, .185, .215, .235, .26), (.045, .052, .080, .096, .092, .066, .043, .040, .055))), z) for z in np.linspace(0, .26, 34)], por, e, 48); aro('j2', (0, 0, .182), .068, .005, bla, e)
    e = cosa('mune', .02, .10); esf('n1', (0, 0, .065), (.075, .075, .068), mat('nieveb', (.85, .88, .92), .7, bump=.3), e); esf('n2', (0, 0, .165), (.055, .055, .052), mat('nieveb', (0, 0, 0)), e); cil('n3', (0, -.05, .165), (0, -.10, .162), .010, mat('zana', (1, .35, .03), .5), e, .002); [esf('n4', (x, -.049, .185), (.007,) * 3, neg, e, 10) for x in (-.018, .018)]; [esf('n4', (0, -.074, z), (.007,) * 3, neg, e, 10) for z in (.05, .08)]; cil('n5', (0, 0, .205), (0, 0, .265), .040, neg, e); cil('n5', (0, 0, .203), (0, 0, .210), .062, neg, e)
    e = cosa('libr', .30, .09); [caja('l1', (x, 0, h / 2), (.038, .15, h), mat(f'lib{i}', c, .6), e, .004) for i, (x, h, c) in enumerate(((-.045, .22, (.65, .05, .06)), (0, .25, (.10, .38, .16)), (.045, .20, (.80, .55, .10))))]
    # nivel con burbuja, martillo y trozos del jarrón
    NI = vacio('nivel'); caja('v1', (0, 0, 0), (.42, .035, .07), mat('nivam', (1, .62, .02), .35, coat=.4), NI, .006); [caja('v2', (x, 0, 0), (.014, .040, .076), neg, NI, .003) for x in (-.21, .21)]; caja('v3', (0, -.012, .0), (.13, .020, .042), mat('nivh', (.02, .03, .02), .5), NI, .004); cil('v4', (-.058, -.022, 0), (.058, -.022, 0), .017, mat('liq', (.35, .85, .10), .1, em=.5, coat=1), NI); [cil('v5', (x - .001, -.0225, 0), (x + .001, -.0225, 0), .0185, neg, NI) for x in (-.018, .018)]; BU = esf('bur', (0, -.034, .004), (.016, .008, .009), mat('burb', (.90, 1, .72), .1, em=1.2), NI, 16)
    MT = vacio('mart'); cil('mt1', (0, 0, -.13), (0, 0, .10), .013, mad, MT); caja('mt2', (0, 0, .11), (.12, .035, .038), acero, MT, .006)
    TR_ = []; r_ = np.random.default_rng(5)
    for i in range(26): o = caja('troz', (0, 0, 0), (r_.uniform(.02, .06), .007, r_.uniform(.02, .05)), por if i % 5 else bla, None, .002); TR_.append((o, r_.uniform(-1, 1), r_.uniform(-1, .2), r_.uniform(1.2, 2.8), r_.uniform(0, 6)))
    NC = [o for o in N.C.objects if o.name.split('.')[0] in ('sofa', 'coj', 'cojin', 'lp', 'lpb', 'lpp')]; ver(NC, False)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (boca_de(ENV.get(k, []), T) for k in ('noelj', 'elfoh')); fin = pl == 'H'
        ver(P.todo + E.todo, True); ver(arbol(NI) + arbol(MT), False); BA.rotation_euler = (0, math.radians(TILT), 0); BA.location = (.0, .56, 1.42)
        no = dict(loc=(-.42, .04, 0), giro=16, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(-.20, -.28, .80), R=(-.64, -.24, .80)); el = dict(loc=(.44, .0, 0), giro=-16, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(.58, -.33, .72), R=(.30, -.33, .72))
        # las cosas resbalan una detrás de otra hacia la derecha y caen
        g = math.radians(TILT); y0 = .43
        for i, (e, x, w) in enumerate(COS):
            q = suave(T, 12.5, 14.0) ** 2 if pl in 'FG' else 0; t0 = (CAE + .28, CAE + .14, CAE)[i]; des = 1.0 * q * (1 - .0 * i); xx = min(x + des, .56) if T < 15.4 else 9; f = T - t0; e.rotation_euler = (0, g, 0); p = V((xx * math.cos(g) + .018 * math.sin(g), y0, 1.42 - xx * math.sin(g) + .018 * math.cos(g)))
            if pl in 'FG' and f > 0: p = V((.55 + .55 * f, y0 - .25 * f, 1.31 - .2 * f - 4.9 * f * f)); e.rotation_euler = (0, g + 5 * f, .8 * f)
            e.location = p; ver(arbol(e), not fin and not (pl == 'G') and p.z > .05 and pl != 'E')
        for o, x, y, v, r in TR_: f = T - (CAE + .78); o.hide_render = not (T > CAE + .78 and pl in 'FGH'); f = max(0, min(f, .55)); o.location = (.72 + .5 * x * f / .55, .10 + .45 * y * f / .55, max(.02, .02 + v * f - 4.9 * f * f)); o.rotation_euler = (r + 9 * f, 2 * r, r * 3)
        if pl == 'A':    # yo, a ojo
            camara((.0, -3.10 + .25 * suave(t, 0, 3.6), 1.40), (.0, .3, 1.04), 53); w = abs(math.sin(t * 10)) * (t < 1.2); h = V((-.20, -.05, 1.30 + .08 * w)); no.update(R=(-.70, -.26, .84), L=V((-.16, -.34, .90)) if t > 1.2 else h, palma=((-1, 0, 0), None), cierra=(.8, .3), cab=(-4, 12, 0), cejas=(.6, 0)); MT.location = V(no['L']) + V((-.03, -.05, .07)); MT.rotation_euler = (.2, -.2, 0); ver(arbol(MT), True); el.update(cab=(-14, -14, 14), cejas=(1, -.5), parp=.04)
        elif pl == 'B':  # está torcida
            camara((.42, -1.72 + .06 * suave(t, 0, 1.7), 1.18), (.42, .0, 1.04), 42); el.update(giro=-8, cab=(-6, -14, 13), cejas=(1.1, -.4), parp=.05); ver(P.todo, False)
        elif pl == 'C':  # está recta
            camara((-.40, -1.92 + .08 * suave(t, 0, 1.8), 1.40), (-.40, .1, 1.23), 42); no.update(giro=6, cab=(0, 6, 13), cejas=(.4, .2), parp=.34); ver(E.todo, False)
        elif pl == 'D':  # el nivel, con la burbuja en la punta
            k = suave(t, .1, .55); camara((.02, -1.62 + .30 * suave(t, .5, 2.2), 1.56), (.02, .4, 1.50), 40); nl = V((.02, .34, 1.42 + .018 + .038 + .22 * (1 - k))); NI.location = nl; NI.rotation_euler = (0, g * k, 0); ver(arbol(NI), True); BU.location.x = -.040 * suave(t, .5, 1.0) - .002 * math.sin(t * 9); ver(P.todo + E.todo, False)
            for e, x, w in COS: ver(arbol(e), abs(x) > .1); e.location.x += (.16 if x > .1 else -.13) * math.cos(g); e.location.z -= (.16 if x > .1 else -.13) * math.sin(g)
        elif pl == 'E':  # el nivel está roto
            camara((-.40, -1.98 + .08 * suave(t, 0, 2), 1.38), (-.38, .1, 1.18), 43); h = V((-.24, -.42, .88)); sh = math.sin(t * 26) * .02 * (t < .6); no.update(giro=4, cab=(8 * (1 - suave(t, .5, .7)), 4, 0), ojos=(0, -8 * (1 - suave(t, .5, .7))), cejas=(-.5, .8), parp=.30, L=h + V((0, 0, sh)), palma=((-1, .2, 0), None), cierra=(.6, .3)); NI.location = h + V((-.10, -.055, .075 + sh)); NI.rotation_euler = (0, -.12, 0); ver(arbol(NI), True); BU.location.x = .034; ver(E.todo, False)
        elif pl == 'F':  # todo resbala y se cae
            go_ = math.exp(-6 * max(0, T - CAE - .78)) * (T > CAE + .78); camara((.04, -3.05, 1.40 + .02 * go_ * math.sin(t * 60)), (.04, .3, 1.02), 53); s_ = suave(T, 12.6, CAE); cae = suave(T, CAE + .2, CAE + .8); no.update(cab=(-6 + 14 * cae, 4 + 26 * s_, 0), ojos=(4, 6 - 14 * cae), cejas=(.4 + .8 * s_, -.3), parp=.10); el.update(loc=(.44 - .34 * suave(T, CAE - .5, CAE), .0, 0), cab=(-10 + 20 * cae, 24 * s_, 0), cejas=(1.3, -.7), parp=0, L=(.52, -.30, .98) if s_ < .5 else (.26, -.30, 1.0), R=(.30, -.33, .90) if s_ < .5 else (-.02, -.30, 1.0), palma=((0, -1, 0),) * 2, cierra=(.05, .05), boca=.7 * s_ * (1 - cae * .6))
        elif pl == 'G':  # lo que está torcido es la casa: se tuerce la cámara hasta que la balda queda recta
            q = suave(t, 2.6, 4.1); el['loc'] = (.36, 0, 0); camara((.0, -2.9 - .25 * q, 1.42), (.0, .3, mez(1.08, 1.12, q)), 52, -TILT * q); no.update(giro=14 * (1 - q) + 2, cab=(2, 12 * (t < 1.4), 0), cejas=(.3, .1), parp=.30, L=(-.18, -.30, .98) if t < 2.5 else (-.20, -.28, .80), palma=((0, -.6, .8), None) if t < 2.5 else (None, None), cierra=(.15, .3)); el.update(giro=-10, cab=(2, (-20) * (1 - suave(t, 1.9, 2.1)), 0), cejas=(.9, -.4), parp=.16)
        else:            # un nivel, en la web
            camara((.0, -2.95 + .18 * suave(t, 0, 6), 1.40), (.0, .3, 1.06), 52); h = V((.30, -.36, .74)); el.update(R=h, L=(.62, -.33, .80), palma=(None, (1, .2, 0)), cierra=(.3, .6), cab=(2, -6, 5 * math.sin(t * 2.4)), cejas=(.9, 0)); NI.location = h + V((.10, -.05, .07)); NI.rotation_euler = (0, .05, 0); BU.location.x = .004 * math.sin(t * 3); ver(arbol(NI), True); no.update(giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, 0), L=(-.18, -.34, .98 + .03 * math.sin(t * 5)), palma=((0, -1, .1), None), cierra=(.15, .3))
        P.pon(**no); E.pon(**el); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['balda'] = [BA.matrix_world @ V((x, -.26, z)) for x in (-.56, .56) for z in (-.03, .05)]; d['burb'] = [NI.matrix_world @ V((x, -.04, z)) for x in (-.075, .075) for z in (-.03, .03)]; d['jarr'] = [COS[0][0].matrix_world @ V((x, 0, z)) for x in (-.1, .1) for z in (0, .26)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
