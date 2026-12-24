"""Reel de Chollesla (29/12): el trineo se abre con el móvil, y el móvil se queda sin batería. Uso: puertas.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.0
LINEAS = [('noeli', 9.95, 11.98, 0.4), ('elfoh', 7.9, 9.26, 3.6), ('noeli', 12.89, 14.04, 5.9), ('noeli', 14.48, 14.94, 9.7), ('renoh', 6.62, 7.13, 15.5), ('renoh', 7.78, 9.85, 16.25), ('noeli', 15.51, 18.23, 21.0)]
PL = [('A', 0, 3.4), ('B', 3.4, 5.6), ('C', 5.6, 7.5), ('D', 7.5, 9.4), ('E', 9.4, 10.9), ('F', 10.9, 15.2), ('G', 15.2, 18.4), ('H', 18.4, 20.7), ('I', 20.7, 27.0)]
SALTOS = [(10.9, '1 hora'), (12.35, '3 horas'), (13.8, '6 horas')]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.55, .03, .05), (.80, .02, .02), brilla=1.4); ENV = json.load(open(AQUI + '/bocas_puertas.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0)
    # móvil con la llave
    MV = vacio('movil'); caja('m1', (0, 0, 0), (.088, .012, .176), neg, MV, .012); mf = mat('mfon', (.015, .03, .07), .2, em=1.0, coat=.8); MF = caja('m2', (0, -.0066, 0), (.078, .001, .160), mf, MV, .006); vd = mat('mver', (.15, 1, .40), .5, em=4); mr = mat('mroj', (1, .12, .08), .5, em=4)
    M1 = rotulo('Mi trineo', .0135, (0, -.0076, .058), MV, tw); M2 = rotulo('ABRIR', .0135, (0, -.0084, -.006), MV, mat('mneg', (.01, .02, .03), .6)); MB = caja('m3', (0, -.0072, -.006), (.062, .0015, .030), vd, MV, .008); M3 = rotulo('Batería 1 %', .0105, (0, -.0076, -.052), MV, mr); CN = [caja('m4', (0, -.0072, .028), (.020, .0015, .015), tw, MV, .002), aro('m5', (0, -.0072, .037), .007, .0018, tw, MV, (math.pi / 2, 0, 0), 18)]; PAN = [M1, M2, MB, M3] + CN
    # nieve que se acumula y vaho
    GR = [gorra(P, .355, .14, .02), gorra(E, .335, .125, .01)]; GR2 = [fundir('acumh', [((s_ * .16, 0, .425), (.10, .10, .05)), ((s_ * .20, -.02, .40), (.07, .09, .045))], nie, r.t, .012, 5) for r in (P, E) for s_ in (-1, 1)]; MT = [fundir('montf', [((x + (.27 if x < 0 else .16) * math.cos(a), -.72 + (.24 if x < 0 else .14) * math.sin(a), .02), (.17, .15, .13)) for a in np.linspace(0, 6.28, 8)[:-1]], nie, None, .025, 6, .01, 9) for x in (-.36, .36)]
    va = mat('vaho', (.8, .86, 1), 1); va.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .09; VA = [esf('vaho', (0, 0, 0), .04, va, seg=12) for _ in range(6)]
    MA = fundir('mantar', [((.26 * math.cos(a), .20 * math.sin(a), z), (.12, .11, .10)) for a in np.linspace(0, 6.28, 13)[:-1] for z in (.50, .62)], mat('manta', (.75, .50, .12), .95, sheen=.7, bump=.8, esc=60), R.r, .016, 5)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, br = (boca_de(ENV.get(k, []), T) for k in ('noeli', 'elfoh', 'renoh')); i_ = sum(T >= h for h, _ in SALTOS); ap = T >= 8.75; fr = T >= 10.9
        nieva(T * (2.2 if fr else 1), None if pl in 'AFGI' else -.2); emision(led, 6 if pl == 'I' else 0); X1.data.body = 'Mi trineo'; X2.data.body = 'Cerrado' if T < 20.7 else 'Hola'; X2.data.size = .066; X3.data.body = 'Acerca el móvil' if T < 20.7 else 'Pasa, no hay puertas'; X4.data.body = ''; ver([BR, bpy.data.objects['ba0']], False); LP.data.energy = .4 if pl == 'I' else 1.4; PA.location = (.74, -.02, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14)); LP.location = (.60, -.34, 1.05)
        ver(P.todo + E.todo, True); ver(R.todo + [MA] + arbol(TZ), T >= 12.35); ver(GR + GR2, fr and pl != 'I'); [ver([m], T >= 12.35 and pl in 'FG') for m in MT]; ver(PAN, not ap); emision(mf, .02 if ap else 1.0); ver(arbol(MV), pl in 'ABCDEF'); ver(PAN, not ap and pl in 'ABCD')
        for o, z, k in zip(GR, (.355, .335), ((.55, .55), (.95, .95), (1.4, 1.4))[max(0, i_ - 1)]): o.scale = (1, 1, k); o.location.z = (z - .03) * (1 - k)
        no = dict(loc=(-.36, -.72, 0), giro=12, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(-.12, -1.02, .84), R=(-.60, -.99, .80)); el = dict(loc=(.36, -.68, 0), giro=-14, boca=be, parp=max(.06, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(.50, -.98, .66), R=(.22, -.98, .66)); re = dict(loc=(.02, .10, .16), giro=2, boca=br, parp=max(.46, parpadeo(T, .7)), incl=1.0 * math.sin(T * 1.2), L=(.24, -.16, .84), R=(-.10, -.22, .88), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.3, .5)); TZ.location = (-.04, -.245, .85); mo = None
        if pl == 'A':    # se abre con el móvil
            camara((.0, -3.85 + .25 * suave(t, 0, 3.4), 1.40), (.0, .1, .94), 52); k = suave(t, .5, .9); h = V((-.14, -1.02, .84 + .16 * k)); no.update(L=h, palma=((-.6, .5, .1), None), cierra=(.55, .3), cab=(0, 6, 0), cejas=(.7, 0)); el.update(cab=(0, -22, 0), cejas=(.6, 0)); mo = h + V((-.030, -.055, .075))
        elif pl == 'B':  # ¿y si te quedas sin batería?
            camara((.36, -2.02 + .06 * suave(t, 0, 2.2), 1.26), (.35, -.6, 1.10), 42); el.update(giro=-6, cab=(0, -16, 6 * math.sin(t * 4) * (be > .1)), cejas=(1, -.4)); ver(P.todo, False)
        elif pl == 'C':  # eso no pasa nunca
            camara((-.36, -2.10 + .08 * suave(t, 0, 2), 1.42), (-.36, -.5, 1.24), 42); no.update(giro=4, cab=(-5, 10, 4 * math.sin(t * 5) * (bn > .1)), cejas=(1, 0), parp=.42); ver(E.todo, False)
        elif pl == 'D':  # 1 %… y se apaga
            camara((-.17, -1.72 + .10 * suave(t, 0, 1.6), 1.10), (-.17, -1.0, 1.075), 32); h = V((-.13, -1.04, .99)); no.update(giro=0, L=h, palma=((-.6, .5, .1), None), cierra=(.55, .3)); mo = h + V((-.030, -.055, .075)); ver(E.todo, False)
        elif pl == 'E':  # vaya
            camara((-.36, -2.02, 1.42), (-.37, -.5, 1.25), 41); no.update(giro=4, cab=(14 * (1 - suave(t, .1, .25)) + 2, 4, 0), ojos=(0, -8 * (1 - suave(t, .1, .25))), cejas=(-.2, -.4), parp=.30); ver(E.todo, False); mo = None
        elif pl == 'F':  # pasan las horas y el reno ya está dentro
            j = i_ - 1; tt = T - SALTOS[j][0]; z_ = salto(tt, 0, .3); camara((.0, -3.72, 1.42), (.0, .1, .98), 52); tb = math.sin(T * 47) * (.4, 1, 1.5)[j]; no.update(incl=(2, 5, 7)[j], cab=((4, 8, 10)[j], -4, 5 * (1 - z_) + tb), parp=(.3, .5, .62)[j], cejas=(-.2, -.6), L=(-.22, -1.02, .78 + .004 * tb), R=(-.50, -1.02, .78 - .004 * tb), palma=((-.6, .3, .6), (.6, .3, .6)), cierra=(.5, .5)); el.update(incl=(2, 5, 7)[j], cab=((4, 8, 10)[j], 4, -5 * (1 - z_) - tb), parp=(.2, .4, .55)[j], cejas=(.4, -.8), L=(.44, -.99, .64 - .004 * tb), R=(.28, -.99, .64 + .004 * tb), palma=((-.6, .3, .6), (.6, .3, .6)), cierra=(.5, .5))
            q = suave((tt % 1.4), .2, .8); re.update(cab=(8 * q, 0, 0), parp=.6); ma = q * V((0, 0, 1)); TZ.location = V((-.04, -.245, .85)) + V((.03, .0, .16)) * q; re['R'] = V((-.10, -.22, .88)) + V((.03, .0, .16)) * q; mo = None
        elif pl == 'G':  # jefe, el trineo no tiene puertas
            q = 1 - suave(t, .1, .35); camara((.02, -1.86 + .14 * suave(t, 0, 3), 1.50), (.02, .1, 1.34), 44); TZ.location = V((-.04, -.245, .85)) + V((.0, .0, .24)); re['R'] = V((-.10, -.22, 1.12)); re.update(cab=(3 + 2 * math.sin(t * 5) * (br > .1), 0, 0), cejas=(.4, .1), parp=.42); ver(P.todo + E.todo + GR + GR2 + MT, False); re['L'] = V((.26, -.20, .84))
        elif pl == 'H':  # Papá Noel y el duende se miran y miran a cámara
            camara((.0, -2.55 + .14 * suave(t, 0, 2.2), 1.36), (.0, -.5, 1.12), 46); g_ = suave(t, .75, .95); no.update(giro=6, cab=(4, 26 * (1 - g_), 0), ojos=(8 * (1 - g_), 0), cejas=(-.3 + .3 * g_, .4), parp=.36, L=(-.22, -1.02, .78), R=(-.50, -1.02, .78), palma=((-.6, .3, .6), (.6, .3, .6)), cierra=(.5, .5)); el.update(giro=-6, cab=(-4, -26 * (1 - g_), 0), ojos=(-8 * (1 - g_), 0), cejas=(1.2, -.6), parp=.05, L=(.44, -.99, .64), R=(.28, -.99, .64), palma=((-.6, .3, .6), (.6, .3, .6)), cierra=(.5, .5)); q = .5 + .5 * math.sin(t * 2); TZ.location = V((-.04, -.245, .85)) + V((.0, .0, .22)); re['R'] = V((-.10, -.22, 1.10)); re.update(parp=.7)
        else:            # todo para tu Tesla: los tres dentro
            camara((.0, -3.72 + .20 * suave(t, 0, 6), 1.44), (.0, .1, 1.0), 52); no.update(loc=(-.44, .10, .14), giro=8, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, 0), L=(-.24, -.20, 1.02 + .03 * math.sin(t * 5)), R=(-.62, -.18, .84), palma=((0, -1, .1), None), cierra=(.15, .3)); el.update(loc=(.46, .14, .20), giro=-6, L=(.60, -.12, .86), R=(.34, -.12, .86), cab=(0, 0, 5 * math.sin(t * 2.4)), cejas=(.8, 0)); re.update(cab=(0, 5 * math.sin(t * 1.4), 0), cejas=(.4, 0), parp=.5)
        if mo is not None: MV.location = mo; MV.rotation_euler = (math.radians(-6), 0, 0)
        else: ver(arbol(MV), False)
        vh = pl in 'FH'; ver(VA, vh)
        for i, o in enumerate(VA): u = (T * .7 + i / 6) % 1; x = -.36 if i % 2 else .36; o.location = (x + (.10 if x < 0 else -.10) * u, -.95 - .20 * u, (1.02 if x < 0 else .82) + .06 * u); o.scale = (.3 + 1.0 * u,) * 3; o.hide_render = not vh or u > .8
        P.pon(**no); E.pon(**el); R.pon(**re); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['movil'] = [MV.matrix_world @ V((x, -.01, z)) for x in (-.05, .05) for z in (-.09, .09)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
