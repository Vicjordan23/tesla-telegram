"""Reel de Chollobrico (31/12, 18:00): tú sujeta el clavo. Uso: clavo.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelz', 0.0, 1.16, 0.5), ('elfoo', 0.01, 1.87, 3.0), ('noelz', 2.11, 4.01, 5.2), ('elfoo', 2.63, 4.16, 12.3), ('noelo', 7.53, 10.25, 20.5)]
PL = [('A', 0, 2.8), ('B', 2.8, 5.0), ('C', 5.0, 7.8), ('D', 7.8, 9.5), ('E', 9.5, 12.0), ('F', 12.0, 14.4), ('G', 14.4, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_clavo.json')); bla, mad, neg, acero, lat = K.bla, K.mad, K.neg, K.acero, K.lat; caja('altos', (0, 2.47, 3.7), (8, .2, 1.5), bpy.data.materials['pared'], bis=0); luz('Lfre', 'AREA', (-.3, -2.9, 2.1), 60, (1, .86, .70), 1.6, (0, .3, .9))
    ZB = .56; caja('bn', (.02, -.42, ZB - .03), (1.30, .42, .06), mad, None, .01); [caja('bp', (x, y, .25), (.07, .07, .50), mad, None, .008) for x in (-.55, .59) for y in (-.56, -.28)]; cb = mat('pinob', (.86, .62, .32), .5, bump=.12, esc=14, coat=.15); caja('tb', (.06, -.42, ZB + .025), (.62, .24, .05), cb, None, .006); ZT = ZB + .05; CX, CY = .06, -.46
    CL = vacio('clavo', None, (CX, CY, ZT)); cil('c1', (0, 0, 0), (0, 0, .115), .0075, acero, CL, seg=14); cil('c2', (0, 0, .115), (0, 0, .122), .019, acero, CL, seg=20)
    # martillo: el origen está en la mano; la cabeza, al final del mango
    MA = vacio('martillo'); cil('m1', (0, 0, -.07), (0, 0, .34), .017, mat('mangom', (.80, .10, .03), .4, coat=.4), MA, .014); cil('m2', (0, -.075, .345), (0, .035, .345), .034, acero, MA); cil('m3', (0, -.105, .345), (0, -.070, .345), .042, acero, MA); caja('m4', (0, .075, .345), (.045, .09, .022), acero, MA, .008)
    de = mat('dedazo', (.95, .06, .03), .35, sss=.2, coat=.3, em=.5); DE = esf('dedo', (0, 0, 0), (.050, .050, .085), de, None, 28); ve = mat('venda', (.92, .90, .84), .9, bump=.4, esc=60); VE = vacio('venda'); esf('v0', (0, 0, 0), (.062, .062, .095), ve, VE, 28); [aro('v1', (0, 0, z), r_, .009, ve, VE, (.18 * (-1) ** i, .1, 0), 28) for i, (z, r_) in enumerate(((-.045, .055), (-.015, .061), (.015, .061), (.045, .054)))]
    PZ = vacio('pinza'); pm = mat('pinzam', (.80, .55, .25), .6, bump=.2, esc=20); [caja('pz', (0, s_ * .011, .0), (.19, .012, .024), pm, PZ, .004) for s_ in (-1, 1)]; aro('pz2', (-.02, 0, 0), .014, .004, acero, PZ, seg=20)
    ES = [malla('estr', [(r_ * math.cos(i * math.pi / 5), 0, r_ * math.sin(i * math.pi / 5)) for i in range(10) for r_ in [(.045 if i % 2 == 0 else .018)]], [tuple(range(10))], mat('estrella', (1, .80, .10), .4, em=5), None, False) for _ in range(6)]; SU = [esf('sud', (0, 0, 0), (.011, .009, .017), mat('sudor', (.55, .80, 1), .08, coat=1, em=.25), None, 12) for _ in range(6)]

    def golpea(m, k):
        """martillo con la mano en `m`; k=0 arriba, k=1 cabeza sobre el clavo"""
        MA.location = m; MA.rotation_euler = (0, 0, math.pi / 2); ang = mez(-.55, math.pi / 2, k); MA.rotation_mode = 'QUATERNION'; MA.rotation_quaternion = (Matrix.Rotation(ang, 3, 'Y') @ Matrix.Rotation(math.pi / 2, 3, 'Z').to_3x3()).to_quaternion()

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelz', 'noelo'), ('elfoo',))); u = lambda x, y: suave(t, x, y)
        ver(P.todo + E.todo + arbol(CL) + arbol(MA), True); ver([DE], pl == 'E'); ver(arbol(VE), pl in 'FGH'); ver(arbol(PZ), pl == 'G' and t > 2.6 or pl == 'H'); ver(ES, pl == 'E'); ver(SU, pl == 'G' and t < 3.4)
        no = dict(loc=(-.42, -.02, 0), giro=12, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); el = dict(loc=(.50, -.06, 0), giro=-14, boca=be, parp=max(.06, parpadeo(T, .4)), incl=2, R=(CX + .055, CY + .02, ZT + .065), palma=(None, (-.2, 0, -1)), cierra=(.3, .7)); mm = V((-.66, -.40, .92)); k = -.05
        if pl == 'A':    # sujeta el clavo
            camara((.04, -3.20 + .16 * u(0, 2.8), 1.38), (.04, .1, .96), 53); no.update(cab=(3, 18, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.7, 0), parp=.2, L=(-.12, -.46, .80), palma=((-.4, -.5, -1), None), cierra=(.3, .85)); el.update(cab=(6, -22, 0), cejas=(.9, -.5), parp=.05)
        elif pl == 'B':  # ¿seguro que no falla?
            camara((.44, -1.90 + .1 * u(0, 2), 1.16), (.44, -.1, .96), 47); ver(P.todo + arbol(MA), False); el.update(cab=(2, -14, 4 * math.sin(t * 5) * (be > .1)), cejas=(.9, -.8), parp=.07)
        elif pl == 'C':  # tranquilo. nunca fallo
            camara((-.36, -2.00 + .1 * u(0, 2.6), 1.42), (-.36, -.1, 1.18), 48); ver(E.todo, False); mm = V((-.70, -.44, 1.06 + .02 * math.sin(t * 4))); no.update(giro=4, cab=(-2, 0, 5 * math.sin(t * 4) * (bn > .1)), cejas=(.8, 0), parp=.34); k = -.15
        elif pl == 'D':  # arriba… y abajo
            camara((-.02, -2.85 + .22 * u(0, 1.6), 1.32), (-.02, .0, .94), 52); q = u(.1, 1.2); f = max(0, min(1, (t - 1.45) / .16)) ** 2; mm = V((-.62, -.42, .90)).lerp(V((-.70, -.40, 1.14)), q).lerp(V((-.30, CY, ZT + .14)), f); k = -.35 * q + f * (1 + .35 * q); no.update(cab=(8, 16, 0), cejas=(.1, .7), parp=.42, incl=-3 * q + 9 * f); el.update(cab=(10, -10, 0), cejas=(1, -1), parp=1 if t > .5 else .05, boca=.1)
        elif pl == 'E':  # el dedo
            camara((.46, -1.95 - .12 * salto(t, 0, .3), 1.24), (.46, -.1, 1.02), 49); ver(P.todo + arbol(MA) + arbol(CL), False); w = .012 * math.sin(t * 46) * (t < 1.8); h = V((.22 + w, -.40, .98)); el.update(giro=-6, R=h, palma=(None, (0, -1, 0)), cierra=(.3, .7), cab=(-10 + 6 * u(1.7, 2.0), -10 + 80 * w, 0), cejas=(1.2, -1), parp=.0, boca=1.0 if t < 1.7 else .15, lad=100 * w); r_ = .72 + .55 * salto(t, .12, .5) + .07 * math.sin(t * 13); DE.location = h + V((.012, -.06, .145)); DE.scale = (r_,) * 3
            for i, o in enumerate(ES): q = t * 3.2 + i * 1.047; c = E.c.matrix_world.translation; o.location = c + V((.25 * math.cos(q), -.02 + .20 * math.sin(q), .33)); o.rotation_euler = (0, q, 0)
        elif pl == 'F':  # ahora sujeta usted
            camara((.42, -1.95 + .1 * u(0, 2.4), 1.18), (.42, -.1, 1.00), 48); ver(P.todo, False); mm = V((.16, -.42, .86 + .015 * math.sin(t * 7))); k = -.1; el.update(giro=-4, L=(.76, -.36, .98), palma=((0, -1, 0), None), cierra=(.7, .85), cab=(0, -12, 4 * math.sin(t * 5) * (be > .1)), cejas=(.1, .8), parp=.30)
        elif pl == 'G':  # Papá Noel suda… y saca una pinza
            camara((.08, -2.95 + .20 * u(0, 5), 1.36), (.08, .0, .96), 52); z_ = t > 2.6; tem = .007 * math.sin(T * 40) * (t < 2.3); q = u(3.6, 4.3); mm = V((.34, -.42, .80)).lerp(V((.27, -.38, 1.00)), u(.2, 1.4) * (1 - q)); k = 0; pz = V((CX - .13, CY, ZT + .055)); hh = V((CX - .06 + tem, CY + .02, ZT + .065)) if not z_ else V((CX - .24, CY + .01, ZT + .065)); fuera = max(0, 1 - abs(t - 2.5) / .35); hh = hh + V((-.10, 0, .05)) * fuera
            no.update(giro=16, L=hh, palma=((.2, 0, -1), None), cierra=(.7, .3), cab=(4, 26 if t < 2.3 else (26 - 30 * u(3.0, 3.3)), 0), cejas=(1, -1) if t < 2.3 else (.8, 0), parp=.04 if t < 2.3 else .28, boca=.25 if t < 2.3 else .06); el.update(loc=(.60, -.06, 0), giro=-20, L=(.90, -.30, .90), palma=((0, -1, 0), None), cierra=(.7, .85), cab=(2, -20 + 30 * u(4.4, 4.7), 0), cejas=(.2, .8) if t < 3.2 else (-.3, .3), parp=.22 if t < 3.2 else .46, boca=.12 if t < 3.2 else 0); PZ.location = pz; el['R'] = None
        else:            # todo para tus chapuzas
            camara((.02, -3.30 + .20 * u(0, 6), 1.38), (.02, .2, 1.0), 54); PZ.location = (CX - .13, CY, ZT + .055); no.update(giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, 0), R=(-.72, -.48, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); el.update(R=None, L=(.76, -.34, 1.02 + .02 * math.sin(t * 5)), palma=((0, -1, 0), None), cierra=(.7, .3), cab=(2, -6, 4 * math.sin(t * 2.4)), cejas=(.7, -.2), parp=.14); ver(arbol(MA), False)
        mano = 'elfo' if pl in 'FG' else 'noel'; golpea(mm, k)
        if pl in 'ACD': no['R'] = mm + V((-.02, .03, -.02)); no['palma'] = (no.get('palma', (None, None))[0], (.7, 0, -.7)); no['cierra'] = (no.get('cierra', (.3, .3))[0], .85)
        if pl in 'FG':
            if pl == 'G':   # mano derecha del duende, martillo hacia la izquierda
                MA.rotation_quaternion = (Matrix.Rotation(-.12, 3, 'Y') @ Matrix.Rotation(-math.pi / 2, 3, 'Z')).to_quaternion()
            el['R'] = mm + V((.02, .03, -.02)); el['palma'] = (el['palma'][0], (-.3, 0, -.9)); el['cierra'] = (el['cierra'][0], .85)
        if pl in 'FGH': h = V(el['L']); VE.location = h + V((-.012, -.05, .125)); VE.rotation_euler = (0, 0, 0)
        for i, o in enumerate(SU): v = (t * .7 + i / 6) % 1; s_ = 1 if i % 2 else -1; o.location = P.c.matrix_world.translation + V((s_ * (.18 + .05 * v), -.14, .24 - .22 * v))
        P.pon(**no); E.pon(**el); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        q = V(DE.location); d['dedo'] = [q + V((x, 0, z)) for x in (-.08, .08) for z in (-.12, .12)]; q = V(PZ.location); d['pinza'] = [q + V((x, 0, z)) for x in (-.11, .16) for z in (-.05, .08)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
