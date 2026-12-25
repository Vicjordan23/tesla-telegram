"""Reel de Chollobrico (3/1): un clavito para colgar un cuadro… y aparece el vecino. Uso: cuadro.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelp', 7.07, 9.1, 0.5), ('pavoj', 6.64, 7.38, 10.0), ('noelp', 9.8, 10.95, 14.6), ('elfoj', 12.58, 13.5, 17.3), ('noelo', 7.53, 10.25, 20.5)]
PL = [('A', 0, 3.2), ('B', 3.2, 5.0), ('C', 5.0, 6.8), ('D', 6.8, 9.0), ('E', 9.0, 11.6), ('F', 11.6, 13.6), ('G', 13.6, 16.4), ('H', 16.4, 20.2), ('I', 20.2, 26.5)]
GOLPES = (3.75, 4.25, 7.45, 8.35)   # el segundo abre un agujerito; el tercero, uno mayor; el cuarto, la pared
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_cuadro.json')); bla, mad, neg, acero, lat = K.bla, K.mad, K.neg, K.acero, K.lat; [setattr(o, 'hide_render', True) for o in arbol(A.di)]
    YP = .95; HX, HZ = .06, 1.24; pv = mat('papelp', (.13, .33, .36), .9, bump=.1, esc=30); lad = mat('ladrillo', (.50, .16, .07), .95, bump=.8, esc=30); rn = np.random.default_rng(4)
    # tabique con el agujero ya hecho: tres tamaños de la misma pared
    def pared(r0, sem):
        q = np.random.default_rng(sem); n = 56; an = np.linspace(0, 2 * math.pi, n + 1)[:-1]; rr = r0 * (1 + .16 * np.sin(5 * an + 1) + .10 * np.sin(9 * an) + q.uniform(-.09, .09, n)); vs = []; fs = []
        for y in (0, .13):
            for a, r in zip(an, rr): vs.append((HX + r * math.cos(a), YP + y, HZ + r * math.sin(a)))
            for a in an: c, s = math.cos(a), math.sin(a); k = min(abs((2.8 if c > 0 else 2.8) / c) if abs(c) > 1e-6 else 9e9, abs((2.4 if s > 0 else HZ) / s) if abs(s) > 1e-6 else 9e9); vs.append((HX + k * c, YP + y, HZ + k * s))
        for i in range(n):
            j = (i + 1) % n; fs.append((i, j, n + j, n + i)); fs.append((2 * n + i, 3 * n + i, 3 * n + j, 2 * n + j))
        o = malla('tab', vs, fs, pv, None, False); m = malla('canto', [(x, y, z) for x, y, z in vs[:n]] + [(HX + (x - HX) * (.90 + .1 * q.random()), y - .01, HZ + (z - HZ) * .93) for x, y, z in vs[2 * n:3 * n]], [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], lad, None, False); y0 = malla('yeso', [(x, YP - .004, z) for x, _, z in vs[:n]] + [(HX + (x - HX) * (1.05 + .05 * q.random()), YP - .004, HZ + (z - HZ) * (1.05 + .05 * q.random())) for x, _, z in vs[:n]], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], mat('yeso', (.80, .78, .72), .95), None, False); return [o, m, y0]
    WA = [pared(r, s) for r, s in ((.0015, 1), (.045, 2), (.125, 3), (.40, 6))]; [caja('rodp', (0, YP - .02, .07), (6, .03, .14), bla, bis=.006)]
    for o in N.C.objects:   # el árbol y el sofá quedan detrás del tabique: fuera
        if o.name.split('.')[0] in ('rama', 'lz', 'bola', 'estr', 'tro', 'reg', 'rl', 'lz2', 'sofa', 'coj', 'cojin', 'cu', 'cu2', 'cu3', 'lp', 'lpb', 'lpp', 'cort', 'barra', 'mv'): o.hide_render = True
    # la casa del vecino
    pp = mat('vpared', (.62, .40, .14), .9); caja('vp', (HX, 2.30, 1.4), (4, .05, 3), pp, bis=0); [caja('vr', (HX - 1.6 + .20 * i, 2.27, 1.4), (.07, .01, 3), mat('vraya', (.72, .52, .24), .9), bis=0) for i in range(17)]; caja('vm', (HX, 1.42, .70), (1.5, .50, .05), mad, bis=.01); LV = luz('Lvec', 'AREA', (HX, 1.35, 2.3), 26, (1, .82, .58), .6, (HX, 1.7, 1.0)); cil('vl', (HX + .30, 2.0, 3), (HX + .30, 2.0, 1.75), .006, neg); torno('vl2', [(.03, .16), (.12, .06), (.17, 0)], mat('vpant', (.75, .08, .05), .5), vacio('vl3', None, (HX + .30, 2.0, 1.60)), 32, grosor=.004); esf('vl4', (HX + .30, 2.0, 1.63), .04, mat('vbom', (1, .8, .5), .4, em=9))
    TZ = vacio('taza'); torno('tz', [(.001, 0), (.036, .002), (.040, .08), (.034, .078), (.030, .012), (.001, .010)], bla, TZ, 28); aro('tz3', (.050, 0, .04), .022, .007, bla, TZ, (math.pi / 2, 0, 0), 20); cil('tz2', (0, 0, .064), (0, 0, .067), .034, mat('cafe', (.10, .04, .015), .3), TZ)
    GN = mat('gdor', (.30, .45, .80), .8); GN2 = mat('gdor2', (.85, .86, .9), .8); A.todo += [fundir('gdo', [((0, .0, .075), (.085, .085, .06)), ((.025, .01, .13), (.065, .065, .06)), ((.075, .02, .165), (.05, .05, .045)), ((.125, .02, .15), (.035, .035, .035))], GN, A.c, .008, 5), esf('gdb', (.155, .02, .115), (.032,) * 3, GN2, A.c, 14), aro('gda', (0, 0, .055), .078, .016, GN2, A.c, seg=28)]
    # martillo, clavo, cuadro pequeño y el marco grande
    MA = vacio('martillo'); cil('m1', (0, 0, -.05), (0, 0, .24), .013, mad, MA); caja('m2', (0, -.0, .25), (.036, .13, .040), acero, MA, .008); cil('m3', (0, .05, .25), (0, .085, .25), .024, acero, MA); CV = vacio('clavo', None, (HX, YP - .055, HZ)); cil('cl1', (0, 0, 0), (0, .07, 0), .005, acero, CV); cil('cl2', (0, -.004, 0), (0, .002, 0), .013, acero, CV)
    def marco(w, h, g, par): return [caja('mar', c, s, lat, par, .012) for c, s in (((0, 0, h / 2 + g / 2), (w + 2 * g, .05, g)), ((0, 0, -h / 2 - g / 2), (w + 2 * g, .05, g)), ((w / 2 + g / 2, 0, 0), (g, .05, h)), ((-w / 2 - g / 2, 0, 0), (g, .05, h)))]
    CU = vacio('cuadro'); marco(.26, .32, .035, CU); caja('cuf', (0, .012, 0), (.27, .006, .33), mat('lienzo', (.42, .62, .80), .8), CU, 0); esf('cs', (.0, .006, -.02), (.055, .006, .070), mat('cren', (.36, .185, .085), .8), CU, 24); esf('cn', (0, -.002, -.045), (.018, .006, .015), mat('cnar', (.9, .03, .03), .3, em=.6), CU, 14); [cil('cc', (x * .03, .004, .04), (x * .075, .004, .12), .006, mad, CU, .003) for x in (-1, 1)]; [esf('co', (x * .020, .0, .005), (.007, .003, .010), neg, CU, 10) for x in (-1, 1)]; esf('cv', (0, .008, -.15), (.11, .004, .07), mat('cver', (.05, .24, .10), .8), CU, 24)
    MG = vacio('marcog'); marco(.86, .92, .085, MG); PC = vacio('placa', MG, (0, -.032, -.503)); caja('pl', (0, 0, 0), (.36, .008, .052), neg, PC, .004); PT = rotulo('EL VECINO', .034, (0, -.006, 0), PC, lat)
    ES = [(caja('esc', (0, 0, 0), tuple(rn.uniform(.03, .10, 3)), lad if i % 3 else bpy.data.materials['yeso'], None, .006), *rn.random(6)) for i in range(60)]
    luz('Lfre', 'AREA', (-.4, -2.8, 2.2), 66, (1, .86, .70), 1.6, (0, .5, 1.0)); luz('Lla', 'AREA', (1.8, -.8, 2.4), 24, (1, .72, .42), .7, (.1, .7, 1.2))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, bp = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelp', 'noelo'), ('elfoj',), ('pavoj',))); u = lambda x, y: suave(t, x, y)
        n = 0 if T < GOLPES[1] else 1 if T < GOLPES[2] else 2 if T < GOLPES[3] else 3
        for i, w in enumerate(WA): ver(w, i == n)
        ver(P.todo + E.todo, True); ver(A.todo, n == 3); ver(arbol(A.di), False); ver(arbol(TZ), n == 3); ver(arbol(CV), T < GOLPES[1]); ver(arbol(MA), pl in 'ABCD'); ver(arbol(CU), pl in 'ACDEF'); ver(arbol(MG), pl in 'GHI')
        for i, (o, p, q, r, v, w, x) in enumerate(ES):   # cascotes
            t0 = GOLPES[3] if i > 9 else GOLPES[2] if i > 3 else GOLPES[1]; f = T - t0 - .12 * w; an = 6.28 * p; ra = .36 * math.sqrt(q) * (1 if i > 9 else .25); x0, z0 = HX + ra * math.cos(an), HZ + ra * math.sin(an); vx, vy = 1.0 * (r - .5) + .5 * math.cos(an) * (i > 9), -.45 - .8 * v; g_ = .5 * 9.8; vz = .5 * x; tf = (vz + math.sqrt(vz * vz + 4 * g_ * (z0 - .03))) / (2 * g_); h = min(max(0, f), tf); o.location = (x0 + vx * h, YP + vy * h, max(.03, z0 + vz * h - g_ * h * h)); o.rotation_euler = (9 * h * r, 7 * h * v, 5 * h * w); ver([o], f > 0)
        NX = -.48; no = dict(loc=(NX, .22, 0), giro=-6, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); el = dict(loc=(.74, .18, 0), giro=-22, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); hc = V((.58, -.20, .80)); CU.location = hc + V((0, -.03, .02)); CU.rotation_euler = (math.radians(-8), 0, math.radians(-14)); cu_ = dict(L=hc + V((.17, .02, -.02)), R=hc + V((-.17, -.02, -.02)), palma=((-1, 0, .1), (1, 0, .1)), cierra=(.6, .6)); el.update(cu_) if pl in 'ACDEF' else None
        av = dict(loc=(HX, 1.62, .34), giro=0, boca=bp, parp=max(.40, parpadeo(T, .3)), cola=.7, cejas=(-.2, .6), incl=.8 * math.sin(T * 2)); so = suave(T % 3.4, 1.6, 2.0) * (1 - suave(T % 3.4, 2.7, 3.1)) * (pl == 'H'); TZ.location = (HX - .17 + .10 * so, 1.33, .98 + .17 * so); av.update(alas=((8, 0), (30 + 20 * so, 60 + 30 * so)))
        def pega(h, k): MA.location = h; MA.rotation_euler = (math.radians(mez(-52, 74, k)), 0, 0); return h
        def golpe_(t0): return suave(T, t0 - .42, t0 - .16) * (1 - suave(T, t0 - .10, t0)) if T < t0 else .25 * math.exp(-8 * (T - t0)) * abs(math.sin(18 * (T - t0)))
        if pl == 'A':    # un clavito, y ya está
            camara((.10, -3.25 + .16 * u(0, 3), 1.40), (.10, .3, 1.04), 54); h = V((-.78, -.12, 1.02 + .02 * math.sin(t * 5))); no.update(cab=(-2, 8, 4 * math.sin(t * 4) * (bn > .1)), cejas=(.8, 0), parp=.30, R=h, palma=(None, (1, 0, 0)), cierra=(.3, .85)); MA.location = h; MA.rotation_euler = (.1, -.15, .3); el.update(cab=(0, 14, 0), cejas=(.8, 0))
        elif pl in 'BD': # martillazos
            t0 = next((g for g in GOLPES if T < g + .45), GOLPES[-1]); k = golpe_(t0) * (1 if pl == 'D' else .55); fu = max(0, T - t0); tb = .030 * math.exp(-5 * fu) * (T > t0) * (pl == 'D'); camara((.34 + tb * math.sin(T * 70), (-1.62 if pl == 'B' else -3.05), 1.42 + tb * math.sin(T * 53)), (-.06 if pl == 'B' else .10, .6, 1.20 if pl == 'B' else 1.08), 44 if pl == 'B' else 53); h = V((HX, YP - .33 - .24 * k, HZ - .12 + .16 * k)); pega(h, k); no.update(loc=(-.36, .28, 0), giro=128, L=h if pl == 'Z' else None, R=h, palma=(None, (1, 0, 0)), cierra=(.3, .85), cab=(0, 20, 0), cejas=(-.1, .5), parp=.24, tw=-14 * k); ver(E.todo, pl == 'D'); ver(arbol(CU), pl == 'D'); el.update(loc=(.84, .10, 0)); hc = V((.68, -.28, .80)); CU.location = hc + V((0, -.03, .02)); el.update(L=hc + V((.17, .02, -.02)), R=hc + V((-.17, -.02, -.02)), cejas=(1.1, -.5), parp=0 if T > t0 - .2 else .1, cab=(0, 24, 0))
        elif pl == 'C':  # mira el agujerito
            camara((-.10, -2.55 + .1 * t, 1.38), (-.12, .4, 1.12), 50); g_ = u(1.0, 1.25); no.update(giro=30, cab=(0, 34 - 30 * g_, 5 * (1 - g_)), ojos=(6 * (1 - g_), 0), cejas=(.2 + .6 * g_, .2), parp=.24, R=V((-.74, -.06, .84)), palma=(None, (1, 0, 0)), cierra=(.3, .85)); MA.location = (-.74, -.06, .84); MA.rotation_euler = (.3, -.2, 0); el.update(cab=(0, 34, 0), cejas=(.4, -.3))
        elif pl == 'E':  # buenos días
            camara((.10, -3.15 + .30 * u(0, 2.4), 1.40), (.08, .5, 1.08), 54); no.update(loc=(-.58, .26, 0), giro=20, cab=(0, 46, 0), cejas=(1.2, -.6), parp=0); el.update(cab=(0, 36, 0), cejas=(1.2, -.6), parp=0)
        elif pl == 'F':  # tierra, trágame
            camara((-.56, -1.62 + .18 * u(0, 2), 1.42), (-.54, .2, 1.22), 43); ver(E.todo + arbol(CU), False); g_ = u(.9, 1.1); no.update(giro=0, cab=(0, 30 * (1 - u(.35, .55)), 0), ojos=(-7 * math.sin(max(0, t - .6) * 6) * (t < 1.4), 0), cejas=(1.2 - .5 * g_, -.6 + .5 * g_), parp=.02 + .2 * g_)
        elif pl == 'G':  # no te muevas
            camara((.08, -3.20 + .10 * u(0, 2.4), 1.40), (.06, .5, 1.08), 54); q = u(.15, .9); y = mez(.40, YP - .035, q); MG.location = (HX, y, HZ + .10 * (1 - q)); MG.rotation_euler = (0, math.radians(7 * (1 - q)), 0); no.update(loc=(-.76, .30, 0), giro=46 - 34 * u(1.7, 2.0), R=None, L=V((HX - .53, y - .08, HZ - .12)) if q < 1 or t < 1.6 else V((-.46, -.10, 1.10)), palma=((1, 0, 0) if t < 1.6 else (0, .4, 1), None), cierra=(.6 if t < 1.6 else .7, .3), cab=(0, 14, 4 * math.sin(t * 7) * (bn > .1)), cejas=(.3, .5), parp=.18); el.update(loc=(.92, .28, 0), giro=-52, R=V((HX + .53, y - .08, HZ - .16)) if t < 1.6 else None, L=None, palma=(None, (-1, 0, 0)), cierra=(.3, .6), cab=(-6, 0, 0), cejas=(.8, -.2))
        elif pl == 'H':  # pues queda bien
            camara((.08, -3.25 + .45 * u(.2, 3.4), 1.36), (.06, .5, 1.10), 54); MG.location = (HX, YP - .035, HZ); MG.rotation_euler = (0, math.radians(2.2 - 2.2 * u(2.4, 2.6)), 0); no.update(loc=(-.60, .12, 0), giro=150, cab=(0, 0, 6), R=None, L=None); el.update(loc=(.72, .10, 0), giro=-150, cab=(0, 0, -6 + 3 * math.sin(t * 5) * (be > .1)), R=None, L=None, palma=(None, None), cierra=(.3, .3))
            if t > 1.9: no.update(giro=150 - 130 * u(1.9, 2.3), cab=(0, 10, 0), cejas=(.9, 0), parp=.3)
        else:            # todo para tus chapuzas
            camara((.06, -3.40 + .20 * u(0, 6), 1.40), (.06, .4, 1.06), 55); MG.location = (HX, YP - .035, HZ); MG.rotation_euler = (0, 0, 0); no.update(loc=(-.62, -.02, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.7, 0), R=(-.92, -.34, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); el.update(loc=(.78, .02, 0), giro=-8, cab=(0, 0, 4 * math.sin(t * 2.4)), cejas=(.8, 0), L=None, R=None, palma=(None, None), cierra=(.3, .3)); av.update(cab=(0, 0, 3 * math.sin(t * 1.7)))
        P.pon(**no); E.pon(**el); A.pon(**av); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        d['hueco'] = [V((HX + x, YP, HZ + z)) for x in (-.43, .43) for z in (-.46, .46)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
