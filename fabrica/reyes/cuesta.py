"""Reel de Voltio (7/1): bajando se recarga; subiendo, empuja el duende. Uso: cuesta.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.0
LINEAS = [('noelw', 0.09, 1.33, 0.5), ('elfol', 16.07, 16.79, 5.3), ('noelw', 1.91, 3.39, 7.1), ('noelw', 4.05, 4.77, 15.6), ('noelq', 9.47, 12.1, 21.1)]
PL = [('A', 0, 3.0), ('B', 3.0, 4.8), ('C', 4.8, 6.8), ('D', 6.8, 9.2), ('E', 9.2, 12.8), ('F', 12.8, 15.2), ('G', 15.2, 17.0), ('H', 17.0, 20.8), ('I', 20.8, 27.0)]
PEN = math.radians(15)
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_cuesta.json')); K = tejado(); globals().update(vars(K)); PA.parent = TR; VO.parent = TR; ver(arbol(TZ), False)
    # fuera el tejado: una ladera nevada que baja hacia la derecha, con abetos y huellas
    for o in N.C.objects:
        if o.name.split('.')[0] in ('tej', 'mur', 'murn', 'chi', 'chi2', 'chin', 'monton', 'sacom', 'cuerda', 'reg', 'rgl') and o.parent is None: o.hide_render = True
    AL = lambda x: -x * math.tan(PEN); LA = caja('ladera', (0, 0, -.5), (60, 9, 1), nie, None, 0); LA.location = (0, 0, -.5 / math.cos(PEN)); LA.rotation_euler = (0, PEN, 0); pi_ = mat('pinol', (.015, .10, .05), .8, bump=.5, esc=20); AB = []
    for i in range(9):
        g = vacio('abeto'); AB.append(g); h = 1 + .35 * ((i * .37) % 1); cil('ta', (0, 0, -.3), (0, 0, .3 * h), .06, mat('troncol', (.12, .06, .03), .9), g)
        for j in range(4): cil('ab', (0, 0, h * (.22 + .32 * j)), (0, 0, h * (.72 + .32 * j)), (.46 - .09 * j) * h, pi_, g, .02, 18); cil('abn', (0, 0, h * (.50 + .32 * j)), (0, 0, h * (.735 + .32 * j)), (.225 - .045 * j) * h, nie, g, .01, 18)
    base = {n: (bpy.data.objects[n].location.copy()) for n in ('Llun', 'Lfri', 'Lcal')}; TC = vacio('tazac'); torno('tzc', [(.001, 0), (.040, .002), (.044, .09), (.038, .088), (.034, .012), (.001, .010)], bla, TC, 28); aro('tzc3', (.055, 0, .045), .024, .007, bla, TC, (math.pi / 2, 0, 0), 20); cil('tzc2', (0, 0, .07), (0, 0, .074), .038, mat('cacaoc', (.13, .05, .02), .4), TC); PL_ = [esf('polvon', (0, 0, 0), 1, nie, None, 12) for _ in range(30)]; SU = [esf('sud', (0, 0, 0), (.012, .010, .018), mat('sudor', (.55, .80, 1), .08, coat=1, em=.25), None, 12) for _ in range(6)]
    P2 = V(PA.location); VO0 = V(VO.location)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelw', 'noelq'), ('elfol',))); u = lambda x, y: suave(t, x, y); ver(P.todo + E.todo, True)
        # recorrido: la cámara va con el trineo, así que se mueven la ladera, los abetos y el polvo
        k = int(t / .95) if pl == 'H' else 0; sube = pl in 'E' or pl == 'H' and k % 2 == 0; vel = {'A': 4.2, 'B': 4.2, 'E': -.55}.get(pl, 0) if pl != 'H' else (-1.6 if k % 2 == 0 else 6.5); av_ = T * vel
        for i, g in enumerate(AB): x = ((i * 1.7 - av_ + 7.6) % 15.3) - 7.6; y = 1.7 + 1.5 * ((i * .61) % 1); g.location = (x, y, AL(x))
        s = -1 if sube else 1; TR.location = (0, 0, .03); TR.rotation_euler = (0, PEN, 0) if s > 0 else (0, -PEN, math.pi); TR.location.z += .012 * abs(math.sin(T * 19)) * (vel > 2); bpy.context.view_layer.update(); M = Matrix.Translation(TR.location) @ Euler(TR.rotation_euler).to_matrix().to_4x4(); W = lambda x, y, z: M @ V((x, y if s > 0 else -y, z))
        nieva(T, -9 if pl in 'AEHI' else -.35); emision(led, 6); c0 = 41; car = {'A': 41, 'B': 41 + (t > .9), 'C': 42, 'D': 42, 'E': 42, 'F': 42, 'G': 42, 'H': 42 + (k + 1) // 2, 'I': 44}[pl]; X1.data.body = 'Recargando' if vel > 2 else 'Trineo'; X2.data.body = f'{car} %'; X2.data.size = .092; X3.data.body = '+1 %' if pl == 'B' and t > .9 else ''; X3.data.size = .050; X3.location.z = -.085; X4.data.body = ''; barra(car / 100); PA.location = (.60, -.10, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14)); LP.data.energy = 0; ver(arbol(PA), not sube); ver([BR, bpy.data.objects['ba0']], not sube); ver(arbol(TC), pl == 'E')
        X0 = -.05; q = W(X0, .0, .12); no = dict(loc=q, giro=6, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=W(.46, -.20, .92), R=W(.24, -.22, .90), palma=((-.4, 0, -1), (.4, 0, -1)), cierra=(.8, .8)); el = dict(loc=(1.05, -.42, AL(1.05)), giro=-30, boca=be, parp=max(.06, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2))
        for i, o in enumerate(PL_): f = (T * 2.2 + i / 30) % 1; on = vel > 2; ver([o], on); o.location = (-.9 - 1.5 * f + .2 * math.sin(i * 7), -.4 + .8 * ((i * .37) % 1), AL(-.9 - 1.5 * f) + .06 + .5 * f * ((i * .61) % 1)); r_ = .03 + .10 * f * (1 - f) * 2; o.scale = (r_, r_, r_)
        sud = pl in 'EF' or pl == 'H' and sube
        if pl == 'A':    # bajando, se recarga
            camara((.0, -3.85 + .2 * u(0, 3), 1.40), (.0, .1, 1.0), 52); no.update(cab=(-2, -10, 4 * math.sin(t * 5) * (bn > .1)), cejas=(1, 0), parp=.1); el.update(loc=W(-.62, -.04, .20), giro=8, incl=-6, cab=(-6, 6, 4 * math.sin(T * 11)), cejas=(1.2, -.4), parp=.02, boca=.6, L=W(-.48, -.20, 1.28), R=W(-.80, -.20, 1.28), palma=((-1, 0, .2), (1, 0, .2)), cierra=(.05, .05))
        elif pl == 'B':  # +1 %
            camara((.80, -1.55 + .12 * u(0, 1.8), .98), (.84, .0, .84), 43); ver(E.todo, False); no.update(cab=(6, 30, 0), ojos=(8, -4), cejas=(1, 0), L=W(.30, -.24, .74), R=W(.16, -.24, .74))
        elif pl == 'C':  # ¿y subiendo?
            camara((.98, -2.05 + .1 * u(0, 2), .98), (.98, .0, .72), 47); el.update(giro=-24, cab=(-4, -10, 4 * math.sin(t * 5) * (be > .1)), cejas=(.8, -.2), L=(1.26, -.66, .56), palma=((0, -.3, 1), None), cierra=(.2, .3))
        elif pl == 'D':  # subiendo, empujas tú
            camara((-.04, -2.10 + .1 * u(0, 2), 1.42), (-.02, .0, 1.22), 47); ver(E.todo, False); no.update(cab=(3, 24, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.5, -.1), parp=.30, L=W(.34, -.46, 1.06), palma=((-.6, -.2, -.6), (.4, 0, -1)), cierra=(.6 - .4 * abs(math.sin(t * 5)), .8))
        elif pl == 'E':  # cuesta arriba
            camara((.48, -4.15 + .2 * u(0, 3.4), 1.30), (.48, .1, .82), 53); h = W(.26, -.30, 1.0); no.update(giro=0, cab=(2, -14 * u(.3, .6) + 34 * u(1.9, 2.3), 0), cejas=(.6, 0), parp=.34, L=None, R=V((-.20, -.36, 1.02 + .10 * u(.8, 1.2) * (1 - u(1.7, 2.0)))), palma=(None, (1, 0, 0)), cierra=(.3, .7)); TC.location = V((-.20, -.36, 1.02 + .10 * u(.8, 1.2) * (1 - u(1.7, 2.0)))) + V((.05, -.05, .02)); x = 1.42; re_ = math.sin(T * 9); el.update(loc=(x, .0, AL(x)), giro=-82, incl=30, paso=T * 8, cab=(-12, 0, 6 * re_), L=(1.02, -.16, AL(1.0) + .86), R=(1.02, .16, AL(1.0) + .86), palma=((-1, 0, 0), (-1, 0, 0)), cierra=(.1, .1), cejas=(-.2, 1), parp=.5, boca=.3 + .2 * abs(re_))
        elif pl == 'F':  # arriba, sin aliento
            camara((.86, -2.35 + .1 * u(0, 2), 1.02), (.86, .0, .66), 49); r_ = math.sin(T * 7); el.update(loc=(.92, -.34, AL(.92) - .20), giro=-10, incl=12 + 4 * r_, lad=6, cab=(4 + 8 * (1 - u(1.4, 1.7)), -26 * u(1.4, 1.7), 8), boca=.35 + .3 * r_, cejas=(.9, -.8), parp=.4, L=(1.16, -.62, .24), R=(.72, -.64, .30), palma=((0, 0, -1),) * 2, cierra=(.1, .1))
        elif pl == 'G':  # otra vez
            camara((-.04, -1.95 + .12 * u(0, 1.6), 1.42), (-.02, .0, 1.24), 46); ver(E.todo, False); no.update(cab=(0, 20 - 20 * u(1.0, 1.3), 4 * math.sin(t * 6) * (bn > .1)), cejas=(1.1, -.1), parp=.1, boca=max(bn, .3 * u(1.0, 1.2)))
        elif pl == 'H':  # sube, baja, sube, baja
            camara((.40, -4.15, 1.34), (.40, .1, .86), 53); x = 1.42
            if sube: el.update(loc=(x, .0, AL(x)), giro=-82, incl=34 + 4 * k, paso=T * 15, cab=(-12, 0, 8 * math.sin(T * 14)), L=(1.02, -.16, AL(1.0) + .86), R=(1.02, .16, AL(1.0) + .86), palma=((-1, 0, 0), (-1, 0, 0)), cierra=(.1, .1), cejas=(-.2, 1), parp=.6, boca=.5); no.update(giro=0, cab=(0, -10, 0), L=None, R=None, cejas=(.8, 0), palma=(None, None), cierra=(.3, .3))
            else: no.update(cab=(-6, -8, 0), cejas=(1.2, 0), parp=.04, boca=.6); el.update(loc=W(-.62, -.04, .20), giro=8, cab=(10, 0, 10 * math.sin(T * 9)), cejas=(.4, -.9), parp=.8, L=None, R=None)
        else:            # todo para tu eléctrico
            camara((.44, -4.05 + .20 * u(0, 6), 1.36), (.44, .1, .88), 53); no.update(cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), giro=2, cejas=(.8, -.1)); el.update(loc=(1.12, -.44, AL(1.12)), giro=-16, incl=6 + 3 * math.sin(T * 6), cab=(4, -10, 0), cejas=(.8, -.8), parp=.42, boca=.25 + .2 * math.sin(T * 6))
        P.pon(**no); E.pon(**el); bpy.context.view_layer.update()
        for i, o in enumerate(SU): f = (T * 1.3 + i / 6) % 1; q = E.c.matrix_world @ V((.24 * math.cos(i * 2.1) * (1 + .7 * f), -.10, .24 + .22 * f - .55 * f * f)); ver([o], sud); o.location = q
        return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
