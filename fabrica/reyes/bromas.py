"""Reel de Chollesla (26/12): Papá Noel estrena el modo bromas del trineo con el reno cuñado sentado encima. Uso: bromas.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.0
LINEAS = [('noelb', 27.72, 29.95, .45), ('renoc', 11.96, 12.6, 6.0), ('elfob', 5.61, 7.52, 7.35), ('noelb', 30.02, 30.80, 10.0), ('elfob', 8.29, 10.34, 15.05), ('renod', .0, 1.45, 18.6), ('noelb', 31.22, 34.74, 20.55)]
PL = [('A', 0, 3.1), ('B', 3.1, 5.0), ('C', 5.0, 7.1), ('D', 7.1, 9.75), ('E', 9.75, 11.7), ('F', 11.7, 14.7), ('G', 14.7, 17.3), ('H', 17.3, 20.1), ('I', 20.1, 26.0)]
PED = [(3.75, .85), (12.75, 1.55), (25.0, .35)]   # (momento, duración) de cada ruido
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.03, .12, .30), (.72, .02, .02), brilla=.5); ENV = json.load(open(AQUI + '/bocas_bromas.json')); K = tejado(); globals().update(vars(K))
    # móvil con el botón de la broma
    MO = vacio('movil'); caja('mo1', (0, 0, 0), (.135, .016, .27), neg, MO, .012); caja('mo2', (0, -.009, 0), (.120, .003, .250), mat('mfon', (.010, .018, .035), .25, em=.7, coat=.5), MO, .004); M1 = rotulo('MODO BROMAS', .0140, (0, -.0125, .096), MO, tw); bot = mat('mbot', (.05, .06, .06), .4, em=1.6); bot_ = esf('mb', (0, -.010, .012), (.046, .005, .046), bot, MO); M2 = rotulo('¡YA!', .028, (0, -.0165, .012), MO, tw); M3 = rotulo('', .0185, (0, -.0125, .068), MO, mat('mest', (.3, 1, .45), .5, em=2.5)); em_ = bpy.data.materials['mest']
    nub = mat('nube', (.45, .62, .18), 1, em=.10); nub.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .16; NU = [esf('nub', (0, 0, 0), .10, nub, seg=16) for _ in range(9)]
    X4.data.body = ''; ba0 = bpy.data.objects['ba0']

    def fuerza(T): return max([suave(T, a, a + .04) * (1 - suave(T, a + d - .12, a + d)) for a, d in PED])

    XN, XE, XR = -.56, .56, .06

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, br, bz = (boca_de(ENV.get(k, []), T) for k in ('noelb', 'elfob', 'renoc', 'renod')); br = max(br, bz); f = fuerza(T); vi = f * math.sin(T * 88)
        for r in (P, E, R): ver(r.todo, True)
        ver(arbol(PA), True); ver([BR, ba0], False); nieva(T, -.1 if pl in 'CGH' else None); ap = 14.7 <= T; emision(led, 6)
        X1.data.body = 'Caja de juguetes'; X2.data.body = 'BROMAS'; X2.data.size = .062; X3.data.body = 'Apagado' if T > 11.7 else 'Encendido'; M3.data.body = 'APAGADO' if ap else 'ENCENDIDO'; emision(em_, 2.5, (1, .30, .22) if ap else (.3, 1, .45)); emision(bot, .25 if ap else 1.6 + 2 * f, (.35, .35, .38) if ap else (.10, .85, .25))
        PA.location = (.76, -.02, 1.05); PA.rotation_euler = (math.radians(-8), 0, math.radians(-22))
        re = dict(loc=(XR, .10, .08 + .10 * salto(T, 3.75, .3) * (T < 5) * (1 - suave(T, 4.05, 4.3))), giro=8, boca=br, parp=max(.34, parpadeo(T, .7)), incl=1. * math.sin(T * 1.4), L=(.38, -.10, .92), R=(XR - .25, -.24, .74), cejas=(.1, .3))
        no = dict(loc=(XN, -.44, 0), giro=26, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), R=(XN - .10, -.80, .74), L=(XN + .27, -.78, .80), palma=((-1, 0, 0), None), cierra=(.45, .3)); el = dict(loc=(XE, -.60, 0), giro=-20, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); mo = None
        if pl == 'A':   # siéntate, siéntate
            camara((.0, -3.55 + .22 * suave(t, 0, 3.1), 1.48), (.0, .3, 1.02), 52); g_ = suave(t, 2.35, 2.7); no.update(cab=(0, 26 * (1 - g_) , 5 * math.sin(t * 4) * (bn > .1)), cejas=(.9, .1), parp=.1, L=V((XN + .34, -.62, .84 + .07 * abs(math.sin(t * 5)))).lerp(V((XN + .27, -.78, .80)), g_), palma=((0, 0, -1), None) if g_ < .5 else ((-1, 0, 0), None), cierra=(.1, .3)); re.update(loc=(XR, .10, .08 + .16 * (1 - suave(t, .5, 1.3))), cab=(4, -24 + 20 * suave(t, 1.5, 2.0), 0), cejas=(-.3, .6), parp=.4); el.update(cab=(-6, -16, 0), cejas=(1.0, -.4), L=(XE + .14, -.90, .74), R=(XE - .16, -.90, .74)); mo = g_ > .5
        elif pl == 'B':  # el botón… y el ruido
            s_ = suave(t, .65, .75); camara((-.16 + .008 * vi, -2.75, 1.40), (-.17, .2, 1.05), 50, .8 * vi); no.update(cab=(10 - 12 * s_, 8 + 24 * s_, 0), ojos=(6, -8 * (1 - s_)), cejas=(1.1, .3), parp=.1, boca=.35 * s_, R=(XN + .16, -.86, 1.04 - .10 * s_), palma=((-1, 0, 0), (0, 1, 0)), cierra=(.45, .75)); re.update(cab=(-10 * s_ + 3 * vi, 0, 3 * vi), cejas=(1.6 * s_, -.5 * s_), parp=.4 * (1 - s_), boca=.35 * f, L=(XR + .36, -.16, .96 + .10 * s_), R=(XR - .36, -.16, .74 + .32 * s_), palma=((0, -.4, -1), (0, -.4, -1)), cierra=(.05, .05)); mo = True; ver(E.todo, False)
        elif pl == 'C':  # no he sido yo
            q = t < .85; camara((XR + .02, -1.28 + .12 * suave(t, 0, 2.1), 1.42), (XR, .1, 1.34), 42); re.update(cab=(2, 6 * math.sin(t * 9) * (not q), 0), ojos=(20 * (1 if (t * 2.6) % 2 < 1 else -1) if q else 0, 0), cejas=(1.2 if q else .6, -.5), parp=.05 if q else .22); ver(P.todo + E.todo, False)
        elif pl == 'D':  # ha sido el trineo
            camara((.48, -2.30 + .12 * suave(t, 0, 2.6), 1.20), (.38, -.3, 1.02), 46); el.update(cab=(-6 + 4 * math.sin(t * 7) * (be > .1), -10, 0), cejas=(1.1, -.2), parp=.03, R=(XE - .22, -.90, .92 + .03 * math.sin(t * 8)), L=(XE + .16, -.88, .74), palma=(None, (0, 0, 1)), cierra=(.3, .1)); re.update(cab=(4, 34, 0), cejas=(.5, .4), parp=.3); ver(P.todo, False)
        elif pl == 'E':  # ¡jo, jo, jo!
            rs = math.sin(t * 17) * (bn > .05); camara((.0, -3.4 + .1 * t, 1.46), (.0, .3, 1.04), 52); no.update(loc=(XN, -.44, .015 * abs(rs)), incl=-7, cab=(-10 + 4 * rs, 14, 0), cejas=(.8, .2), parp=.72, boca=max(bn, .3), R=(XN - .12, -.78, .80 + .02 * rs), palma=((-1, 0, 0), (1, .2, 0))); re.update(cab=(4, -30, 0), cejas=(-.7, .9), parp=.42); el.update(incl=-4, cab=(-6 + 4 * rs, -10, 6), cejas=(1, 0), parp=.6, boca=.45 + .2 * rs, R=(XE - .10, -.90, .84), palma=(None, (0, 1, 0))); mo = True
        elif pl == 'F':  # el segundo, y nadie ha tocado nada
            z_ = suave(t, 0, 3); s_ = suave(t, 1.05, 1.15); camara((.006 * vi, -3.40 + .35 * z_, 1.45), (0, .3, 1.05), 52, .5 * vi); no.update(cab=(0, 14 + 18 * s_, 0), ojos=(4, 0), cejas=(.3 + 1.1 * s_, 0), parp=.12, boca=.3 * s_, R=(XN - .10, -.80, .80)); el.update(cab=(-4, -10 - 30 * s_, 0), cejas=(.6 + .9 * s_, -.5 * s_), parp=0, boca=.35 * s_, L=(XE + .14, -.90, .78), R=(XE - .16, -.90, .78)); re.update(loc=(XR + .006 * vi, .10, .08 + .03 * f), lad=9 * s_ * (1 - suave(t, 2.6, 2.85)), cab=(2 + 2 * vi, -6, 3 * vi), ojos=(0, 10 * s_), cejas=(.3 + .8 * s_, -.4), parp=.16); mo = True
        elif pl == 'G':  # ahora estaba apagado
            camara((-.02, -2.10 + .10 * suave(t, 0, 2.6), 1.30), (-.02, -.4, 1.05), 54); no.update(loc=(-.36, -.52, 0), giro=20, cab=(14 - 14 * suave(t, 1.6, 1.9), 12, 0), ojos=(4, -10), cejas=(1.0, -.2), parp=.1, L=(-.03, -.90, .93), R=(-.56, -.90, .74), palma=((-1, 0, 0), None)); el.update(loc=(.36, -.60, .10), giro=-18, cab=(12 * (1 - suave(t, .2, .45)) - 2, -16 * (1 - suave(t, .2, .45)) - 30 * suave(t, .3, .6) * (t < 1.5) - 4, 0), cejas=(1.3, -.6), parp=.02, R=(.13, -.92, .94), L=(.54, -.92, .74), palma=(None, (-.2, 1, 0)), cierra=(.3, .75)); mo = True; ver(R.todo, False)
        elif pl == 'H':  # las zanahorias
            u = t < 1.3; camara((XR + .02, -1.75 + .60 * suave(t, .1, 2.0), 1.40), (XR, .1, 1.32), 42); re.update(cab=(3 + 6 * suave(t, 1.9, 2.2), 0, 0), ojos=(16 * (1 if t < .5 else -1) if u and t > .2 else 0, 0), cejas=(.9 if u else -.1, -.4 if u else .3), parp=max(.30, parpadeo(T + .3)) if u else .42); ver(P.todo + E.todo, False)
        else:            # todo para tu Tesla
            fi = T > 24.9; camara((.0 + .006 * vi, -3.55 + .16 * suave(t, 0, 5.5), 1.48), (.0, .3, 1.02), 52); w = math.sin(t * 11); no.update(giro=22, cab=(-2 + 3 * math.sin(t * 3) * (bn > .1), -6 + 30 * suave(T, 25.02, 25.15), 4 * math.sin(t * 2)), cejas=(.6 + .8 * fi, 0), parp=.14, L=(XN + .20, -.80, .97 + .03 * math.sin(t * 5)), R=(XN - .14, -.78, .78), palma=((-.3, -1, 0), None), cierra=(.1, .3)); el.update(cab=(-2, 14, 0), cejas=(.4, .6), parp=.35, L=(XE + .10 + .05 * w, -.90, 1.02), R=(XE - .16, -.90, .76), palma=((-.2, 1, 0), None), cierra=(.05, .3)); re.update(cab=(8 - 6 * fi, 0, -3), ojos=(0, -10 if not fi else 6), cejas=(-.2 + 1.3 * fi, -.4), parp=.45 - .35 * fi, lad=8 * suave(T, 24.95, 25.1))
        P.pon(**no); E.pon(**el); R.pon(**re); bpy.context.view_layer.update(); ver(arbol(MO), bool(mo))
        if mo: q = P.ma['L'].o.matrix_world @ V((0, .055, -.03)); MO.location = q + V((.0, -.015, .10)); MO.rotation_euler = (math.radians(-10), 0, math.radians(10 if pl != 'G' else 4))
        for i, o in enumerate(NU):   # nubecilla que sale de detrás
            t0 = next((x for x, d in PED if x <= T < x + 2.4), None); ver([o], t0 is not None and pl in 'BFI')
            if t0 is not None: u = max(0, T - t0 - .06 * i); k = min(1, u / .5); o.location = (XR - .20 - .16 * k - .07 * u + .07 * math.sin(i * 2.4), .10 + .10 * math.cos(i * 1.7), .60 + .16 * u + .10 * math.sin(i * 1.9)); o.scale = ((.3 + 1.1 * k) * max(0, 1 - u / 2.2) + .001,) * 3
        return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['mov'] = [MO.matrix_world @ V((x, 0, z)) for x in (-.08, .08) for z in (-.15, .15)]; d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
