"""Reel de Chollobrico (5/1): encontrar la punta del celo. Uso: celo.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noels', 5.2, 6.46, 0.6), ('noels', 7.01, 7.6, 6.95), ('elfok', 3.8, 5.25, 12.5), ('noels', 8.22, 8.94, 15.0), ('noelo', 7.53, 10.25, 20.5)]
PL = [('A', 0, 2.8), ('B', 2.8, 6.4), ('C', 6.4, 8.4), ('D', 8.4, 11.6), ('E', 11.6, 14.4), ('F', 14.4, 16.8), ('G', 16.8, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_celo.json')); bla, mad, neg, acero, lat = K.bla, K.mad, K.neg, K.acero, K.lat; caja('altos', (0, 2.47, 3.7), (8, .2, 1.5), bpy.data.materials['pared'], bis=0)
    luz('Lfre', 'AREA', (-.3, -2.9, 2.1), 60, (1, .86, .70), 1.6, (0, .3, .9))
    # mesa baja, caja a medio envolver, papel y rollo de celo
    MB = vacio('mesab', None, (.10, -.50, 0)); caja('mb1', (0, 0, .50), (.80, .46, .04), mad, MB, .015); [cil('mb2', (x, y, 0), (x, y, .49), .024, mad, MB, .030) for x in (-.34, .34) for y in (-.18, .18)]
    pap = mat('papelr', (.60, .03, .04), .35, coat=.5); lun = mat('lunar', (.95, .90, .78), .5); cel = mat('celo', (.95, .82, .42), .12, coat=1, alfa=.55); nuc = mat('nucleoc', (.62, .42, .22), .8)
    CX = vacio('cajar', None, (.10, -.50, .52)); caja('cx', (0, 0, .11), (.28, .24, .22), pap, CX, .008); [esf('cxl', (-.10 + .10 * (i % 3), -.121, .05 + .12 * (i // 3)), (.014, .002, .014), lun, CX, 12) for i in range(6)]
    CR_ = mat('carton', (.55, .36, .18), .85); CZ = vacio('cajac', None, (.10, -.50, .52)); caja('cz', (0, 0, .11), (.28, .24, .22), CR_, CZ, .006); PP = caja('pliego', (-.10, -.56, .524), (.52, .30, .003), pap, bis=0, giro=9)
    RO = vacio('rollo'); aro_ = [(.050, -.022), (.082, -.022), (.082, .022), (.050, .022), (.050, -.022)]; torno('ro1', aro_, cel, RO, 56); torno('ro2', [(.044, -.023), (.051, -.023), (.051, .023), (.044, .023), (.044, -.023)], nuc, RO, 56); mc = [caja('ro3', (.0815 * math.cos(a), .0815 * math.sin(a), 0), (.004, .010, .044), nuc, RO, 0) for a in (0,)]; mc[0].rotation_euler.z = 0; TI = Tubo('tira', cel, 14, 8)
    # el duende, empaquetado: funda de papel, vueltas de celo y lazo
    FU = vacio('funda', E.r); torno('fu', [(.30, .10), (.315, .30), (.300, .55), (.265, .74), (.215, .84), (.205, .84), (.255, .73), (.29, .55), (.305, .30), (.29, .10), (.30, .10)], pap, FU, 64, lambda t, z: 1 + .025 * math.sin(9 * t + 7 * z)); [esf('ful', ((.308 - .10 * max(0, z - .5)) * math.sin(a) * 1.0, -(.308 - .10 * max(0, z - .5)) * math.cos(a), z), (.022, .012, .022), lun, FU, 12) for z, k in ((.22, 0), (.40, .35), (.58, 0), (.72, .35)) for a in (-1.05 + k, -.35 + k, .35 + k)]
    VU = []
    for i, (z, r, g1, g2) in enumerate(((.20, .322, 5, 3), (.33, .325, -7, 4), (.46, .318, 6, -5), (.58, .305, -5, -3), (.68, .288, 7, 5))): o = torno('vu', [(r, -.024), (r + .004, -.024), (r + .004, .024), (r, .024), (r, -.024)], cel, FU, 64); o.location.z = z; o.rotation_euler = (math.radians(g1), math.radians(g2), 0); VU.append(o)
    LZ = vacio('lazo'); do = mat('lazoo', (1, .62, .10), .3, coat=.6, me=.3)
    for i in range(6): o = aro('lz', (0, 0, 0), .058, .014, do, LZ, (math.pi / 2, 0, 0), 26); a = i * 1.047; o.location = (.055 * math.cos(a), .055 * math.sin(a), .035); o.scale = (1, .55, 1.6); o.rotation_euler = (math.pi / 2, math.radians(20), a)
    esf('lz2', (0, 0, .055), .030, do, LZ, 18); [cil('lz3', (0, 0, .03), (s_ * .12, -.09, -.04), .012, do, LZ, .016) for s_ in (-1, 1)]
    VOL = [caja('vol', (0, 0, 0), (.10 + .03 * (i % 3), .002, .07), pap if i % 2 else cel, None, 0) for i in range(16)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noels', 'noelo'), ('elfok',))); u = lambda x, y: suave(t, x, y); emp = pl in 'EFGH'
        ver(P.todo + E.todo, True); ver(arbol(FU), emp); ver(arbol(CX), False); ver(arbol(CZ) + [PP], pl in 'ABCD' ); ver(arbol(MB), pl in 'ABCD'); ver([TI.o], False); ver(VOL, False); ver(arbol(LZ), pl in 'FGH'); ver(arbol(RO), pl in 'ABCF')
        no = dict(loc=(-.20, -.02, 0), giro=8, boca=bn, parp=max(.16, parpadeo(T)), incl=3 + 1.2 * math.sin(T * 1.6)); el = dict(loc=(.52, .06, 0), giro=-16, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); LZ.scale = (1, 1, 1)
        if pl == 'A':    # ¿dónde empieza el celo?
            camara((.10, -3.00 + .16 * u(0, 2.8), 1.40), (.10, .1, .96), 52); h = V((.02, -.40, 1.00)); no.update(L=h, R=(-.22, -.42, .98), palma=((-1, 0, .1), (1, 0, .1)), cierra=(.45, .25), cab=(10, 12, 5 * math.sin(t * 3)), ojos=(0, -5), cejas=(-.1, .4), parp=.34); RO.location = h + V((-.12, -.03, .04)); RO.rotation_euler = (math.radians(80), 0, T * 1.3); el.update(cab=(4, 14, 0), cejas=(.6, 0), L=(.52, -.30, .64), R=(.36, -.32, .62), palma=((-1, 0, 0), (1, 0, 0)))
        elif pl == 'B':  # primer plano: gira, y gira, y gira
            k = int(t / 1.2); tk = t - 1.2 * k; camara((.0, -1.42 + .08 * u(0, 3.4), 1.22), (.0, -.1, 1.10), 44); ver(E.todo + arbol(CZ) + [PP] + arbol(MB), False); h = V((.135, -.38, .90)); g_ = (1.6, -2.4, 4.0)[min(k, 2)]; no.update(loc=(.0, .10, 0), giro=0, incl=8, L=h, R=(-.135, -.38, .90), palma=((-1, 0, .1), (1, 0, .1)), cierra=(.30, .18 + .16 * math.sin(T * 12)), cab=(5, 0, (6, -9, 0)[min(k, 2)]), ojos=(7 * math.sin(T * 6), -7), cejas=((.2, .3), (-.2, .8), (-.6, 1.1))[min(k, 2)], parp=(.30, .42, .52)[min(k, 2)], boca=.05); RO.location = (.0, -.43, .97); RO.rotation_euler = (math.radians(84), 0, T * g_)
        elif pl == 'C':  # ya lo tengo
            camara((-.10, -2.10 + .14 * u(0, .3), 1.38), (-.10, .0, 1.14), 48); ver(E.todo, False); q = u(.25, .7); h = V((.02, -.40, .98)); r = V((-.16, -.42, 1.00)).lerp(V((-.42, -.38, 1.36)), q); no.update(L=h, R=r, palma=((-1, 0, .1), (.6, 0, -.6)), cierra=(.45, .75), cab=(4 - 10 * q, -14 * q, 0), cejas=(.4 + .8 * q, -.1), parp=.14, boca=max(bn, .35 * q)); RO.location = h + V((-.09, -.03, .06)); RO.rotation_euler = (math.radians(84), 0, 2.0 + 3 * q); ver([TI.o], q > .02); c = V(RO.location) + V((-.03, 0, .08)); TI.pon([tuple(c), tuple(c.lerp(r, .5) + V((0, 0, -.03 * (1 - q)))), tuple(r + V((0, -.02, .02)))], [.020], (1, .12), (0, 1, 0))
        elif pl == 'D':  # remolino de papel y celo
            camara((.10 + .012 * math.sin(T * 31), -2.95, 1.40 + .010 * math.sin(T * 27)), (.10, .1, .98), 52); w = T * 15; no.update(loc=(-.12 + .05 * math.sin(w * .5), -.02, .03 * abs(math.sin(w * .5))), incl=9, cab=(12, 14 * math.sin(w * .4), 0), cejas=(-.1, .9), parp=.4, L=(.16 + .16 * math.cos(w), -.44, .84 + .15 * math.sin(w)), R=(.02 - .16 * math.cos(w), -.44, .84 - .15 * math.sin(w)), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.4, .4)); el.update(loc=(.50 + .02 * math.sin(w), .02, 0), cab=(0, 10 * math.sin(w * .6), 8 * math.sin(w * .5)), cejas=(1.1, -.5), parp=.02, boca=.4, L=(.60, -.24, .88 + .05 * math.sin(w)), R=(.34, -.24, .88 + .05 * math.cos(w)), palma=((0, -1, 0), (0, -1, 0)), cierra=(.05, .05)); ver(VOL, True); CZ.rotation_euler.z = w
            for i, o in enumerate(VOL): f = i / 16 * 6.283 + T * (5 + i % 3); r = .35 + .30 * ((i * .37) % 1); o.location = (.14 + r * 1.25 * math.cos(f), -.42 + .32 * r * math.sin(f) - .1, .70 + .75 * ((i * .61 + T * .5) % 1)); o.rotation_euler = (f, T * 6 + i, f * 1.4)
        elif pl == 'E':  # jefe, no me puedo mover
            camara((.36, -2.45 + .14 * u(0, 2.6), 1.12), (.38, .1, .82), 48); s_ = math.sin(T * 9) * (t < 1.0); el.update(giro=-4 + 5 * s_, lad=2 * s_, L=(.62, -.02, .50), R=(.42, -.02, .50), cab=(0, 12 * s_ - 8 * (t > 1), 4 * math.sin(t * 5) * (be > .1)), cejas=(1, -.7), parp=.04); no.update(loc=(-.42, .06, 0), giro=24, cab=(6, 6, 0), cejas=(.8, 0), parp=.2)
        elif pl == 'F':  # falta el lazo
            camara((-.12, -2.35 + .1 * u(0, 2), 1.38), (-.10, .0, 1.10), 48); h = V((.10, -.44, 1.00)); no.update(loc=(-.30, -.05, 0), giro=14, cab=(3, 12, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.2, .2), parp=.34, L=h, palma=((-.2, 0, 1), None), cierra=(.35, .3)); LZ.location = h + V((0, -.03, .07)); LZ.rotation_euler = (math.radians(50), 0, .2 * math.sin(t * 3)); el.update(loc=(.56, .06, 0), L=(.66, -.02, .50), R=(.46, -.02, .50), cab=(0, 24, 0), cejas=(.9, -.8), parp=.06); ver(arbol(RO), False)
        elif pl == 'G':  # y se lo pone
            camara((.26, -2.75 + .55 * u(1.3, 3.2), 1.36 - .10 * u(1.3, 3.2)), (.28, .1, 1.02 + .02 * u(1.3, 3.2)), 50); q = u(.1, .7); so = u(.95, 1.3); top = V((.46, -.19, 1.11)); h = V((.10, -.40, 1.10)).lerp(top + V((-.05, -.03, .05)), q).lerp(V((-.02, -.36, .76)), so); no.update(loc=(-.16, .0, 0), giro=34, L=h, palma=((0, .4, -1), None), cierra=(.35, .3), cab=(4, 12 - 46 * u(2.0, 2.3), 0), cejas=(.7, 0), parp=.2 + .3 * (t > 2.0), boca=.25 * so); el.update(loc=(.48, .02, -.03 * math.exp(-9 * max(0, t - .72)) * (t > .72)), giro=-6, L=(.58, -.06, .50), R=(.38, -.06, .50), cab=(0, 0, 0), ojos=(0, 7 * (t > .8) * (t < 1.7)), cejas=(-.2, -.6) if t > 1.7 else (1, -.6), parp=.45 if t > 1.7 else .05); LZ.location = V((.10, -.42, 1.16)).lerp(top, q); LZ.rotation_euler = (math.radians(66), 0, 0); LZ.scale = (1 + .25 * math.exp(-8 * max(0, t - .7)) * (t > .7),) * 3
        else:            # todo para tus chapuzas
            camara((.05, -3.25 + .20 * u(0, 6), 1.38), (.05, .2, .98), 54); no.update(loc=(-.34, -.16, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, 0), R=(-.64, -.48, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); sa = .06 * abs(math.sin(t * 5)) * (t < 4.5); el.update(loc=(.48, -.06, sa), giro=-6, L=(.58, -.10, .50 + sa), R=(.38, -.10, .50 + sa), cab=(0, 0, 6 * math.sin(t * 5)), cejas=(-.2, -.6), parp=.4); LZ.location = V((.47, -.27, 1.11 + sa)); LZ.rotation_euler = (math.radians(66), 0, 0)
        P.pon(**no); E.pon(**el)
        if emp:
            ver([o for k in ('L', 'R') for o in [E.man[k].o, E.puno[k]] + arbol(E.ma[k].o)], False)
        return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        q = RO.matrix_world; d['rollo'] = [q @ V((x, y, 0)) for x in (-.09, .09) for y in (-.09, .09)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
