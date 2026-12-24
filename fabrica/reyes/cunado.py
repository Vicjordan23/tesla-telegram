"""Reel de Voltio (25/12): Papá Noel cuenta en la comida de Navidad que tiene trineo eléctrico y los renos opinan. Uso: cunado.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 24.5
LINEAS = [('noel', 20.5, 22.86, .45), ('reno', 0, 1.22, 4.85), ('renob', 0, 1.98, 6.4), ('reno', 1.75, 2.78, 8.75), ('renob', 2.75, 4.56, 10.15), ('noel', 23.05, 25.96, 13.2), ('reno', 3.62, 4.56, 17.35), ('noel', 26.45, 29.5, 18.95)]
PL = [('A', 0, 3.2), ('B', 3.2, 4.7), ('C', 4.7, 6.25), ('D', 6.25, 8.55), ('E', 8.55, 12.9), ('F', 12.9, 16.3), ('G', 16.3, 18.6), ('H', 18.6, 24.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, de_dia
    import nucleo as N
    nueva((.045, .055, .07), 1); S = N.S; K = salon(); de_dia(K); K.LC.data.energy = 45; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), K.pared, bis=0); P = papa_noel(); R1 = Reno('reno', (.03, .12, .30), (.72, .02, .02), brilla=.35); R2 = Reno('renob', (.05, .24, .10), col=(.27, .125, .055), dibujo=(.90, .55, .10)); ENV = json.load(open(AQUI + '/bocas_cunado.json')); bla = K.bla
    # mesa de Navidad
    Z = .60; man = mat('mantel', (.62, .035, .045), .85, sheen=.5, bump=.2, esc=70); caja('tab', (0, -.02, Z - .025), (2.3, .72, .05), man, bis=.02); caja('cae', (0, -.375, Z - .20), (2.28, .015, .36), man, bis=.006); dorad = K.lat
    for i in range(-9, 10): esf('fle', (i * .125, -.386, Z - .37), (.05, .010, .022), dorad, seg=12)
    caja('cam', (0, -.02, Z + .002), (2.3, .26, .004), bla, bis=0)
    def plato(x, y): torno('pl', [(.001, .006), (.10, .006), (.155, .026), (.16, .029), (.15, .020), (.09, .0), (.001, .0)], bla, vacio('pv', None, (x, y, Z + .004)), 40)
    for x in (-.52, 0, .52): plato(x, .17)
    cri = mat('cristal', (.75, .85, .9), .05, trans=.9, coat=1); vino = mat('vino', (.25, .008, .03), .1, coat=1)
    for x in (-.28, .25, .76): e = vacio('copa', None, (x, .10, Z + .004)); torno('co', [(.036, 0), (.030, .004), (.005, .012), (.005, .08), (.026, .10), (.038, .135), (.034, .175)], cri, e, 24); torno('vi', [(.001, .102), (.024, .104), (.034, .130), (.001, .131)], vino, e, 24)
    cera = mat('cera', (.85, .80, .68), .5, sss=.3); llama = mat('llama', (1, .62, .20), .5, em=16); FL = []
    for x in (-.62, .62): cil('vela', (x, -.10, Z), (x, -.10, Z + .17), .022, cera); cil('velb', (x, -.10, Z), (x, -.10, Z + .02), .045, dorad); o = esf('fl', (x, -.10, Z + .20), (.010, .010, .026), llama, seg=12); FL.append(o)
    zan = mat('zan', (1, .27, .025), .5, bump=.3, esc=30); ver_ = mat('hojaz', (.06, .32, .06), .7)
    def zanahoria(n):
        e = vacio(n); torno('z', [(.001, -.16), (.010, -.14), (.024, -.03), (.030, .05), (.024, .075), (.001, .08)], zan, e, 20); [cil('zh', (0, 0, .07), (.030 * math.cos(a), .030 * math.sin(a), .16), .005, ver_, e, .003, 6) for a in np.linspace(0, 6.28, 6)[:-1]]; return e
    Z1, Z2 = zanahoria('z1'), zanahoria('z2'); rn = np.random.default_rng(2)
    fue = vacio('fuente', None, (0, -.13, Z + .004)); torno('fu', [(.001, .006), (.16, .008), (.225, .040), (.23, .043), (.215, .034), (.14, .0)], dorad, fue, 48)
    for i in range(17): e = zanahoria('zz'); e.parent = fue; e.location = (rn.uniform(-.10, .10), rn.uniform(-.05, .05), .035 + .011 * (i % 8)); e.rotation_euler = (math.pi / 2, rn.uniform(0, 6.28), math.pi / 2 + rn.uniform(-.45, .45) + math.pi * (i % 2)); e.scale = (.85,) * 3
    TE = vacio('tenedor'); cil('t1', (0, 0, 0), (0, 0, .12), .006, K.acero, TE); caja('t2', (0, 0, .135), (.030, .006, .03), K.acero, TE, .004); [cil('t3', (x, 0, .145), (x, 0, .19), .0026, K.acero, TE, seg=6) for x in (-.012, 0, .012)]
    LU = luz('Lmesa', 'AREA', (0, -2.4, 2.2), 44, (1, .88, .72), 1.8, (0, .5, .9)); luz('Lven', 'AREA', (-.24, 2.3, 1.7), 34, (.75, .87, 1), 1.0, (0, .5, .8)); luz('Lvel', 'POINT', (0, -.10, Z + .30), 5, (1, .62, .28), .08); luz('Lcon', 'AREA', (0, 1.75, 2.3), 26, (1, .85, .65), 1.4, (0, .55, 1))
    XA, XB, Y = -.60, .60, .66
    base = lambda x: (x, .36, Z + .045)

    def zmano(e, r, k): e.matrix_world = r.ma[k].o.matrix_world @ Matrix.Translation((0, .075, -.030)) @ Euler((math.radians(-78), 0, 0)).to_matrix().to_4x4()

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, b1, b2 = (boca_de(ENV[k], T) for k in ('noel', 'reno', 'renob'))
        for r in (P, R1, R2): ver(r.todo, True)
        for i, o in enumerate(FL): o.scale = (1, 1, 1 + .18 * math.sin(T * 13 + i * 2))
        no = dict(loc=(0, Y + .04, 0), boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=base(.20), R=base(-.20), palma=((0, -.2, -1),) * 2); r1 = dict(loc=(XA, Y, 0), giro=14, boca=b1, parp=max(.16, parpadeo(T, .4)), incl=1.2 * math.sin(T * 1.5 + 1), L=base(XA + .20), R=base(XA - .19)); r2 = dict(loc=(XB, Y, 0), giro=-14, boca=b2, parp=max(.26, parpadeo(T, .7)), incl=1.2 * math.sin(T * 1.4 + 2), L=base(XB + .19), R=base(XB - .20)); ver(arbol(TE), pl in 'AB')
        def come(r, d, x, s, ph, ab=1.):   # zanahoria a la boca, con el brazo de fuera
            d.update(masca=T * 13 + ph, boca=.10 + .10 * math.sin(T * 13 + ph)); d['R' if s < 0 else 'L'] = (x + s * .13, Y - .40, .90 + .015 * math.sin(T * 6 + ph))
        quieto = lambda z: z
        if pl == 'A':   # lo suelta
            camara((0, -2.62 + .22 * suave(t, 0, 3.2), 1.42), (0, .4, 1.02), 52); an = T > .45; no.update(cab=(-2 + 3 * math.sin(t * 5) * (bn > .1), 8 * math.sin(t * 2), 4 * math.sin(t * 3)), cejas=(.8, 0), parp=.04, L=(.27, .40, .95 + .03 * math.sin(t * 5)), palma=((0, -1, .2), (0, -.2, -1)), cierra=(.15, .25)); come(R1, r1, XA, -1, 0); come(R2, r2, XB, 1, 2)
            if t > 2.85: r1.update(masca=0, boca=.12); r2.update(masca=0, boca=.12)
            r1.update(cab=(8, 0, 0)); r2.update(cab=(8, 0, 0)); TE.location = (.33, .16, Z + .02); TE.rotation_euler = (math.radians(84), 0, .2)
        elif pl == 'B':  # se hace el silencio: los dos giran la cabeza a la vez
            g_ = suave(t, .25, .75); camara((0, -1.95 + .25 * suave(t, .2, 1.5), 1.34), (0, .5, 1.08), 52); no.update(cab=(0, 0, 0), cejas=(1.2 * suave(t, .8, 1.0), -.4), ojos=(18 * math.sin(max(0, t - .8) * 8), 0), parp=0, L=(.27, .40, .95), palma=((0, -1, .2), (0, -.2, -1)), cierra=(.15, .25)); r1.update(cab=(6, 46 * g_, 0), cejas=(.9 * g_, .5), parp=.12, L=base(XA + .20), R=(XA - .13, Y - .40, .90), boca=.14); r2.update(cab=(6, -46 * g_, 0), cejas=(.9 * g_, .5), parp=.12, L=(XB + .13, Y - .40, .90), boca=.14)
        elif pl == 'C':  # ¿y si te quedas tirado?
            camara((XA + .16, -1.12 + .10 * suave(t, 0, 1.5), 1.34), (XA + .05, .45, 1.24), 42); r1.update(giro=8, cab=(-2 + 5 * math.sin(t * 8) * (b1 > .1), 16, -6), cejas=(1.2, .3), ojos=(6, 0), parp=.18, R=(XA - .20, .22, .84), cierra=(.2, .2)); ver(P.todo, False)
        elif pl == 'D':  # en invierno no anda
            camara((XB - .16, -1.12 + .10 * suave(t, 0, 2), 1.34), (XB - .05, .45, 1.24), 42); r2.update(giro=-8, cab=(-6 + 3 * math.sin(t * 5) * (b2 > .1), -14 + 9 * math.sin(t * 6) * (.5 < t < 2), 5), cejas=(-.3, .7), parp=.46, L=(XB + .20, .24, .74), R=(XB - .16, .26, .74), ojos=(-4, 0)); ver(P.todo, False)
        elif pl == 'E':  # rodeado
            q = suave(t, .0, .35); q2 = suave(t, 1.45, 1.75); camara((0, -1.62 + .30 * suave(t, .3, 4.2), 1.30), (0, .5, 1.13), 45); no.update(cab=(2, 0, 0), cejas=(-.4 - .3 * suave(t, 3.2, 3.6), .4), ojos=(0, 0), parp=.30 + .70 * (3.35 < t < 3.75), incl=0); r1.update(loc=(XA + .14 * q, Y - .04, 0), giro=24, incl=7 * q, cab=(0, 34, 8 + 4 * math.sin(t * 5) * (b1 > .1)), cejas=(1.2, .2), parp=.15, L=base(XA + .30)); r2.update(loc=(XB - .14 * q2, Y - .04, 0), giro=-24, incl=7 * q2, cab=(0, -34, -8 + 4 * math.sin(t * 4) * (b2 > .1)), cejas=(.2, .5), parp=.40, R=base(XB - .30)); 
        elif pl == 'F':  # vosotros paráis cada hora
            camara((0, -1.05 + .10 * suave(t, 0, 3.2), 1.26), (0, .55, 1.13), 38); no.update(cab=(3 + 3 * math.sin(t * 4) * (bn > .1), -16 * suave(t, .1, .3) + 32 * suave(t, .9, 1.2) - 16 * suave(t, 1.8, 2.1), 0), ojos=(0, 0), cejas=(-.3 + 1.0 * suave(t, 1.9, 2.2), .8 - .5 * suave(t, 1.9, 2.2)), parp=.22, R=(-.27, .40, .97 + .03 * math.sin(t * 5)), palma=((0, -.2, -1), (0, -1, .1)), cierra=(.3, .15)); r1.update(loc=(XA - .12, Y + .1, 0)); r2.update(loc=(XB + .12, Y + .1, 0))
        elif pl == 'G':  # pillados con la zanahoria
            camara((0, -2.15 + .18 * suave(t, 0, 2.2), 1.36), (0, .45, 1.04), 52); no.update(cab=(2, 0, 0), cejas=(-.2, .2), parp=.34); r1.update(cab=(5, 2 + 26 * suave(t, .85, 1.0), 0), ojos=(22 * (t < .85), 0), cejas=(1.2, -.4), parp=.05, R=(XA - .13, Y - .40, .90 - .12 * suave(t, .85, 1.05)), boca=max(b1, .16 * (t < .85))); r2.update(cab=(5, -2, 0), ojos=(-22, 0), cejas=(1.2, -.4), parp=.05, L=(XB + .13, Y - .40, .90), boca=.14 if t < 1.95 else .2, masca=0 if t < 1.95 else T * 13)
        else:            # las cuentas claras
            camara((0, -2.62 + .28 * suave(t, 0, 5), 1.42), (0, .4, 1.02), 52); no.update(cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 4 * math.sin(t * 2)), cejas=(.6, 0), parp=.12, R=(-.27, .40, .95 + .03 * math.sin(t * 5)), L=(.27, .40, .95 - .03 * math.sin(t * 5)), palma=((0, -1, .2), (0, -1, .2)), cierra=(.15, .15)); come(R1, r1, XA, -1, 0); come(R2, r2, XB, 1, 2); r1.update(cab=(6, 10, -4), ojos=(14, 0), cejas=(-.4, .7), parp=.3); r2.update(cab=(6, -10, 4), ojos=(-14, 0), cejas=(-.4, .7), parp=.36)
        P.pon(**no); R1.pon(**r1); R2.pon(**r2); bpy.context.view_layer.update()
        c1 = pl in 'ABGH'; ver(arbol(Z1) + arbol(Z2), c1)
        if c1: zmano(Z1, R1, 'R'); zmano(Z2, R2, 'L')
        return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('reno', R1), ('renob', R2)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in ((-.24, .24) if n != 'noel' else (-.19, .19)) for z in (-.04, .36)]
        d['fuente'] = [fue.matrix_world @ V((x, 0, z)) for x in (-.24, .24) for z in (0, .14)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
