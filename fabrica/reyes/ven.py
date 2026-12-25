"""Reel de Chollesla (7/1): «mira, viene solo». Y viene. Uso: ven.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelw', 5.19, 6.46, 0.6), ('noelw', 7.31, 7.63, 3.9), ('renom', 2.65, 3.34, 7.6), ('noelw', 7.31, 7.63, 9.6), ('noelw', 8.14, 8.65, 12.8), ('renom', 4.04, 5.67, 14.4), ('noelq', 12.2, 15.43, 20.5)]
PL = [('A', 0, 3.0), ('B', 3.0, 4.8), ('C', 4.8, 7.2), ('D', 7.2, 9.2), ('E', 9.2, 12.4), ('F', 12.4, 14.4), ('G', 14.4, 16.2), ('H', 16.2, 20.2), ('I', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=2); ENV = json.load(open(AQUI + '/bocas_ven.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); PA.parent = TR; VO.parent = TR; ver(arbol(TZ), False)
    for o in N.C.objects:
        if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl') and o.parent is None: o.hide_render = True
    TB = vacio('movil'); caja('m1', (0, 0, 0), (.13, .014, .25), neg, TB, .014); caja('m2', (0, -.008, 0), (.118, .001, .232), mat('pmov', (.02, .05, .11), .2, em=1), TB, .006); aro('g1', (0, -.010, 0), .046, .004, ta, TB, (math.pi / 2, 0, 0), 40); G1 = rotulo('VEN', .036, (0, -.0105, 0), TB, tw); FA = [esf('fa', (.98, y, .62), (.03, .07, .05), mat('faros', (1, .96, .85), .3, em=14), TR, 20) for y in (-.24, .24)]; LF_ = luz('Lfaro', 'AREA', (-2.6, -.8, 1.0), 0, (1, .95, .82), .7, (.2, 0, 1.0))
    # lo que se trae de su paseo: antena, bragas tendidas… y nieve
    EX = vacio('extra', TR); cil('an1', (-.55, 0, .6), (-.62, 0, 1.75), .014, mat('antena', (.6, .6, .62), .3, me=1), EX); [cil('an2', (-.55 - .012 * i - .0, -.30 + .03 * i, 1.15 + .14 * i), (-.55 - .012 * i, .30 - .03 * i, 1.15 + .14 * i), .009, bpy.data.materials['antena'], EX) for i in range(4)]; cu = Tubo('cuerdat', bla, 40, 8); cu.o.parent = EX; cu.pon([(-.60, -.10, 1.5), (-.2, -.30, 1.16), (.25, -.36, 1.12), (.70, -.30, .95)], [.006]); [caja('ropa', (x, -.32, z), (.17, .010, .20), mat(f'ropa{i}', c, .9), EX, .008) for i, (x, z, c) in enumerate(((-.28, 1.06, (.75, .10, .12)), (.0, 1.02, (.92, .92, .90)), (.28, 1.0, (.12, .30, .70))))]; fundir('nt', [((-.3 + .2 * i, 0, .55 + .05 * (i % 2)), (.20, .30, .12)) for i in range(5)], nie, EX, .02, 5)
    PO = [esf('polvon', (0, 0, 0), 1, nie, None, 12) for _ in range(30)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, br = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelw', 'noelq'), ('renom',))); u = lambda x, y: suave(t, x, y)
        nieva(T, -9 if pl in 'ACHI' else -.35); emision(led, 6); X1.data.body = 'Trineo'; X2.data.body = 'YA VOY'; X2.data.size = .076; X3.data.body = ''; X4.data.body = ''; ver([BR, bpy.data.objects['ba0']], False); PA.location = (.56, -.02, 1.02); LP.data.energy = 0; ver(P.todo + R.todo + arbol(TB), True); ver(arbol(EX), T > 16.5); LF_.data.energy = 0; TR.rotation_euler = (0, 0, 0); TR.location = (.25, 1.05, 0); v = 0
        no = dict(loc=(-.42, -.40, 0), giro=18, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); re = dict(loc=(.60, -.36, 0), giro=-24, boca=br, parp=.42, incl=1.0 * math.sin(T * 1.4)); h = V((-.12, -.72, .98)); movil = True
        if pl == 'A':    # mira, viene solo
            camara((.10, -3.40 + .18 * u(0, 3), 1.40), (.10, .1, 1.02), 53); no.update(L=h + V((0, 0, .03 * math.sin(t * 4))), palma=((-1, .2, 0), None), cierra=(.5, .3), cab=(-3, 18, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.9, -.1), parp=.24); re.update(cab=(0, -14, 0), cejas=(-.1, .5))
        elif pl == 'B':  # ven
            h = V((-.10, -.78, 1.02)); camara((-.24, -1.75 + .08 * u(0, 1.6), 1.32), (-.24, -.4, 1.18), 44); ver(R.todo, False); p_ = u(.25, .5) * (1 - u(.7, .9)); no.update(loc=(-.42, -.20, 0), L=h, R=V((-.30, -.80, .92)).lerp(h + V((-.06, -.09, .04)), p_), palma=((-1, .2, 0), (.5, .8, 0)), cierra=(.5, .55), cab=(8, 16, 0), ojos=(4, -5), cejas=(.6, 0), parp=.26)
        elif pl == 'C':  # se va marcha atrás
            camara((.10, -3.40, 1.40), (.10, .1, 1.02), 53); q = max(0, t - .4); TR.location = (.25 - 1.5 * q * q, 1.05, 0); v = -1; g_ = mez(24, -46, u(.5, 1.7)); no.update(L=h, palma=((-1, .2, 0), None), cierra=(.5, .3), cab=(0, g_, 0), giro=mez(18, -8, u(.6, 1.6)), cejas=(1.1, -.3), parp=.06, boca=.25 * u(.8, 1.2)); re.update(cab=(0, mez(-10, -34, u(.6, 1.7)), 0), giro=-40, cejas=(.3, .4))
        elif pl == 'D':  # muy listo
            camara((.58, -2.05 + .1 * u(0, 2), 1.44), (.58, -.1, 1.24), 47); ver(P.todo, False); movil = False; TR.location.x = -9; re.update(giro=-14, cab=(-2, -14, 4 * math.sin(t * 5) * (br > .1)), cejas=(-.2, .6), parp=.46)
        elif pl == 'E':  # ven… (y de lejos, los golpes)
            camara((-.10, -2.35 + .16 * u(0, 3), 1.40), (-.08, -.1, 1.16), 49); TR.location.x = -9; s_ = sum(math.exp(-9 * (T - x)) for x in (10.7, 11.2, 11.75) if T >= x); p_ = max(0, math.sin((t - .1) * 9)) * (t < 1.1); no.update(L=h, R=V((-.34, -.76, .90)).lerp(h + V((-.06, -.09, .04)), p_), palma=((-1, .2, 0), (.5, .8, 0)), cierra=(.5, .55), cab=(6 * (t < 1.3) - 4 * s_, 14 - 44 * u(1.5, 1.8), 0), cejas=(.4, -.3) if t < 1.5 else (1.2, -.6), parp=.2 if t < 1.5 else .04, loc=(-.42, -.40, .03 * s_)); re.update(cab=(0, -20, 0), cejas=(.2, .4) if t < 1.6 else (1, -.2), loc=(.60, -.36, .03 * s_), parp=.42 - .3 * u(1.6, 1.8))
        elif pl == 'F':  # ya viene
            camara((-.36, -1.95 + .1 * u(0, 2), 1.42), (-.34, -.1, 1.20), 46); ver(R.todo, False); TR.location.x = -9; LF_.data.energy = 90 * u(.8, 2.0); no.update(giro=-6, L=h, palma=((-1, .2, 0), None), cierra=(.5, .3), cab=(0, -26 + 30 * u(.2, .4) * (1 - u(1.3, 1.5)), 3 * math.sin(t * 5) * (bn > .1)), cejas=(.8, -.2), parp=.18)
        elif pl == 'G':  # sí. corre
            camara((.58, -2.05 + .1 * u(0, 2), 1.44), (.58, -.1, 1.24), 47); ver(P.todo, False); movil = False; TR.location.x = -9; LF_.data.energy = 90 + 130 * u(0, 1.6); re.update(giro=-14, cab=(-2, -30 + 34 * u(.1, .3) * (1 - u(.7, .9)), 3 * math.sin(t * 6) * (br > .1)), cejas=(1.2, -.5), parp=.06)
        elif pl == 'H':  # los persigue, de un lado a otro
            k = int(t / 2.0); tk = t - 2.0 * k; s = 1 if k == 0 else -1; camara((.0, -4.7, 1.46), (.0, .1, .98), 54); x = s * (-2.6 + 2.6 * tk); no.update(loc=(x + s * .55, -.42, 0), giro=s * 84, paso=T * 19, incl=10, cab=(0, -s * 0, 0), cejas=(1.2, -.7), parp=.02, boca=.6, L=(x + s * .55 + s * .22, -.72 if s > 0 else -.12, .80 + .08 * math.sin(T * 19)), R=(x + s * .55 + s * .22, -.12 if s > 0 else -.72, .80 - .08 * math.sin(T * 19)), palma=((0, 0, 1),) * 2, cierra=(.1, .1)); re.update(loc=(x + s * 1.15, -.12, 0), giro=s * 80, paso=T * 19 + 1, incl=14, cejas=(1.2, -.6), parp=.02, boca=.5); v = s; TR.location = (x - s * .85, .30, .02 * abs(math.sin(T * 23))); TR.rotation_euler = (0, math.radians(-4 * s), 0 if s > 0 else math.pi); movil = False
        else:            # todo para tu Tesla
            camara((.10, -3.55 + .20 * u(0, 6), 1.42), (.10, .1, 1.04), 54); TR.location = (.18, .72, 0); no.update(giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, -.2), R=(-.72, -.72, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); re.update(cab=(2, 0, 4 * math.sin(t * 2.4)), cejas=(-.2, .6), incl=5 + 3 * math.sin(T * 5), boca=.2); movil = False
        ver(arbol(TB), movil); TB.location = h + V((-.03, -.045, .09)); TB.rotation_euler = (math.radians(-6), 0, math.radians(-6))
        for i, o in enumerate(PO): f = (T * 2.2 + i / 30) % 1; ver([o], v != 0); s = 1 if v > 0 else -1; x = TR.location.x - s * (.8 + 1.0 * f); o.location = (x, TR.location.y - .4 + .8 * ((i * .37) % 1), .06 + .5 * f * ((i * .61) % 1)); r_ = .03 + .10 * f * (1 - f) * 2; o.scale = (r_, r_, r_)
        P.pon(**no); R.pon(**re); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('reno', R)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['trineo'] = [TR.matrix_world @ V((x, -.45, z)) for x in (-.95, 1.1) for z in (.0, 1.1)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
