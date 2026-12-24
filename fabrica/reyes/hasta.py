"""Reel de Voltio (27/12): el trineo se carga en un enchufe normal y termina el 5 de enero, cuando pasa Melchor. Uso: hasta.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.0
LINEAS = [('noeld', 3.88, 6.2, 0.4), ('elfod', 2.84, 4.32, 4.0), ('noeld', 6.5, 7.26, 7.4), ('melchord', 0, 1.12, 13.5), ('noeld', 7.96, 9.08, 15.3), ('melchord', 1.78, 3.6, 17.2), ('noeld', 9.56, 12.28, 19.8)]
PL = [('A', 0, 3.7), ('B', 3.7, 5.7), ('C', 5.7, 7.0), ('D', 7.0, 8.8), ('E', 8.8, 12.6), ('F', 12.6, 15.0), ('G', 15.0, 17.0), ('H', 17.0, 19.2), ('I', 19.2, 26.0)]
# días que se ven en la espera: comienzo, fecha y batería
DIAS = [(8.8, '27 de diciembre', 4), (9.75, '31 de diciembre', 34), (10.7, '2 de enero', 52), (11.65, '5 de enero', 80)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=2); M = N.trio.__globals__['Rey']('melchor', (.78, .50, .37), (.80, .78, .74), (.16, .045, .30), (.42, .02, .06), gema=(.75, .02, .06)); ENV = json.load(open(AQUI + '/bocas_hasta.json')); K = tejado(); globals().update(vars(K)); ba0 = bpy.data.objects['ba0']
    # enchufe de casa en un murete, clavija y cable
    EN = vacio('ench', None, (-1.22, -.52, 0)); caja('e1', (0, 0, .42), (.34, .20, .84), bpy.data.materials['ladr'], EN, .02); fundir('e2', [((-.10, 0, .86), (.12, .12, .05)), ((.08, 0, .87), (.13, .12, .055))], nie, EN, .012, 6); caja('e3', (0, -.105, .62), (.17, .016, .17), bla, EN, .02); cil('e4', (0, -.112, .62), (0, -.118, .62), .056, mat('gris', (.55, .55, .55), .4), EN)
    for x in (-.02, .02): cil('e5', (x, -.119, .62), (x, -.122, .62), .008, neg, EN, seg=10)
    CV = vacio('clav'); cil('c1', (0, 0, 0), (0, -.075, 0), .040, neg, CV); [cil('c2', (x, .035, 0), (x, 0, 0), .007, oro, CV, seg=10) for x in (-.02, .02)]; CB = Tubo('cable', neg, 50, 12)
    # nieve que se va juntando encima y gorros de fin de año
    GR = [gorra(P, .355, .14, .02), gorra(E, .335, .125, .01), gorra(R, .315, .10)]; GR2 = [fundir('acumh', [((s_ * .16, 0, .425), (.10, .10, .05)), ((s_ * .20, -.02, .40), (.07, .09, .045))], nie, r.t, .012, 5) for r in (P, E, R) for s_ in (-1, 1)]; MT = fundir('montf', [((-.95 + .27 * i, -.50 + .10 * (i % 2), .02), (.24, .20, .15 + .05 * (i % 3))) for i in range(8)], nie, None, .025, 8, .01, 9)
    FI = []
    for r, c, z, x in ((P, (.95, .70, .05), .36, -.04), (E, (.10, .55, .95), .34, .03), (R, (.95, .15, .45), .27, 0)): m_ = mat('cono' + r.n, c, .4, coat=.6); o = cil('cono', (x, -.02, z), (x, 0, z + .24), .075, m_, r.c, .004, 24); FI += [o, esf('conob', (x, 0, z + .25), (.030,) * 3, bla, r.c, 14)]
    FU = []
    for j, (x, y, z, c) in enumerate(((-1.7, 9, 4.3, (1, .35, .15)), (1.0, 9, 5.0, (.25, .9, 1)), (2.3, 9, 3.9, (1, .8, .2)), (-.4, 9, 3.7, (1, .25, .8)))):
        m_ = mat(f'fuego{j}', c, .5, em=14); e = vacio('fue', None, (x, y, z)); FU.append(e); r_ = np.random.default_rng(j)
        for a in range(16):
            for q in (1, .62): d = V((math.cos(a * math.pi / 8 + q), 0, math.sin(a * math.pi / 8 + q))); cil('ch', d * q * .75, d * q, .016, m_, e, .004, 6)
    # regalo de Melchor
    RG = vacio('regm'); caja('rm1', (0, 0, 0), (.24, .20, .20), mat('rmm', (.05, .28, .55), .4, coat=.4), RG, .01); caja('rm2', (0, 0, 0), (.05, .206, .206), oro, RG, .004); caja('rm3', (0, 0, 0), (.246, .05, .206), oro, RG, .004); [aro('rm4', (s_ * .04, 0, .12), .035, .010, oro, RG, (math.pi / 2, 0, 0), 20) for s_ in (-1, 1)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, bm = (boca_de(ENV.get(k, []), T) for k in ('noeld', 'elfod', 'melchord'))
        fe, ba = next(((d[1], d[2]) for d in reversed(DIAS) if T >= d[0]), ('24 de diciembre', 3)); ta_ = suave(T, 8.8, 11.9); esp = T >= 9.75; fin = 9.75 <= T < 10.7
        nieva(T * (3.2 if pl == 'E' else 1), None if pl in 'AEFHI' else -.1); emision(led, 6)
        X1.data.body = fe; X1.data.size = .034; X2.data.body = f'{ba} %'; X3.data.body = 'Completo: el 5 de enero' if T < 11.65 else 'Ya casi está'; X3.data.size = .027; X4.data.body = 'Enchufe normal'; barra(ba / 100); PA.location = (.60, -.10, .98) if pl not in 'EFI' else (.72, -.10, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14))
        ver(P.todo, pl not in 'D'); ver(E.todo, True); ver(R.todo, True); ver(M.todo + arbol(RG), pl in 'FHI'); ver(GR + GR2 + [MT], esp and pl not in 'D')
        for o, z in zip(GR, (.355, .335, .315)): k = .7 + .8 * ta_; o.scale = (1, 1, k); o.location.z = (z - .03) * (1 - k)
        ver(FI, fin); [ver(arbol(e), fin) for e in FU]
        for j, e in enumerate(FU): e.scale = (max(.01, 1.15 * suave((T - 9.80 - .20 * j) % .9, 0, .4)),) * 3
        en = suave(T, 2.45, 2.75); pc_ = V((-.93, -.86, .80)).lerp(V((-1.22, -.655, .62)), en); CV.location = pc_; CV.rotation_euler = (0, 0, 0); q = pc_ + V((0, -.075, 0)); CB.pon([q, q + V((.02, -.06, -.10)), (-1.02, -.74, .06), (-.80, -.56, .03), (-.62, -.50, .10), (-.62, -.44, .34)], [.013])
        re = dict(loc=(-.02, .12, .14), giro=6, boca=0, parp=max(.40, parpadeo(T, .7)), incl=1.1 * math.sin(T * 1.4), L=(.20, -.14, .80), R=(-.24, -.14, .80), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.5, .5)); el = dict(loc=(-.50, .12, .16), giro=8, boca=be, parp=max(.08, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(-.36, -.14, .80), R=(-.64, -.12, .80)); no = dict(loc=(-.44, -.66, 0), giro=16, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(-.20, -.94, .80), R=(-.64, -.96, .80)); me = dict(loc=(.52, -.62, 0), giro=-24, boca=bm, parp=max(.18, parpadeo(T, .5)), incl=1.0 * math.sin(T * 1.5 + 2), L=(.62, -.95, .84), R=(.36, -.90, .84), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.3, .3)); RG.location = (.49, -.965, .86); RG.rotation_euler = (0, 0, math.radians(-24))
        if pl in 'EFI':  # en fila: duende, Papá Noel, reno y Melchor
            el.update(loc=(-.66, -.46, 0), giro=14, L=(-.48, -.72, .62), R=(-.82, -.74, .62)); no.update(loc=(-.20, -.66, 0), L=(.04, -.94, .80), R=(-.42, -.96, .80)); re.update(loc=(.16, .12, .14), L=(.38, -.14, .80), R=(-.06, -.14, .80)); me['loc'] = (.58, -.62, 0)
        if pl == 'A':    # lo enchufo aquí y en un rato nos vamos
            camara((-.52, -3.50 + .25 * suave(t, 0, 3.7), 1.36), (-.52, .1, .98), 53); h = pc_ + V((.03, -.07, .035)); su_ = suave(t, 2.95, 3.25); no.update(loc=(-.66, -.62, 0), giro=mez(-30, 10, su_), cab=(8 * (1 - su_) + 2, -12 * (1 - su_) + 6 * su_, 0), cejas=(.5, 0), R=h.lerp(V((-.90, -.92, .82)), su_), L=(-.38, -.90, .84 + .02 * math.sin(t * 5)), palma=((0, -.4, 1), (0, 0, -1) if su_ < .3 else None), cierra=(.15, .55 * (1 - su_) + .2)); el.update(loc=(-.16, .12, .16), giro=-16, L=(-.02, -.14, .80), R=(-.30, -.12, .80), cab=(0, -14, 0)); re.update(loc=(.30, .12, .14), giro=-8, L=(.50, -.14, .80), R=(.10, -.14, .80), cab=(0, -10, 0))
        elif pl == 'B':  # ¿cuánto le queda?
            camara((-.26, -2.05 + .10 * suave(t, 0, 2), 1.44), (-.26, .1, 1.22), 46); el.update(cab=(0, 6 + 18 * suave(t, 1.3, 1.5), 4 * math.sin(t * 4)), cejas=(1, -.2)); re.update(cab=(0, -18 + 40 * suave(t, 1.3, 1.5), 0)); ver(P.todo, False)
        elif pl == 'C':  # la pantalla
            camara((.42, -1.02 + .10 * suave(t, 0, 1.3), 1.06), (.59, -.10, .98), 32); ver(P.todo, False)
        elif pl == 'D':  # hasta Reyes
            ver(P.todo, True); camara((.02, -2.02 + .08 * suave(t, 0, 1.8), 1.42), (-.02, -.4, 1.24), 42); no.update(loc=(-.04, -.62, 0), giro=6, cab=(2, 26 * (1 - suave(t, .9, 1.05)), 0), ojos=(8 * (1 - suave(t, .9, 1.05)), 0), cejas=(-.2, .2), parp=.34, L=(.20, -.90, .80), R=(-.24, -.92, .80)); ver(E.todo + R.todo, False)
        elif pl == 'E':  # pasan los días
            i_ = sum(T >= d[0] for d in DIAS) - 1; tt = T - DIAS[i_][0]; z_ = salto(tt, 0, .3); camara((-.12, -3.45, 1.44), (-.12, .2, 1.02), 53); ps = ((0, 0, .16), (-3, 0, .10), (12, 6, .95), (6, -8, .55))[i_]; no.update(cab=(ps[0], ps[1], 5 * (1 - z_)), parp=ps[2], cejas=((.3, 0), (.9, -.2), (0, .1), (-.3, .3))[i_]); el.update(cab=(ps[0] * .7, (8, -6, 14, 10)[i_], -6 * (1 - z_) + (0, 0, 10, 0)[i_]), parp=(.08, .02, 1, .5)[i_], cejas=(.6, -.2)); re.update(cab=((0, -2, 10, 0)[i_], (-8, 4, -10, 6)[i_], 4 * (1 - z_)), parp=(.4, .3, 1, .5)[i_])
            if fin: no.update(L=(.17, -.86, 1.06 + .05 * math.sin(tt * 14)), palma=((0, -1, 0), None), cierra=(.1, .3)); el.update(R=(-.88, -.58, 1.02 + .05 * math.sin(tt * 14 + 1)), palma=(None, (0, -1, 0)), cierra=(.2, .1))
        elif pl == 'F':  # llega Melchor
            u = suave(t, 0, 1.0); x = mez(1.60, .58, u); camara((-.02, -3.55, 1.44), (-.02, .2, 1.02), 53); me.update(loc=(x, -.62, 0), giro=mez(-72, -26, suave(t, .8, 1.1)), paso=t * 9 if t < 1.0 else None, L=(x + .10, -.95, .84), R=(x - .16, -.90, .84), cejas=(1.0 * suave(t, 1.1, 1.3), 0), cab=(3, -14, 0)); RG.location = (x - .03, -.965, .86); g_ = suave(t, 1.0, 1.25); no.update(giro=16 + 16 * g_, cab=(4 - 4 * g_, 16 * g_, 0), parp=.5 - .3 * g_); el.update(cab=(0, 24 * g_, 0), parp=.4 - .3 * g_); re.update(cab=(0, 22 * g_, 0))
        elif pl == 'G':  # al ochenta por ciento
            camara((-.40, -2.02 + .08 * suave(t, 0, 2), 1.42), (-.42, -.4, 1.24), 42); no.update(giro=12, cab=(4, 22, 0), ojos=(6, 0), cejas=(.8, -.6), parp=.22, L=(-.18, -.88, .80), R=(-.68, -.90, .80))
        elif pl == 'H':  # nosotros venimos en camello
            camara((.48, -2.12 + .08 * suave(t, 0, 2), 1.42), (.50, -.4, 1.24), 42); g_ = suave(t, 1.55, 1.75); me.update(cab=(-2, -20 + 34 * g_, 0), cejas=(.8, 0), parp=.30, ojos=(-5 * (1 - g_), 0)); no.update(loc=(-.52, -.60, 0), giro=30, cab=(0, 14, 0)); ver(P.todo + GR[:1] + GR2[:2], False)
        else:            # un cargador de pared, en chollovoltio.es
            camara((.03, -3.6 + .18 * suave(t, 0, 5.5), 1.44), (.03, .2, 1.0), 54); no.update(giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, -.2), parp=max(.2, parpadeo(T)), L=(.06, -.98, .98 + .03 * math.sin(t * 5)), R=(-.42, -.94, .80), palma=((0, -1, .1), None), cierra=(.15, .3)); RG.location = (.55, -.965, .86); me.update(L=(.68, -.95, .84), R=(.42, -.90, .84), cab=(0, -10 + 4 * math.sin(t * 2), 0)); el.update(cab=(0, 0, 4 * math.sin(t * 2))); re.update(cab=(0, 6 * math.sin(t * 1.4), 0))
        P.pon(**no); E.pon(**el); R.pon(**re); M.pon(**me); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R), ('melchor', M)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; d['ench'] = [EN.matrix_world @ V((x, -.12, z)) for x in (-.12, .12) for z in (.50, .74)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
