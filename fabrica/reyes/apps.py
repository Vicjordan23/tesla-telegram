"""Reel de Voltio (8/1): una aplicación por cargador. Uso: apps.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelx', 8.09, 9.03, 0.6), ('elfom', 1.71, 3.66, 3.5), ('noelx', 9.71, 10.21, 6.2), ('elfom', 4.36, 5.86, 14.9), ('noelq', 9.47, 12.1, 20.5)]
PL = [('A', 0, 3.2), ('B', 3.2, 5.8), ('C', 5.8, 7.6), ('D', 7.6, 11.6), ('E', 11.6, 14.6), ('F', 14.6, 17.2), ('G', 17.2, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_apps.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); PA.parent = TR; VO.parent = TR; ver(arbol(TZ), False)
    for o in N.C.objects:
        if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl') and o.parent is None: o.hide_render = True
    # cargador con pantalla y lector de tarjetas (diseño propio)
    CG = vacio('cargador', None, (.10, -.12, 0)); bp = mat('postec', (.80, .82, .84), .3, coat=.6); caja('po', (0, 0, .72), (.38, .26, 1.44), bp, CG, .05); lc = mat('lcar', (1, .35, .10), .4, em=5); caja('po2', (0, -.128, 1.34), (.30, .012, .022), lc, CG, .006); caja('po3', (0, -.128, 1.10), (.31, .012, .34), neg, CG, .012); caja('po4', (0, -.135, 1.10), (.285, .002, .312), fon, CG, .003)
    Y1 = rotulo('', .036, (0, -.139, 1.20), CG, tw); Y2 = rotulo('', .036, (0, -.139, 1.145), CG, ta); Y3 = rotulo('', .022, (0, -.139, 1.03), CG, tw); caja('le', (0, -.130, .80), (.17, .014, .12), neg, CG, .012); lt = mat('ltar', (.35, .75, 1), .4, em=3); [aro('ond', (-.02, -.139, .80), .016 + .015 * i, .0030, lt, CG, (math.pi / 2, 0, 0), 24) for i in range(3)]
    for s_ in (-1, 1): fundir('nca', [((.10 * s_, 0, 1.45), (.12, .13, .035)), ((0, .02, 1.46), (.12, .12, .045))], nie, CG, .012, 5)
    CB = Tubo('cable', neg, 40, 12); CB.pon([(.28, -.14, .62), (.40, -.30, .25), (.62, -.10, .08), (.86, .30, .30), (.92, .62, .46)], [.020])
    # móvil con pantalla que se va llenando
    TB = vacio('movil'); caja('m1', (0, 0, 0), (.15, .014, .28), neg, TB, .016); pm = mat('pmov', (.02, .05, .11), .2, em=1); caja('m2', (0, -.008, 0), (.138, .001, .262), pm, TB, .006); ic = [(1, .30, .10), (.10, .75, .35), (.15, .45, 1), (.90, .15, .45), (.95, .75, .10), (.45, .25, .90), (.10, .75, .80), (.95, .95, .95)]; IC = []
    for i in range(24): x, z = -.045 + .030 * (i % 4), .088 - .031 * (i // 4); g = vacio('icono', TB, (x, -.0092, z)); caja('i1', (0, 0, 0), (.024, .002, .024), mat(f'ico{i % 8}', ic[i % 8], .4, em=1.4), g, .004); caja('i2', (0, -.0014, .002), (.004, .001, .012), tw, g, .0); caja('i3', (.0, -.0014, -.004), (.010, .001, .004), tw, g, 0); IC.append(g)
    W1 = rotulo('', .0165, (0, -.0105, .045), TB, tw); W2 = rotulo('', .0165, (0, -.0105, .015), TB, tw); W3 = rotulo('', .034, (0, -.0105, -.040), TB, tr)
    TJ = vacio('tarjeta'); caja('tj', (0, 0, 0), (.115, .005, .072), mat('tarj', (.95, .62, .08), .25, coat=.8), TJ, .008); caja('tj2', (-.030, -.003, .008), (.020, .002, .016), oro, TJ, .002); caja('tj3', (0, .003, .020), (.115, .001, .014), neg, TJ, 0)
    GO = gorra(P, .47, .13); HM = [gorra(P, .30, .10, -.02)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelx', 'noelq'), ('elfom',))); u = lambda x, y: suave(t, x, y)
        nieva(T, -9 if pl in 'AEH' else -.35); ok = T >= 16.0; emision(led, 6 if ok else .8); emision(lc, 5, (.10, 1, .30) if ok else (1, .35, .10)); X1.data.body = 'Trineo'; X2.data.body = 'Cargando' if ok else '2 %'; X2.data.size = .062 if ok else .078; X3.data.body = ''; X4.data.body = ''; barra(.6 if ok else .02); PA.location = (.56, -.02, 1.02); LP.data.energy = 0; TR.location = (1.02, .95, 0); TR.rotation_euler = (0, 0, 0)
        ver(P.todo + E.todo + arbol(TB), True); ver(arbol(TJ), pl in 'F' or pl == 'G'); ver([GO] + HM, pl in 'EG'); emision(pm, 1); ver([W1, W2, W3], False); ver([o for g in IC for o in arbol(g)], False)
        Y1.data.body, Y2.data.body, Y3.data.body = ('CARGANDO', '¡Listo!', 'Gracias') if ok else ('DESCARGA', 'LA APP', 'Otra. No esa.' if T > 5.8 else 'La nuestra')
        no = dict(loc=(-.46, -.42, 0), giro=20, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); el = dict(loc=(.60, -.52, 0), giro=-26, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); h = V((-.10, -.80, .88)); ap = 4; mo = pl in 'ACDEG'
        if pl == 'A':    # ya tengo la aplicación
            camara((.06, -3.35 + .18 * u(0, 3), 1.40), (.06, .1, 1.00), 53); h = h + V((0, 0, .05 * salto(t, .3, .6))); no.update(L=h, palma=((-1, .2, 0), None), cierra=(.5, .3), cab=(-2, 14, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.9, 0), parp=.24); el.update(cab=(0, 14, 0), cejas=(.4, 0))
        elif pl == 'B':  # esa no vale aquí
            camara((.36, -2.10 + .12 * u(0, 2.5), 1.18), (.36, -.1, 1.02), 47); ver(P.todo + arbol(TB), False); el.update(giro=-14, R=V((.34, -.60, .92)), palma=(None, (.3, .6, -.4)), cierra=(.3, .6), cab=(-2, -4, 4 * math.sin(t * 5) * (be > .1)), cejas=(.7, -.3))
        elif pl == 'C':  # ¿otra más?
            camara((-.40, -2.05 + .1 * u(0, 2), 1.40), (-.38, -.2, 1.18), 47); ver(E.todo, False); no.update(giro=8, L=h, palma=((-1, .2, 0), None), cierra=(.5, .3), cab=(3, 26 - 20 * u(1.0, 1.2), 4 * math.sin(t * 5) * (bn > .1)), cejas=(.2, -.5), parp=.22)
        elif pl == 'D':  # la pantalla del móvil se llena
            camara((-.10, -1.62 + .05 * u(0, 4), 1.13), (-.13, -.645, 1.10), 24); ver(P.todo + E.todo, False); h = V((-.10, -.60, 1.0)); ver(P.todo, False); ap = int(4 + 20 * u(.1, 1.5)) if t < 1.7 else 0
            if t >= 1.7: k = 0 if t < 2.4 else 1 if t < 3.2 else 2; ver([W1, W2, W3], True); W1.data.body, W2.data.body, W3.data.body = (('Crea una', 'cuenta', '1 de 14'), ('Contraseña', 'incorrecta', 'X'), ('Mira tu', 'correo', '...'))[k]
        elif pl == 'E':  # una hora después
            camara((-.12, -2.75 + .14 * u(0, 3), 1.42), (-.12, -.1, 1.10), 50); of = t > 1.7; ap = 0; W3.data.body = '1 %'; ver([W3], not of); emision(pm, 0 if of else 1); no.update(giro=10, L=h, R=V((-.36, -.80, .90)).lerp(h + V((-.06, -.09, .04)), max(0, math.sin(t * 8)) * (not of)), palma=((-1, .2, 0), (.5, .8, 0)), cierra=(.5, .55), cab=(10 - 12 * u(1.9, 2.1), 14 - 14 * u(1.9, 2.1), 0), ojos=(0, -5 * (not of)), cejas=(-.2, .7) if not of else (.6, -.8), parp=.3); el.update(loc=(.66, -.30, 0), cab=(6, 12, 0), parp=.45, cejas=(0, .2))
        elif pl == 'F':  # jefe, con tarjeta
            camara((.30, -2.30 + .12 * u(0, 2.5), 1.18), (.30, -.1, .94), 48); ver(P.todo + arbol(TB), False); f = u(.9, 1.3); m = V((.42, -.66, .82)).lerp(V((.18, -.40, .80)), f); el.update(loc=(.56, -.50, 0), giro=-34, R=m, palma=(None, (0, .2, -1)), cierra=(.3, .7), cab=(-2, 6 - 10 * u(.7, .9), 4 * math.sin(t * 5) * (be > .1)), cejas=(.6, 0)); TJ.location = m + V((-.05, .05, .02)); TJ.rotation_euler = (0, 0, 0)
        elif pl == 'G':  # la mirada
            camara((-.27, -2.15 + .25 * u(.4, 2.6), 1.40), (-.27, -.2, 1.16), 48); ver(E.todo, False); ver(arbol(TJ), False); emision(pm, 0); ap = 0; no.update(giro=10, L=h + V((0, 0, .02)), palma=((-1, .2, 0), None), cierra=(.5, .3), cab=(0, 24 - 24 * u(1.1, 1.5), 0), ojos=(6 * (1 - u(1.1, 1.5)), 0), cejas=(-.2, .2 - .6 * u(1.6, 1.9)), parp=.40 - .1 * u(1.6, 1.9))
        else:            # todo para tu eléctrico
            camara((.10, -3.55 + .20 * u(0, 6), 1.42), (.10, .1, 1.04), 54); ver(arbol(TB), False); no.update(giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, -.1), R=(-.76, -.74, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); m = V((.33, -.88, .90 + .02 * math.sin(t * 5))); ver(arbol(TJ), True); el.update(giro=-10, R=m, palma=(None, (0, .6, -.6)), cierra=(.3, .6), cab=(2, 0, 4 * math.sin(t * 2.4)), cejas=(1, 0), parp=.06, boca=.2); TJ.location = m + V((-.01, -.04, .09)); TJ.rotation_euler = (0, 0, 0)
        for i, g in enumerate(IC): ver(arbol(g), i < ap and mo); g.scale = (1, 1, 1)
        TB.location = h + V((-.03, -.045, .10)); TB.rotation_euler = (math.radians(-6), 0, math.radians(-6)) if pl != 'D' else (0, 0, 0); P.pon(**no); E.pon(**el); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        q = TB.matrix_world; d['movil'] = [q @ V((x, 0, z)) for x in (-.075, .075) for z in (-.14, .14)]; d['cargador'] = [V((.10 + x, -.26, z)) for x in (-.16, .16) for z in (.93, 1.27)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
