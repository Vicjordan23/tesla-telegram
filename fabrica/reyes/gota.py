"""Reel de Chollobrico (6/1): un grifo que gotea y Papá Noel con una llave. Uso: gota.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('elfol', 0.02, 2.07, 0.5), ('noelu', 0.0, 1.07, 3.6), ('elfol', 3.02, 5.28, 11.1), ('noelu', 1.51, 2.4, 14.1), ('noelo', 7.53, 10.25, 20.5)]
PL = [('A', 0, 3.2), ('B', 3.2, 5.6), ('C', 5.6, 7.4), ('D', 7.4, 10.6), ('E', 10.6, 13.6), ('F', 13.6, 16.4), ('G', 16.4, 20.2), ('H', 20.2, 26.5)]
PUM = 7.0
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); E = duende(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_gota.json')); bla, lat = K.bla, K.lat; K.noche(1); K.ltu.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + arbol(K.AF) + [K.nota, K.laf] + arbol(A.di) + [o for o in N.C.objects if o.name.startswith('vaso')]: o.hide_render = True
    ver(K.CC, False)
    # fregadero, grifo y llave inglesa
    cro = mat('cromo', (.80, .82, .85), .12, me=1); GX = .30; caja('frg', (GX, -.12, Z + .002), (.44, .32, .010), cro, None, .02); caja('frg2', (GX, -.13, Z + .006), (.38, .25, .008), mat('fondof', (.10, .11, .12), .3, me=.8), None, .02)
    GR = vacio('grifo', None, (GX, .10, Z)); cil('gr1', (0, 0, 0), (0, 0, .05), .036, cro, GR, .028); tg = Tubo('grt', cro, 40, 16); tg.o.parent = GR; tg.pon([(0, 0, .03), (0, 0, .24), (0, -.03, .32), (0, -.11, .35), (0, -.18, .31), (0, -.19, .25)], [.018]); cil('gr2', (0, -.19, .262), (0, -.19, .235), .023, cro, GR); TU = vacio('tuerca', GR, (0, 0, .12)); cil('tu', (0, 0, -.02), (0, 0, .02), .034, mat('laton2', (.95, .62, .22), .25, me=1), TU, seg=6); cil('pal', (.03, 0, .06), (.12, 0, .085), .010, cro, GR, .013)
    LL = vacio('llave'); caja('ll1', (0, 0, -.13), (.034, .016, .26), mat('rojoll', (.70, .04, .03), .35, coat=.5), LL, .008); caja('ll2', (0, 0, .02), (.050, .020, .06), cro, LL, .006); [caja('ll3', (x, 0, .065), (.022, .022, .06), cro, LL, .005) for x in (-.034, .034)]
    # agua: gotas, chorro, inundación, flotador y patito
    ag = mat('aguag', (.35, .66, .95), .05, coat=1, em=.12); GT = esf('gota', (0, 0, 0), (.011, .011, .015), ag, None, 14); CH = Tubo('chorro', ag, 40, 16); SP = [esf('salp', (0, 0, 0), .010 + .014 * ((i * .37) % 1), ag, None, 10) for i in range(70)]; ma = velo(mat('mar', (.05, .34, .72), .08, em=.03), .50); MAR = caja('mar', (0, .75, -.5), (7, 3.3, 1), ma, None, 0); FL = vacio('flota'); [torno('fl', [(.25 + .075 * math.cos(q), .070 * math.sin(q)) for q in np.linspace(0, 6.283, 18)], m_, FL, 20, None, (i * .785, (i + 1) * .785)) for i in range(8) for m_ in [bla if i % 2 else mat('rojof', (.80, .04, .03), .35, coat=.6)]]
    PA_ = vacio('pato'); am = mat('patito', (1, .72, .03), .3, coat=.8); fundir('pt', [((0, 0, .03), (.085, .06, .05)), ((-.05, 0, .11), (.045, .042, .042)), ((.08, 0, .06), (.03, .02, .02))], am, PA_, .005, 4); esf('ptp', (-.10, 0, .10), (.022, .020, .008), mat('picop', (1, .28, .02), .4), PA_, 14); [esf('pto', (-.075, y, .125), .007, bpy.data.materials['negro'], PA_, 10) for y in (-.03, .03)]
    OL = torno('olla', [(.001, 0), (.30, 0), (.34, .04), (.35, .26), (.365, .265), (.335, .262), (.325, .05), (.29, .02), (.001, .02)], mat('ollam', (.10, .26, .52), .25, coat=1), None, 48); luz('Lfre2', 'AREA', (-.8, -3.2, 2.0), 32, (1, .86, .70), 1.6, (0, .2, .9))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelu', 'noelo'), ('elfol',))); u = lambda x, y: suave(t, x, y); ol = .014 * math.sin(T * 2.2)
        ver(P.todo + E.todo, True); ver(A.todo + [OL], pl == 'G'); ver(arbol(A.di), False); niv = {'D': .10 + .22 * u(0, 3), 'E': .80, 'F': .86, 'G': .86, 'H': .74}.get(pl, -1) + ol; MAR.location.z = niv - .5; ver([MAR], niv > 0); ver(arbol(FL), pl in 'EFGH'); ver(arbol(PA_), pl in 'EFGH'); ver([GT], pl in 'ABC' and T < PUM); f = (T * 1.25) % 1; GT.location = (GX, -.09, Z + .235 - .22 * f * f); ch = T >= PUM and pl in 'CD'; ver([CH.o] + SP, ch); ver(arbol(GR), pl in 'ABCD' ); ver(arbol(LL), pl in 'BCDF'); LL.rotation_euler = (0, 0, 0); TU.rotation_euler.z = 0
        if ch:
            h = (.9 + .10 * math.sin(T * 31)) * min(1, (T - PUM) / .15); CH.pon([(GX, .10, Z + .10), (GX + .01 * math.sin(T * 23), .10, Z + .10 + h * .5), (GX + .02 * math.sin(T * 19), .10, Z + .10 + h)], [.030, .036, .060])
            for i, o in enumerate(SP): f = (T * (1.3 + .5 * ((i * .31) % 1)) + i * .137) % 1; q = i * 2.399; r = (.15 + .9 * ((i * .53) % 1)) * f; o.location = (GX + r * math.cos(q), .10 + .7 * r * math.sin(q), Z + .10 + h + .28 * f - 1.35 * f * f)
        no = dict(loc=(-.06, .58, 0), giro=6, boca=bn, parp=max(.16, parpadeo(T)), incl=3); el = dict(loc=(-.62, .46, .14), giro=16, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); av = dict(loc=(0, 9, 0))
        if pl == 'A':    # jefe, el grifo gotea
            camara((-.04, -2.75 + .16 * u(0, 3), 1.36), (-.04, .3, .98), 52); el.update(cab=(3, 22, 4 * math.sin(t * 5) * (be > .1)), cejas=(.8, -.4), L=(-.32, .16, Z + .26), palma=((0, -.4, 1), None), cierra=(.5, .3)); no.update(cab=(8, 16, 0), ojos=(4, -6), cejas=(.2, .3), L=(.10, .20, Z + .05), R=(-.24, .22, Z + .05), palma=((0, -.2, -1),) * 2)
        elif pl == 'B':  # eso es una tuerca
            camara((-.04, -2.0 + .1 * u(0, 2), 1.38), (-.04, .3, 1.12), 48); ver(E.todo, False); h = V((.18, .10, 1.02)); no.update(L=h, R=(-.26, .24, Z + .10), palma=((-.4, -.6, .2), None), cierra=(.8, .3), cab=(0, 8, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.7, .1), parp=.32); LL.location = h + V((0, -.03, .12)); LL.rotation_euler = (0, math.radians(12 + 8 * math.sin(t * 6)), 0)
        elif pl == 'C':  # un cuarto de vuelta
            camara((GX - .02, -.98 + .06 * u(0, 1.6), Z + .32), (GX, .12, Z + .18), 44); ver(E.todo, False); q = math.radians(50 * u(.2, 1.3)); TU.rotation_euler.z = q; LL.location = (GX - .10 * math.cos(q), .10 - .10 * math.sin(q), Z + .12); LL.rotation_euler = (0, math.radians(90), q); LL.location = V((GX, .10, Z + .12)) + Euler((0, 0, q)).to_matrix() @ V((-.075, 0, 0)); h = V((GX, .10, Z + .12)) + Euler((0, 0, q)).to_matrix() @ V((-.24, 0, .03)); no.update(loc=(-.22, .58, 0), incl=8, L=h, palma=((.2, .3, -1), None), cierra=(.8, .3), cab=(12, 18, 0), ojos=(4, -8), cejas=(-.2, .8), parp=.4)
        elif pl == 'D':  # el géiser
            s_ = math.sin(T * 21); camara((-.02 + .010 * s_, -2.85, 1.40), (-.02, .3, 1.06), 54); no.update(loc=(-.10, .60, 0), incl=-4, cab=(-6, 14, 5 * s_), cejas=(1.2, -.6), parp=.10 + .4 * abs(s_), boca=.7, L=(GX + .02, .12, Z + .34 + .05 * s_), R=(GX - .12, .10, Z + .34 - .05 * s_), palma=((0, 0, -1), (0, 0, -1)), cierra=(.1, .1)); el.update(cab=(-4, 16, 6 * s_), cejas=(1.2, -.6), parp=.02, boca=.8, L=(-.48, .20, 1.14), R=(-.76, .20, 1.14), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.05, .05)); LL.location = (-.34, .16 , Z + .012); LL.rotation_euler = (math.radians(90), 0, .8)
        elif pl == 'E':  # jefe, ya no gotea (flotando)
            camara((-.40, -2.15 + .12 * u(0, 3), 1.34), (-.40, .3, 1.08), 49); el.update(loc=(-.52, .20, .32 + ol * 2), giro=10 + 5 * math.sin(T * .9), lad=3 * math.sin(T * 1.4), cab=(-2, 10, 4 * math.sin(t * 5) * (be > .1)), cejas=(.9, -.1), parp=.10, L=(-.32, .02, .98), R=(-.72, .02, .98), palma=((0, 0, -1),) * 2); no.update(loc=(.18, .62, 0), giro=-14, cab=(0, -14, 0), cejas=(-.4, .2), parp=.44, incl=0); PA_.location = (.32 - .06 * t, .0, niv - .005)
        elif pl == 'F':  # arreglado
            camara((.08, -1.95 + .1 * u(0, 2.4), 1.36), (.08, .3, 1.14), 48); ver(E.todo, False); h = V((.30, .16, 1.16)); no.update(loc=(.02, .60, 0), giro=4, incl=0, L=h, palma=((-.3, -.8, .1), None), cierra=(.8, .3), cab=(-2, 0, 3 * math.sin(t * 5) * (bn > .1)), cejas=(.6, 0), parp=.30); LL.location = h + V((0, -.03, .11)); LL.rotation_euler = (0, math.radians(10), 0); PA_.location = (-.42 + .10 * t, .0, niv - .005)
        elif pl == 'G':  # pasa el pavo en la olla
            camara((-.02, -2.85 + .12 * u(0, 3.6), 1.42), (-.02, .3, 1.02), 54); x = -1.65 + .92 * t; z = niv - .10; av = dict(loc=(x, .02, z + .03), giro=10, incl=2 * math.sin(T * 2), cab=(0, 0, 4 * math.sin(T * 2)), cejas=(-.2, .7), parp=.44, alas=((20, 10), (46 + 14 * math.sin(T * 4), 40)), cola=.8); OL.location = (x, .02, z); OL.rotation_euler = (0, math.radians(3 * math.sin(T * 1.7)), 0); g_ = max(-34, min(34, 30 * (x - .1))); no.update(loc=(.24, .80, 0), incl=0, cab=(0, g_, 0), ojos=(g_ * .15, 0), cejas=(.4, .2), parp=.3); el.update(loc=(-.62, .62, .30 + ol * 2), giro=10, cab=(0, g_, 0), cejas=(1, -.3), parp=.06); PA_.location = (x + .62, -.20, niv - .005)
        else:            # todo para tus chapuzas
            camara((-.04, -2.85 + .20 * u(0, 6), 1.40), (-.04, .3, 1.04), 53); no.update(loc=(-.10, .58, 0), incl=0, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, 0), R=(-.38, .24, 1.06 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); el.update(loc=(.50, .24, .26 + ol * 2), giro=-12, lad=3 * math.sin(T * 1.4), cab=(0, -8, 4 * math.sin(t * 2.4)), cejas=(1, -.2), parp=.06, L=(.70, .06, .92), R=(.30, .06, .92), palma=((0, 0, -1),) * 2); PA_.location = (-.62 + .03 * t, -.10, niv - .005)
        ex, ey, ez = el['loc']; FL.location = (ex, ey, niv + .01); FL.rotation_euler = (0, math.radians(3 * math.sin(T * 1.4)), .3); PA_.rotation_euler = (0, math.radians(6 * math.sin(T * 2.6)), .2 * math.sin(T))
        P.pon(**no); E.pon(**el); A.pon(**av); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['tuerca'] = [V((GX + x, .10, Z + .12 + z)) for x in (-.05, .05) for z in (-.04, .04)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
