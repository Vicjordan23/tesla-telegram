"""Reel de Chollobrico (26/12): el reno cuñado cuelga un cuadro sin mirar si pasa un cable. Uso: taladro.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 25.0
LINEAS = [('renoc', 4.07, 6.76, .35), ('noelb', 20.82, 22.4, 3.35), ('renoc', 8.43, 9.45, 5.5), ('noelb', 22.68, 23.34, 10.2), ('renoc', 10.58, 11.04, 12.75), ('noelc', 5.87, 10.24, 17.2)]
PL = [('A', 0, 3.2), ('B', 3.2, 5.1), ('C', 5.1, 6.8), ('D', 6.8, 9.0), ('E', 9.0, 11.6), ('F', 11.6, 14.1), ('G', 14.1, 17.0), ('H', 17.0, 25.0)]
ZAP = 8.70; LUZ = 14.35; CAE = 21.7
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); R = Reno('reno', (.03, .12, .30), (.05, .02, .015)); ENV = json.load(open(AQUI + '/bocas_taladro.json')); bla, mad, neg = K.bla, K.mad, K.neg
    caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), K.pared, bis=0)
    # tabique de perfil, con agujeros y el cuadro
    XW = .74; caja('tab', (XW + .30, .95, 1.6), (.60, 2.9, 3.2), mat('tabique', (.52, .50, .40), .9, bump=.1, esc=30), bis=.01); caja('tabr', (XW - .01, .95, .07), (.03, 2.9, .14), bla, bis=.006)
    AG = []; rn = np.random.default_rng(8)
    for i in range(15): y, z = (.34, 1.24) if i == 0 else (rn.uniform(-.05, .95), rn.uniform(.85, 1.85)); AG.append(cil('agu', (XW - .004, y, z), (XW + .01, y, z), .016 + .008 * rn.random(), mat('agu', (.02, .015, .012), .9), seg=12))
    CU = vacio('cuadro', None, (XW - .012, .42, 1.62)); caja('q1', (-.012, 0, -.20), (.024, .40, .48), mad, CU, .006); caja('q2', (-.026, 0, -.20), (.006, .33, .41), mat('lienzo', (.50, .70, .85), .8), CU, .001); esf('q3', (-.030, 0, -.30), (.002, .15, .09), mat('monte', (.12, .32, .14), .8), CU); esf('q4', (-.031, .07, -.10), (.002, .04, .04), mat('sol', (1, .75, .15), .8), CU); clv = cil('clavo', (XW - .05, .42, 1.63), (XW, .42, 1.63), .006, K.acero)
    QM = vacio('cuadrom', None); caja('q5', (0, 0, 0), (.36, .025, .44), mad, QM, .006); caja('q6', (0, -.014, 0), (.30, .006, .38), bpy.data.materials['lienzo'], QM, .001); esf('q7', (0, -.018, -.10), (.13, .002, .08), bpy.data.materials['monte'], QM); esf('q8', (.06, -.019, .09), (.04, .002, .04), bpy.data.materials['sol'], QM)
    # taladro: la broca apunta a +X
    MD = vacio('taladro'); am = mat('tamar', (1, .50, .02), .35, coat=.5); caja('t1', (.02, 0, .10), (.22, .075, .085), am, MD, .025); caja('t2', (0, 0, .0), (.055, .05, .16), neg, MD, .018); caja('t3', (.01, 0, -.10), (.12, .08, .055), am, MD, .014); cil('t4', (.13, 0, .10), (.18, 0, .10), .030, neg, MD, .022); BRO = vacio('broca', MD, (.18, 0, .10)); cil('t5', (0, 0, 0), (.13, 0, 0), .008, K.acero, BRO, .004); [esf('t6', (.02 + .02 * i, .006 * math.cos(i * 1.6), .006 * math.sin(i * 1.6)), .005, K.acero, BRO, 8) for i in range(5)]
    chi = mat('chispa', (1, .75, .25), .5, em=30); CH = [esf('chis', (0, 0, 0), .010, chi, seg=6) for _ in range(26)]; cv = [(-abs(rn.normal(0, 1.4)), rn.normal(0, 1.1), rn.uniform(-.3, 2.0)) for _ in CH]
    hu = mat('humo', (.45, .45, .48), 1); hu.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .16; HU = [esf('humo', (0, 0, 0), .07, hu, seg=14) for _ in range(12)]
    # casas de enfrente, que también se quedan sin luz
    VE = [mat(f'vec{i}', (1, .66, .28), .6, em=5) for i in range(5)]; [caja('vec', (-1.5 + .36 * i + .1 * (j % 2), 6.3, 1.30 + .22 * j), (.13, .02, .13), VE[(i + 2 * j) % 5], bis=0) for i in range(9) for j in range(3)]; caja('vecb', (-.2, 6.4, .7), (5, .05, 2.5), mat('vecb', (.015, .02, .05), .9), bis=0)
    LI = luz('Llin', 'SPOT', (-.3, -.9, .95), 0, (1, .95, .85), .03, (.1, .6, 1.3), 46); LZ_ = luz('Lzap', 'POINT', (XW - .12, .34, 1.24), 0, (.65, .8, 1), .05); luz('Lrel', 'AREA', (-1.0, -2.6, 1.9), 40, (1, .86, .70), 1.6, (0, .6, 1)); LU = {o: o.data.energy for o in N.C.objects if o.type == 'LIGHT' and o.name not in ('Llin', 'Lzap', 'Lnoche')}
    pi, cr = bpy.data.materials['renopiel'], bpy.data.materials['renocrema']; ojb = bpy.data.materials['ojo']; tono = lambda m, c: setattr(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'], 'default_value', (*c, 1))
    XN, XE, XR = -.62, -.28, .10

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, br, bc = (boca_de(ENV.get(k, []), T) for k in ('noelb', 'elfob', 'renoc', 'noelc')); bn = max(bn, bc)
        for r in (P, E, R): ver(r.todo, True)
        # corriente eléctrica
        k = 1 if T < ZAP or T >= LUZ + .5 else (1 if LUZ < T < LUZ + .08 or LUZ + .22 < T < LUZ + .30 else 0); osc = 1 - k
        for o, e in LU.items(): o.data.energy = e * max(k, .035)
        for i in range(4): emision(K.lz[i], 9 * k)
        for n, v in (('estr', 12), ('pantl', 2.6)): emision(bpy.data.materials[n], v * k)
        for i, m in enumerate(VE): emision(m, 5 * (T < ZAP + .25 + .22 * i or T >= LUZ + .5))
        N.S.world.node_tree.nodes['Background'].inputs[1].default_value = max(k, .25); emision(ojb, .5 * osc * (pl == 'E'), (.9, .9, .9)); quem = T >= ZAP; tono(pi, (.055, .035, .025) if quem else (.36, .185, .085)); tono(cr, (.13, .10, .08) if quem else (.72, .52, .34))
        ver(AG[:1], T >= 7.25); ver(AG[1:], T >= LUZ); ver(arbol(CU), LUZ <= T); ver([clv], LUZ <= T); ver(arbol(QM), pl in 'A'); LI.data.energy = 0; LZ_.data.energy = 60 * (ZAP - .28 < T < ZAP + .06) * (.5 + .5 * math.sin(T * 140))
        no = dict(loc=(XN, .95, 0), giro=26, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(XN + .16, .55, .74), R=(XN - .14, .55, .74), palma=((-1, 0, 0), (1, 0, 0))); el = dict(loc=(XE, .42, 0), giro=30, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); re = dict(loc=(XR, .74, 0), giro=48, boca=br, parp=max(.34, parpadeo(T, .7)), incl=1. * math.sin(T * 1.4)); tal = None
        if pl == 'A':   # cinco minutos
            camara((-.30, -2.75 + .22 * suave(t, 0, 3.2), 1.38), (.0, .5, 1.06), 51); w = math.sin(t * 6) * (br > .08); re.update(loc=(XR + .10, .70, 0), giro=-4, cab=(-3 + 3 * w, -8, 4 * w), cejas=(.5, .6), parp=.42, R=(XR - .19, .34, 1.10 + .03 * w), L=(XR + .30, .32, .84)); tal = (V((XR - .19, .30, 1.15 + .03 * w)), (0, math.radians(-68), math.radians(-14))); QM.location = V((XR + .28, .22, .88)); el['loc'] = (XE - .14, .30, 0); QM.rotation_euler = (0, math.radians(4 * w), .1); no.update(cab=(0, 14, 0), cejas=(.4, .3), parp=.2); el.update(cab=(-10, 14, 0), cejas=(1, -.3)); pt = t
        elif pl == 'B':  # ¿has mirado si pasa un cable?
            camara((-.36, -1.35 + .10 * suave(t, 0, 2), 1.34), (-.50, .8, 1.16), 46); no.update(giro=12, cab=(3, 20, 5 * math.sin(t * 4) * (bn > .1)), cejas=(1.0, -.1), parp=.12, L=(XN + .24, .52, .96 + .02 * math.sin(t * 6)), palma=((0, -1, .2), (1, 0, 0)), cierra=(.15, .3)); el.update(giro=10, cab=(-8, -20 + 36 * suave(t, 1.1, 1.4), 0), cejas=(1.2, -.5)); ver(R.todo, False)
        elif pl == 'C':  # por aquí no pasa nada: golpecitos en la pared
            tc = abs(math.sin(t * 11)) * (t < .75 or t > 1.35); camara((-.32, -1.45 + .10 * suave(t, 0, 1.7), 1.42), (.24, .7, 1.26), 46); re.update(loc=(XR + .10, .74, 0), giro=52, cab=(0, 20, 14), ojos=(0, 10), cejas=(.4, .5), parp=.46, L=(XW - .10 - .05 * tc, .58, 1.26), R=(XR + .06, .32, .84)); tal = (V((XR + .06, .28, .88)), (0, math.radians(20), 0)); ver(P.todo + E.todo, False)
        elif pl == 'D':  # a taladrar
            on = T > 7.15; vb = .006 * math.sin(T * 120) * on * (T < ZAP); em = suave(T, 7.15, 8.4); camara((-.48 + vb, -2.25 + .25 * suave(t, 0, 2), 1.40), (.10, .6, 1.10 + vb), 50, 50 * vb); re.update(loc=(XR + .02 + .06 * em, .72, 0), giro=62, incl=5, cab=(6 + 200 * vb, 10, 200 * vb), cejas=(-.5, .9), parp=.5, R=(XW - .40 + .09 * em + vb, .34, 1.13), L=(XW - .10, .72, 1.28)); tal = (V((XW - .38 + .09 * em + vb, .34, 1.14)), (0, 0, 0)); el.update(loc=(XE - .10, .36, 0), giro=20, cab=(4, 20, 200 * vb), cejas=(1.2, -.6), parp=.7, L=(XE + .10, .22, 1.02), R=(XE - .30, .22, 1.02), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.05, .05)); no.update(cab=(0, 14, 0), cejas=(1.3, -.4), parp=.05)
            if T > ZAP - .28: q = math.sin(T * 150); re.update(cab=(-10, 0, 9 * q), cejas=(1.5, -.8), parp=0, boca=.9, incl=-4 + 3 * q); no.update(boca=.5, cejas=(1.5, -.6), parp=0); el.update(parp=0, boca=.6)
        elif pl == 'E':  # a oscuras. ¿Ha pasado?
            camara((-.42, -2.45 + .16 * suave(t, 0, 2.6), 1.40), (-.12, .6, 1.12), 50); g_ = suave(t, 1.0, 1.2); no.update(cab=(0, -10 + 34 * g_, 0), cejas=(1.0 - 1.2 * g_, .5 * g_), parp=max(.1, parpadeo(T * 2.4))); el.update(cab=(-6, 26 * math.sin(t * 2.5), 0), cejas=(1.4, -.6), parp=parpadeo(T * 2.6, .3)); re.update(giro=20, cab=(0, -24, 0), cejas=(1.3, -.6), parp=max(.04, parpadeo(T * 2.2, .5)), R=(XR + .02, .34, .90))
        elif pl == 'F':  # la linterna. Ha pasado
            on = T > 12.05; LI.data.energy = 60 * on; camara((-.12, -1.35 + .14 * suave(t, .4, 2.4), 1.40), (XR, .7, 1.30), 45); re.update(giro=0, cab=(3 + 8 * suave(t, 1.75, 1.95), 0, -3), cejas=(1.0 - .8 * suave(t, .9, 1.2), -.3), parp=.10 + .25 * suave(t, .9, 1.2) + parpadeo(T * 2) * .8, incl=0, R=(XR - .16, .36, .84), L=(XR + .20, .36, .80)); ver(P.todo + E.todo, False)
        elif pl == 'G':  # vuelve la luz: quince agujeros y el cuadro torcido
            camara((-.46, -2.45 + .25 * suave(t, .4, 2.8), 1.42), (.16, .6, 1.18), 50, 5 * suave(t, 1.3, 2.4)); re.update(giro=16, cab=(-4, 8 * math.sin(t * 2), -4), cejas=(.4, .6), parp=.44, L=(XW - .12, .50, 1.02), R=(XR - .08, .34, .82)); tal = (V((XR - .08, .30, .86)), (0, math.radians(35), math.radians(-30))); no.update(cab=(-3, 20, -8 * suave(t, 1.6, 2.4)), cejas=(1.1, -.2), parp=.08); el.update(cab=(-12, 26, -10 * suave(t, 1.4, 2.2)), cejas=(1.3, -.4), parp=.02, boca=.35)
        else:            # detectores de cables
            f = max(0, T - CAE); c_ = T > CAE + .42; camara((-.46, -2.45 + .10 * suave(t, 0, 4), 1.42), (.08, .6, 1.12), 51, 1.2 * math.sin(f * 40) * math.exp(-5 * (f - .42)) if c_ else 0); s_ = suave(T, 22.5, 22.8); no.update(giro=14, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), -4 + 26 * suave(T, CAE + .45, CAE + .6), 0), cejas=(.6 + .7 * c_, 0), parp=.14, L=(XN + .24, .52, .96 + .03 * math.sin(t * 5)), palma=((0, -1, .2), (1, 0, 0)), cierra=(.12, .3)); el.update(cab=(-4, 6 + 20 * c_, 0), cejas=(.6 + .8 * c_, -.5 * c_), parp=.05); re.update(giro=16 + 6 * c_, cab=(-2 + 6 * c_, 0 + 30 * suave(T, CAE + .5, CAE + .7) - 30 * s_, 0), cejas=(-.1 + 1.2 * c_ - .8 * s_, .5), parp=.42 - .3 * c_ + .3 * s_, L=(XW - .16, .44, .86), R=V((XR - .08, .34, .84)).lerp(V((XR - .10, .30, 1.18)), s_)); m_ = V((XR - .08, .30, .88)).lerp(V((XR - .10, .26, 1.22)), s_); tal = (m_, (0, math.radians(35 - 97 * s_), math.radians(-30)))
        # cuadro torcido que acaba cayéndose
        f = max(0, T - CAE); CU.location = (XW - .012, .42, max(.50, 1.62 - 5 * f * f)); CU.rotation_euler = (math.radians(17 + 3 * math.sin(max(0, T - LUZ) * 3) * math.exp(-(T - LUZ) * .8) + 60 * min(f, .45)), 0, 0)
        P.pon(**no); E.pon(**el); R.pon(**re); bpy.context.view_layer.update(); ver(arbol(MD), tal is not None)
        if tal: MD.location, MD.rotation_euler = tal; BRO.rotation_euler.x = T * 60 if pl == 'D' and T > 7.1 else 0
        f = T - (ZAP - .28)
        for o, v in zip(CH, cv): ver([o], 0 < f < .55 and pl == 'D'); u = max(0, f); o.location = V((XW - .02, .34, 1.24)) + V(v) * u * .8 + V((0, 0, -2.2 * u * u))
        for i, o in enumerate(HU): u = (T * .55 + i / 12) % 1; ver([o], pl in 'FG'); o.location = R.c.matrix_world @ V(((-.17 if i % 2 else .17) + .05 * math.sin(i + 3 * T), .02, .50 + .45 * u)); o.scale = ((.35 + .9 * u) * (1 - u) * 1.6 + .001,) * 3
        return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['pared'] = [V((XW, y, z)) for y in (.0, .7) for z in (.95, 1.65)]; d['cuadro'] = [CU.matrix_world @ V((-.02, y, z)) for y in (-.2, .2) for z in (-.44, .04)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
