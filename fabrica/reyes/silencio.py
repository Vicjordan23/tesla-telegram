"""Reel de Voltio (3/1): el trineo eléctrico «no arranca»… lleva diez minutos encendido. Uso: silencio.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelq', 0.0, 0.91, 0.4), ('renok', 5.07, 6.69, 6.5), ('noelq', 1.05, 4.13, 10.5), ('renok', 7.36, 8.03, 14.0), ('noelq', 4.68, 6.38, 15.6), ('noelq', 9.47, 12.1, 20.5)]
PL = [('A', 0, 2.8), ('B', 2.8, 4.3), ('C', 4.3, 6.2), ('D', 6.2, 8.8), ('E', 8.8, 10.4), ('F', 10.4, 13.65), ('G', 13.65, 15.2), ('H', 15.2, 17.4), ('I', 17.4, 20.2), ('J', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=2); ENV = json.load(open(AQUI + '/bocas_silencio.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); PA.parent = TR; VO.parent = TR
    for o in N.C.objects:
        if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl') and o.parent is None: o.hide_render = True
    # botón de arranque con su luz verde, y rayas de velocidad para cuando hace de motor
    bv = mat('bverde', (.10, 1, .30), .4, em=4); BT = [cil('bot', (.205, -.034, -.105), (.205, -.012, -.105), .030, neg, PA), aro('bot2', (.205, -.034, -.105), .031, .006, bv, PA, (math.pi / 2, 0, 0), 26)]
    NU = [fundir('nube', [((.32 * j - .5, .05 * (j % 2), .06 * (j % 2)), (.30, .20, .13 + .05 * ((j + i) % 3))) for j in range(4)], mat('nubem', (.34, .42, .60), 1, em=.05), None, .04, 6) for i in range(5)]; nq = np.random.default_rng(3).random((5, 3))
    base = {n: bpy.data.objects[n].data.energy for n in ('Llun', 'Lfri', 'Lcal')}; pos = {n: V(bpy.data.objects[n].location) for n in base}

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, br = (boca_de(ENV.get(k, []), T) for k in ('noelq', 'renok')); u = lambda x, y: suave(t, x, y); vu = T >= PL[5][1]; ALT = 3.2 if vu else 0; br_ = pl == 'F' or pl in 'GI' or (pl == 'H' and t < .35)
        TR.location = (0, 0, ALT + (.05 * math.sin(T * 1.7) if vu else 0)); TR.rotation_euler = (0, math.radians(-3 + 1.2 * math.sin(T * 1.3)) if vu else 0, 0); W = lambda x, y, z: V((x, y, z)) + V((0, 0, TR.location.z))
        for q in base: o = bpy.data.objects[q]; o.location = pos[q] + V((0, 0, ALT))
        for i, o in enumerate(CO):
            p, q, v, f = cq[i]; o.location = (2.8 - 5.6 * ((p + T * (.35 + .2 * f)) % 1), -.9 + 3.6 * q, ALT - .6 + 3.2 * ((v - T * (.10 + .05 * f)) % 1)) if vu else (-2.6 + 5.2 * p + .12 * math.sin(T * 1.3 + 9 * f), -.9 + 3.6 * q, 3.0 * ((v - T * (.16 + .08 * f)) % 1)); o.hide_render = bool(o.location.y < (-.3 if pl not in 'AFJ' else -9))
        for i, o in enumerate(NU): p, q, r = nq[i]; o.location = (3.6 - 7.2 * ((p + i / 5 + T * .11) % 1), 3.2 + 1.8 * q, ALT - .5 + 1.6 * ((i * .37 + r * .2) % 1)); ver([o], vu)
        emision(led, 6); X1.data.body = 'Trineo'; X2.data.body = 'LISTO'; X2.data.size = .075; X3.data.body = 'Encendido: 10 min'; X3.data.size = .030; X4.data.body = ''; barra(.8); PA.location = (.60, -.10, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14)); LP.data.energy = 0; emision(bv, 5)
        X0 = -.05; no = dict(loc=W(X0, .0, .14), giro=6, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=W(.30, -.20, .92), R=W(X0 - .20, -.32, .86), palma=((-.4, 0, -1), None), cierra=(.6, .3)); re = dict(loc=W(-.58, .04, .12), giro=8, boca=br, parp=.42, incl=1.0 * math.sin(T * 1.4), L=W(-.40, -.24, .80), R=W(-.78, -.24, .80), cierra=(.5, .5)); bt = PA.matrix_world @ V((.205, -.05, -.105))
        z_ = .012 * math.sin(T * 60) * (br_ and pl != 'H')
        if pl == 'A':    # no arranca
            camara((.0, -3.9 + .2 * u(0, 2.4), 1.42), (.0, .1, 1.0), 53); k = abs(math.sin(t * 7)) * (t > .9); no.update(L=W(.62, -.40, .90 + .0) + V((.06 * k, .10 * k, 0)), palma=((0, 0, -1), None), cierra=(.55, .3), giro=20, cab=(4, 10, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.1, .6), parp=.24); re.update(cab=(0, 16, 0))
        elif pl == 'B':  # zarandeando el volante
            s_ = math.sin(t * 21); camara((.22, -2.25, 1.32), (.12, .0, 1.14), 47); no.update(incl=6 + 7 * s_, L=W(.46, -.20, .92 + .03 * s_), R=W(.24, -.22, .90 + .03 * s_), palma=((-.4, 0, -1), (.4, 0, -1)), cierra=(.8, .8), cab=(8 * s_, 0, 5 * s_), cejas=(-.6, 1), parp=.3, boca=.2)
        elif pl == 'C':  # pega la oreja: nada
            camara((.10, -2.55 + .1 * t, 1.18), (.16, .0, .92), 48); g_ = u(.1, .5); no.update(loc=W(.10, .0, .10 - .02 * g_), giro=30, incl=34 * g_, cab=(6 * g_, -10 * g_, 32 * g_), L=W(.60, -.30, .74), R=W(-.14, -.36, .80), palma=((0, 0, -1), (0, 0, -1)), cierra=(.1, .2), ojos=(8 * math.sin(t * 4), 6), cejas=(.8, .2), parp=.12); re.update(cab=(2, 14, 0))
        elif pl == 'D':  # lleva diez minutos encendido
            camara((-.30, -2.35 + .12 * u(0, 2.4), 1.46), (-.36, .0, 1.24), 47); no.update(cab=(0, -34 * u(1.0, 1.25), 0), cejas=(.6, 0), parp=.16, loc=W(.02, .0, .14)); re.update(cab=(0, 8, 4 * math.sin(t * 5) * (br > .1)), cejas=(-.3, .5), parp=.46, ojos=(4, 0))
        elif pl == 'E':  # y es verdad
            camara((.52, -1.58 + .12 * u(0, 1.6), 1.20), (.55, .0, 1.02), 43); no.update(cab=(6, 34, 0), ojos=(8, -4), cejas=(1.2, -.6), parp=.02)
        elif pl in 'FG' or pl == 'I':  # brum, brum
            am = max(bn, .55 * abs(math.sin(T * 17)) if pl in 'GI' else bn); camara((.0, -3.9 + .2 * u(0, 3), ALT + 1.42), (.0, .1, ALT + 1.0), 53); no.update(loc=W(X0, 0, .14 + z_), incl=6 + 3 * math.sin(T * 5), cab=(4, 6 * math.sin(T * 2.2), 3 * math.sin(T * 31)), boca=am, cejas=(-.3, .8), parp=.22, L=W(.46, -.20, .92 + .05 * math.sin(T * 4)), R=W(.24, -.22, .90 - .05 * math.sin(T * 4)), palma=((-.4, 0, -1), (.4, 0, -1)), cierra=(.8, .8)); re.update(cab=(0, 26 * (pl != 'I'), 0), cejas=(.9, -.2), parp=.18)
            if pl == 'F' and t > 1.5: camara((.14, -2.05, ALT + 1.36), (.12, .0, ALT + 1.16), 45)
            elif pl == 'G': camara((-.42, -2.25 + .1 * t, ALT + 1.46), (-.42, .0, ALT + 1.24), 46); re.update(cab=(0, 22 - 18 * u(.9, 1.1), 4 * math.sin(t * 5) * (br > .1)), cejas=(.6, .3), parp=.34)
            elif pl == 'I': k = u(.9, 1.2); re.update(loc=W(-.58, .04, .12 + z_ * k), cab=(4 * k, 20 * (1 - k), 4 * math.sin(T * 29) * k), boca=.6 * abs(math.sin(T * 14 + 1)) * k, cejas=(-.2, .8 * k), parp=.42 - .16 * k, incl=5 * k, L=W(-.36, -.30, .92 + .04 * math.sin(T * 5)), R=W(-.64, -.30, .92 - .04 * math.sin(T * 5)), palma=((0, 0, -1),) * 2)
        elif pl == 'H':  # es que lo echo de menos
            camara((-.02, -1.95 + .16 * u(0, 2), ALT + 1.44), (-.06, .0, ALT + 1.28), 44); g_ = u(.35, .6); no.update(cab=(2 + 6 * g_, -16 * g_, 6 * g_), ojos=(-3 * g_, -4 * g_), cejas=(.4 * g_, -.9 * g_), parp=.24 + .14 * g_, boca=bn if t > .4 else .4 * abs(math.sin(T * 17)), L=W(.30, -.20, .92))
        else:            # todo para tu eléctrico
            camara((.0, -3.9 + .22 * u(0, 6), ALT + 1.42), (.0, .1, ALT + 1.0), 53); no.update(cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), giro=2, cejas=(.5, 0), L=W(.20, -.36, 1.10 + .03 * math.sin(t * 5)), palma=((0, -1, .1), None), cierra=(.15, .3)); re.update(cab=(3, 0, 3 * math.sin(T * 29) * (t < 5)), boca=.45 * abs(math.sin(T * 14)) * (t > 3.4), cejas=(-.2, .6), parp=.35)
        P.pon(**no); R.pon(**re); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('reno', R)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
