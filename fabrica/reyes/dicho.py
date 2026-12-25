"""Reel de Voltio (2/1): ¿cuánto tarda en decir que es eléctrico? Uso: dicho.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('renok', 0.05, 1.74, 0.6), ('elfoj', 2.32, 3.18, 3.6), ('renok', 2.19, 2.79, 5.0), ('noelp', 0.0, 1.0, 7.52), ('noelp', 1.48, 2.42, 8.55), ('pavoj', 12.86, 13.81, 12.3), ('renok', 3.48, 4.48, 18.4), ('noelq', 9.47, 12.1, 20.7)]
PL = [('A', 0, 3.4), ('B', 3.4, 6.2), ('C', 6.2, 9.6), ('D', 9.6, 11.6), ('E', 11.6, 13.8), ('F', 13.8, 16.0), ('G', 16.0, 20.4), ('H', 20.4, 26.5)]
LLEGA = 7.5; SALTA = 8.55   # Antonio llega; el cronómetro se para
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=2); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_dicho.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0)
    TR.location = (.15, .62, 0); [setattr(o, 'hide_render', True) for o in arbol(A.di)]
    # cronómetro del reno, billete… de zanahorias y paño de sacar brillo
    CR = vacio('crono'); cil('c1', (0, .014, 0), (0, -.014, 0), .072, oro, CR, seg=40); cil('c2', (0, -.014, 0), (0, -.017, 0), .063, neg, CR, seg=40); cil('c3', (0, 0, .070), (0, 0, .098), .014, oro, CR); D1 = rotulo('0:00', .040, (0, -.019, .0), CR, mat('dcr', (.35, 1, .45), .5, em=4))
    zn = mat('zanah', (1, .30, .03), .5, bump=.4, esc=60); hj = mat('hojaz', (.06, .35, .06), .8); ZA = []
    for i in range(3): e = vacio('zanah'); cil('z1', (0, 0, 0), (0, 0, -.20), .026, zn, e, .005); [cil('z2', (0, 0, 0), (.03 * math.cos(q), .03 * math.sin(q), .085), .006, hj, e, .010, 8) for q in (0, 1.3, 2.6, 3.9, 5.2)]; ZA.append(e)
    PN = fundir('pano', [((.03 * math.cos(i), .0, .03 * math.sin(i * 1.7)), (.045, .016, .040)) for i in range(6)], mat('pano', (1, .72, .10), .95, sheen=.6), None, .006, 4)
    GO = [fundir('gor', [((0, .005, .075), (.088, .088, .06)), ((0, .01, .125), (.060, .060, .05))], mat('lana', (.12, .28, .62), .95, sheen=.6, bump=.8, esc=60), A.c, .008, 5), aro('gor2', (0, .003, .060), .080, .018, mat('lana2', (.92, .88, .80), .95, sheen=.6), A.c, seg=30), esf('gor3', (0, .01, .185), .030, bpy.data.materials['lana2'], A.c, 14), aro('buf', (0, -.115, .455), .098, .034, bpy.data.materials['lana'], A.t, (.25, 0, 0), 40)]; A.todo += GO
    N1, N2 = gorra(E, .30, .15), gorra(R, .36, .15); HO = [esf('hom', (x * .20, 0, .88), (.10, .09, .03), nie, q.r, 14) for q in (E, R) for x in (-1, 1)]; HN = esf('nac', (0, 0, 0), (.5, .4, .06), nie, None, 24)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, br, bp = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelp', 'noelq'), ('elfoj',), ('renok',), ('pavoj',))); u = lambda x, y: suave(t, x, y)
        nieva(T, -9 if pl in 'CGH' else -.35); emision(led, 6); X1.data.body = 'Batería'; X2.data.body = '80 %'; X3.data.body = 'Listo'; X4.data.body = ''; barra(.8); PA.location = (.71, .52, 1.02); PA.rotation_euler = (math.radians(-6), 0, math.radians(-10)); LP.data.energy = 0; VO.location = (.57, .60, .86)
        ver(P.todo + E.todo + R.todo, True); ver(A.todo, pl in 'EFGH' or T > LLEGA - .1); ver(arbol(A.di), False); ver(arbol(CR), pl in 'BCD'); [ver(arbol(z), pl == 'D') for z in ZA]; ver([PN], pl in 'ABC' and T < LLEGA); nv = pl == 'G'; ver([N1, N2] if not isinstance(N1, list) else N1 + N2, nv and t > 1.2); ver(HO, nv and t > 2.2); ver([HN], False)
        s = 0 if T < LLEGA + .15 else min(T, SALTA) - LLEGA - .15; D1.data.body = f'0:0{int(s)},{int(s * 10) % 10}' if pl != 'B' else '0:00'; D1.data.size = .034
        no = dict(loc=(.38, .02, 0), giro=10, boca=bn, parp=max(.18, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); el = dict(loc=(-.42, -1.30, 0), giro=-24, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); re = dict(loc=(-.86, -1.22, 0), giro=24, boca=br, parp=.40, incl=1.0 * math.sin(T * 1.4)); av = dict(loc=(1.02, -.12, 0), giro=-34, boca=bp, parp=max(.30, parpadeo(T, .3)), cola=.7, cejas=(.2, .2), incl=1.0 * math.sin(T * 1.9))
        def frota(): q = V((.62 + .10 * math.cos(T * 7), .14, .58 + .06 * math.sin(T * 7))); PN.location = q + V((0, .04, 0)); no.update(loc=(.38, -.10, 0), giro=172, L=None, R=q + V((0, -.05, .03)), palma=(None, (0, 1, 0)), cierra=(.2, .15), cab=(6, 10 * math.sin(T * 1.7), 6))
        if pl == 'A':    # los dos, cuchicheando
            camara((-.52, -3.75 + .16 * u(0, 3.2), 1.40), (-.40, .0, 1.04), 53); frota(); re.update(giro=38, cab=(4, 14, 5 * math.sin(t * 5) * (br > .1)), cejas=(.2, .4), ojos=(6, 0), L=(-.60, -1.58, .84 + .02 * math.sin(t * 6)), palma=((-.6, 0, .2), None), cierra=(.1, .3)); el.update(giro=-30, cab=(0, -8, -4), cejas=(.8, 0), ojos=(-6, 4))
        elif pl == 'B':  # la apuesta
            camara((-.62, -3.10 + .12 * u(0, 2.8), 1.38), (-.62, -.9, 1.10), 50); frota(); g_ = u(1.25, 1.5); h = V((-.92, -1.66, .60)).lerp(V((-.80, -1.72, .83)), g_); re.update(giro=20, cab=(2, 10, 4 * math.sin(t * 5) * (br > .1)), cejas=(.1, .6), R=h, palma=(None, (0, .3, -1)), cierra=(.3, .7)); CR.location = h + V((0, -.05, .09)); el.update(giro=-16, cab=(0, -12, 4 * math.sin(t * 5) * (be > .1)), cejas=(.7, 0), L=(-.10, -1.56, .92), palma=((0, -1, .1), None), cierra=(.1, .3)); ver(arbol(CR), g_ > .1)
        elif pl == 'C':  # buenas noches. es eléctrico
            camara((.34, -4.05 + .20 * u(0, 3), 1.38), (.36, .0, 1.0), 55); q = u(.1, 1.3); el.update(loc=(-.56, -1.0, 0), giro=-150, cab=(0, 0, 0)); re.update(loc=(-1.0, -.95, 0), giro=-160); av.update(loc=(mez(1.75, 1.02, q), -.42, 0), giro=mez(-88, -50, q)); g_ = suave(T, LLEGA + .10, LLEGA + .3)
            if T < LLEGA: frota()
            else: no.update(loc=(.38, -.10, 0), giro=mez(172, 40, g_), cab=(0, 14, 4 * math.sin(t * 7) * (bn > .1)), cejas=(1, 0), parp=.06, L=(.70, -.40, 1.02), R=(.16, .10, .92), palma=((0, 0, 1), (0, -1, 0)), cierra=(.1, .1))
            ver(arbol(CR), False)
        elif pl == 'D':  # a pagar
            camara((-.68, -3.0 + .10 * u(0, 2), 1.32), (-.68, -.9, 1.04), 49); ver(P.todo + A.todo, False); h = V((-.86, -1.72, .84)); CR.location = h + V((0, -.05, .09)); q = u(.55, 1.1); re.update(giro=16, cab=(-4, 6, 0), cejas=(.2, .6), R=h, L=(-.70, -1.62, .74 + .06 * q), palma=((0, 0, 1), (0, .3, -1)), cierra=(.1, .7)); h2 = V((-.42, -1.66, .66)).lerp(V((-.54, -1.68, .78)), q); el.update(giro=-8, cab=(10, -8, -6), cejas=(-.2, -.6), parp=.34, R=h2, palma=(None, (0, -1, 0)), cierra=(.3, .7))
            for i, z in enumerate(ZA): z.location = h2 + V((.02 * (i - 1), -.05, .04 + .01 * i)); z.rotation_euler = (0, math.radians(18 * (i - 1)), 0)
        elif pl == 'E':  # el mío también
            camara((1.02, -2.0 + .12 * u(0, 2.2), 1.05), (1.02, -.3, .84), 42); ver(E.todo + R.todo + P.todo, False); g_ = u(.7, .9); av.update(loc=(1.02, -.42, 0), giro=-14, cab=(-4 * g_, -14 * (1 - g_), 4 * math.sin(t * 5) * (bp > .1)), cejas=(-.2 + 1.0 * g_, .5 - .5 * g_), parp=.42 - .16 * g_, cola=.4 + .6 * g_, alas=((10, 0), (20 + 30 * g_, 10)))
        elif pl == 'F':  # flechazo
            camara((.38, -1.95 + .30 * u(.2, 2.0), 1.36), (.38, .0, 1.19), 42); ver(E.todo + R.todo + A.todo, False); g_ = u(.3, .5); no.update(giro=8, cab=(-2, 6, 6 * g_), cejas=(1.2, -.5), parp=.02, boca=.6 * g_, L=(.52, -.30, 1.0), R=(.24, -.30, 1.0), palma=((-1, .2, 0), (1, .2, 0)), cierra=(.1, .1))
        elif pl == 'G':  # y ya no hay quien los pare
            camara((.0, -4.25 + .08 * t, 1.38), (.02, .0, .98), 60); g = T * 5; no.update(loc=(.30, -.08, 0), giro=40, cab=(0, 6, 6 * math.sin(g)), cejas=(1, 0), boca=.5 * abs(math.sin(T * 9)) * (math.sin(T * 1.8) > -.2), L=(.62, -.34, 1.0 + .14 * math.sin(g)), R=(.10, -.40, 1.0 + .14 * math.sin(g + 2)), palma=((0, 0, 1),) * 2, cierra=(.1, .1)); av.update(loc=(.92, -.36, 0), giro=-52, boca=.7 * abs(math.sin(T * 11)) * (math.sin(T * 1.8) < .3), cab=(0, 0, 8 * math.sin(g + 1)), alas=((20 + 40 * abs(math.sin(g)), 30), (20 + 40 * abs(math.sin(g + 1)), 30)), cola=1); el.update(loc=(-.24, -1.24, 0), giro=-4, cab=(8, 0, -6), cejas=(-.3, -.6), parp=.52, R=(-.32, -1.50, .90), L=(-.16, -1.50, .90), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.6, .6)); q = u(1.9, 2.2); re.update(loc=(-.76, -1.20, 0), giro=8, cab=(4, 14 * q, 4 * math.sin(t * 5) * (br > .1)), cejas=(-.3, .5), parp=.46)
        else:            # todo para tu eléctrico
            camara((-.06, -3.95 + .20 * u(0, 6), 1.38), (-.06, .0, 1.0), 55); no.update(loc=(.02, -.30, 0), giro=2, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.8, 0), L=(.26, -.60, 1.02 + .03 * math.sin(t * 5)), R=(-.24, -.60, .80), palma=((0, -1, .1), None), cierra=(.15, .3)); av.update(loc=(.72, -.42, 0), giro=-10, cola=1, cejas=(.6, 0), cab=(-4, 0, 6 * math.sin(t * 2.4))); el.update(loc=(-.54, -.14, 0), giro=10, cab=(4, 0, 0), cejas=(-.2, -.4), parp=.42); re.update(loc=(-.98, .00, 0), giro=14, parp=.5)
        P.pon(**no); E.pon(**el); R.pon(**re); A.pon(**av); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        q = CR.matrix_world; d['crono'] = [q @ V((x, 0, z)) for x in (-.08, .08) for z in (-.08, .1)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
