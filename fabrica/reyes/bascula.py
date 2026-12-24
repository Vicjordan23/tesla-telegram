"""Reel de Recetas (26/12): Papá Noel se sube a una báscula que habla. Uso: bascula.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.0
LINEAS = [('bascula', 0, 1.65, 1.35), ('noelb', 0, 1.44, 3.45), ('bascula', 2.23, 3.44, 5.15), ('noelb', 2.28, 3.69, 7.35), ('bascula', 4.15, 5.07, 9.6), ('noelb', 4.31, 5.54, 11.0), ('pavob', 0, 1.61, 12.45), ('pavob', 1.90, 4.24, 14.5), ('noelb', 6.28, 7.7, 17.45), ('pavob', 4.63, 5.92, 19.15), ('pavob', 6.34, 10.03, 20.9), ('bascula', 5.69, 7.44, 24.85)]
PL = [('A', 0, 3.25), ('B', 3.25, 4.95), ('C', 4.95, 6.7), ('D', 6.7, 9.3), ('E', 9.3, 10.8), ('F', 10.8, 14.2), ('G', 14.2, 17.2), ('H', 17.2, 20.7), ('I', 20.7, 27.0)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    from salon import rotulo
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_bascula.json')); bla, dor = K.bla, K.dor; K.noche(1); K.ltu.data.energy = 0; K.laf.data.energy = 0
    for o in arbol(K.plato) + arbol(K.tup) + [K.nota] + arbol(A.di): o.hide_render = True
    for o in N.C.objects:
        if o.name.startswith('vaso'): o.hide_render = True
    # báscula de farmacia: plataforma, columna y pantalla con ojos
    BX, BY = -.22, -.78; BS = vacio('bascula', None, (BX, BY, 0)); az = mat('bverde', (.10, .42, .40), .3, coat=.7); cro = mat('cromo', (.72, .74, .78), .15, me=1); caja('b1', (.06, 0, .045), (.74, .56, .09), az, BS, .03); caja('b2', (-.04, -.02, .092), (.46, .46, .012), mat('goma', (.05, .05, .055), .8, bump=.4, esc=120), BS, .004); [caja('b3', (-.04, -.18 + .064 * i, .099), (.42, .014, .004), cro, BS, .001) for i in range(6)]
    CO_ = vacio('col', BS, (.36, .10, 0)); cil('b4', (0, 0, .08), (0, 0, 1.02), .035, cro, CO_); CB = vacio('cabb', CO_, (0, 0, 1.20)); caja('b5', (0, 0, 0), (.40, .13, .34), az, CB, .05); caja('b6', (0, -.066, 0), (.35, .012, .28), mat('negrob', (.008, .012, .014), .2, coat=1), CB, .025); lu = mat('luzb', (.35, 1, .75), .5, em=4); OJ = [esf('b7', (x * .075, -.074, .045), (.024, .006, .036), lu, CB, 18) for x in (-1, 1)]; BO = caja('b8', (0, -.074, -.028), (.075, .006, .014), lu, CB, .003); TX = rotulo('', .040, (0, -.076, -.095), CB, mat('luzt', (1, .62, .15), .5, em=4)); esf('b9', (0, 0, .195), .024, mat('bomb', (1, .15, .08), .3, em=2.5), CB, 16)
    # pavo cocinero y muslos de pollo
    GO = vacio('toque', A.c, (0, .012, .085)); tela = mat('tela', (.88, .88, .86), .85, sheen=.4); torno('to1', [(.082, -.02), (.086, .055)], tela, GO, 40, grosor=.006); fundir('to2', [((.055 * math.cos(a), .055 * math.sin(a), .085), (.052, .052, .045)) for a in np.linspace(0, 6.28, 8)[:-1]] + [((0, 0, .10), (.07, .07, .05))], tela, GO, .008, 3)
    PP = vacio('platop'); torno('pl', [(.001, .006), (.10, .006), (.155, .028), (.16, .031), (.15, .022), (.09, .0), (.001, .0)], bla, PP, 40); po = mat('pollo', (.62, .25, .055), .42, bump=.5, esc=55, sss=.1, coat=.3); hue = mat('hueso', (.85, .80, .68), .5); ens = mat('ensal', (.10, .42, .06), .6, bump=.5)
    for i in range(3):
        e = vacio('mus', PP, ((i - 1) * .078, .012 - .02 * (i % 2), .052)); e.rotation_euler = (math.radians(18), 0, math.radians(-12 + 12 * i)); fundir('mu', [((0, .02, 0), (.040, .048, .036)), ((0, -.025, .002), (.027, .040, .025)), ((0, -.055, .003), (.017, .025, .016))], po, e, .006, 4); cil('hu', (0, -.06, .003), (0, -.115, .005), .009, hue, e, .008); [esf('hu2', (x * .010, -.118, .006), .012, hue, e, 12) for x in (-1, 1)]
    [esf('en', (.115 * math.cos(a), .115 * math.sin(a), .035), (.026, .020, .010), ens, PP, 12) for a in np.linspace(0, 6.28, 15)[:-1]]
    caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    luz('Lfre2', 'AREA', (-.8, -3.4, 2.0), 40, (1, .86, .70), 1.6, (0, -.5, .9)); luz('Lbas', 'POINT', (BX + .30, BY - .35, 1.2), 1.2, (.35, 1, .75), .10)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bb, bn, bp = (boca_de(ENV.get(k, []), T) for k in ('bascula', 'noelb', 'pavob'))
        ver(P.todo, pl not in 'G'); ver(A.todo, pl in 'FGHI'); ver(arbol(A.di), False); ver(arbol(GO), pl in 'FGHI'); K.AF.location = (.02, .10, Z); emision(K.vent, 1.0 if pl in 'GHI' else 0); K.tc_.body = '180°' if pl in 'GHI' else '--'; K.caj.location.y = 0; PP.location = (.36, -.20, Z); ver(arbol(PP), pl in 'GHI')
        # la cara de la báscula
        su = suave(T, .75, .85) * (1 - suave(T, 24.55, 24.7)); ab = 1; ec = 0
        TX.data.body = 'HOLA' if T < .8 else ('· · ·' if T < 1.35 else '2 PERSONAS' if T < 5.1 else '+ 1 SACO' if T < 9.35 else f'{int(180 + 400 * abs(math.sin(T * 9)))} kg' if T < 10.75 else 'ERROR' if T < 24.75 else 'ADIÓS'); TX.data.size = .040
        par = parpadeo(T * 1.6, .2); an = 1.35 if 9.35 < T < 10.8 else .55 if pl in 'D' else 1; [setattr(o, 'scale', (1, 1, max(.08, an * (1 - par)))) for o in OJ]; BO.scale = (1 + .2 * bb, 1, 1 + 3.6 * bb); mi = {'B': -.012, 'D': -.012}.get(pl, 0); [setattr(o.location, 'x', x * .075 + mi) for o, x in zip(OJ, (-1, 1))]; te = .004 * math.sin(T * 70) * (9.35 < T < 10.8 or .8 < T < 1.3); CB.rotation_euler = (0, math.radians(3 * math.sin(T * 2)) + te * 6, math.radians(-14)); BS.location = (BX + te, BY, 0)
        no = dict(loc=(BX - .04, BY + .02, .10 * su), giro=6, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(BX + .17, BY - .30, .78), R=(BX - .27, BY - .28, .74), palma=((-1, 0, 0), (1, 0, 0))); av = dict(loc=(.52, .06, Z), giro=-12, boca=bp, parp=max(.10, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=1)
        if pl == 'A':   # se sube. De uno en uno, por favor
            camara((-.02, -3.65 + .28 * suave(t, 0, 3.2), 1.32), (-.02, -.4, .98), 52); an_ = T < .85; no.update(loc=(BX - .04 - .42 * (1 - suave(t, 0, .7)), BY + .02, .10 * su), giro=6 + 50 * (1 - suave(t, .5, .85)), paso=t * 11 if an_ else None, cab=(14 * suave(t, .85, 1.05) * (1 - suave(t, 1.5, 1.7)), 26 * suave(t, 1.5, 1.7), 0), ojos=(6, -6), cejas=(.4 + .8 * suave(t, 2.5, 2.8), .1), parp=.12)
        elif pl == 'B':  # estoy solo
            camara((BX + .04, -2.02 + .10 * suave(t, 0, 1.7), 1.40), (BX + .02, -.7, 1.30), 40); no.update(cab=(3, 22 - 14 * suave(t, .9, 1.2), 0), ojos=(10, 0), cejas=(-.3, .5), parp=.28)
        elif pl == 'C':  # pues suelte el saco
            camara((BX + .28, -2.05 + .12 * suave(t, 0, 1.7), 1.32), (BX + .30, -.7, 1.20), 36); no.update(cab=(0, 26, 0), ojos=(8, 0), cejas=(.2, .3), parp=.25)
        elif pl == 'D':  # no llevo saco
            camara((-.06, -3.15 + .18 * suave(t, 0, 2.6), 1.34), (-.06, -.5, 1.06), 48); g_ = suave(t, .1, .35); d_ = suave(t, 1.75, 2.0); no.update(cab=(20 * d_, -26 * suave(t, .1, .3) + 48 * suave(t, .4, .6) - 22 * suave(t, .7, .9), 0), ojos=(0, -14 * d_), cejas=(.9, .1 + .4 * d_), parp=.14, L=V((BX + .20, BY - .30, .78)).lerp(V((BX + .24, BY - .34, .98)), g_), R=V((BX - .27, BY - .28, .74)).lerp(V((BX - .34, BY - .30, .98)), g_), palma=((0, -.4, 1), (0, -.4, 1)), cierra=(.08, .08))
        elif pl == 'E':  # ay, madre
            camara((BX + .30, -1.86 + .06 * math.sin(t * 40) * (t < .2), 1.32), (BX + .32, -.7, 1.20), 36); no.update(cab=(4, 24, 0), ojos=(8, 0), cejas=(1.3, -.4), parp=.05)
        elif pl == 'F':  # será el traje. Será el turrón
            c2 = t > 1.5; g_ = suave(t, .1, .35) * (1 - suave(t, 1.6, 1.8)); no.update(cab=(12 * g_, 26 * suave(t, 1.8, 2.05), 0), ojos=(8 * c2, -6 * g_), cejas=(.4 - .8 * c2, .3 + .5 * c2), parp=.2, L=V((BX + .17, BY - .30, .78)).lerp(V((BX + .15, BY - .32, .82 + .02 * math.sin(t * 9))), g_), R=V((BX - .27, BY - .28, .74)).lerp(V((BX - .16, BY - .34, .82 + .02 * math.sin(t * 9))), g_), cierra=(.25 + .4 * g_, .25 + .4 * g_)); q = salto(t, 1.3, .3); av.update(loc=(.50, .06, Z - .75 * (1 - q)), giro=-26, cab=(0, -20, 5 * math.sin(t * 6) * (bp > .1)), cejas=(.1, .6), parp=.32, alas=((20, 0), (30 + 20 * bp, 40)))
            camara((.10, -3.30 + .15 * suave(t, 0, 3.4), 1.38), (.10, -.3, 1.08), 50)
        elif pl == 'G':  # hoy, pollo en la freidora
            camara((.40, -1.72 + .14 * suave(t, 0, 3), 1.36), (.42, .0, 1.12), 46); w = math.sin(t * 7); av.update(giro=-4, cab=(-3 + 3 * w * (bp > .1), 0, 5 * math.sin(t * 4)), cejas=(.7, .1), parp=.10, alas=((30, 20), (24, 55 + 10 * w)), cuello=(0, 0, .03)); PP.location = (.40, -.22, Z)
        elif pl == 'H':  # ¿ese no es tu primo? No nos hablamos
            c2 = t > 1.8; no.update(giro=24, cab=(2, 26 - 0 * t, 0), ojos=(8, -4 * (t < .5)), cejas=(-.2 + 1.2 * c2, .6 - .5 * c2), parp=.22)
            if not c2: camara((.04, -2.75, 1.42), (.10, -.4, 1.20), 46); av.update(giro=-22, cab=(0, -14, 0), ojos=(-10, 0), cejas=(1.2 * suave(t, .9, 1.2), -.5), parp=.05, cola=1 - .6 * suave(t, 1.0, 1.3))
            else: camara((.48, -1.10 + .08 * suave(t, 1.8, 3.4), 1.52), (.52, .0, 1.46), 42); av.update(giro=4, cab=(-8, 24 * suave(t, 1.8, 2.0), 0), ojos=(-16 * suave(t, 2.95, 3.1), 0), cejas=(-.4, .7), parp=.42, cola=.4, cuello=(0, 0, .04)); ver(P.todo, False)
        else:            # más ideas ligeras, en la web
            ba = suave(t, 3.75, 4.15); camara((.10, -3.45 + .22 * suave(t, 0, 5.8), 1.38), (.10, -.3, 1.04), 51); no.update(loc=(BX - .04 - .30 * ba, BY + .02, .10 * su), giro=20 - 10 * ba, paso=t * 11 if 3.72 < t < 4.2 else None, cab=(4 + 6 * suave(t, 4.4, 4.7), 24, 4 * math.sin(t * 2)), cejas=(.6, 0), parp=.18, L=(BX + .17 - .30 * ba, BY - .30, .84), R=(BX - .27 - .22 * ba, BY - .28, .74)); av.update(giro=-6, cab=(-3 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * math.sin(t * 2.4)), cejas=(.5, .2), parp=max(.12, parpadeo(T, .3)), alas=((50 + 10 * math.sin(t * 5), 25), (30, 60 + 8 * math.sin(t * 6))), cuello=(0, 0, .03))
        P.pon(**no); A.pon(**av); return pl

    def cajas():
        d = {}
        if not P.todo[1].hide_render: d['noel'] = puntos_rey(P); q = P.c.matrix_world; d['hnoel'] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]; w = P.r.matrix_world; d['tripa'] = [w @ V((x, -.25, z)) for x in (-.26, .26) for z in (.36, .72)]
        if not A.todo[1].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.17, .17) for z in (-.15, .28)]
        d['basc'] = [CB.matrix_world @ V((x, -.07, z)) for x in (-.2, .2) for z in (-.17, .17)]; d['pollo'] = [PP.location + V((x, 0, z)) for x in (-.17, .17) for z in (0, .10)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
