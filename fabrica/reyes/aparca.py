"""Reel de Chollesla (8/1): aparca solo, al milímetro. Uso: aparca.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelx', 11.16, 12.82, 0.6), ('noelx', 13.53, 14.31, 9.0), ('elfom', 6.16, 7.31, 11.2), ('noelx', 15.12, 15.77, 14.9), ('noelq', 12.2, 15.43, 20.5)]
PL = [('A', 0, 3.0), ('B', 3.0, 4.8), ('C', 4.8, 8.6), ('D', 8.6, 10.8), ('E', 10.8, 12.8), ('F', 12.8, 16.4), ('G', 16.4, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_aparca.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); PA.parent = TR; VO.parent = TR; ver(arbol(TZ), False)
    for o in N.C.objects:
        if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl', 'chi', 'chi2', 'chin') and o.parent is None: o.hide_render = True
    # las dos chimeneas que dejan el hueco justo (el trineo va de x -1,00 a 1,20)
    YH = .55; la = bpy.data.materials['ladr']; ho = bpy.data.materials['hormi']
    for x in (-1.36, 1.57): caja('cha', (x, YH, .50), (.66, .92, 1.0), la, None, .02); caja('chb', (x, YH, 1.03), (.74, 1.0, .09), ho, None, .02); fundir('chc', [((x + .2 * a, YH + .2 * b_, 1.10), (.24, .26, .07)) for a in (-1, 0, 1) for b_ in (-1, 1)], nie, None, .02, 6)
    rh = mat('rayah', (.25, .75, 1), .5, em=3); RY = [caja('ry', c, s_, rh, None, .004) for c, s_ in (((.10, .02, .012), (2.22, .03, .006)), ((-.99, .28, .012), (.03, .5, .006)), ((1.20, .28, .012), (.03, .5, .006)))]
    TC = vacio('tazac'); torno('tzc', [(.001, 0), (.040, .002), (.044, .09), (.038, .088), (.034, .012), (.001, .010)], bla, TC, 28); aro('tzc3', (.055, 0, .045), .024, .007, bla, TC, (math.pi / 2, 0, 0), 20); cil('tzc2', (0, 0, .07), (0, 0, .074), .038, mat('cacaoc', (.13, .05, .02), .4), TC)
    MU = vacio('multa', TR, (.70, -.435, .60)); caja('mu', (0, 0, 0), (.20, .006, .27), mat('multam', (.98, .85, .30), .8, em=.15), MU, .004); rotulo('MULTA', .046, (0, -.006, .085), MU, mat('multat', (.55, .02, .03), .6)); [caja('mu2', (0, -.004, .03 - .035 * i), (.14, .002, .008), neg, MU, 0) for i in range(4)]
    NV = vacio('nevada', TR); fundir('nvt', [((-.80 + .22 * i, .04 * (-1) ** i, .60 + .02 * (i % 2)), (.18, .30, .07)) for i in range(2)] + [((.74 + .10 * i, 0, .84), (.12, .36, .06)) for i in range(2)], nie, NV, .02, 6); GN = [gorra(P, .47, .13), gorra(P, .30, .10, -.02), gorra(E, .44, .12), gorra(E, .30, .10, -.02)]
    b0 = {n: V(bpy.data.objects[n].location) for n in ('Lcal',)}

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelx', 'noelq'), ('elfom',))); u = lambda x, y: suave(t, x, y)
        nieva(T, -9 if pl in 'ACGH' else -.35); emision(led, 6 if T < 16.4 or pl == 'H' else 1.2); ver(P.todo + E.todo, True); ver(arbol(MU) + arbol(NV) + GN + arbol(TC), pl == 'G'); ver(RY, T < 8.0); emision(rh, 3 + 3 * (math.sin(T * 8) > 0)); PA.location = (.60, -.10, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14)); LP.data.energy = 0
        # maniobra: pasa de largo, marcha atrás y dentro
        q = u(.3, 3.3) if pl == 'C' else (0 if T < 4.8 else 1); y = mez(-.62, YH, suave(q, .25, 1.0)); x = .0 + .10 * math.sin(math.pi * q) * 3 * (1 - q); gi = 13 * math.sin(math.pi * min(1, q * 1.05)) * (q < 1); TR.location = (x, y, .012 * abs(math.sin(T * 19)) * (0 < q < 1)); TR.rotation_euler = (0, 0, math.radians(gi))
        if pl == 'A': TR.location = (mez(-.62, 0, u(-.6, 2.0)), -.62, .008 * abs(math.sin(T * 17)))
        bpy.context.view_layer.update(); M = Matrix.Translation(TR.location) @ Euler(TR.rotation_euler).to_matrix().to_4x4(); W = lambda x, y, z: M @ V((x, y, z)); gz = gi
        d_ = {'A': 0, 'B': 0}.get(pl, 1); X1.data.body = 'Aparcando' if pl in 'BC' else 'Trineo'; X2.data.body = 'HUECO' if pl in 'AB' else ('SOLO' if pl == 'C' else 'OK'); X2.data.size = .078; X3.data.body = 'encontrado' if pl in 'AB' else ('' if pl == 'C' else '1 mm    1 mm'); X4.data.body = ''; barra(q if pl == 'C' else 1); ver([BR, bpy.data.objects['ba0']], pl == 'C'); X3.data.size = .040; X3.location.z = -.045 if pl in 'AB' else -.070
        no = dict(loc=W(-.05, 0, .12), giro=6 + gz, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=W(.46, -.20, .92), R=W(.24, -.22, .90), palma=((-.4, 0, -1), (.4, 0, -1)), cierra=(.8, .8)); el = dict(loc=W(-.60, -.04, .22), giro=8 + gz, boca=be, parp=max(.06, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2), L=W(-.46, -.24, .82), R=W(-.74, -.24, .82), palma=((0, 0, -1),) * 2)
        libre = dict(L=W(.22, -.40, 1.24), R=W(-.34, -.40, 1.24), palma=((-.3, -1, .2), (.3, -1, .2)), cierra=(.05, .05))
        if pl == 'A':    # mira. aparca solo
            camara((.06, -4.20 + .2 * u(0, 3), 1.42), (.06, .1, .98), 55); no.update(**libre) if t > 1.2 else None; no.update(cab=(-2, -10, 4 * math.sin(t * 5) * (bn > .1)), cejas=(1, 0), parp=.14); el.update(cab=(0, 12, 0), cejas=(.9, -.3), boca=.2)
        elif pl == 'B':  # hueco encontrado
            camara((.56, -2.05 + .12 * u(0, 1.8), 1.08), (.60, -.6, 1.02), 38); ver(E.todo, False); no.update(cab=(6, 26, 0), ojos=(8, -4), cejas=(1, 0), L=W(.34, -.34, .70), R=W(.16, -.30, .70))
        elif pl == 'C':  # marcha atrás y dentro, sin manos
            camara((.10, -4.10 + .15 * u(0, 3.6), 1.56), (.10, .2, .92), 60); no.update(**libre); no.update(cab=(0, 24 * math.sin(t * 2.2), 0), cejas=(1, 0), parp=.12, boca=.15); el.update(cab=(0, -30 * math.sin(t * 2.2), 0), cejas=(1.2, -.6), parp=.02, boca=.5, L=W(-.44, -.36, 1.30), R=W(-.78, -.36, 1.30), palma=((-1, 0, .2), (1, 0, .2)), cierra=(.05, .05))
        elif pl == 'D':  # al milímetro
            camara((-.02, -1.75 + .1 * u(0, 2), 1.46), (-.02, .5, 1.30), 47); ver(E.todo, False); no.update(cab=(-2, 0, 5 * math.sin(t * 4) * (bn > .1)), cejas=(.9, 0), parp=.34, L=W(.17, -.42, 1.12), palma=((-.6, -.6, 0), (.4, 0, -1)), cierra=(.75, .8))
        elif pl == 'E':  # ¿y cómo salimos?
            camara((-.60, -1.75 + .1 * u(0, 2), 1.40), (-.60, .5, 1.22), 47); ver(P.todo, False); el.update(cab=(0, -44 * u(.0, .2) * (1 - u(.3, .5)) + 24 * u(.3, .5), 4 * math.sin(t * 5) * (be > .1)), cejas=(.9, -.6), parp=.08)
        elif pl == 'F':  # mira a un lado, al otro… no salimos
            camara((.10, -3.85 + 1.0 * u(1.7, 2.2), 1.46), (.10, .4, 1.04), 57 - 5 * u(1.7, 2.2)); g_ = 48 * u(.2, .5) * (1 - u(.9, 1.2)) - 48 * u(.9, 1.2) * (1 - u(1.6, 1.9)); no.update(cab=(0, g_, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.6, -.3 - .5 * u(1.6, 1.9)), parp=.2 + .14 * u(1.6, 1.9)); el.update(cab=(0, g_ * .9 * (t < 1.6) + 22 * (t >= 1.6), 0), cejas=(1, -.7), parp=.06)
        elif pl == 'G':  # tres días después
            camara((.10, -3.90 + .30 * u(0, 3.8), 1.46), (.10, .4, 1.00), 57); m = W(.12, -.42, .98 + .10 * u(1.6, 2.0) * (1 - u(2.7, 3.0))); no.update(R=m, L=W(.40, -.30, .80), palma=((0, 0, -1), (1, 0, 0)), cierra=(.3, .6), cab=(4 - 8 * u(1.6, 2.0) * (1 - u(2.7, 3.0)), 0, 3), parp=.40, cejas=(-.2, .1)); TC.location = m + V((.03, -.05, -.02)); el.update(cab=(8, 0, -14), parp=1 if math.sin(t * 1.2) > -.2 else .5, cejas=(0, -.3), boca=.12 + .12 * math.sin(t * 2))
        else:            # todo para tu Tesla
            camara((.10, -3.80 + .20 * u(0, 6), 1.46), (.10, .3, 1.04), 56); no.update(cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, -.1), R=W(-.34, -.42, 1.20) + V((0, 0, .03 * math.sin(t * 5))), palma=((-.4, 0, -1), (0, -1, .1)), cierra=(.8, .15)); el.update(cab=(2, 0, 4 * math.sin(t * 2.4)), cejas=(.7, -.3))
        P.pon(**no); E.pon(**el); ver(P.pie + E.pie, False); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        M = TR.matrix_world; d['izq'] = [M @ V((x, -.42, z)) for x in (-1.12, -.92) for z in (.45, 1.05)]; d['der'] = [M @ V((x, -.42, z)) for x in (1.05, 1.25) for z in (.10, .62)]; d['multa'] = [MU.matrix_world @ V((x, 0, z)) for x in (-.10, .10) for z in (-.135, .135)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
