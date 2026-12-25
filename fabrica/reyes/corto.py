"""Reel de Voltio (29/12): al cable del cargador le falta un palmo. Uso: corto.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noeli', 0.01, 1.7, 0.4), ('noeli', 2.43, 3.0, 3.6), ('elfoh', 3.92, 5.79, 5.65), ('noeli', 3.6, 4.59, 8.0), ('elfoh', 6.43, 7.4, 11.1), ('noeli', 5.1, 5.8, 12.9), ('renoh', 3.26, 4.31, 14.9), ('renoh', 4.9, 6.04, 18.1), ('noeli', 6.59, 9.14, 20.4)]
PL = [('A', 0, 3.1), ('B', 3.1, 5.4), ('C', 5.4, 7.8), ('D', 7.8, 9.6), ('E', 9.6, 12.5), ('F', 12.5, 14.5), ('G', 14.5, 16.4), ('H', 16.4, 20.1), ('I', 20.1, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=2); ENV = json.load(open(AQUI + '/bocas_corto.json')); K = tejado(); globals().update(vars(K))
    # el trineo se puede girar entero; la toma va en la punta, con un aro verde
    lv = mat('ledv', (.12, 1, .35), .4, em=6)
    TO = vacio('toma', None, (0, 0, 0)); cil('to1', (0, 0, 0), (0, -.018, 0), .062, neg, TO); aro('to2', (0, -.020, 0), .062, .009, lv, TO, (math.pi / 2, 0, 0), 32); [cil('to3', (x, -.017, z), (x, -.021, z), .010, mat('gris', (.55, .55, .55), .4), TO, seg=10) for x, z in ((-.02, .015), (.02, .015), (0, -.02))]
    SAC = [o for o in N.C.objects if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl')]
    # cargador de casa; debajo, el trozo de tejado que sale con él
    CG = vacio('carg'); caja('cg1', (0, 0, .62), (.30, .18, 1.24), bla, CG, .05); caja('cg2', (0, -.093, .98), (.22, .010, .28), neg, CG, .02); aro('cg3', (0, -.10, .52), .055, .010, lv, CG, (math.pi / 2, 0, 0), 30); rotulo('CASA', .052, (0, -.102, 1.05), CG, tw); C2 = rotulo('Listo', .040, (0, -.102, .95), CG, mat('cgv', (.3, 1, .45), .5, em=3)); caja('cgn', (0, 0, 1.27), (.34, .22, .07), nie, CG, .03)
    TI = fundir('tierra', [((x, y, z), (.13, .12, .10)) for x, y, z in ((-.10, 0, -.02), (.10, .02, -.02), (0, 0, -.07), (-.05, -.04, -.14), (.06, .02, -.13))], mat('ladr', (0, 0, 0)), CG, .012, 5, .012, 14); [cil('raiz', (x, 0, -.10), (x * 1.7, .02, -.30), .008, neg, CG, .003, 8) for x in (-.10, .0, .09)]
    HOY = fundir('hoyo', [((.10 * math.cos(a), .09 * math.sin(a), .0), (.08, .07, .04)) for a in np.linspace(0, 6.28, 9)[:-1]], mat('hoyom', (.10, .06, .04), .95), None, .012, 4)
    CV = vacio('clav'); cil('c1', (0, 0, 0), (-.13, 0, 0), .034, neg, CV); cil('c2', (.03, 0, 0), (0, 0, 0), .046, neg, CV); aro('c3', (.03, 0, 0), .044, .006, lv, CV, (0, math.pi / 2, 0), 24); CB = Tubo('cable', neg, 60, 12)
    caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0)
    # raya roja con lo que falta
    rj = mat('falta', (1, .12, .08), .5, em=5); FA = vacio('falta'); caja('f1', (0, 0, 0), (1, .006, .010), rj, FA, 0); F1 = [caja('f2', (x, 0, 0), (.010, .006, .07), rj, FA, 0) for x in (-.5, .5)]

    def cable(a, b, tenso, lado):
        a, b = V(a), V(b); m = [a.lerp(b, k) for k in (.25, .5, .75)]; ca = (1 - tenso)
        CB.pon([a, m[0] + V((0, -.05 * ca, -.42 * ca * (a.z > .3))), V((m[1].x, m[1].y - .10 * ca, mez(m[1].z, .04, ca))), m[2] + V((0, -.05 * ca, -.40 * ca * (b.z > .3))), b - V((.13 * lado, 0, 0)), b], [.014])

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, br = (boca_de(ENV.get(k, []), T) for k in ('noeli', 'elfoh', 'renoh')); s_ = 1 if T < 9.6 else -1   # s_: hacia dónde queda la toma
        nieva(T, None if pl in 'AEHI' else -.1); emision(led, 6); X1.data.body = 'Batería'; X2.data.body = '2 %' if T < 18.0 else 'Cargando'; X2.data.size = .078 if T < 18.0 else .062; X3.data.body = 'Sin conectar' if T < 18.0 else 'Por fin'; X4.data.body = ''; barra(.02 if T < 18 else .03 + .02 * suave(T, 18, 26))
        ver(P.todo + E.todo + R.todo, True); ver([TI] + [o for o in arbol(CG) if o.name.startswith('raiz')] + [HOY], T >= 16.4); ver(arbol(FA), False)
        dx = .10 * s_; TR.scale.x = s_; TR.location.x = dx; ver(SAC, False); to = V((dx + s_ * .60, -.455, .52)); TO.location = to; PA.location = (dx + s_ * .52, .10, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14 * s_)); VO.location.x = dx + s_ * .40; LP.location = PA.location + V((-.12 * s_, -.30, .05)); LP.data.energy = 1.2
        cg = V((-1.12 * s_, -.52, 0)); CG.rotation_euler = (0, 0, 0); HOY.location = cg
        el = dict(loc=(-.42 * s_, .02, .10), giro=8 * s_, boca=be, parp=max(.06, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(-.42 * s_ + .14, -.26, .78), R=(-.42 * s_ - .14, -.26, .78)); re = dict(loc=(.12 * s_, .14, .14), giro=4 * s_, boca=br, parp=max(.42, parpadeo(T, .7)), incl=1.1 * math.sin(T * 1.4), L=(.12 * s_ + .22, -.12, .82), R=(.12 * s_ - .22, -.12, .82), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.5, .5))
        ma = 'L' if s_ > 0 else 'R'; ot = 'R' if s_ > 0 else 'L'; px = -.12 * s_; pu = V((.22 * s_, -.98, .74)); no = dict(loc=(px, -.78, 0), giro=10 * s_, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); te = 1.; pal = lambda p: (p, None) if s_ > 0 else (None, p)
        no[ma] = pu; no[ot] = V((px - .24 * s_, -1.02, .82)); no['palma'] = pal((0, 0, -1)); no['cierra'] = (.75, .3) if s_ > 0 else (.3, .75)
        if pl == 'A':    # lo enchufo y nos vamos
            u = suave(t, 1.3, 2.6); camara((-.14, -4.35 + .20 * suave(t, 0, 3), 1.44), (-.14, .1, .92), 53); px = mez(-.62, -.12, u); pu = V((px + .28, -1.02, .78)).lerp(pu, u); no.update(loc=(px, -.78, 0), giro=mez(-6, 34, suave(t, 1.1, 1.5)) - 20 * suave(t, 2.5, 2.8), paso=(t - 1.3) * 9 if 1.3 < t < 2.5 else None, L=pu, R=(px - .24, -1.02, .82), cejas=(.5, 0), cab=(0, 8, 0)); te = .75 * u + .25 * suave(t, 2.5, 2.7)
        elif pl == 'B':  # no llega
            w = math.sin(t * 15) * suave(t, .9, 1.0) * (1 - suave(t, 1.7, 1.9)); camara((.24, -3.0 + .12 * suave(t, 0, 2.2), 1.22), (.24, -.3, .92), 48); pu = pu + V((.012 * w, 0, 0)); no.update(L=pu, cab=(6 * (1 - suave(t, .4, .6)) + 3 * w, 26, 0), ojos=(6, -6), cejas=(-.2 + .8 * suave(t, .4, .6), .3), parp=.2); ver(arbol(FA), t > .7 and (t * 4) % 1 < .75)
        elif pl == 'C':  # la toma está al otro lado
            camara((-.42, -1.62 + .06 * suave(t, 0, 2.2), 1.36), (-.42, .02, 1.20), 42); el.update(cab=(0, 6, 5 * math.sin(t * 5) * (be > .1)), cejas=(1, -.2), L=(-.18, -.34, .98), palma=((0, 0, 1), None), cierra=(.2, .3)); ver(P.todo + R.todo + arbol(CV) + [CB.o], False)
        elif pl == 'D':  # pues le doy la vuelta
            camara((-.12, -2.12 + .08 * suave(t, 0, 1.8), 1.42), (-.13, -.5, 1.24), 42); no.update(giro=2, cab=(0, 0, 4 * math.sin(t * 4) * (bn > .1)), cejas=(.8, -.1), parp=.24)
        elif pl == 'E':  # al otro lado… y tampoco
            camara((.24, -4.2, 1.44), (.24, .1, .92), 53); q = suave(t, 0, .35); te = 1; w = math.sin(t * 15) * (.4 < t < 1.2); pu = pu + V((.012 * w, 0, 0)); no.update(cab=(6 * (1 - suave(t, 1.9, 2.1)) + 2 * w, -26 * (1 - suave(t, 1.9, 2.1)), 0), cejas=(-.3, .5), parp=.26); no[ma] = pu; el.update(cab=(0, -10, 0), cejas=(.4, -.3)); re.update(cab=(0, -8, 0)); ver(arbol(FA), .5 < t and (t * 4) % 1 < .75)
        elif pl == 'F':  # por un palmo
            w = math.sin(t * 19) * (t > .9); camara((-.06, -2.75 + .12 * suave(t, 0, 2), 1.24), (-.06, -.5, 1.02), 46); pu = pu + V((-.02 - .015 * abs(w), 0, 0)); no[ma] = pu; no.update(incl=3, lad=-4 * suave(t, .8, 1.0), cab=(2, -14, 5 * w), cejas=(-.7, 1), parp=.40); ver(arbol(FA), (t * 4) % 1 < .75)
        elif pl == 'G':  # ya tiro yo
            camara((-.12, -1.78 + .10 * suave(t, 0, 1.8), 1.54), (-.12, .1, 1.42), 42); g_ = suave(t, .1, .3); re.update(cab=(0, 14 * (1 - g_) - 16 * suave(t, 1.2, 1.4), 0), cejas=(.6 * g_ - .5 * suave(t, 1.2, 1.4), .8 * suave(t, 1.2, 1.4)), parp=.32); ver(P.todo + E.todo + arbol(CV) + [CB.o], False)
        elif pl == 'H':  # el reno trae el cargador entero, de cuajo
            u = suave(t, .15, 1.15); x = mez(.95, .02, u); go_ = math.exp(-6 * max(0, t - 1.35)) * (t > 1.35); ca = suave(t, 1.15, 1.35); camara((.10, -4.15 + .15 * suave(t, 0, 3), 1.44 + .03 * go_ * math.sin(t * 60)), (.10, .1, .92), 53); cg = V((x - .30, -.98 - .02, mez(.42, .28, ca))); CG.rotation_euler = (0, math.radians(-7 * (1 - ca)), 0)
            re.update(loc=(x + .02, -.72, 0), giro=mez(-40, -8, suave(t, 1.0, 1.3)), paso=t * 10 if .15 < t < 1.15 else None, L=cg + V((.17, -.02, .52)), R=cg + V((-.15, -.10, .34)), palma=((-1, 0, 0), (1, 0, .3)), cierra=(.3, .3), cab=(0, 6, 0), cejas=(.6, -.1), parp=.40); pu = to + V((0, -.05, 0)); te = 0; q_ = suave(t, 1.2, 1.5); no.update(loc=(.62, -.74, 0), giro=-22, cab=(4, -16, 0), cejas=(1.4 * q_, -.5), parp=.04, L=(.76, -1.02, .82), R=(.40, -1.04, .80), palma=(None, None), cierra=(.3, .3)); el.update(loc=(.30, .06, .12), L=(.44, -.22, 1.06), R=(.16, -.22, 1.06), palma=((0, -1, 0),) * 2, cierra=(.05, .05), cejas=(1.4, -.7), parp=0, cab=(0, -20, 0))
        else:            # un cable más largo, en la web
            camara((.10, -4.10 + .20 * suave(t, 0, 6), 1.44), (.10, .1, .92), 53); cg = V((-.28, -1.0, .28)); re.update(loc=(.04, -.72, 0), giro=-8, L=cg + V((.17, -.02, .52)), R=cg + V((-.15, -.10, .34)), palma=((-1, 0, 0), (1, 0, .3)), cierra=(.3, .3), cab=(0, 5 * math.sin(t * 1.4), 0), cejas=(.4, 0)); pu = to + V((0, -.05, 0)); te = 0; no.update(loc=(.62, -.74, 0), giro=-10, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, 0), L=(.88, -1.04, .98 + .03 * math.sin(t * 5)), R=(.42, -1.04, .80), palma=((0, -1, .1), None), cierra=(.15, .3)); el.update(loc=(.30, .06, .12), cab=(0, 0, 5 * math.sin(t * 2.4)), cejas=(.8, 0), L=(.44, -.22, .80), R=(.16, -.22, .80))
        if pl in 'HI': ver(E.todo, False)
        CG.location = cg; en = pl in 'HI'; h = V(pu); CV.location = h + (V((.05 * s_, -.02, .03)) if not en else V((0, -.02, 0))); CV.rotation_euler = (0, 0, (0 if s_ > 0 else math.pi) if not en else math.pi / 2); ba_ = CV.location - V((.13 * s_, 0, 0)) if not en else CV.location + V((0, -.13, 0))
        if en: q = cg + V((-.10, -.10, .40)); CB.pon([q, q + V((-.16, -.05, -.20)), (q.x - .20, q.y - .06, .05), (-.70, -.98, .03), (-.78, -.80, .10), ba_ + V((-.03, -.10, -.10)), ba_], [.014])
        else: cable(cg + V((.0, -.10, .42)), ba_, te, s_)
        FA.location = ((CV.location.x + to.x) / 2 + .02 * s_, -1.0, .90); w_ = abs(to.x - CV.location.x) - .04; FA.children[0].scale.x = w_; F1[0].location.x = -w_ / 2; F1[1].location.x = w_ / 2
        P.pon(**no); E.pon(**el); R.pon(**re); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['falta'] = [V((x, -1.0, z)) for x in (CV.location.x, TO.location.x) for z in (.86, .94)]; d['toma'] = [TO.matrix_world @ V((x, -.02, z)) for x in (-.09, .09) for z in (-.09, .09)]; d['carg'] = [CG.matrix_world @ V((x, -.1, z)) for x in (-.16, .16) for z in (0, 1.3)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
