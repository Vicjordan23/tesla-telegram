"""Reel de Chollobrico (30/12, 18:00): la ha cortado dos veces y sigue corta. Uso: corta.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noely', 0.0, 2.2, 0.4), ('elfon', 0.0, 0.6, 6.3), ('noely', 2.66, 3.89, 9.3), ('noely', 4.5, 7.08, 14.1), ('noelo', 7.53, 10.25, 20.5)]
PL = [('A', 0, 3.4), ('B', 3.4, 6.0), ('C', 6.0, 9.0), ('D', 9.0, 11.2), ('E', 11.2, 13.8), ('F', 13.8, 17.2), ('G', 17.2, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_corta.json')); bla, mad, neg, acero, lat = K.bla, K.mad, K.neg, K.acero, K.lat; caja('altos', (0, 2.47, 3.7), (8, .2, 1.5), bpy.data.materials['pared'], bis=0); luz('Lfre', 'AREA', (-.3, -2.9, 2.1), 60, (1, .86, .70), 1.6, (0, .3, .9))
    cl = mat('pinoc', (.66, .42, .19), .55, bump=.12, esc=12, coat=.1); cb = mat('pinob', (.86, .62, .32), .5, bump=.12, esc=14, coat=.15); ama = mat('metroa', (1, .72, .04), .35, coat=.5)
    # banco de trabajo y la estantería que espera su balda
    ZB = .64; BN = vacio('banco'); caja('bn', (-.42, -.42, ZB - .03), (1.05, .40, .06), mad, BN, .01); [caja('bp', (x, y, .30), (.07, .07, .60), mad, BN, .008) for x in (-.86, .02) for y in (-.56, -.28)]
    MO = [vacio('monte') for _ in 'LR']; [caja('mo', (0, 0, .84), (.05, .26, 1.68), cl, g, .006) for g in MO]; TX = caja('mot', (0, 0, 1.70), (1, .28, .04), cl, None, .006); TX2 = caja('mot2', (0, 0, .10), (1, .26, .04), cl, None, .006)
    # la tabla (se escala a lo largo), el trozo que sobra, la sierra, el metro y el serrín
    TA = vacio('tabla'); caja('ta', (0, 0, 0), (1, .22, .035), cb, TA, .004); SO = vacio('sobra'); caja('so', (0, 0, 0), (.24, .22, .035), cb, SO, .004)
    SI = vacio('sierra'); n_ = 18; malla('hoja', [(0, 0, .055), (.46, 0, .02)] + [(.46 - .46 * i / n_, 0, (-.075 if i % 2 else -.055) + .02 * i / n_ - .0) for i in range(n_ + 1)], [tuple(range(n_ + 3))], acero, SI, False).modifiers.new('s', 'SOLIDIFY').thickness = .004; aro('mang', (-.055, 0, -.005), .042, .018, mat('mangos', (.75, .12, .03), .4, coat=.5), SI, (math.pi / 2, 0, 0), 24)
    ME = vacio('metro'); caja('me', (0, 0, 0), (.09, .05, .085), ama, ME, .02); cil('me2', (0, -.026, 0), (0, -.03, 0), .028, neg, ME); CI = caja('cinta', (0, 0, 0), (1, .002, .028), ama, None, 0)
    SE = [esf('serrin', (0, 0, 0), .007, cb, None, 6) for _ in range(40)]; rs = np.random.default_rng(4).random((40, 4)); MT = [fundir('monts', [((-.10, -.58, .0), (.20, .12, .05)), ((.05, -.52, .0), (.16, .12, .07))], cb, None, .012, 4)]
    TZ = vacio('tazab'); torno('tzb', [(.001, 0), (.045, .002), (.050, .10), (.044, .098), (.040, .012), (.001, .010)], mat('tazar', (.70, .05, .05), .3, coat=.6), TZ, 28); aro('tzb3', (.062, 0, .05), .027, .008, bpy.data.materials['tazar'], TZ, (math.pi / 2, 0, 0), 20)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noely', 'noelo'), ('elfon',))); u = lambda x, y: suave(t, x, y)
        ver(P.todo + E.todo, True); ver(arbol(TZ), pl in 'GH'); ver(arbol(SI), pl in 'BE'); ver(arbol(ME) + [CI], pl == 'A'); ver(MT, T > 4.6 and pl not in 'GH'); MT[0].scale = (1, 1, 1 if T < 11.2 else 1.7); ver(arbol(SO) + SE, False)
        fin = pl in 'GH'; MX, MY = (.62, .30); an = .30 if fin else .86; ver(arbol(BN), not fin)
        for g, s_ in zip(MO, (1, -1)): g.location = (MX + s_ * an / 2, MY, 0)
        for o, z in ((TX, 1.70), (TX2, .10)): o.scale.x = an + .05; o.location = (MX, MY, z)
        if fin: MX = .30
        L = .98 if T < 4.7 else (.58 if T < 12.5 else .25); TA.scale = (L, 1, 1); TA.rotation_euler = (0, 0, 0); TA.location = (-.90 + L / 2, -.42, ZB + .018)
        no = dict(loc=(-.42, .04, 0), giro=2, boca=bn, parp=max(.16, parpadeo(T)), incl=3 + 1.2 * math.sin(T * 1.6)); el = dict(loc=(.62, -.10, 0), giro=-4, boca=be, parp=max(.06, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2))
        if pl == 'A':    # mide dos veces, corta una
            camara((-.10, -3.45 + .16 * u(0, 3.4), 1.42), (-.10, .1, .96), 54); q = u(.1, .7) - .8 * u(1.5, 1.8) + .8 * u(1.9, 2.4); m = V((-.84, -.45, ZB + .09)); f = m + V((.10 + .78 * q, 0, -.02)); ME.location = m; CI.scale.x = f.x - m.x; CI.location = ((f.x + m.x) / 2, -.455, m.z - .02); no.update(L=f + V((.02, .02, .05)), R=m + V((-.02, .03, .07)), palma=((0, 0, -1),) * 2, cierra=(.6, .5), cab=(4, 6, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.8, 0), parp=.2); el.update(cab=(4, -30, 0), cejas=(.7, -.2), boca=.12)
        elif pl in 'BE':  # sierra
            cx0 = -.36 if pl == 'B' else -.58; camara((cx0, -2.40 + .15 * u(0, 2.5), 1.36), (cx0, -.1, .94), 50); ver(E.todo, False); c = 1.25 if pl == 'B' else 1.3; v = math.sin(T * 15); q = t < c; cx = -.32 if pl == 'B' else -.65; k = V((cx - .10 + .13 * v, -.46, ZB + .15 - .05 * u(0, c))) if q else V((cx - .16, -.30, ZB + .30)); SI.location = k; SI.rotation_euler = (0, .30, 0)
            no.update(R=k + V((-.07, .0, .015)), L=(cx + .30 if pl == 'B' else cx + .24, -.40, ZB + .07), palma=((0, 0, -1), (.8, 0, -.3)), cierra=(.2, .8), cab=(14 * (1 - u(c, c + .3)), -4, 4 * v * q), cejas=(.1, .7) if q else (.9, 0), parp=.3 if q else .16, incl=7 + 2 * v * q, boca=.15 * q)
            ver(arbol(SO), True); w = t - c; L0, L1 = (.98, .58) if pl == 'B' else (.58, .25); TA.scale = (L1, 1, 1); TA.location = (-.90 + L1 / 2, -.42, ZB + .018); ls = L0 - L1; SO.scale = (ls / .24, 1, 1); SO.location = (-.90 + L1 + ls / 2 + .004 + max(0, w) * .5, -.42, ZB + .018 - 3.2 * max(0, w) ** 2 * (w > .12)); SO.rotation_euler = (0, max(0, w) * 3, 0)
            for i, o in enumerate(SE):
                f = (T * 2.2 + rs[i, 0]) % 1; o.hide_render = not q; o.location = (-.90 + L1 + .24 * (rs[i, 1] - .5) * f, -.44 - .22 * rs[i, 2] * f, ZB + .06 + .22 * rs[i, 3] * f - .5 * f * f)
        elif pl == 'C':  # no llega
            camara((.62, -2.55 + .14 * u(0, 3), 1.26), (.62, .1, .98), 49); ver(P.todo + MT + arbol(BN), False); q = u(.2, .9); p = V((MX - an / 2 + .03 + L / 2, .02, .74 + .16 * (1 - q) + .008 * math.sin(t * 6))); TA.location = p; TA.rotation_euler = (0, .015 * math.sin(t * 7), 0); el.update(loc=(.56, .36, 0), giro=-2, L=p + V((.20, .02, -.03)), R=p + V((-.18, .02, -.03)), palma=((0, 0, 1),) * 2, cierra=(.3, .3), cab=(4, 34 * u(1.4, 1.7) * (1 - u(2.4, 2.6)), 0), cejas=(.9, -.5), parp=.08)
        elif pl == 'D':  # se ha quedado corta
            camara((-.40, -2.05 + .12 * u(0, 2.2), 1.42), (-.40, -.1, 1.18), 47); ver(E.todo, False); TA.location = (-.42, -.44, .95); p = V(TA.location); no.update(giro=4, L=p + V((.25, .03, .0)), R=p + V((-.25, .03, .0)), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.4, .4), cab=(8 - 8 * u(.3, .5), 0, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.1, -.6), parp=.26)
        elif pl == 'F':  # la he cortado otra vez y sigue corta
            camara((-.40, -2.05 + .14 * u(0, 3), 1.42), (-.40, -.1, 1.18), 47); ver(E.todo, False); TA.location = (-.42, -.46, 1.0 + .01 * math.sin(t * 4)); p = V(TA.location); no.update(giro=4, L=p + V((.125, .03, .0)), R=p + V((-.125, .03, .0)), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.5, .5), cab=(6 * (t < .4) - 1, 0, 5 * math.sin(t * 5) * (bn > .1)), cejas=(.7, -.9), parp=.18)
        else:            # la estantería, a la medida de la tabla
            for g, s_ in zip(MO, (1, -1)): g.location = (.08 + s_ * an / 2, .10, 0)
            for o, z in ((TX, 1.70), (TX2, .10)): o.location = (.08, .10, z)
            TA.scale = (.255, 1, 1); TA.location = (.08, .10, 1.04); TZ.location = (.07, .06, 1.058)
            if pl == 'G': camara((.06, -3.10 + .25 * u(0, 3), 1.42), (.06, .1, 1.00), 53); no.update(loc=(-.50, -.12, 0), giro=22, cab=(-2, 14 - 26 * u(1.6, 1.9), 0), cejas=(1, 0), parp=.24, boca=.12, L=(-.14, -.20, 1.10), palma=((.4, -.9, 0), None), cierra=(.1, .3)); el.update(loc=(.58, -.14, 0), giro=-20, cab=(2, -16 + 34 * u(1.0, 1.3), 0), cejas=(-.1, .5), parp=.42)
            else: camara((.06, -3.35 + .20 * u(0, 6), 1.42), (.06, .2, 1.0), 54); no.update(loc=(-.46, -.20, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, 0), R=(-.76, -.52, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); el.update(loc=(.60, -.16, 0), giro=-12, cab=(4, 0, 4 * math.sin(t * 2.4)), cejas=(.7, -.6), parp=.2)
        P.pon(**no); E.pon(**el); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        q = TA.matrix_world; d['tabla'] = [q @ V((x, -.11, z)) for x in (-.5, .5) for z in (-.03, .03)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
