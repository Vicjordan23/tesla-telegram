"""Reel de Chollobrico (2/1): la mesa cojea y Papá Noel la va igualando. Uso: mesa.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelo', 0.0, 0.58, 0.5), ('noelo', 0.83, 1.98, 2.05), ('noelo', 2.21, 3.79, 6.5), ('noelo', 4.52, 5.27, 13.3), ('elfoj', 0.01, 1.96, 15.1), ('noelo', 5.68, 6.84, 18.0), ('noelo', 7.53, 10.25, 20.7)]
PL = [('A', 0, 3.4), ('B', 3.4, 5.6), ('C', 5.6, 8.2), ('D', 8.2, 12.2), ('E', 12.2, 14.8), ('F', 14.8, 17.2), ('G', 17.2, 20.4), ('H', 20.4, 26.5)]
ALTO = (.62, .50, .37, .24)   # altura de la mesa en cada corte del montaje
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_mesa.json')); bla, mad, neg, acero, lat = K.bla, K.mad, K.neg, K.acero, K.lat
    luz('Lfre', 'AREA', (-.3, -2.9, 2.1), 62, (1, .86, .70), 1.6, (0, .2, .8)); caja('altos', (0, 2.47, 3.7), (8, .2, 1.5), bpy.data.materials['pared'], bis=0); MY = -.62; PX, PY = .50, .22
    # la mesa: tablero y cuatro patas que se acortan
    TB = vacio('mesa'); ro = mat('roble', (.46, .25, .10), .4, bump=.2, esc=14, coat=.35); caja('tb', (0, 0, -.022), (1.22, .62, .044), ro, TB, .012); caja('tb2', (0, 0, -.075), (1.06, .48, .07), ro, TB, .006); PT = []
    for x in (-PX, PX):
        for y in (-PY, PY): PT.append((caja('pt', (x, y, 0), (.075, .075, 1), ro, TB, .006), x, y))
    TC = [caja('taco', (0, 0, 0), (.075, .075, h), ro, None, .006) for h in (.05, .12, .12, .13, .13, .10, .12, .11)]; se = mat('serrin', (.72, .48, .22), .95); rn = np.random.default_rng(5); SR_ = [(esf('ser', (0, 0, 0), .006, se, seg=6), *rn.random(4)) for _ in range(40)]; MO = fundir('monto', [((.05 * math.cos(i * 2.4) * (i % 4) / 2, .035 * math.sin(i * 2.4) * (i % 4) / 2, .004), (.05, .04, .014)) for i in range(10)], se, None, .008, 4, .003, 60)
    # serrucho: mango en el origen, hoja hacia +X
    SI = vacio('sierra'); malla('hoj', [(x, y, z) for y in (-.0015, .0015) for x, z in ((.05, .045), (.05, -.045), (.50, -.030), (.50, .012))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], acero, SI, False); [cil('dien', (.06 + .0125 * i, 0, -.044 + .0004 * i), (.06 + .0125 * i, 0, -.056 + .0004 * i), .005, acero, SI, .0005, 5) for i in range(35)]; aro('man', (0, 0, 0), .040, .015, mat('mango', (.70, .10, .05), .35, coat=.6), SI, (math.pi / 2, 0, 0), 26)
    # cena: velas, platos con rollitos, palillos y cojines
    CE = vacio('cena', TB, (0, 0, 0)); alga = mat('alga', (.012, .035, .018), .5); arr = mat('arroz', (.90, .88, .82), .7, bump=.6, esc=120); sal_ = mat('salmon', (1, .28, .10), .35, coat=.3); piz = mat('pizarra', (.03, .032, .036), .5); ll = mat('llama', (1, .55, .12), .5, em=14)
    for x in (-.36, .36):
        caja('pz', (x, .02, .010), (.34, .17, .018), piz, CE, .004)
        for i in range(5): q = x - .12 + .06 * i; cil('al', (q, .03, .020), (q, .03, .058), .026, alga, CE, seg=20); cil('ar', (q, .03, .021), (q, .03, .060), .0225, arr, CE, seg=20); cil('sa', (q, .03, .024), (q, .03, .062), .010, sal_, CE, seg=12)
        cil('so', (x + (.24 if x < 0 else -.24), .06, .002), (x + (.24 if x < 0 else -.24), .06, .022), .034, bla, CE); cil('so2', (x + (.24 if x < 0 else -.24), .06, .021), (x + (.24 if x < 0 else -.24), .06, .0225), .029, mat('soja', (.02, .008, .004), .1, coat=1), CE)
    cil('ve', (0, .10, .0), (0, .10, .13), .022, mat('vela', (.92, .88, .78), .5, sss=.2), CE); esf('ve2', (0, .10, .158), (.010, .010, .022), ll, CE, 12); LV = luz('Lvela', 'POINT', (0, MY + .05, .40), 0, (1, .60, .25), .05)
    PA = [[vacio('palv') for _ in range(2)] for _ in range(2)]; [cil('pal', (0, -.03, 0), (0, .24, 0), .0085, mat('palo', (.85, .60, .28), .5), e, .005) for q in PA for e in q]; co_ = [mat('cojz', (.62, .06, .08), .9, sheen=.6), mat('cojz2', (.10, .28, .42), .9, sheen=.6)]; CJ = [esf('cojz', (x, -.10, .05), (.44, .36, .075), co_[i], None, 40) for i, x in enumerate((-.36, .42))]
    BA = vacio('bandeja'); torno('ban', [(.001, 0), (.16, 0), (.18, .02), (.17, .02), (.155, .008), (.001, .008)], acero, BA, 40); [torno('pl', [(.001, .01), (.06, .01), (.09, .028), (.085, .028), (.055, .016), (.001, .016)], bla, vacio('plz', BA, (0, 0, .014 * i)), 32) for i in range(4)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (boca_de(ENV.get(k, []), T) for k in ('noelo', 'elfoj')); ver(P.todo + E.todo, True); fin = pl in 'GH'
        i = min(3, int(t / 1.0)) if pl == 'D' else 0; ti = t - i if pl == 'D' else 0
        H = {'A': .74, 'B': .74, 'C': .71, 'E': .12, 'F': .12, 'G': .20, 'H': .20}.get(pl) or ALTO[i]; H = .125 if pl in 'EF' else H; tl = 0
        if pl == 'A': tl = 2.6 * math.sin(max(0, t - .1) * 8) * (t < 1.9) * (1 if t > .1 else 0)
        elif pl == 'C': tl = -2.8 * abs(math.sin(t * 7)) * (t < 1.7)
        elif pl == 'E': tl = 0
        TB.location = (0, MY, H + abs(math.sin(math.radians(tl))) * PX * .6); TB.rotation_euler = (0, math.radians(tl), 0)
        for o, x, y in PT: L = max(.02, H - .05); o.scale = (1, 1, L); o.location = (x, y, -.05 - L / 2)
        ver(arbol(CE), fin); ver(CJ, fin); ver([o for p in PA for q in p for o in arbol(q)], fin); LV.data.energy = 4 if fin else 0; ver(arbol(SI), pl in 'BD'); ver(arbol(BA), pl == 'F'); n = {'A': 0, 'B': 0, 'C': 1, 'D': 2 + 2 * i}.get(pl, 8); n = 0 if fin else min(8, n)
        for j, o in enumerate(TC): o.location = ((-.72, -.12, -1.00, .84, .70, -.86, .30, .98)[j], (-.98, -1.12, -.80, -.92, -1.14, -1.12, -1.02, -1.18)[j], .034); o.rotation_euler = (math.pi / 2, .4 * j, 1.3 * j); ver([o], j < n)
        ver([MO], not fin and pl != 'A'); MO.location = (-PX, MY - PY, 0); MO.scale = (1 + .9 * (n / 8),) * 3; ver([o for o, *_ in SR_], False); la = -1
        no = dict(loc=(0, -.02, 0), giro=0, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); el = dict(loc=(.86, -.30, 0), giro=-20, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); ver(E.todo, pl in 'FGH')
        def sierra(lado, z, vel, tt):   # lado -1: pata izquierda; corta con vaivén
            d = .10 * math.sin(tt * vel); h = V((lado * (PX + .27) + lado * d, MY - PY, z)); SI.location = h; SI.rotation_euler = (0, 0, 0 if lado < 0 else math.pi)
            for o, p, q, r, v in SR_: f = (tt * 1.9 + p) % 1; ver([o], True); o.location = (lado * PX + lado * (.02 + .16 * (q - .3) * f), MY - PY - .04 - .10 * r * f, max(.008, z + .10 * v * f - .55 * f * f)); o.scale = (.7 + p,) * 3
            return h
        if pl == 'A':    # cojea
            camara((.0, -3.35 + .16 * suave(t, 0, 3.2), 1.40), (.0, .0, .98), 53); z = lambda x: H + .015 - math.sin(math.radians(tl)) * x; no.update(L=(.30, -.42, z(.30) + .03), R=(-.30, -.42, z(-.30) + .03), palma=((0, -.3, -1),) * 2, cierra=(.05, .05), lad=-.8 * tl, cab=(8, 0, 4 * math.sin(t * 4) * (bn > .1)), cejas=(.1 if t < 1.6 else .8, .4 if t < 1.6 else 0), ojos=(0, -6)); g_ = suave(t, 1.9, 2.2); no.update(R=(-.30 - .16 * g_, -.42, z(-.3) + .03 + .30 * g_), palma=((0, -.3, -1), (0, -.3, -1) if g_ < .3 else (.6, -.6, .3)), cierra=(.05, .05 + .3 * g_))
        elif pl == 'B':  # un poquito de aquí
            h = sierra(-1, .06, 17, t); camara((-.55, -2.75 + .10 * t, .80), (-.70, -.4, .52), 52); no.update(loc=(-1.10, -.56, -.34), giro=48, incl=14, L=h + V((0, .0, .0)), R=(-.62, -.76, .42), palma=((0, 1, 0), (1, 0, 0)), cierra=(.8, .5), cab=(16, 0, 6), ojos=(0, -8), cejas=(.2, .5), parp=.24)
        elif pl == 'C':  # ahora cojea de esta
            camara((.0, -3.35 + .1 * t, 1.40), (.0, .0, .96), 53); z = lambda x: H + .015 - math.sin(math.radians(tl)) * x; g_ = suave(t, 1.1, 1.35); no.update(L=(.30 + .16 * g_, -.42, z(.30) + .03 + .28 * g_), R=(-.30, -.42, z(-.30) + .03), palma=((0, -.3, -1) if g_ < .3 else (-.6, -.6, .3), (0, -.3, -1)), cierra=(.05 + .3 * g_, .05), cab=(8, 14 * g_, 0), ojos=(4 * g_, -6), cejas=(-.2, .6), parp=.24)
        elif pl == 'D':  # y esta, y esta, y esta
            la = 1 if i % 2 == 0 else -1; camara((.0, -3.95, 1.18), (.0, .0, .74), 57); h = sierra(la, .055, 24, t); ot = V((la * .74, -.62, max(.30, H + .06))); no.update(loc=(la * .98, -.36, -.26 - .04 * i), giro=-la * 48, incl=12 + 2 * math.sin(t * 24), L=h if la < 0 else ot, R=ot if la < 0 else h, palma=((0, 1, 0), (0, 1, 0)), cierra=(.8, .8), cab=(14, 0, 5 * math.sin(t * 24)), cejas=(-.1, .3 + .2 * i), parp=.24 + .05 * i, ojos=(0, -8))
        elif pl == 'E':  # perfecta
            camara((.0, -3.55 + .22 * suave(t, 0, 2.4), 1.30), (.0, .0, .74), 55); g_ = suave(t, .1, .35) * (1 - suave(t, .75, 1.0)); no.update(loc=(0, -.02, 0), incl=20 * g_, cab=(20 * g_ + 4, 0, 4 * math.sin(t * 5) * (bn > .1)), L=(.34, -.34, .78 - .22 * g_), R=(-.34, -.34, .78 - .22 * g_), cejas=(.9, -.1), parp=.30, ojos=(0, -4))
        elif pl == 'F':  # ¿y dónde cenamos?
            camara((.28, -3.15 + .12 * suave(t, 0, 2.4), 1.30), (.28, .0, .86), 54); q = suave(t, 0, .4); no.update(loc=(-.16, -.02, 0), cab=(2, 24, 0), cejas=(.6, 0), parp=.26); el.update(loc=(.80 + .5 * (1 - q), -.34, 0), giro=-24, cab=(8, 8, 4 * math.sin(t * 6) * (be > .1)), ojos=(-4, -10), cejas=(1.0, -.4), L=(.90, -.68, .72), R=(.60, -.66, .72), palma=((-.2, 0, 1), (.2, 0, 1)), cierra=(.1, .1), paso=T * 11 if q < 1 else None); BA.location = (.75 + .5 * (1 - q), -.76, .755)
        else:            # cena japonesa
            if pl == 'G': camara((.03, -2.75 + .18 * suave(t, 0, 3), 1.02), (.03, .0, .62), 50)
            else: camara((.03, -2.75 + .16 * suave(t, 0, 6), 1.02), (.03, .0, .62), 50)
            w = math.sin(T * 3.1); k = suave(T % 2.6, .5, 1.0) * (1 - suave(T % 2.6, 1.9, 2.4)); h1 = V((-.12, -.42, .36 + .17 * k)); h2 = V((.24, -.42, .36 + .06 * abs(math.sin(T * 6)))); no.update(loc=(-.36, -.10, -.38), giro=5, L=h1, R=(-.66, -.34, .30), palma=((-.3, 0, -1), (0, 0, -1)), cierra=(.6, .2), cab=(4, 6 * (pl == 'G' and bn > .05), 4 * math.sin(t * 5) * (bn > .1)), cejas=(.8, 0), parp=.34); el.update(loc=(.42, -.10, -.34), giro=-6, R=h2, L=(.70, -.36, .30), palma=((0, 0, -1), (.3, 0, -1)), cierra=(.2, .6), cab=(16, -8, 4 * math.sin(T * 6)), ojos=(-6, -10), cejas=(-.2, .5), parp=.12)
            for (p1, p2), h, s_ in zip(PA, (h1, h2), (1, 1)):
                for j, o in enumerate((p1, p2)): o.location = h + V((.02 * j - .01, -.03, .01)); o.rotation_euler = (math.radians(-62), 0, math.pi + (.10 if j else -.10) * (1 + .6 * math.sin(T * 6 + (h is h2))))
            if pl == 'H': no.update(R=(-.70, -.46, .70 + .03 * math.sin(t * 5)), palma=((-.3, 0, -1), (0, -1, .1)), cierra=(.6, .15), cab=(2 + 3 * math.sin(t * 3) * (bn > .1), 0, 0))
        P.pon(**no); E.pon(**el)
        if fin: ver(P.pie + E.pie, False)
        return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        q = TB.matrix_world; d['mesa'] = [q @ V((x, -.31, z)) for x in (-.61, .61) for z in (-.12, .02)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
