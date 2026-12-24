"""Reel de Chollobrico (25/12): el último regalo no trae pilas. Uso: pilas.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('elfo', 6.3, 7.56, .55), ('noel', 30.12, 31.1, 3.05), ('elfo', 8.08, 8.92, 4.5), ('noel', 31.45, 33.0, 5.95), ('elfo', 9.3, 11.08, 7.95), ('noel', 33.5, 34.88, 10.15), ('noel', 35.2, 35.78, 12.3), ('robot', 0, 4.8, 13.3), ('elfo', 11.24, 12.5, 15.5), ('nino', .1, 1.2, 18.35), ('noel', 36.2, 39.12, 20.4)]
PL = [('A', 0, 2.95), ('B', 2.95, 4.3), ('C', 4.3, 5.7), ('D', 5.7, 7.7), ('E', 7.7, 9.95), ('F', 9.95, 13.2), ('G', 13.2, 17.0), ('H', 17.0, 19.9), ('I', 19.9, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); B = Robot(); ENV = json.load(open(AQUI + '/bocas_pilas.json')); bla, mad, neg = K.bla, K.mad, K.neg
    caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), K.pared, bis=0)
    # mesa baja, caja del juguete, mando, pilas, cojín y nota
    Z = .52; caja('mt', (0, 0, Z - .025), (1.7, .56, .05), mad, bis=.02); [cil('mp', (x, y, 0), (x * .97, y, Z - .04), .028, mad, None, .034) for x in (-.72, .72) for y in (-.18, .18)]; caja('mb', (0, 0, .16), (1.4, .44, .03), mad, bis=.01)
    CA = vacio('cajaj', None, (-.44, .02, Z)); az = mat('cajaz', (.05, .24, .55), .4, coat=.4); caja('c1', (0, 0, .16), (.26, .16, .32), az, CA, .006); ti = mat('blancot', (1, 1, 1), .5, em=.35); am = mat('amart', (1, .72, .05), .5, em=.35); rj = mat('rojob', (.80, .03, .04), .4); rotulo('ROBOTÍN', .042, (0, -.083, .285), CA, am); caja('c2', (0, -.081, .175), (.20, .004, .15), am, CA, .002); rotulo('baila y canta', .022, (0, -.083, .080), CA, ti); caja('c3', (0, -.083, .035), (.24, .004, .044), rj, CA, .001); rotulo('PILAS NO INCLUIDAS', .0185, (0, -.087, .035), CA, ti)
    b2 = Robot('mini'); b2.r.parent = CA; b2.pon((0, -.084, .108)); b2.r.scale = (.42, .02, .42); b2.r.location = (0, -.085, .108)
    MA = vacio('mando'); caja('m1', (0, 0, 0), (.052, .20, .022), neg, MA, .008); [esf('mb', (x, y, .012), (.0075, .0075, .004), mat(f'mbt{c}', ((.8, .05, .05), (.55, .58, .62))[c], .4), MA, 10) for x, y, c in [(0, .080, 0)] + [(x, y, 1) for x in (-.015, 0, .015) for y in (.05, .03, .01, -.01, -.04, -.06)]]; HU = caja('m2', (0, -.045, .0125), (.036, .075, .003), mat('hueco', (.10, .10, .11), .6), MA, .002); TA = caja('m3', (0, 0, 0), (.044, .080, .006), neg, None, .003)
    CJ = caja('cojg', (0, 0, 0), (.44, .34, .15), mat('cojg', (.80, .48, .10), .9, sheen=.6, bump=.3), bis=.07); NO = vacio('nota'); caja('n1', (0, 0, .105), (.30, .004, .21), mat('nota', (.90, .84, .55), .8), NO, .001); tn = mat('tinta', (.03, .05, .16), .7); rotulo('Os debo\ndos pilas.', .046, (0, -.005, .130), NO, tn); rotulo('Papá Noel', .030, (.05, -.005, .045), NO, mat('tintar', (.7, .03, .03), .7))
    LZ = [vacio('lazr', B.r, (0, 0, .33))]; lr = mat('lazor', (.05, .38, .14), .35, coat=.5); [setattr(esf('lz', (s_ * .045, 0, .0), (.045, .020, .028), lr, LZ[0]), 'rotation_euler', (0, -s_ * .35, 0)) for s_ in (-1, 1)]; esf('lz', (0, -.008, 0), .017, lr, LZ[0])
    LF = luz('Lfre', 'AREA', (0, -2.6, 1.9), 46, (1, .84, .66), 1.5, (0, .5, .8)); LP = luz('Lpas', 'SPOT', (-2.6, -1.5, 1.9), 0, (1, .80, .55), .15, (0, .5, .8), 60); LM = luz('Lman', 'SPOT', (.2, -.6, 2.6), 0, (1, .85, .50), .10, (.44, .30, 1.2), 26); LB = luz('Lrob', 'POINT', (0, -.35, Z + .30), 0, (.35, .8, 1), .06)
    XN, XE, Y = -.30, .42, .70

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (boca_de(ENV.get(k, []), T) for k in ('noel', 'elfo'))
        for r in (P, E): ver(r.todo, pl != 'I')
        ver(arbol(LZ[0]), T < 7.7); ver([CJ], pl == 'H'); ver(arbol(NO), pl == 'I'); ver(arbol(MA), pl in 'EFI'); ver([TA], pl == 'I'); LP.data.energy = 0; LM.data.energy = 0; LB.data.energy = 0; LF.data.energy = 46
        no = dict(loc=(XN, Y + .02, 0), giro=6, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(XN + .20, .34, Z + .05), R=(XN - .20, .34, Z + .05), palma=((0, -.2, -1),) * 2); el = dict(loc=(XE, Y - .08, .12), giro=-10, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(XE + .17, .34, Z + .05), R=(XE - .17, .34, Z + .05), palma=((0, -.2, -1),) * 2); rb = dict(loc=(.06, -.06, Z), giro=0); CA.location = (-.52, -.04, Z); CA.rotation_euler = (0, 0, .15)
        if pl == 'A':   # último regalo. Listo
            baj = 1 - suave(t, .1, .55); camara((.05, -2.45 + .22 * suave(t, 0, 3), 1.32), (.05, .4, .95), 50); rb['loc'] = (.06, -.06, Z + .24 * baj); fro = suave(t, 1.2, 1.45); su = .03 * math.sin(t * 16) * (fro > .5); el.update(cab=(6 - 6 * fro, -14 * (1 - fro), 5 * fro), cejas=(.6, 0), L=V((.20, .06, Z + .13 + .24 * baj)).lerp(V((XE + .05 + su, .30, .86)), fro), R=V((-.06 + .0, .10, Z + .13 + .24 * baj)).lerp(V((XE - .05 - su, .30, .86)), fro), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.25, .25), incl=12 * (1 - fro)); no.update(cab=(8, 12, 0), ojos=(6, -8), cejas=(.4, 0))
        elif pl == 'B':  # ¿y las pilas?
            camara((-.12, -1.30 + .06 * suave(t, 0, 1.3), 1.26), (-.16, .5, 1.10), 44); no.update(cab=(4, 18, -4), ojos=(8, -2), cejas=(-.3, .6), parp=.24); el.update(cab=(0, -14, 0), cejas=(.4, 0))
        elif pl == 'C':  # ¿qué pilas?
            k = suave(t, .85, 1.1); camara((XE - .04, -1.12, 1.18), (XE, .4, 1.02), 38); el.update(giro=-4, cab=(-3 * (1 - k), -18 * (1 - k), 8 * (1 - k)), cejas=(1.2, -.5), parp=0, ojos=(14 * math.sin(max(0, t - 1) * 14), 0)); ver(P.todo, False)
        elif pl == 'D':  # pilas no incluidas
            CA.location = (0, -.02, .70); CA.rotation_euler = (math.radians(-8), 0, math.radians(3 * math.sin(t * 2))); z_ = suave(t, .1, 1.9); camara((0, mez(-1.18, -.86, z_), mez(1.02, .90, z_)), (0, 0, mez(.96, .85, z_)), 42); no.update(loc=(-.02, .52, 0), giro=0, cab=(18, 0, 0), ojos=(0, -14), cejas=(-.5, .8), L=(.155, .06, .82), R=(-.155, .06, .82), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.45, .45)); ver(E.todo, False); rb['loc'] = (.7, .1, Z)
        elif pl == 'E':  # el mando de la tele
            s_ = suave(t, .55, 1.0); camara((.20, -1.75 + .16 * suave(t, .4, 2.2), 1.30), (.20, .45, 1.10), 46); LM.data.energy = 330 * s_; LF.data.energy = 46 - 20 * s_; p = V((.25, .22, mez(.66, 1.02, s_))); el.update(giro=-14, cab=(-14 * s_, -24 + 14 * s_, 0), ojos=(-8, 12 * s_), cejas=(1.2, -.5), parp=0, R=p + V((-.06, .04, -.06)), L=(XE + .17, .34, .70), palma=(None, (0, -1, 0)), cierra=(.3, .7)); no.update(cab=(2 - 4 * s_, 24, 0), ojos=(10, 4), cejas=(1.2 * s_, -.2), parp=.08)
        elif pl == 'F':  # eso no se hace… Dámelo
            c2 = t > 1.75; camara((-.10, -1.30 + .08 * suave(t, 0, 3.2), 1.28), (-.14, .5, 1.10), 45); d_ = suave(t, 2.35, 2.6); mi = suave(t, 1.55, 1.75) - suave(t, 1.95, 2.1); no.update(cab=(3, 16 * (1 - suave(t, 1.3, 1.5)) + 18 * suave(t, 2.2, 2.4), 0), ojos=(10 * mi, 0), cejas=(-.5 + 1.0 * suave(t, 2.0, 2.2), .9 - .6 * suave(t, 2.0, 2.2)), parp=.22 + .7 * (1.62 < t < 1.76), L=V((XN + .20, .34, Z + .05)).lerp(V((.02, .22, .90)), d_), R=(XN - .24, .36, .96 + .02 * math.sin(t * 6)) if t < 1.4 else (XN - .20, .34, Z + .05), palma=((0, 0, 1) if d_ > .3 else (0, -.2, -1), (0, -1, 0) if t < 1.4 else (0, -.2, -1)), cierra=(.12, .1 if t < 1.4 else .3)); el.update(cab=(0, -30, 0), cejas=(1, -.4), R=(.20, .22, .86), palma=(None, (0, -1, 0)), cierra=(.3, .7))
        elif pl == 'G':  # ¡feliz Navidad! ×3
            on = t < 3.55; LB.data.energy = 5 * on * (.6 + .4 * math.sin(T * 25)); camara((.05 + .008 * math.sin(t * 50), -2.25 + .35 * suave(t, 0, 1.3), 1.26), (.05, .4, .93), 50, .7 * math.sin(t * 34)); jp = .10 * math.sin(min(1, t / .3) * math.pi); rb.update(on=1, t=T, loc=(.05 + .12 * math.sin(t * 3.2), -.08, Z)); ag = suave(t, 1.3, 1.6); w = math.sin(t * 13)
            no.update(loc=(XN - .06, Y + .04, jp), cab=(-4 + 14 * ag, 14, 0), ojos=(4, -10), cejas=(1.5, -.4), parp=0, boca=.55 + .1 * w if t < 1.6 else .3, L=V((XN + .22, .40, 1.0)).lerp(V((-.04 + .05 * w, .14, .92)), ag), R=V((XN - .32, .40, 1.0)).lerp(V((-.42 - .04 * w, .22, .90)), ag), palma=((0, -1, 0), (0, -1, 0)) if ag < .5 else ((0, -.4, -1), (0, -.4, -1)), cierra=(.05, .05)); el.update(loc=(XE + .03, Y - .06, .12 + jp * 1.2), cab=(-4 + 10 * ag, -16, 5 * w), ojos=(-4, -10), cejas=(1.5, -.6), parp=0, boca=max(be, .5 * (t < 1.4)), L=(XE + .24, .38, .98 + .05 * w), R=V((XE - .20, .38, .98)).lerp(V((.26 + .04 * w, .16, .84)), ag), palma=((-1, 0, 0), (0, -.5, -1)), cierra=(.05, .1))
        elif pl == 'H':  # cojín encima y todos quietos
            p_ = suave(t, .0, .16); oi = suave(t, 1.5, 1.6); LP.data.energy = 420 * suave(t, 1.05, 1.12); camara((.0, -2.10, 1.30), (.05, .4, .95), 50, 1.2 * math.sin(t * 60) * math.exp(-9 * t)); te = .006 * math.sin(T * 60) * (t < 1.0); CJ.location = (.06 + te, .05, Z + .30 - .12 * p_ + te); CJ.scale = (1, 1, 1 - .25 * p_); CJ.rotation_euler = (0, te * 6, .1); rb.update(loc=(.06 + te * 2, -.19, Z + .065), tumba=-90 + 700 * te, giro=300 * te); no.update(loc=(XN + .02, Y - .06, 0), incl=16 * p_, cab=(-10, 8 - 42 * oi, 0), ojos=(-16 * oi, 2), cejas=(1.4, -.5), parp=0, L=(.10, .02, Z + .27), R=(-.12, .02, Z + .27), palma=((0, 0, -1),) * 2, cierra=(.1, .1), boca=0); el.update(loc=(XE - .02, Y - .12, .12), incl=14 * p_, cab=(-8, -8 - 30 * oi, 0), ojos=(-14 * oi, 2), cejas=(1.5, -.6), parp=0, R=(.22, .02, Z + .27), L=(XE + .13, .28, Z + .08), palma=((0, -.2, -1), (0, 0, -1)), cierra=(.2, .1), boca=.1)
        else:            # la nota
            LF.data.energy = 60; camara((.05, -2.15 + .30 * suave(t, 0, 6), 1.16), (.05, .3, .86), 47); NO.location = (-.26, -.06, Z); NO.rotation_euler = (math.radians(-12), 0, .10); MA.location = (.12, -.17, Z + .016); MA.rotation_euler = (math.radians(16), 0, -.9); TA.location = (.30, -.20, Z + .006); TA.rotation_euler = (0, 0, .5); on = 1 if 4.55 < t < 5.6 else 0; rb.update(loc=(.40, .06, Z), giro=-10, on=on, t=T); LB.data.energy = 3 * on; CA.location = (-.62, .12, Z)
        P.pon(**no); E.pon(**el); B.pon(**rb); bpy.context.view_layer.update()
        if pl in 'EF': MA.matrix_world = Matrix.Translation(E.ma['R'].o.matrix_world @ V((0, .06, -.034))) @ Euler((math.radians(75), 0, .12)).to_matrix().to_4x4()
        return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['robot'] = [B.r.matrix_world @ V((x, -.05, z)) for x in (-.14, .14) for z in (0, .39)]; d['caja'] = [CA.matrix_world @ V((x, -.08, z)) for x in (-.13, .13) for z in (0, .32)]; d['mando'] = [MA.matrix_world @ V((x, y, 0)) for x in (-.04, .04) for y in (-.11, .11)]; d['cojin'] = [CJ.location + V((x, -.17, z)) for x in (-.22, .22) for z in (-.08, .08)]; d['nota'] = [NO.matrix_world @ V((x, 0, z)) for x in (-.15, .15) for z in (0, .21)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
