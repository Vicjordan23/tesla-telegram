"""Reel de Recetas (27/12): tres días cenando sobras. Uso: sobras.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 25.0
LINEAS = [('noeld', 20.34, 21.16, 0.4), ('pavod', 1.62, 2.48, 2.0), ('noeld', 21.52, 21.94, 3.7), ('pavod', 2.8, 3.6, 4.95), ('noeld', 21.52, 21.94, 7.0), ('pavod', 4.22, 5.12, 8.45), ('noeld', 22.48, 22.96, 9.9), ('pavod', 5.58, 6.45, 12.0), ('noeld', 23.48, 24.38, 15.0), ('pavod', 6.82, 11.06, 17.1)]
PL = [('A', 0, 3.2), ('B', 3.2, 6.3), ('C', 6.3, 9.5), ('D', 9.5, 11.2), ('E', 11.2, 13.4), ('F', 13.4, 16.7), ('G', 16.7, 25.0)]
CAMP = (1.95, 4.95, 8.45)   # cuándo se levanta la campana cada noche
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    from salon import rotulo
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_sobras.json')); bla, dor = K.bla, K.dor; K.noche(1); K.ltu.data.energy = 0; K.laf.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + [K.nota] + arbol(A.di): o.hide_render = True
    for o in N.C.objects:
        if o.name.startswith('vaso'): o.hide_render = True
    # calendario de taco
    CA = vacio('calen', None, (-.485, -.24, Z)); caja('k1', (0, .02, .13), (.24, .05, .27), mat('kmad', (.30, .15, .06), .5), CA, .01); caja('k2', (0, -.008, .12), (.20, .012, .22), bla, CA, .003); caja('k3', (0, -.010, .205), (.20, .014, .05), mat('krojo', (.75, .03, .04), .5), CA, .002); ne = mat('ktinta', (.03, .03, .035), .6); DI = rotulo('25', .135, (0, -.016, .105), CA, ne); rotulo('DICIEMBRE', .0235, (0, -.019, .205), CA, mat('kbl', (1, 1, 1), .6, em=.4)); HO = caja('k4', (0, -.016, .10), (.20, .002, .16), bla, CA, .001)
    # plato con campana: sobras o croquetas
    PX, PY = .16, -.13; PP = vacio('platos', None, (PX, PY, Z)); torno('pl', [(.001, .006), (.12, .006), (.175, .028), (.18, .031), (.17, .022), (.11, .0), (.001, .0)], bla, PP, 48); rn = np.random.default_rng(6)
    SO = vacio('sobra', PP); fundir('s1', [((rn.uniform(-.07, .07), rn.uniform(-.06, .06), .035 + .02 * rn.random()), (rn.uniform(.03, .05), rn.uniform(.03, .05), .028)) for _ in range(9)], mat('guiso', (.24, .15, .07), .45, bump=.8, esc=60, coat=.3), SO, .008, 3); [caja('s2', (rn.uniform(-.08, .08), rn.uniform(-.07, .05), .072), (.026, .022, .02), mat(f'sc{i % 3}', ((.75, .25, .04), (.16, .32, .06), (.62, .52, .30))[i % 3], .6), SO, .006, rn.uniform(0, 90)) for i in range(12)]
    CRO = vacio('crok', PP)
    for i in range(12): a = i * 2.4; r = .040 * math.sqrt(i % 8); o = esf('cr', (r * math.cos(a), r * math.sin(a), .034 + .036 * (i // 8)), (.028, .046, .027), dor, CRO, 20); o.rotation_euler.z = a * 1.7
    CM = vacio('campana'); torno('cm', [(.165, 0), (.163, .04), (.145, .10), (.105, .145), (.05, .168), (.001, .172)], mat('platac', (.80, .80, .82), .12, me=1), CM, 48, grosor=.004); esf('cm2', (0, 0, .185), (.018, .018, .018), mat('platac', (0, 0, 0)), CM)
    GO = vacio('toque', A.c, (0, .012, .085)); tela = mat('tela', (.88, .88, .86), .85, sheen=.4); torno('to1', [(.082, -.02), (.086, .055)], tela, GO, 40, grosor=.006); fundir('to2', [((.055 * math.cos(a), .055 * math.sin(a), .085), (.052, .052, .045)) for a in np.linspace(0, 6.28, 8)[:-1]] + [((0, 0, .10), (.07, .07, .05))], tela, GO, .008, 3)
    CQ = esf('croqn', (0, 0, 0), (.028, .046, .027), dor)
    # torre de táperes que va creciendo
    TU = []; cols = [(.10, .35, .60), (.70, .10, .10), (.85, .55, .08), (.12, .42, .20)]
    for i in range(9): e = vacio('tap', None, (-.10 + .02 * math.sin(i * 2.1), .22, Z + .085 * i)); caja('ta1', (0, 0, .034), (.22, .16, .066), mat('tapc', (.72, .76, .78), .3, coat=.4), e, .014); caja('ta2', (0, 0, .073), (.235, .175, .018), mat(f'tapt{i % 4}', cols[i % 4], .4), e, .007); e.rotation_euler.z = math.radians(9 * math.sin(i * 1.7)); TU.append(e)
    luz('Lfre2', 'AREA', (-.8, -3.2, 2.0), 34, (1, .86, .70), 1.6, (0, .2, .9))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bp = (boca_de(ENV.get(k, []), T) for k in ('noeld', 'pavod')); dia = 0 if T < 3.2 else 1 if T < 6.3 else 2
        ver(P.todo + A.todo, True); ver(arbol(A.di), False); ver(arbol(GO), True); K.AF.location = (.98, .06, Z); K.tc_.body = '200°' if dia == 2 else '--'; emision(K.vent, 1.0 * (dia == 2))
        fin = T > 23.2; DI.data.body = str(25 + dia + fin); u = {0: 1, 1: suave(T, 3.25, 3.55), 2: suave(T, 6.35, 6.65)}[dia] if not fin else suave(T, 23.2, 23.5); HO.location = (.10 * u, -.016 - .35 * math.sin(u * 2.6), .10 - .30 * u * u); HO.rotation_euler = (u * 2.2, u * 1.4, 0); ver([HO], 0 < u < 1)
        ver(arbol(SO), dia < 2); ver(arbol(CRO), dia == 2); [ver(arbol(e), i < (1, 3, 5)[dia] + (4 if fin else 0) and pl not in 'DF') for i, e in enumerate(TU)]; ver([CQ], False)
        h = suave(T, CAMP[dia], CAMP[dia] + .3); CM.location = (PX - .16 * h, PY - .02 * h, Z + .012 + .30 * h); CM.rotation_euler = (0, -.5 * h, 0); ver(arbol(CM), pl in 'ABC')
        can = (0, .5, 1)[dia]; av = dict(loc=(-.30, .14, Z), giro=14, boca=bp, parp=max(.10, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=.8, cejas=(.3, .2), alas=((14 + 40 * h, 20 + 60 * h), (18, 0))); no = dict(loc=(.44, .74, 0), giro=-14, boca=bn, parp=max(.14 + .16 * can, parpadeo(T)), incl=3 + 5 * can + 1.2 * math.sin(T * 1.6), L=(.68, .36, Z + .05), R=(.22, .36, Z + .05), palma=((0, -.2, -1),) * 2)
        if pl in 'ABC':  # tres noches, el mismo plato
            camara((.0, -2.60 + .10 * suave(t, 0, 3.2), 1.36), (.0, .3, 1.02), 52); ca = suave(T, CAMP[dia] + .25, CAMP[dia] + .5)
            no.update(cab=(4 + 10 * can * (1 - ca) + 12 * ca * (dia < 2), -20 + 6 * ca, 6 * can), ojos=(-6, -8 * ca), cejas=((.9, .2, -.5)[dia] + (0 if dia < 2 else 1.7 * ca), (.0, .4, .2)[dia]), parp=max((.10, .26, .40)[dia] * (1 - .8 * ca * (dia == 2)), parpadeo(T))); av.update(cab=(0, 16 * (1 - ca) - 6 * ca, 4 * math.sin(t * 4) * (bp > .1)), cejas=(.5 if dia < 2 else .9, .1), parp=.12 if dia < 2 else .28)
        elif pl == 'D':  # ¡por fin!
            k = abs(math.sin(t * 9)) * (t < 1.1); camara((.40, -.95, 1.34), (.44, .6, 1.24), 42); no.update(loc=(.44, .74, .03 * k), giro=-6, incl=0, cab=(-10 - 4 * k, 0, 4 * math.sin(t * 9)), cejas=(1.3, -.6), parp=.05, L=(.72, .42, 1.12 + .05 * k), R=(.16, .42, 1.12 + .05 * k), palma=((0, -1, .1), (0, -1, .1)), cierra=(.05, .05)); ver(A.todo + arbol(GO), False)
        elif pl == 'E':  # de sobras
            camara((-.28, -1.08 + .08 * suave(t, 0, 2.2), 1.50), (-.30, .1, 1.44), 42); q = suave(t, .55, .7); av.update(giro=0, cab=(-4 * q, 20 * (1 - q), 0), ojos=(12 * (1 - q), 0), cejas=(-.3, .6), parp=.42, cuello=(0, 0, .04), alas=((16, 0), (16, 0))); ver(P.todo, False)
        elif pl == 'F':  # las prueba… y están buenísimas
            camara((.40, -1.02 + .08 * suave(t, 0, 3), 1.24), (.44, .5, 1.12), 40); m_ = suave(t, .15, .55); s_ = suave(t, .72, .95); mu = V((.44, .42, 1.045)); pr = V((.24, .30, .72)).lerp(mu + V((-.10, -.075, -.055)), m_ * (1 - s_)); ma = .35 * abs(math.sin(t * 9)) * (.72 < t < 1.5 or t > 2.9); g_ = suave(t, 1.05, 1.3); no.update(giro=-4, incl=0, cab=(4 - 6 * g_, 0, 5 * math.sin(t * 3) * g_), cejas=(-.2 + 1.2 * g_, .4 - .4 * g_), parp=max(.34 - .2 * g_, parpadeo(T)), boca=max(bn, ma, .75 * (.45 < t < .72)), R=pr, L=(.66, .38, .70), palma=((0, -.2, -1), (.9, .3, .5)), cierra=(.3, .6)); CQ.location = pr + V((.075, .02, .045)); CQ.rotation_euler = (0, 0, 1.2); ver([CQ], t < .70); ver(A.todo + arbol(GO), False)
        else:            # las croquetas, en la web
            camara((.0, -2.68 + .20 * suave(t, 0, 6), 1.38), (.0, .3, 1.02), 53); ma = .3 * abs(math.sin(t * 8)) * (not fin); av.update(giro=8, cola=1, cab=(-3 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * math.sin(t * 2.4)), cejas=(.5, .2), alas=((40 + 10 * math.sin(t * 5), 50), (30, 10)), cuello=(0, 0, .03)); no.update(cab=(8 - 6 * fin, -6 - 20 * fin, 4 * math.sin(t * 2)), cejas=(.6 + .8 * fin, 0 - .3 * fin), parp=max(.30 - .25 * fin, parpadeo(T)), boca=ma, R=(.24, .36, .80), cierra=(.25, .5))
        P.pon(**no); A.pon(**av); return pl

    def cajas():
        d = {}
        if not P.todo[1].hide_render: q = P.c.matrix_world; d['hnoel'] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[1].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.17, .17) for z in (-.15, .28)]
        d['cal'] = [CA.matrix_world @ V((x, -.02, z)) for x in (-.13, .13) for z in (0, .28)]; d['plato'] = [PP.matrix_world @ V((x, 0, z)) for x in (-.19, .19) for z in (0, .12)]; n = [e for e in TU if not e.children[0].hide_render]
        if n: d['taper'] = [V((x, .14, z)) for x in (-.24, .04) for z in (Z, n[-1].location.z + .09)]
        return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
