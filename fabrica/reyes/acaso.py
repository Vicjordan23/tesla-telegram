"""Reel de Voltio (30/12, 12:00): por si acaso, paramos a cargar. Uso: acaso.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noely', 12.09, 14.35, 0.5), ('elfon', 1.38, 3.95, 3.4), ('noely', 15.36, 16.23, 8.7), ('elfon', 5.11, 7.2, 14.3), ('noelq', 9.47, 12.1, 20.5)]
PL = [('A', 0, 3.2), ('B', 3.2, 6.2), ('C', 6.2, 8.4), ('D', 8.4, 10.6), ('E', 10.6, 14.0), ('F', 14.0, 17.0), ('G', 17.0, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_acaso.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); PA.parent = TR; VO.parent = TR; ver(arbol(TZ), False)
    for o in N.C.objects:
        if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl') and o.parent is None: o.hide_render = True
    # cargador con pantalla y su cable
    CG = vacio('cargador', None, (.06, -.10, 0)); bp = mat('postec', (.80, .82, .84), .3, coat=.6); caja('po', (0, 0, .72), (.38, .26, 1.44), bp, CG, .05); lc = mat('lcar', (.10, 1, .30), .4, em=5); caja('po2', (0, -.128, 1.34), (.30, .012, .022), lc, CG, .006); caja('po3', (0, -.128, 1.10), (.31, .012, .34), neg, CG, .012); caja('po4', (0, -.135, 1.10), (.285, .002, .312), fon, CG, .003)
    Y1 = rotulo('BATERÍA', .034, (0, -.139, 1.20), CG, tw); Y2 = rotulo('98 %', .094, (0, -.139, 1.105), CG, ta); Y3 = rotulo('Quedan 4 min', .026, (0, -.139, 1.005), CG, tw); lt = mat('ltar', (.35, .75, 1), .4, em=3); rayo = malla('rayo', [(.02, 0, .10), (-.05, 0, -.01), (-.005, 0, -.01), (-.025, 0, -.10), (.05, 0, .02), (.005, 0, .02)], [(0, 1, 2, 3, 4, 5)], lt, CG, False); rayo.location = (0, -.133, .72)
    for s_ in (-1, 1): fundir('nca', [((.10 * s_, 0, 1.45), (.12, .13, .035)), ((0, .02, 1.46), (.12, .12, .045))], nie, CG, .012, 5)
    CB = Tubo('cable', neg, 40, 12); EN = vacio('enchufe'); cil('en1', (-.09, 0, 0), (.02, 0, 0), .026, neg, EN); cil('en2', (.02, 0, 0), (.065, 0, 0), .040, neg, EN); caja('en3', (-.03, 0, -.045), (.030, .030, .08), neg, EN, .01)
    # cartel con el kilómetro y la casa de Papá Noel, ahí mismo
    MJ = vacio('mojon', None, (.06, -.10, 1.47)); [cil('mjp', (x, 0, -.02), (x, 0, .10), .014, oro, MJ) for x in (-.14, .14)]; caja('mj', (0, 0, .20), (.50, .05, .24), mat('mojon', (.03, .16, .55), .5, coat=.3), MJ, .03); caja('mj2', (0, -.026, .20), (.46, .004, .20), mat('mojonb', (.90, .90, .88), .5), MJ, .02); caja('mj3', (0, -.029, .20), (.44, .003, .18), bpy.data.materials['mojon'], MJ, .02); KM = rotulo('KM 1', .125, (0, -.034, .20), MJ, tw); fundir('mjn', [((-.12, 0, .33), (.13, .05, .03)), ((.10, 0, .33), (.15, .05, .035))], nie, MJ, .012, 4)
    CA = vacio('casa', None, (1.55, 3.6, 0)); caja('ca', (0, 0, .62), (1.5, .9, 1.24), mat('madera', (.34, .15, .06), .8, bump=.2, esc=8), CA, .02); [caja('cv', (x, -.46, .78), (.30, .03, .34), ven, CA, .01) for x in (-.45, .45)]; caja('cp', (0, -.46, .42), (.32, .04, .80), mat('puertar', (.60, .03, .03), .5), CA, .02); malla('ctej', [(-.95, -.62, 1.20), (.95, -.62, 1.20), (.95, .62, 1.20), (-.95, .62, 1.20), (-.95, 0, 1.95), (.95, 0, 1.95)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)], nie, CA, False); caja('ccar', (0, -.70, 1.42), (.86, .05, .26), mad if 'mad' in globals() else mat('mad', (.34, .17, .075), .45), CA, .02); rotulo('MI CASA', .155, (0, -.735, 1.42), CA, ta); luz('Lcas', 'POINT', (1.55, 2.7, .9), 60, (1, .66, .30), .2)
    GO = [gorra(E, .44, .12), gorra(P, .47, .13)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noely', 'noelq'), ('elfon',))); u = lambda x, y: suave(t, x, y)
        nieva(T, -9 if pl in 'AEH' else -.35); emision(led, 6); X1.data.body = 'Trineo'; X2.data.body = '99 %' if T > 11.8 else '98 %'; X3.data.body = ''; X4.data.body = ''; barra(.99); PA.location = (.56, -.02, 1.02); LP.data.energy = 0; TR.location = (1.14, .75, 0); TR.rotation_euler = (0, 0, 0)
        ver(P.todo + E.todo + arbol(CG) + arbol(EN) + [CB.o] + arbol(MJ), True); ver(GO, pl == 'E' and t > 1.7 or pl == 'F'); cas = pl in 'FGH'; ver(arbol(CA), cas); [o.__setattr__('hide_render', cas) for o in N.C.objects if o.name.split('.')[0] in ('casa', 'tejc', 'vent') and o.parent is None and o.type == 'MESH' and o.location.x > -1.5]
        km = 1 if T < 6.2 else (2 if T < 10.6 else 3); k3 = 0
        if pl == 'E': k3 = min(2, int(t / 1.133)); km = 3 + k3
        if pl in 'FGH': km = 6
        KM.data.body = f'KM {km}'; Y2.data.body = '98 %' if T < 11.7 else '99 %'; Y3.data.body = 'Quedan 4 min' if T < 11.7 else 'Quedan 2 min'
        to = V((.62, .34, .55)); no = dict(loc=(-.44, -.36, 0), giro=20, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); el = dict(loc=(.60, -.46, 0), giro=-22, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); en = to; rt = 0
        if pl == 'A':    # por si acaso, paramos a cargar
            camara((.02, -3.45 + .18 * u(0, 3.2), 1.42), (.02, .1, 1.00), 54); m = V((-.10, -.74, .92 + .03 * math.sin(t * 5))); en = m + V((.04, -.02, .02)); no.update(L=m, palma=((-.3, .2, -1), None), cierra=(.8, .3), cab=(-2, 12, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.6, -.3), parp=.22); el.update(cab=(0, -20, 0), cejas=(.3, .1), parp=.3)
        elif pl == 'B':  # vamos al 98 %
            camara((.34, -2.15 + .12 * u(0, 2.8), 1.20), (.34, -.1, 1.04), 47); ver(P.todo, False); el.update(loc=(.62, -.42, 0), giro=-16, R=V((.33, -.52, 1.00)), palma=(None, (.3, .6, -.4)), cierra=(.3, .6), cab=(-2, -6 + 20 * (1 - u(.2, .4)), 4 * math.sin(t * 5) * (be > .1)), cejas=(.8, -.5))
        elif pl in 'CD':  # un kilómetro después: por si acaso
            if pl == 'C': camara((-.10, -3.65 + .14 * u(0, 2.2), 1.40), (-.10, .1, .94), 55); q = u(.2, 1.2); no.update(loc=(-.52 + .10 * q, -.40, 0), L=V((-.20, -.70, .86)).lerp(V((.02, -.72, .80)), q), palma=((-.3, .2, -1), None), cierra=(.8, .3), cab=(4, 16, 0), cejas=(.4, 0)); en = V(no['L']) + V((.04, -.02, .02)); el.update(cab=(0, -24 + 24 * u(1.2, 1.5), 0), cejas=(.2, .1), parp=.34)
            else: camara((-.42, -2.00 + .1 * u(0, 2), 1.42), (-.42, -.2, 1.20), 46); ver(E.todo, False); no.update(giro=6, cab=(-1, 0, 6 * math.sin(t * 4) * (bn > .1)), cejas=(.9, -.4), parp=.22, R=(-.62, -.72, 1.05), palma=(None, (.2, -1, .1)), cierra=(.3, .1))
        elif pl == 'E':  # km 3, km 4, km 5
            tt = t - 1.133 * k3; camara((-.10, -3.55 + .10 * tt, 1.40), (-.10, .1, .94), 55); no.update(loc=(-.52, -.40, 0), giro=(20, 34, 8)[k3], L=(.02, -.72, .80 + .06 * math.sin(tt * 9)), palma=((-.3, .2, -1), None), cierra=(.8, .3), cab=(3, 12, 5 * math.sin(tt * 6)), cejas=(.8, 0), boca=.15); en = V((.06, -.74, .82 + .06 * math.sin(tt * 9))); el.update(cab=((4, 10, 16)[k3], (-14, 0, 6)[k3], (0, 6, 14)[k3]), parp=(.34, .55, .85)[k3], cejas=(-.1, .3), giro=(-22, -10, -4)[k3])
        elif pl == 'F':  # desde aquí se ve la casa
            camara((.62, -2.55, 1.30), (mez(.60, .86, u(.8, 1.7)), .3, 1.06), 52); ver(P.todo + arbol(CG) + [CB.o] + arbol(EN) + arbol(MJ) + arbol(TR), False); el.update(loc=(.34, -.42, 0), giro=-2, L=(.66, -.30, 1.02), palma=((0, .3, -1), None), cierra=(.55, .3), cab=(-2, 18, 4 * math.sin(t * 5) * (be > .1)), cejas=(.6, -.6), parp=.12)
        elif pl == 'G':  # mira la casa… y enchufa
            camara((-.04, -3.20 + .16 * u(0, 3), 1.42), (-.04, .1, 1.04), 53); g_ = u(.2, .5) * (1 - u(1.1, 1.4)); m = V((-.10, -.74, .92)); q = u(1.9, 2.3); m = m.lerp(V((-.02, -.52, .78)), q); no.update(L=m, palma=((-.3, .2, -1), None), cierra=(.8, .3), cab=(-2, 18 + 26 * g_ - 20 * u(1.1, 1.4), 0), cejas=(.6 - .5 * u(1.4, 1.6), -.4), parp=.2 + .16 * u(1.4, 1.7)); en = m + V((.04, -.02, .02)); el.update(loc=(.60, -.46, 0), cab=(8 * u(2.2, 2.5), -20, 0), cejas=(.2, .4), parp=.36 + .4 * u(2.3, 2.6))
        else:            # todo para tu eléctrico
            camara((.06, -3.60 + .20 * u(0, 6), 1.42), (.06, .1, 1.04), 54); no.update(giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, -.1), R=(-.76, -.74, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); el.update(giro=-10, cab=(2, 0, 4 * math.sin(t * 2.4)), cejas=(.8, 0), parp=.10, boca=.12)
        en = V(en); EN.location = en; pc = V((.20, -.20, .62)); CB.pon([pc, pc + V((.10, -.10, -.22)), (pc + en) / 2 + V((0, -.10, -.42)), en + V((-.16, -.02, -.12)), en + V((-.08, 0, 0))], [.018]); P.pon(**no); E.pon(**el); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['pant'] = [V((.06 + x, -.24, z)) for x in (-.16, .16) for z in (.93, 1.27)]; d['km'] = [V((.06 + x, -.13, z)) for x in (-.25, .25) for z in (1.55, 1.79)]; d['casa'] = [V((1.55 + x, 2.95, z)) for x in (-.7, .7) for z in (.1, 1.55)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
