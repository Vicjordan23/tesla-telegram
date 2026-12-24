"""Reel de Chollobrico (31/12): la lista de arreglos del año es la misma de siempre. Uso: lista.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noell', 0.0, 1.59, 0.4), ('elfoi', 0.0, 2.13, 5.75), ('elfoi', 2.76, 3.83, 8.55), ('noell', 2.2, 2.65, 13.9), ('noell', 3.46, 4.59, 14.75), ('noell', 5.2, 8.09, 20.4)]
PL = [('A', 0, 3.0), ('B', 3.0, 5.6), ('C', 5.6, 8.0), ('D', 8.0, 10.6), ('E', 10.6, 13.7), ('F', 13.7, 16.4), ('G', 16.4, 20.1), ('H', 20.1, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_lista.json')); bla, neg, lat = K.bla, K.neg, K.lat; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), K.pared, bis=0); luz('Lfre', 'AREA', (0, -2.6, 1.9), 46, (1, .84, .66), 1.5, (0, .5, .8))
    # la lista: hoja con cinco arreglos y el año en una pegatina encima de otra
    pap = mat('papell', (.93, .90, .80), .85, bump=.1, esc=40); ne = mat('tintal', (.03, .03, .035), .6); rj = mat('rojol', (.78, .04, .04), .5); LI = vacio('lista'); caja('h1', (0, .002, -.01), (.30, .003, .44), pap, LI, .001); rotulo('ARREGLOS DE', .024, (-.045, -.002, .175), LI, ne)
    for i, s in enumerate(('Grifo que gotea', 'Persiana atascada', 'Enchufe del pasillo', 'Puerta que chirría', 'Barra de la cortina')):
        z = .105 - .058 * i; rotulo(s, .0185, (-.095, -.002, z), LI, ne, ancho='LEFT'); [caja('cu', (-.120 + a, -.001, z + b), c, ne, LI, 0) for a, b, c in ((-.010, 0, (.002, .001, .022)), (.010, 0, (.002, .001, .022)), (0, .010, (.022, .001, .002)), (0, -.010, (.022, .001, .002)))]
    ANOS = list(range(2019, 2028)); PE = []; cp = [mat(f'pega{i}', c, .6) for i, c in enumerate(((1, .85, .20), (.45, .80, 1), (1, .60, .70), (.60, .92, .50)))]
    for i, a in enumerate(ANOS):
        e = vacio('peg', LI, (.092, -.002 - .0012 * i, .175)); caja('pg', (0, 0, 0), (.085, .0008, .036), cp[i % 4], e, 0); rotulo(str(a), .026, (0, -.0009, 0), e, ne); PE.append(e)
    # rollo larguísimo
    RL = malla('rollo', [], [], pap, None); m = RL.modifiers.new('s', 'SOLIDIFY'); m.thickness = .003; RO = cil('rol', (-.13, 0, 0), (.13, 0, 0), .035, pap); XR, YR = -.36, -.40; ln = [caja('lin', (0, 0, 0), (.17, .003, .010), ne, None, 0) for _ in range(26)]
    def cam(s, z0=1.02):   # recorrido del papel: baja y sigue por el suelo hacia cámara y a la derecha
        d = z0 - .03
        if s < d: return V((XR, YR - .02, z0 - s)), V((0, -1, 0))
        q = s - d; return V((XR + .10 * q, YR - .02 - .75 * q, .022)), V((0, 0, 1))
    # la barra de la cortina se suelta y cuelga
    BR = [o for o in N.C.objects if o.name.split('.')[0] in ('barra', 'cort')]; EJ = vacio('eje', None, (K.WX + .95, 2.30, 2.08)); bpy.context.view_layer.update()
    for o in BR: mw = o.matrix_world.copy(); o.parent = EJ; o.matrix_world = mw
    GT = [esf('gota', (0, 0, 0), .014, mat('gota', (.55, .80, 1), .05, coat=1, em=.3), None, 14) for _ in range(3)]; CU = vacio('cubo', None, (.98, .55, 0)); torno('cb', [(.001, .01), (.11, .01), (.145, .26), (.150, .27), (.138, .26), (.104, .02), (.001, .02)], mat('cubo', (.10, .35, .70), .35, coat=.5), CU, 40); aro('cb2', (0, 0, .265), .148, .008, bla, CU); cil('cb3', (0, 0, .13), (0, 0, .135), .122, mat('agua', (.30, .55, .75), .03, coat=1), CU)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (boca_de(ENV.get(k, []), T) for k in ('noell', 'elfoi')); ver(P.todo + E.todo, True); ver(arbol(LI), True); ver([RL, RO] + ln, False)
        n_ = 9 if T < 6.9 else 8 if T < 8.5 else max(1, 8 - int((T - 8.5) / .22)); vis = n_ if T < 13.6 else 1
        for i, e in enumerate(PE):
            u = suave(T, (6.9, 8.5 + .22 * (7 - i))[i < 8] - .02, (6.9, 8.5 + .22 * (7 - i))[i < 8] + .20) if i > 0 else 0; e.location = (.092 + .30 * u, -.002 - .0012 * i - .10 * u, .175 + .10 * math.sin(u * 3) - .25 * u * u); e.rotation_euler = (1.5 * u, 2.2 * u, 0); ver(arbol(e), u < .99 and T < 20.1 or i == 8 and T >= 20.1)
            if T >= 20.1 and i == 8: e.location = (.092, -.004, .175); e.rotation_euler = (0, 0, 0)
        no = dict(loc=(-.40, .10, 0), giro=14, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(-.18, -.26, .84), R=(-.62, -.22, .80)); el = dict(loc=(.42, .06, 0), giro=-16, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(.56, -.27, .72), R=(.28, -.27, .72)); lp = V((-.40, -.42, .92)); lr = (math.radians(-10), 0, 0)
        def sujeta(c, s_=.165, z=-.02): c = V(c); no.update(L=c + V((s_, .05, z)), R=c + V((-s_, .05, z)), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.55, .55))
        cae = 0 if T < 16.9 else min(1, ((T - 16.9) / .45) ** 2); reb = math.exp(-4 * max(0, T - 17.35)) * math.sin(max(0, T - 17.35) * 16) * .10; EJ.rotation_euler.y = math.radians(-52) * (cae + reb) if T < 20.1 else math.radians(-52)
        for i, o in enumerate(GT): u = (T * .9 + i / 3) % 1; o.location = (.98, .55, 2.6 - 2.45 * u * u); o.scale = (1, 1, 1.4); ver([o], T > 10.6 and pl in 'EGH')
        ver(arbol(CU), T > 10.6)
        if pl == 'A':    # este año lo arreglo todo
            camara((.0, -2.95 + .22 * suave(t, 0, 3), 1.36), (.0, .2, .90), 52); lp = V((-.40, -.42, .86)); sujeta(lp); no.update(cab=(0, 6, 0), cejas=(.8, 0)); el.update(cab=(0, -20, 0), cejas=(.6, 0))
        elif pl == 'B':  # la lista
            camara((-.02, -1.30 + .10 * suave(t, 0, 2.6), 1.03), (-.02, -.4, 1.0), 40); lp = V((-.02, -.42, 1.0)); no.update(loc=(-.02, .14, 0), giro=0); sujeta(lp, .165, -.10); lr = (0, 0, 0); ver(E.todo, False)
        elif pl == 'C':  # es la misma del año pasado: despega el año
            camara((.38, -1.95 + .08 * suave(t, 0, 2.4), 1.16), (.38, .1, .96), 45); lp = V((.36, -.42, .90)); lr = (0, 0, 0); q = suave(t, 1.1, 1.3); el.update(giro=-4, cab=(8 * (1 - suave(t, .5, .7)) + 2, 0, 5 * math.sin(t * 5) * (be > .1)), cejas=(.9, .2), L=(.53, -.38, .84), R=(.19, -.38, .84), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.55, .55)); lp = V((.36, -.44, .62)); el.update(L=(.53, -.40, .62), R=(.19, -.40, .62)); ver(P.todo, False)
        elif pl == 'D':  # y del anterior, y del anterior…
            camara((.01, -1.22 + .06 * suave(t, 0, 2.6), 1.08), (.01, -.4, 1.11), 38); lp = V((.0, -.42, .985)); lr = (0, 0, 0); no.update(loc=(.0, .14, 0), giro=0); sujeta(lp, .165, -.10); ver(E.todo, False)
        elif pl in 'EG':  # la lista se desenrolla hasta el suelo
            camara((.06, -3.35 + .1 * t, 1.42), (.06, .2, .92), 52); no.update(cab=(12 if pl == 'E' else 2, 0, 0), cejas=(-.1, .2), parp=.2); ver(arbol(LI), False); no.update(loc=(-.40, .10, 0), giro=2, L=(XR + .13, YR + .02, 1.02), R=(XR - .13, YR + .02, 1.02), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.6, .6)); L_ = .25 + (2.05 * suave(t, .3, 2.0) if pl == 'E' else 2.05)
            vs = []; n = 40
            for i in range(n + 1): p, _ = cam(L_ * i / n, 1.06); vs += [p + V((-.13, 0, 0)), p + V((.13, 0, 0))]
            RL.data.clear_geometry(); RL.data.from_pydata([tuple(v) for v in vs], [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)]); RL.data.materials.clear(); RL.data.materials.append(pap); p, _ = cam(L_, 1.06); RO.location = p + V((0, -.03, .035)); RO.rotation_euler = (L_ * 20, 0, 0); ver([RL, RO], True)
            for i, o in enumerate(ln):
                s = .07 + .085 * i; p, nn = cam(s, 1.06); ver([o], s < L_ - .03); o.location = p + nn * .003 + V((-.02 * (i % 3), 0, 0)); o.rotation_euler = (0 if nn.y < 0 else math.pi / 2, 0, 0); o.scale.x = (.9, .65, 1.1)[i % 3]
            el.update(cab=(14 * suave(t, .4, 1.2) if pl == 'E' else 0, -20, 0), cejas=(1.2, -.4), parp=.05)
            if pl == 'G':  # se cae la barra de la cortina
                g_ = suave(T, 17.35, 17.6); no.update(cab=(2, 0, 0), cejas=(.3 + .9 * g_ * (T < 18.4), 0), parp=.30 if T > 18.4 or T < 17.35 else 0, lad=0); el.update(cab=(0, -20 + 70 * g_ * (1 - suave(T, 18.4, 18.7)) + 20 * suave(T, 18.4, 18.7), 0), cejas=(1.3 - 1.2 * suave(T, 18.4, 18.7), -.4), parp=0 if T < 18.4 else .34, incl=-3 * math.exp(-5 * max(0, T - 17.35)) * (T > 17.35))
        elif pl == 'F':  # mejor: así ya está escrita
            camara((-.38, -1.42 + .06 * suave(t, 0, 2.6), 1.32), (-.40, .1, 1.20), 42); no.update(giro=4, cab=(-3, 6, 4 * math.sin(t * 4) * (bn > .1)), cejas=(1, 0), parp=.34, L=(-.18, -.26, .98), palma=((0, -.6, .8), None), cierra=(.15, .3)); ver(E.todo + arbol(LI), False)
        else:            # herramientas, en la web
            camara((.0, -2.95 + .18 * suave(t, 0, 6), 1.36), (.0, .2, .90), 52); no.update(giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, 0), L=(-.18, -.26, .98 + .03 * math.sin(t * 5)), palma=((0, -1, .1), None), cierra=(.15, .3)); lp = V((.42, -.44, .70)); el.update(giro=-6, L=(.59, -.38, .68), R=(.25, -.38, .68), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.55, .55), cab=(2, -4, 5 * math.sin(t * 2.4)), cejas=(.7, 0)); lr = (math.radians(-6), 0, 0)
        LI.location = lp; LI.rotation_euler = lr; P.pon(**no); E.pon(**el); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['hoja'] = [LI.matrix_world @ V((x, 0, z)) for x in (-.15, .15) for z in (-.23, .21)]; d['ano'] = [LI.matrix_world @ V((x, 0, z)) for x in (.045, .14) for z in (.155, .195)]; d['barra'] = [V((x, 2.3, z)) for x in (-1.2, .5) for z in (.9, 2.1)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
