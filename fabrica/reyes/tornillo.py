"""Reel de Chollobrico (8/1): iba a por un tornillo. Uso: tornillo.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelx', 0.45, 3.07, 0.4), ('noelx', 3.59, 4.39, 10.0), ('elfom', 0.0, 0.94, 12.6), ('noelx', 0.45, 3.07, 16.8), ('noelo', 7.53, 10.25, 20.5)]
PL = [('A', 0, 3.6), ('B', 3.6, 5.8), ('C', 5.8, 9.6), ('D', 9.6, 12.2), ('E', 12.2, 14.2), ('F', 14.2, 16.6), ('G', 16.6, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_tornillo.json')); bla, mad, neg, acero, lat = K.bla, K.mad, K.neg, K.acero, K.lat; caja('altos', (0, 2.47, 3.7), (8, .2, 1.5), bpy.data.materials['pared'], bis=0); luz('Lfre', 'AREA', (-.3, -2.9, 2.1), 60, (1, .86, .70), 1.6, (0, .3, .9))
    # estantería a medio montar: la balda la sujeta el duende
    cl = mat('pinoc', (.66, .42, .19), .55, bump=.12, esc=12, coat=.1); [caja('mont', (x, .42, .86), (.05, .26, 1.72), cl, None, .006) for x in (.24, 1.06)]; [caja('bal', (.65, .42, z), (.80, .26, .035), cl, None, .005) for z in (.20, .58, 1.68)]
    BA = vacio('baldas'); caja('ba', (0, 0, 0), (.80, .24, .035), cl, BA, .005)
    # las compras: cajas con su herramienta escrita
    CJ = []
    for i, (n, s_, c) in enumerate((('MOTOSIERRA', (.62, .36, .24), (.80, .20, .02)), ('SIERRA', (.52, .34, .20), (.04, .22, .50)), ('LIJADORA', (.46, .32, .19), (.90, .55, .04)), ('TALADRO', (.40, .30, .18), (.05, .34, .22)), ('OTRO TALADRO', (.36, .28, .15), (.50, .04, .06)), ('SOPLADOR', (.50, .34, .22), (.10, .36, .40)), ('RADIAL', (.42, .32, .19), (.35, .10, .42)), ('COMPRESOR', (.60, .40, .34), (.72, .60, .10)), ('PISTOLA', (.36, .28, .16), (.12, .12, .14)))):
        g = vacio('compra'); caja('cj', (0, 0, s_[2] / 2), s_, mat(f'cjc{i}', c, .5, coat=.25), g, .010); caja('cj2', (0, -s_[1] / 2 - .001, s_[2] / 2), (s_[0] * .88, .004, .085), bla, g, .002); rotulo(n, min(.062, s_[0] * 1.18 / len(n)), (0, -s_[1] / 2 - .005, s_[2] / 2), g, neg); CJ.append((g, s_[2]))
    # tela de araña entre la balda y el gorro, y el tornillo que no está
    te = mat('telar', (.9, .9, .92), .6, em=.35); TA = vacio('telara'); [cil('tl', (0, 0, 0), (.20 * math.cos(q), 0, -.20 * math.sin(q)), .0016, te, TA, seg=6) for q in np.linspace(0, math.pi / 2, 6)]
    for r_ in (.06, .11, .16): t_ = Tubo('tl2', te, 16, 6); t_.o.parent = TA; t_.pon([(r_ * math.cos(q), 0, -r_ * math.sin(q)) for q in np.linspace(0, math.pi / 2, 6)], [.0014])
    SU = [esf('sud', (0, 0, 0), (.011, .009, .017), mat('sudor', (.55, .80, 1), .08, coat=1, em=.25), None, 12) for _ in range(5)]
    SUELO = [(-.88, .60, 0, 10), (-.90, .56, .24, -6), (-.86, .60, .44, 4), (-.26, .85, 0, -8), (-.28, .82, .22, 12), (-.70, -.62, 0, 14), (-.90, .62, .62, 8), (-.27, .84, .41, -14), (-.70, -.64, .19, -10)]
    ORD = [0, 1, 3, 5, 6, 2, 7, 8, 4]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelx', 'noelo'), ('elfom',))); u = lambda x, y: suave(t, x, y)
        ver(P.todo + E.todo + arbol(BA), True); ver(arbol(TA), T > 5.8 and pl not in 'H'); ver(SU, pl in 'BE'); com = pl in 'DEFGH'; [ver(arbol(g), com or pl == 'C' and i < 5) for i, (g, _) in enumerate(CJ)]
        for k, (x, y, z, gi) in zip(ORD, SUELO): CJ[k][0].location = (x, y, z); CJ[k][0].rotation_euler = (0, 0, math.radians(gi))
        cae = 0; tm = .006 * math.sin(T * 31) * (pl in 'BCEFG'); z = .70 - .04 * (T > 3.6) - .02 * (T > 5.8) + tm; bl = V((.64, -.34, z)); el = dict(loc=(.64, -.02, 0), giro=0, boca=be, parp=max(.06, parpadeo(T, .4)), incl=2, L=bl + V((.24, .02, -.03)), R=bl + V((-.24, .02, -.03)), palma=((0, 0, 1),) * 2, cierra=(.25, .25)); no = dict(loc=(-.40, -.10, 0), giro=14, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); BA.rotation_euler = (0, .02 * math.sin(T * 9) * (T > 3.6), 0)
        if pl == 'A':    # voy a por un tornillo
            camara((.12, -3.10 + .16 * u(0, 3.5), 1.38), (.12, .1, .96), 53); no.update(cab=(2, 22, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.8, 0), parp=.2, L=(.02, -.50, .98), palma=((-.5, -.8, 0), None), cierra=(.45, .3)); el.update(cab=(0, -22, 0), cejas=(.8, -.2), boca=.15)
        elif pl == 'B':  # cinco horas después
            camara((.62, -2.0 + .12 * u(0, 2.2), 1.22), (.62, -.1, .98), 46); ver(P.todo, False); el.update(cab=(8, -8 + 6 * math.sin(t * 1.5), 5), cejas=(1, -.8), parp=.34 + .2 * abs(math.sin(t * 2)), boca=.22)
        elif pl == 'C':  # entra con la tienda entera
            camara((.02, -3.55, 1.36), (.02, .1, .98), 55); q = u(-.3, 2.8); x = mez(-1.75, -.44, q); an = q < 1; h = V((x + .02, -.40, .66)); bam = 3.2 * math.sin(T * 6) * an; no.update(loc=(x, -.05, 0), giro=mez(56, 16, u(2.2, 3.0)), paso=T * 9 if an else None, incl=-5, L=h + V((.28, .02, .05)), R=h + V((-.28, .02, .05)), palma=((-.2, 0, 1), (.2, 0, 1)), cierra=(.3, .3), cab=(-6, 0, 0)); z_ = .70
            for i in range(5): g, al = CJ[i]; g.location = (x + .02 + .010 * i * math.sin(T * 6 - i * .4) * an, -.42, z_); g.rotation_euler = (0, math.radians(bam * .25 * i), math.radians(8 * math.sin(i * 2.1))); z_ += al
            el.update(cab=(0, -26, 0), cejas=(1.1, -.3), parp=.08, boca=.3 * u(1, 1.6))
        elif pl == 'D':  # estaba de oferta
            camara((-.42, -2.25 + .12 * u(0, 2.4), 1.40), (-.42, -.1, 1.16), 48); ver(E.todo + arbol(TA) + arbol(BA), False); g = CJ[4][0]; g.location = (-.40, -.52, .94 + .02 * math.sin(t * 5)); g.rotation_euler = (0, 0, 0); h = V(g.location); no.update(giro=4, L=h + V((.21, .04, .07)), R=h + V((-.21, .04, .07)), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.25, .25), cab=(0, 0, 5 * math.sin(t * 4)), cejas=(1, 0), parp=.26)
        elif pl == 'E':  # ¿y el tornillo?
            camara((.62, -1.95 + .1 * u(0, 2), 1.20), (.62, -.1, 1.0), 45); ver(P.todo, False); el.update(cab=(2, -16, 5 * math.sin(t * 5) * (be > .1)), cejas=(.8, -.6), parp=.12)
        elif pl == 'F':  # se le borra la sonrisa
            camara((-.40, -1.85 + .22 * u(0, 2.3), 1.40), (-.40, -.1, 1.22), 45); ver(E.todo + arbol(TA) + arbol(BA), False); no.update(giro=4, cab=(0 + 8 * u(.7, .9) * (1 - u(1.3, 1.5)), 14 - 40 * u(.7, .9) * (1 - u(1.3, 1.5)) - 14 * u(1.3, 1.5), 0), ojos=(0, 0), cejas=(1 - 1.4 * u(.3, .5), -.5 * u(.3, .5)), parp=.14, boca=0)
        elif pl == 'G':  # voy a por un tornillo. cinco minutos
            camara((.0, -3.35 + .1 * u(0, 3), 1.38), (.0, .1, .98), 54); q = u(2.3, 3.6); no.update(loc=(-.40 - .0 * q, -.10 - .1 * q, 0), giro=mez(18, -74, u(2.0, 2.4)), paso=T * 9 if t > 2.3 else None, cab=(2, 20 * (1 - u(1.9, 2.1)), 4 * math.sin(t * 5) * (bn > .1)), cejas=(.8, 0), parp=.2, L=(.02, -.50, .98) if t < 1.9 else None, palma=((-.5, -.8, 0), None), cierra=(.45, .3)); no['loc'] = (-.40 - 1.9 * q, -.34 * u(2.0, 2.4) - .10, 0); el.update(cab=(4, -24 * (1 - u(2.7, 2.9)), 0), cejas=(.6, -.8), parp=.2 + .3 * u(2.7, 2.9))
        else:            # todo para tus chapuzas
            camara((.02, -3.35 + .20 * u(0, 6), 1.40), (.02, .2, 1.0), 54); no.update(loc=(-.32, -.20, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, 0), R=(-.62, -.52, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); el.update(cab=(4, -8, 4 * math.sin(t * 2.4)), cejas=(.7, -.6), parp=.2)
        BA.location = bl; TA.location = (.27, .28, 1.655)
        for i, o in enumerate(SU): v = (t * .7 + i / 5) % 1; q = E.c.matrix_world.translation; o.location = q + V((.17 * (1 if i % 2 else -1) + .05 * v * (1 if i % 2 else -1), -.14, .22 - .22 * v))
        P.pon(**no); E.pon(**el); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        q = V(BA.location); d['balda'] = [q + V((x, -.12, z)) for x in (-.40, .40) for z in (-.05, .05)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
