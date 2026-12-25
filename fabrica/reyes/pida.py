"""Reel de Recetas (3/1): «harina, la que pida»… y Papá Noel le pregunta a la masa. Uso: pida.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('elfoj', 10.08, 11.78, 0.5), ('noelp', 11.63, 12.63, 5.1), ('pavoj', 7.4, 8.21, 7.15), ('noelp', 13.24, 14.09, 8.6), ('pavoj', 7.4, 8.21, 13.2), ('pavoj', 8.63, 12.41, 20.5)]
PL = [('A', 0, 3.2), ('B', 3.2, 6.4), ('C', 6.4, 8.4), ('D', 8.4, 10.0), ('E', 10.0, 12.6), ('F', 12.6, 14.2), ('G', 14.2, 16.2), ('H', 16.2, 20.2), ('I', 20.2, 26.5)]
PUM = 15.7   # la nube
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    from salon import rotulo
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); E = duende(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_pida.json')); bla, lat, mad = K.bla, K.lat, K.mad; K.noche(1); K.ltu.data.energy = 0; K.laf.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + [K.nota] + arbol(A.di) + arbol(K.AF) + [o for o in N.C.objects if o.name.startswith('vaso')]: o.hide_render = True
    BX, BY = .06, -.12; ha = mat('harina', (.92, .90, .84), .95, sss=.1, bump=.5, esc=70); BO = vacio('bol', None, (BX, BY, Z)); torno('bo', [(.001, .004), (.07, .004), (.145, .07), (.175, .135), (.180, .138), (.166, .135), (.135, .074), (.06, .014), (.001, .014)], mat('bolm', (.10, .30, .55), .3, coat=.6), BO, 48); MS = fundir('masa', [((0, 0, .06), (.12, .12, .045)), ((.03, .02, .085), (.07, .06, .03)), ((-.04, -.02, .08), (.06, .06, .03))], mat('masam', (.80, .62, .36), .7, sss=.1), BO, .010, 6)
    MT = fundir('monte', [((.10 * math.cos(i * 2.4) * math.sqrt(i / 14), .10 * math.sin(i * 2.4) * math.sqrt(i / 14), .10 * (1 - i / 14)), (.10, .10, .07)) for i in range(14)], ha, None, .012, 6, .004, 50)
    # saco de harina y libro de la abuela
    SA = vacio('saco'); pa = mat('papels', (.80, .70, .52), .9, bump=.4, esc=30); caja('sa', (0, 0, 0), (.20, .12, .30), pa, SA, .03); caja('sa2', (0, 0, .165), (.19, .05, .06), pa, SA, .02); caja('sa3', (0, -.0605, -.01), (.15, .004, .14), bla, SA, .004); rotulo('HARINA', .032, (0, -.064, .01), SA, mat('tins', (.55, .03, .04), .6)); [cil('esp', (x * .03, -.064, -.055), (x * .03, -.064, -.02), .004, lat, SA) for x in (-1, 0, 1)]
    LI = vacio('libro'); cub = mat('cub', (.50, .06, .08), .7); [caja('li', (x * .085, .008, 0), (.17, .012, .23), cub, LI, .004) for x in (-1, 1)]; [caja('li2', (x * .082, .0, 0), (.155, .012, .21), bla, LI, .006) for x in (-1, 1)]; rotulo('Recetas', .034, (.085, .0145, .04), LI, lat).rotation_euler = (math.pi / 2, 0, math.pi); rotulo('de la abuela', .020, (.085, .0145, .0), LI, lat).rotation_euler = (math.pi / 2, 0, math.pi)
    CH = [(esf('cho', (0, 0, 0), .012, ha, seg=8), *np.random.default_rng(i).random(4)) for i in range(70)]; NB = [(esf('nub', (0, 0, 0), .10, ha, seg=16), *np.random.default_rng(90 + i).random(4)) for i in range(34)]
    # montoncitos en gorros y hombros, y la harina que cubre la mesa
    BL = [fundir('acum', [((0, .0, .33 if r is not P else .30), (.13, .12, .04)), ((.06, .0, .345 if r is not P else .315), (.08, .08, .04))], ha, r.c, .010, 5) for r in (P, E)] + [esf('hom', (x * .20, 0, .88), (.10, .09, .03), ha, r.r, 14) for r in (P, E) for x in (-1, 1)]; ME = fundir('mesah', [((-.85 + .17 * i, -.12 + .08 * (i % 3 - 1), Z - .005), (.16, .20, .030 + .02 * (i % 2))) for i in range(11)], ha, None, .016, 6, .004, 40)
    luz('Lfre2', 'AREA', (-.6, -3.2, 2.0), 32, (1, .86, .70), 1.6, (0, .2, .9)); BLC = (.90, .88, .82); TIN = []
    for m in bpy.data.materials:   # telas y pieles que se vuelven blancas
        if m.name.split('.')[0] in ('noelropa', 'noelcapa', 'noelpiel', 'elforopa', 'elfocapa', 'elfopiel', 'elfobanda', 'elfopelo') and m.use_nodes: i_ = m.node_tree.nodes['Principled BSDF'].inputs['Base Color']; TIN.append((i_, tuple(i_.default_value), .55 if 'piel' in m.name else .86))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, bp = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelp',), ('elfoj',), ('pavoj',))); u = lambda x, y: suave(t, x, y); wh = 1 if T > PUM + .12 else 0
        for i_, c, k in TIN: i_.default_value = (*[mez(x, y, k * wh) for x, y in zip(c[:3], BLC)], 1)
        ver(BL + [ME], wh); ver(P.todo + E.todo, True); ver(BL + [ME], wh); ver(A.todo, pl in 'CFHI'); ver(arbol(A.di), False); ver(arbol(SA), pl in 'DEFG'); ver(arbol(LI), pl in 'ABDHI'); ver([MS], T < 11)
        q = suave(T, 10.5, 12.6) * .55 + suave(T, 14.4, PUM) * .45; ver([MT], q > .02); MT.location = (BX, BY, Z + .07 + .02 * q); MT.scale = (.6 + 1.4 * q, .6 + 1.2 * q, .4 + 2.1 * q)
        NX = .16; no = dict(loc=(NX, .52, 0), giro=0, boca=bn, parp=max(.18, parpadeo(T)), incl=3, L=(NX + .28, .06, Z + .05), R=(NX - .30, .06, Z + .05), palma=((0, -.2, -1),) * 2); lh = V((-.52, .04, .98)); el = dict(loc=(-.60, .48, 0), giro=14, boca=be, parp=max(.06, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=lh + V((.17, .02, -.06)), R=lh + V((-.17, -.02, -.06)), palma=((-1, 0, .2), (1, 0, .2)), cierra=(.5, .5), cab=(12, 0, 0), ojos=(0, -6)); LI.location = lh; LI.rotation_euler = (math.radians(28), 0, math.radians(180 + 12)); av = dict(loc=(.70, .10, Z - .60), giro=-24, boca=bp, parp=max(.34, parpadeo(T, .3)), cola=.2, cejas=(-.1, .7))
        lh.z = .86; LI.location = lh; el.update(L=lh + V((.17, .02, -.06)), R=lh + V((-.17, -.02, -.06)))
        if pl == 'A':    # harina, la que pida
            camara((-.20, -2.75 + .14 * u(0, 3), 1.36), (-.20, .3, 1.02), 52); no.update(cab=(4, -24 * (1 - u(2.0, 2.3)), 0), cejas=(.4 + .4 * u(2.0, 2.3), 0), ojos=(0, -8 * u(2.0, 2.3)), parp=.2); el.update(cab=(12 - 14 * u(1.9, 2.2), 14 * u(1.9, 2.2), 4 * math.sin(t * 5) * (be > .1)), cejas=(.7, 0))
        elif pl == 'B':  # acerca la oreja
            camara((.06, -1.85 + .16 * u(0, 3), 1.16), (.02, .1, .94), 49); g_ = u(.2, .8) * (1 - u(2.0, 2.4)); no.update(loc=(.20, .42 - .06 * g_, -.14 * g_), incl=3 + 30 * g_, cab=(10 * g_, -30 * g_, 34 * g_), ojos=(-6 * g_, 0), cejas=(.8 - .7 * u(2.3, 2.5), .3 * u(2.3, 2.5)), parp=.16 + .14 * u(2.3, 2.5), R=(-.18, .02, .74 + .12 * g_), palma=((0, -.2, -1), (1, 0, 0) if g_ > .3 else (0, -.2, -1)), cierra=(.05, .1)); el.update(loc=(-.66, .48, 0), cab=(6, 26, 0), cejas=(.9, -.3), ojos=(4, -4))
        elif pl == 'C':  # el pavo, por detrás del bol
            camara((.36, -1.55 + .08 * u(0, 2), .98), (.40, .1, .86), 46); g_ = u(.1, .4) * (1 - u(1.6, 1.85)); ver(E.todo + arbol(LI), False); av.update(loc=(.60, .08, Z - .62 + .32 * g_), giro=-10, cab=(6, -34, 0), ojos=(-5, 0), cejas=(-.2, .9), parp=.40); no.update(loc=(-.10, .50, 0), cab=(10, -10, 0), ojos=(0, -8), cejas=(.2, .2), L=(.14, .08, Z + .05), R=(-.40, .08, Z + .05))
        elif pl == 'D':  # ¡ha dicho más!
            camara((.06, -1.95 + .2 * u(0, .3), 1.32), (.02, .3, 1.10), 47); h = V((.44, .06, 1.02)); no.update(cab=(-4, -12, 5 * math.sin(t * 8) * (bn > .1)), cejas=(1.2, -.4), parp=.02, L=h + V((.02, 0, -.06)), palma=((-1, 0, 0), (0, -.2, -1)), cierra=(.6, .1)); SA.location = h + V((-.09, -.02, .06)); SA.rotation_euler = (0, .1, 0); el.update(cab=(0, 20, 0), cejas=(1, -.4), parp=0)
        elif pl in 'EFG':  # venga harina
            camara((-.02, -2.35 + .10 * u(0, 2.5), 1.34), (-.02, .2, 1.0), 50); fz = .5 + .5 * math.sin(T * 13); h = V((BX + .16, -.02, 1.12 + .05 * fz)); no.update(L=h + V((.13, .02, .03)), R=h + V((-.16, .02, .06)), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.4, .4), cab=(6, 4, 3 * math.sin(T * 13)), ojos=(0, -8), cejas=(1, -.2), parp=.12, incl=5); SA.location = h; SA.rotation_euler = (math.radians(20), math.radians(128 + 12 * fz), 0); el.update(cab=(0, 16, 0), cejas=(1.1, -.6), parp=0)
            if pl == 'F':    # más
                camara((.42, -1.60 + .06 * u(0, 2), 1.02), (.42, .1, .92), 46); g_ = u(.05, .3); ver(E.todo, False); av.update(loc=(.66, .06, Z - .62 + .34 * g_), giro=-10, cab=(6, -30, 0), ojos=(-5, 0), cejas=(-.2, .9), parp=.40); no.update(loc=(-.10, .52, 0), L=(.16, .06, 1.10), R=(-.34, .06, 1.02)); SA.location = (-.10, .0, 1.12)
            if pl == 'G' and T > PUM: camara((-.02 + .03 * math.sin(T * 60) * math.exp(-4 * (T - PUM)), -2.25, 1.34), (-.02, .2, 1.0), 50)
        elif pl == 'H':  # blancos como la pared
            camara((-.02, -2.30 + .30 * u(0, 3.6), 1.34), (.02, .2, 1.02), 52); no.update(cab=(0, 0, 0), cejas=(.6, 0), ojos=(0, 0), parp=1 if t < .7 or 1.1 < t < 1.25 else .14, L=(.44, .06, Z + .12), R=(-.10, .06, Z + .12)); ver(arbol(LI), False); el.update(loc=(-.58, .46, 0), giro=10, cab=(0, 0, 0), ojos=(0, 0), parp=1 if t < 1.0 or 1.5 < t < 1.65 else .02, cejas=(.7, -.4), L=(-.40, .04, Z + .12), R=(-.76, .04, Z + .12), palma=((0, -.2, -1),) * 2, cierra=(.1, .1)); g_ = u(1.7, 2.1); av.update(loc=(.70, .02, Z - .62 + .62 * g_), giro=-14, cab=(0, -20 * (1 - u(2.6, 2.8)), 0), cejas=(-.3, .9), parp=.44)
        else:            # con las cantidades, en la web
            camara((.06, -2.62 + .20 * u(0, 6), 1.38), (.06, .3, 1.04), 53); av.update(loc=(.56, -.04, Z), giro=-8, cab=(-2 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * math.sin(t * 2.4)), cejas=(.5, 0), cola=.8, alas=((10, 0), (40 + 10 * math.sin(t * 5), 40))); no.update(loc=(.02, .60, 0), L=(.20, .16, Z + .12), R=(-.24, .16, Z + .12), cab=(2, 16, 0), cejas=(.5, 0), parp=.3); el.update(loc=(-.62, .50, 0), cab=(0, 14, 0), ojos=(0, 0), cejas=(.6, 0)); ver(arbol(LI), False); el.update(L=(-.44, .06, Z + .12), R=(-.80, .06, Z + .12), palma=((0, -.2, -1),) * 2, cierra=(.1, .1))
        for o, p, q_, r, v in CH:   # el chorro
            f = (T * 2.1 + p) % 1; k = pl == 'E' and t > .35 or pl == 'G' and T < PUM; ver([o], k); o.location = (BX + .05 + (.10 * (q_ - .5)) * (1 + f), -.06 + .08 * (r - .5) - .05 * f, 1.03 - .34 * f * f - .02); o.scale = (.8 + 1.3 * v,) * 3
        for o, p, q_, r, v in NB:   # la nube, de bolas que crecen y se van
            f = (T - PUM + .10) / .55; k = 0 < f < 1; ver([o], k)
            if k: an = 6.28 * p; o.location = (BX + (.1 + 1.0 * f) * math.cos(an) * (.4 + q_), -.25 + .35 * (r - .5), Z + .15 + (.1 + .9 * f) * (.2 + v)); o.scale = (4.2 * math.sin(math.pi * min(1, f * 1.05)) * (.6 + .6 * q_),) * 3
        P.pon(**no); E.pon(**el); A.pon(**av); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        d['bol'] = [V((BX + x, BY, Z + z)) for x in (-.2, .2) for z in (0, .3)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
