"""Reel de Voltio (31/12): el que no bebe en Nochevieja acaba llevando a todos. Uso: llevas.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('elfoi', 4.53, 5.7, 0.4), ('noell', 10.25, 11.93, 2.2), ('elfoi', 6.2, 7.51, 11.35), ('noell', 12.86, 13.25, 13.6), ('noell', 14.56, 15.89, 14.6), ('noell', 16.59, 19.57, 20.3)]
PL = [('A', 0, 2.0), ('B', 2.0, 4.6), ('C', 4.6, 11.2), ('D', 11.2, 13.0), ('E', 13.0, 14.4), ('F', 14.4, 17.2), ('G', 17.2, 20.0), ('H', 20.0, 26.5)]
SUBE = [4.75, 6.05, 7.35, 8.65, 9.95]   # se van subiendo: duende, reno, pavo, Melchor y el robot
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.55, .03, .05), (.80, .02, .02), brilla=1.4); A = Pavo(); M = Rey('melchor', (.78, .50, .37), (.80, .78, .74), (.16, .045, .30), (.42, .02, .06), gema=(.75, .02, .06)); B = Robot(); ENV = json.load(open(AQUI + '/bocas_llevas.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); ver([BR, bpy.data.objects['ba0']], False)
    for o in arbol(A.di): o.hide_render = True
    # gorros de cono, matasuegras, collares y confeti
    cc = [mat(f'fies{i}', c, .4, coat=.5) for i, c in enumerate(((.95, .10, .30), (.10, .55, .95), (1, .72, .08), (.20, .75, .30), (.75, .30, .95)))]; GO = {}
    for r, k, z, x in ((E, 1, .335, .03), (R, 2, .27, 0), (A, 0, .085, 0), (M, 3, .33, .05), (P, 2, .37, -.05)): GO[r] = [cil('cono', (x, 0, z), (x, .02, z + .24), .075, cc[k], r.c, .004, 24), esf('conob', (x, .02, z + .25), (.028,) * 3, bla, r.c, 14)] + [aro('conoa', (x, .003 + .02 * q, z + .24 * q), .075 * (1 - q) + .003, .006, bla, r.c, seg=24) for q in (.25, .55)]
    COL = [(aro('collar', (0, -.03, .50), .175, .020, cc[k], r.t, (.18, 0, 0), 30)) for r, k in ((E, 4), (M, 2), (R, 1))]
    for r, o in zip((E, M, R), COL): GO[r].append(o)
    for r in GO: r.todo += GO[r]
    ver(arbol(VO), False)
    CF = []; r_ = np.random.default_rng(4)
    for i in range(70): CF.append((caja('conf', (0, 0, 0), (.022, .002, .014), cc[i % 5], None, 0), *r_.random(4)))
    # móvil del duende y cables de todos hacia el salpicadero
    MV = vacio('movil'); caja('m1', (0, 0, 0), (.088, .012, .176), neg, MV, .012); caja('m2', (0, -.0066, 0), (.078, .001, .160), mat('mfon', (.015, .03, .07), .2, em=1.0, coat=.8), MV, .006); rj = mat('mroj', (1, .12, .08), .5, em=4); caja('m3', (-.004, -.0072, .052), (.040, .001, .020), rj, MV, 0); caja('m4', (.019, -.0072, .052), (.005, .001, .010), rj, MV, 0); rotulo('1 %', .022, (0, -.0076, .020), MV, rj)
    FU = []
    for j, (x, y, z, c) in enumerate(((-1.7, 9, 4.3, (1, .35, .15)), (1.0, 9, 5.0, (.25, .9, 1)), (2.3, 9, 3.9, (1, .8, .2)), (-.4, 9, 3.7, (1, .25, .8)))):
        m_ = mat(f'fuego{j}', c, .5, em=14); e = vacio('fue', None, (x, y, z)); FU.append(e); q_ = np.random.default_rng(j)
        for a in range(16):
            for q in (1, .62): d = V((math.cos(a * math.pi / 8 + q), 0, math.sin(a * math.pi / 8 + q))); cil('ch', d * q * .75, d * q, .016, m_, e, .004, 6)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (boca_de(ENV.get(k, []), T) for k in ('noell', 'elfoi')); n_ = sum(T >= s for s in SUBE) if T < 20 else 5
        nieva(T, None if pl in 'ACGH' else -.2); emision(led, 6); LP.data.energy = .4; LP.location = (.7, -.4, 1.2); X1.data.body = 'Plazas: 1'; X2.data.body = f'{1 + n_ if T > 4.7 else 1} dentro'; X2.data.size = .062; X3.data.body = 'Buen viaje' if n_ < 2 else 'No cabe nadie más'; X4.data.body = ''; PA.location = (.74, -.10, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14))
        hu = .035 * max(0, n_ - 1); zas = max([math.exp(-6 * (T - s - .28)) * math.sin((T - s - .28) * 22) for s in SUBE if T > s + .28] or [0]); dz = -.05 * zas * (pl == 'C'); inc = math.radians(1.2 * n_ * (pl in 'CEFGH')); TR.location = (0, 0, dz); TR.rotation_euler = (0, 0, 0)
        for o in FU: ver(arbol(o), pl in 'AC' and T < 11.2)
        for j, e in enumerate(FU): e.scale = (max(.01, 1.15 * suave((T + .25 * j) % 1.3, 0, .5)),) * 3
        g0 = lambda x, y, z: V((x, y, z + dz)); no = dict(loc=g0(-.06, -.02, .14), giro=4, boca=bn, parp=max(.18, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=g0(.18, -.34, .86), R=g0(-.26, -.34, .86)); ver(P.todo, True); ver(GO[P], False)
        w = math.sin(T * 5); en = lambda i: suave(T, SUBE[i], SUBE[i] + .28) if T < 20 else 1.
        # sitio final de cada uno, y caen desde arriba
        ca = lambda i, p: g0(*p) + V((0, 0, 1.5 * (1 - en(i)) ** 1.0))
        el = dict(loc=ca(0, (.48, .02, .22)), giro=-10, boca=be, parp=max(.16, parpadeo(T, .4)), incl=1.5 * w, lad=2 * w); p = el['loc']; el.update(L=p + V((.18, -.26, .84)), R=p + V((-.12, -.30, .66)), palma=((0, -1, 0), None), cierra=(.1, .3), cab=(0, 10, 6 * w), cejas=(.6, 0))
        re = dict(loc=ca(1, (-.58, .10, .16)), giro=14, parp=.46, incl=1.5 * w, lad=-2 * w); p = re['loc']; re.update(L=p + V((.20, -.26, .74)), R=p + V((-.22, -.24, .98)), palma=(None, (0, -1, 0)), cierra=(.4, .3), cab=(0, 0, -7 * w), cejas=(.4, 0), boca=.25 * abs(math.sin(T * 6)) * (pl in 'CG'))
        me = dict(loc=ca(3, (.16, .42, .38)), giro=0, parp=.40, lad=2 * w); p = me['loc']; me.update(L=p + V((.24, -.18, 1.02)), R=p + V((-.22, -.22, .70)), palma=((0, -1, 0), None), cierra=(.1, .3), cab=(0, 0, 6 * w), cejas=(.7, 0), boca=.25 * abs(math.sin(T * 5 + 1)) * (pl in 'CG'))
        av = dict(loc=ca(2, (-.34, .40, .86)), giro=8, parp=.40, cola=.35, cab=(0, 0, 8 * w), alas=((30 + 20 * w, 30), (30 - 20 * w, 30)), cejas=(.4, 0), boca=.4 * abs(math.sin(T * 6 + 2)) * (pl in 'CG'))
        ro = ca(4, (-.05, -.03, 1.52)); vi = [E, R, A, M]; [ver(r.todo, pl != 'A' and i < n_ and T >= SUBE[i]) for i, r in enumerate(vi)]; ver(arbol(A.di), False); ver(B.todo, n_ >= 5); mo = None
        if pl == 'A':    # ¿me llevas a casa?
            camara((.10, -3.75 + .2 * suave(t, 0, 2), 1.42), (.10, .1, .98), 52); ver(E.todo, True); el.update(loc=(.52, -.72, 0), giro=-26, L=(.62, -1.02, .82), R=(.34, -1.04, .78), palma=((-1, 0, .4), (1, 0, .4)), cierra=(.2, .2), cab=(-4, -20, 8), cejas=(1, -.5), lad=0); no.update(cab=(4, 26, 0), cejas=(.4, 0))
        elif pl == 'B':  # yo os llevo, que no bebo
            camara((-.04, -1.52 + .06 * suave(t, 0, 2.6), 1.52), (-.05, .0, 1.36), 42); no.update(giro=2, cab=(-2, 8 * (1 - suave(t, .8, 1)), 4 * math.sin(t * 4) * (bn > .1)), cejas=(.8, 0), parp=.28, L=g0(.16, -.34, 1.10), palma=((0, -.6, .8), None), cierra=(.15, .3)); ver(E.todo, False)
        elif pl == 'C':  # y se van subiendo
            camara((.0, -3.95, 1.52), (.0, .1, 1.12 + .02 * n_), 54); k = min(4, n_ - 1); s_ = SUBE[k]; q = suave(T, s_ + .25, s_ + .4) * (1 - suave(T, s_ + .9, s_ + 1.1)); no.update(cab=(3 * q + 14 * q * (k == 4), (28, -28, -24, 20, 0)[k] * q, (0, 0, 0, 0, 0)[k]), cejas=((.6, .3, .9, 0, -.3)[k], (0, .1, -.3, .4, .5)[k]), parp=(.14, .24, .10, .36, .44)[k])
        elif pl == 'D':  # ¿y me cargas el móvil?
            camara((.44, -1.68 + .06 * suave(t, 0, 1.8), 1.30), (.44, .0, 1.18), 42); h = V((.32, -.34, 1.02)); el.update(giro=-14, lad=0, R=h, palma=((0, -1, 0), (.6, .5, .1)), cierra=(.1, .55), cab=(0, -16, 8), cejas=(1.1, -.4), parp=.12); mo = h + V((.03, -.055, .075)); ver(P.todo + R.todo + A.todo + M.todo + B.todo, False)
        elif pl in 'EF':  # uno: dije que llevaba a uno
            camara((-.04, -1.62 + .10 * suave(T, 13, 17.2), 1.50), (-.05, .0, 1.34), 43); no.update(giro=2, cab=(3, 0, 0), cejas=(-.4, .7), parp=.42 if pl == 'E' else .30, L=g0(.16, -.34, 1.06), palma=((0, -1, .1), None), cierra=(.55 if pl == 'F' else .3, .3))
        elif pl == 'G':  # el robot se pone a bailar encima de él
            camara((.0, -3.75, 1.54), (.0, .1, 1.18), 53); no.update(cab=(3, 0, 2 * math.sin(T * 17)), cejas=(-.2, .5), parp=.46)
        else:
            camara((.0, -3.85 + .15 * suave(t, 0, 6), 1.54), (.0, .1, 1.16), 54); no.update(cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.4, 0), L=g0(.20, -.36, 1.02 + .03 * math.sin(t * 5)), palma=((0, -1, .1), None), cierra=(.15, .3))
        ver(arbol(MV), mo is not None)
        if mo is not None: MV.location = mo; MV.rotation_euler = (math.radians(-6), 0, 0)
        for o, p, q_, r, v in CF:
            f = (T * .30 + v) % 1; z = 2.7 - 2.7 * f; o.location = (-1.2 + 2.4 * p + .06 * math.sin(f * 9 + 9 * r), -.6 + 1.4 * q_, z); o.rotation_euler = (T * 4 * r + p * 6, T * 3 * q_, 0); ver([o], bool(pl in 'CGH' and n_ > 0))
        P.pon(**no); E.pon(**el); R.pon(**re); M.pon(**me); A.pon(**av); on = 1 if pl == 'G' else .0; B.pon(loc=ro, giro=0, on=on, t=T); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R), ('melchor', M)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['todos'] = [V((x, 0, z)) for x in (-.95, .95) for z in (.6, 2.0)]; d['movil'] = [MV.matrix_world @ V((x, -.01, z)) for x in (-.05, .05) for z in (-.09, .09)]; d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
