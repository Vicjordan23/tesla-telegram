"""Reel de Chollesla (4/1): el cuñado abre el capó y no hay motor. Uso: robado.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.0
LINEAS = [('renol', 0.01, 1.85, 0.5), ('renol', 2.23, 3.34, 7.3), ('noels', 3.44, 4.68, 9.7), ('renol', 3.89, 5.49, 12.5), ('noelq', 12.2, 15.43, 21.1)]
PL = [('A', 0, 3.0), ('B', 3.0, 4.8), ('C', 4.8, 7.0), ('D', 7.0, 9.4), ('E', 9.4, 11.6), ('F', 11.6, 14.6), ('G', 14.6, 17.0), ('H', 17.0, 20.8), ('I', 20.8, 27.0)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=2); ENV = json.load(open(AQUI + '/bocas_robado.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); TR.location = (-.30, .45, 0); PA.parent = TR; VO.parent = TR; ver(arbol(TZ), False)
    # morro del trineo: un cofre rojo con tapa, y dentro, nada (alfombrilla y una luz)
    MX, MY = .98, .10; CF = vacio('cofre', None, (MX - .16, MY, 0)); al = mat('alfomb', (.035, .037, .042), .95, sheen=.4)
    for c, s in (((0, -.36, .40), (.64, .05, .50)), ((0, .36, .40), (.64, .05, .50)), ((-.32, 0, .40), (.05, .74, .50)), ((.32, 0, .40), (.05, .74, .50))): caja('cof', c, s, rojo, CF, .02)
    caja('cof2', (0, 0, .20), (.62, .70, .04), al, CF, .005); [caja('cof3', c, s, al, CF, 0) for c, s in (((0, -.332, .41), (.58, .006, .44)), ((0, .332, .41), (.58, .006, .44)), ((-.292, 0, .41), (.006, .66, .44)), ((.292, 0, .41), (.006, .66, .44)))]; [cil('patc', (x, y, .0), (x, y, .20), .022, oro, CF) for x in (-.24, .24) for y in (-.28, .28)]; [esf('faro', (x, -.392, .50), (.055, .018, .035), mat('faro', (.9, .96, 1), .2, em=5), CF, 20) for x in (-.20, .20)]
    TP = vacio('tapa', CF, (0, .36, .66)); caja('tap', (0, -.36, .012), (.68, .78, .035), rojo, TP, .015); caja('tap2', (0, -.36, -.008), (.58, .66, .01), al, TP, .003); LC = luz('Lcof', 'POINT', (MX - .16, MY + .22, .56), 0, (.85, .93, 1), .06)
    # lupa del experto y cartel de «se busca»
    LU = vacio('linterna'); cil('l1', (0, 0, 0), (0, 0, -.16), .020, neg, LU); cil('l2', (0, 0, .0), (0, 0, .055), .022, neg, LU, .036); LS = luz('Llin', 'SPOT', (0, 0, 0), 0, (1, .95, .8), .02, None, 40)
    CT = vacio('cartel', None, (MX - .16, MY - .415, .40)); caja('ca', (0, 0, 0), (.44, .008, .56), mat('papelc', (.82, .72, .52), .9), CT, .002); rotulo('SE BUSCA', .066, (0, -.006, .205), CT, neg); mm = mat('acer2', (.35, .36, .40), .4, me=.6); caja('mo', (0, -.010, .0), (.20, .012, .13), mm, CT, .012); [caja('mo2', (-.066 + .044 * i, -.012, .085), (.032, .012, .045), mm, CT, .006) for i in range(4)]; aro('mo3', (.125, -.012, -.01), .035, .010, neg, CT, (math.pi / 2, 0, 0), 24); rotulo('MOTOR', .070, (0, -.006, -.135), CT, bpy.data.materials['ptro']); rotulo('Visto por última vez: nunca', .0215, (0, -.006, -.215), CT, neg)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, br = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noels', 'noelq'), ('renol',))); u = lambda x, y: suave(t, x, y)
        ver(arbol(TR), pl != 'C'); nieva(T, -9 if pl in 'AHI' else (99 if pl == 'C' else -.35)); emision(led, 6); X1.data.body = 'Trineo'; X2.data.body = 'LISTO'; X3.data.body = ''; X4.data.body = ''; barra(.9); PA.location = (.56, -.02, 1.02); LP.data.energy = 0
        ab = suave(T, 3.7, 4.3) if T < 17 else 1 - suave(T, 17.05, 17.35); TP.rotation_euler = (math.radians(-78 * ab), 0, 0); LC.data.energy = 5 * (ab > .2); ver(arbol(CT), T > 17.9); ver(arbol(LU), pl in 'F'); LS.data.energy = 0; ver(P.todo + R.todo, True)
        no = dict(loc=(.02, -.28, 0), giro=26, boca=bn, parp=max(.20, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); re = dict(loc=(1.42, -.20, 0), giro=-40, boca=br, parp=.42, incl=1.0 * math.sin(T * 1.4)); CXX = MX - .16
        if pl == 'A':    # abre, que le miro el motor
            camara((.66, -3.55 + .16 * u(0, 3), 1.36), (.66, .0, 1.02), 53); no.update(cab=(0, 20, 0), cejas=(.4, 0)); re.update(cab=(-3, -16, 4 * math.sin(t * 5) * (br > .1)), cejas=(.4, .4), L=None, R=(1.16, -.50, .86 + .04 * abs(math.sin(t * 4))), palma=(None, (0, 0, -1)), cierra=(.3, .3))
        elif pl == 'B':  # se abre la tapa
            camara((.72, -3.0, 1.52), (.74, .0, .90), 52); no.update(cab=(8, 26, 0), ojos=(4, -6)); re.update(cab=(8, -20, 0), incl=6 * u(1.0, 1.5), cejas=(.5, .3), ojos=(0, -6)); h = V((.44, -.42, .70)).lerp(V((.46, -.36, 1.02)), u(.6, 1.2)); no.update(L=h if t < 1.4 else None, palma=((0, 0, 1), None), cierra=(.2, .3))
        elif pl == 'C':  # desde dentro: dos caras y ningún motor
            camara((CXX, .28, .30), (CXX, -.50, 1.10), 74); no.update(loc=(.46, -.60, 0), giro=152, incl=26, cab=(10, 0, 10), ojos=(0, -4), cejas=(.5, .1), L=None, R=None); re.update(loc=(1.20, -.62, 0), giro=-152, incl=28, cab=(6, 0, -8), ojos=(5 * math.sin(t * 5) * (t < 1.4), -4), cejas=(.4 + .8 * u(1.5, 1.7), .5 - .8 * u(1.5, 1.7)), parp=.40 - .36 * u(1.5, 1.7), L=None, R=None)
        elif pl == 'D':  # ¡te han robado el motor!
            s_ = math.sin(T * 11); camara((1.24, -2.45 + .25 * u(0, .3), 1.40), (1.20, -.1, 1.18), 47); re.update(giro=-14, cab=(-4, -14, 6 * s_ * (br > .1)), cejas=(1.2, -.6), parp=.02, L=(1.62, -.30, 1.36), R=(1.22, -.30, 1.36), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.1, .1)); no.update(cab=(0, 34, 0), cejas=(-.2, .2), parp=.4)
        elif pl == 'E':  # eso es el maletero
            camara((.10, -2.20 + .12 * u(0, 2), 1.42), (.12, -.1, 1.20), 47); no.update(giro=14, cab=(2, 20 * (1 - u(1.6, 1.8)), 4 * math.sin(t * 5) * (bn > .1)), cejas=(-.2, .4), parp=.40, L=(.40, -.50, .86), palma=((0, -.2, 1), None), cierra=(.1, .3))
        elif pl == 'F':  # lo han dejado muy limpio
            camara((.92, -2.75 + .16 * u(0, 3), 1.46), (.92, .0, .96), 50); g_ = u(.1, .6) * (1 - u(1.35, 1.7)); re.update(loc=(1.34, -.40, 0), giro=-70, incl=30 * g_, cab=(16 * g_ - 2, 30 * u(1.5, 1.8), 4 * math.sin(t * 5) * (br > .1)), cejas=(.6, .3), ojos=(0, -6 * g_), parp=.36); h = V((1.06, -.36, .88 + .0 * g_)); re.update(L=None, R=h, palma=(None, (0, 0, -1)), cierra=(.3, .7)); LU.location = h + V((-.02, 0, -.06)); LU.rotation_euler = (math.radians(180), math.radians(-20), 0); no.update(cab=(4, 34, 0), cejas=(-.3, .3), parp=.42)
        elif pl == 'G':  # Papá Noel nos mira
            camara((.04, -1.95 + .30 * u(.2, 2.2), 1.42), (.04, -.1, 1.22), 44); ver(R.todo, False); no.update(giro=4, cab=(2, 24 * (1 - u(.5, .7)), 0), ojos=(0, 0), cejas=(-.3, .1), parp=1 if 1.5 < t < 1.68 else .44)
        elif pl == 'H':  # se busca
            camara((.78, -3.3 + .55 * u(.9, 3.2), 1.30 - .28 * u(.9, 3.2)), (.80, .0, .96 - .24 * u(.9, 3.2)), 52); q = u(.7, 1.0); re.update(loc=(1.46, -.36, 0), giro=-54, L=None, R=(1.16, -.62, .62 + .05 * math.sin(t * 9) * (t < 1.4)) if t < 1.6 else (1.20, -.60, .92), palma=(None, (-.6, 1, 0)), cierra=(.3, .1), cab=(6, 0 + 26 * u(1.7, 2.0), 0), cejas=(-.2, .6), parp=.42); no.update(cab=(4, 26, 5), cejas=(-.4, .1), parp=.48)
        else:            # todo para tu Tesla
            camara((.62, -3.65 + .20 * u(0, 6), 1.38), (.62, .0, 1.0), 53); no.update(loc=(.12, -.52, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, 0), R=(-.18, -.84, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); re.update(giro=-14, cab=(2, 0, 4 * math.sin(t * 2.4)), cejas=(-.2, .6))
        P.pon(**no); R.pon(**re); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('reno', R)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['hueco'] = [V((MX - .16 + x, MY + y, z)) for x in (-.3, .3) for y in (-.3, .3) for z in (.22, .62)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
