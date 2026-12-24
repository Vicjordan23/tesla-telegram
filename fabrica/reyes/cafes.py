"""Reel de Voltio (30/12): un café mientras carga… y otro, y otro. Uso: cafes.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelk', 0, 2.5, 0.4), ('elfoh', 14.24, 16.0, 3.8), ('noelk', 2.83, 3.85, 5.9), ('noelk', 18.77, 21.15, 12.9), ('elfoh', 16.27, 17.35, 17.6), ('noelk', 22.27, 25.31, 20.3)]
PL = [('A', 0, 3.6), ('B', 3.6, 5.7), ('C', 5.7, 7.5), ('D', 7.5, 12.6), ('E', 12.6, 15.4), ('F', 15.4, 17.3), ('G', 17.3, 19.9), ('H', 19.9, 26.5)]
VEZ = [(7.5, 40, 4), (8.9, 60, 9), (10.2, 80, 15), (11.4, 100, 24)]   # momento, batería y tazas
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_cafes.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); lv = mat('ledv', (.12, 1, .35), .4, em=6)
    # cargador, cable y mesita
    CG = vacio('carg', None, (.98, -.30, 0)); caja('cg1', (0, 0, .62), (.30, .18, 1.24), bla, CG, .05); caja('cg2', (0, -.093, .98), (.24, .010, .28), neg, CG, .02); aro('cg3', (0, -.10, .52), .055, .010, lv, CG, (math.pi / 2, 0, 0), 30); C1 = rotulo('', .080, (0, -.102, 1.01), CG, tw); C2 = rotulo('Cargando', .036, (0, -.102, .91), CG, mat('cgv', (.3, 1, .45), .5, em=3)); caja('cgn', (0, 0, 1.27), (.34, .22, .07), nie, CG, .03)
    CB = Tubo('cable', neg, 40, 12); CB.pon([(.98, -.40, .44), (.96, -.62, .12), (.84, -.66, .03), (.72, -.60, .12), (.68, -.50, .50)], [.014]); cil('clv', (.68, -.40, .52), (.68, -.51, .50), .040, neg); aro('clv2', (.68, -.445, .515), .052, .008, lv, None, (math.pi / 2, 0, 0), 28)
    MX, MY, MZ = .02, -1.02, .50; mad = mat('mad', (.34, .17, .075), .45, bump=.15, esc=12, coat=.2); cil('mt', (MX, MY, MZ - .03), (MX, MY, MZ), .36, mad, seg=48); cil('mp', (MX, MY, 0), (MX, MY, MZ - .03), .035, mat('orm', (1, .62, .18), .25, me=1)); cil('mb', (MX, MY, 0), (MX, MY, .025), .18, bpy.data.materials['orm'], seg=32)
    # tazas: se van juntando en torres
    caf = mat('cafe', (.045, .018, .008), .15, coat=1)
    def taza(n):
        e = vacio(n); torno('tz', [(.001, 0), (.036, .002), (.046, .070), (.041, .068), (.032, .010), (.001, .008)], bla, e, 28); aro('tz3', (.052, 0, .038), .020, .006, bla, e, (math.pi / 2, 0, 0), 18); return e
    TT = []; rn = np.random.default_rng(2); PIL = [(-.24, .05), (-.13, .15), (-.15, -.08), (.24, .04), (.13, .15), (.15, -.08)]
    for i in range(24):
        e = taza('taza_'); p = i % 6; h = i // 6; x, y = PIL[p]; e.location = (MX + x + rn.uniform(-.006, .006) * h, MY + y, MZ + .052 * h); e.rotation_euler = (0, 0, rn.uniform(0, 6)); TT.append(e)
    TM = taza('tazam'); cil('tzc', (0, 0, .058), (0, 0, .061), .040, caf, TM); hu = mat('humo', (.8, .85, .95), 1); hu.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .10; HU = [esf('hum', (0, 0, 0), .02, hu, seg=10) for _ in range(5)]
    P3 = papa_noel('noelf')   # estela: el mismo Papá Noel, repetido, cuando va acelerado
    for o in P3.todo: o.hide_render = True

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (boca_de(ENV.get(k, []), T) for k in ('noelk', 'elfoh')); n_, ba = 0, 4
        for h, c, q in VEZ:
            if T >= h: n_, ba = q, c
        if 3.6 <= T < 7.5: ba, n_ = 20, 1
        if pl in 'GH': n_ = 24
        ac = {4: .2, 9: .45, 15: .75, 24: 1.}.get(n_, 0) if pl in 'DE' else 0; vib = lambda f, k_=1.: math.sin(T * 71 + f) * ac * k_
        nieva(T * (4 if pl == 'D' else 1), None if pl in 'ADFGH' else -.2); emision(led, 6); C1.data.body = f'{ba} %'; C2.data.body = 'Cargando' if ba < 100 else 'Completo'; X1.data.body = 'Batería'; X2.data.body = f'{ba} %'; X3.data.body = 'Cargando' if ba < 100 else 'Listo'; X4.data.body = ''; barra(ba / 100); PA.location = (.50, .10, 1.06); PA.rotation_euler = (math.radians(-8), 0, math.radians(-10)); LP.data.energy = .25; LP.location = (.40, -.2, 1.1)
        ver(P.todo + E.todo, True); ver(P3.todo, False); [ver(arbol(e), i < n_) for i, e in enumerate(TT)]; tm = pl in 'ACD'; hv = False
        h = V((-.18, -.92, .82)); no = dict(loc=(-.42, -.62, 0), giro=14, boca=bn, parp=max(.18, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=h, R=(-.68, -.94, .80), palma=((-.5, .4, 0), None), cierra=(.6, .3)); el = dict(loc=(.44, -.58, 0), giro=-14, boca=be, parp=max(.06, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(.58, -.88, .68), R=(.30, -.88, .68))
        if pl == 'A':    # un café mientras carga
            camara((.02, -4.0 + .25 * suave(t, 0, 3.5), 1.42), (.02, .1, .92), 52); no.update(cab=(0, 12, 0), cejas=(.5, 0)); el.update(cab=(0, -18, 0), cejas=(.6, 0))
        elif pl == 'B':  # va por el veinte por ciento
            camara((.66, -2.42 + .06 * suave(t, 0, 2), 1.24), (.66, -.5, 1.02), 46); el.update(giro=6, cab=(0, 30 * (1 - suave(t, .8, 1.0)) - 10, 0), cejas=(.7, 0), L=(.64, -.78, .92), palma=((0, -.3, 1), None), cierra=(.1, .3)); ver(P.todo + arbol(TM), False)
        elif pl == 'C':  # pues otro café
            camara((-.36, -2.02 + .06 * suave(t, 0, 1.8), 1.40), (-.36, -.5, 1.20), 43); no.update(giro=8, cab=(0, 10, 4), cejas=(.8, 0), L=(-.18, -.92, .96)); ver(E.todo, False)
        elif pl == 'D':  # tazas y más tazas, cada vez más despierto
            i_ = sum(T >= q[0] for q in VEZ) - 1; tt = T - VEZ[i_][0]; z_ = salto(tt, 0, .3); d_ = VEZ[i_ + 1][0] - VEZ[i_][0] if i_ < 3 else 1.2; camara((.0, -3.55 + .06 * i_, 1.40), (.0, .1, .98), 51); q = suave(tt, .25, .42) * (1 - suave(tt, d_ - .45, d_ - .3)); h = V((-.18, -.92, .82)).lerp(V((-.31, -.86, 1.05)), q); no.update(L=h + V((vib(0, .006), 0, vib(1, .006))), R=(-.68 + vib(3, .008), -.94, .80 + vib(4, .008)), cab=(-9 * q + vib(2, 2.5), 6 * (1 - q), 5 * (1 - z_) + vib(5, 2.5)), cejas=(.3 + .35 * i_, -.1 * i_), parp=(.14, .06, 0, 0)[i_] if i_ > 1 else max((.14, .06, 0, 0)[i_], parpadeo(T)), lad=vib(6, 1.2)); el.update(cab=(0, -22, -5 * (1 - z_)), cejas=(.4 + .25 * i_, -.2 * i_), parp=(.2, .12, .05, .0)[i_])
        elif pl == 'E':  # ¡vámonos, vámonos, vámonos!
            camara((-.36 + vib(0, .004), -1.92 + .22 * suave(t, 0, 2.8), 1.42 + vib(1, .004)), (-.37, -.5, 1.24), 43); no.update(giro=4, cab=(vib(2, 3), 14 * math.sin(t * 9), vib(5, 3)), ojos=(9 * math.sin(T * 23), 4 * math.sin(T * 31)), cejas=(1.5, -.5 + vib(3, .3)), parp=-.10, L=(-.14 + vib(4, .02), -.90, 1.02 + .05 * math.sin(T * 19)), R=(-.62 + vib(7, .02), -.90, 1.02 - .05 * math.sin(T * 19)), palma=((0, -1, .1),) * 2, cierra=(.05, .05)); ver(E.todo, False)
        elif pl == 'F':  # da vueltas alrededor del trineo a toda velocidad
            camara((.0, -4.0, 1.44), (.0, .1, .92), 53); w = t * 7.4 + 2.4
            for r, d in ((P, 0), (P3, .34)): f = w - d; x, y = 1.05 * math.cos(f), .22 + .86 * math.sin(f); ver(r.todo, True); k_ = dict(loc=(x, y, 0), giro=math.degrees(math.atan2(math.cos(f), -math.sin(f))) + 90, paso=T * 30, cab=(6, 0, 0), cejas=(1.4, -.5), parp=0, boca=.7, incl=12); r.pon(**k_)
            el.update(loc=(.30, -1.0 + .0, 0), giro=0, L=(.44, -1.30, .68), R=(.16, -1.30, .68), cab=(0, 34 * math.cos(w), 0), cejas=(1.2, -.6), parp=.04); el['loc'] = (.40, -.95, 0); el.update(L=(.54, -1.25, .68), R=(.26, -1.25, .68)); [ver(arbol(e), True) for e in TT]; E.pon(**el)
        elif pl == 'G':  # conduzco yo
            camara((.42, -1.86 + .06 * suave(t, 0, 2.4), 1.22), (.43, -.5, 1.06), 42); el.update(giro=-4, cab=(2, 0, 4 * math.sin(t * 4) * (be > .1)), cejas=(-.3, .3), parp=.38); ver(P.todo, False)
        else:            # carga en casa: el duende al volante y Papá Noel vibrando
            ac = .35; camara((.0, -3.72 + .20 * suave(t, 0, 6), 1.44), (.0, .1, 1.0), 52); el.update(loc=(.24, .12, .20), giro=-4, L=(.50, -.10, .90), R=(.34, -.12, .90), palma=((-.4, 0, -1), (.4, 0, -1)), cierra=(.6, .6), cab=(0, 0, 5 * math.sin(t * 2.4)), cejas=(.4, 0)); no.update(loc=(-.42, .10, .14), giro=8, cab=(vib(1, 2) + 3 * math.sin(t * 3) * (bn > .1), 0, vib(2, 2)), cejas=(1.2, -.4), parp=-.05, L=(-.20 + vib(3, .01), -.20, 1.02 + .03 * math.sin(t * 5)), R=(-.62 + vib(4, .01), -.18, .84), palma=((0, -1, .1), None), cierra=(.15, .3))
        ver(arbol(TM), tm); TM.location = V(no['L']) + V((-.045, -.035, .045)); TM.rotation_euler = (0, 0, 3.0) if pl != 'D' else (math.radians(38 * suave(h.z, .95, 1.04)), 0, 3.0)
        for i, o in enumerate(HU): u = (T * .8 + i / 5) % 1; o.location = TM.location + V((.012 * math.sin(6 * u + i), 0, .07 + .13 * u)); o.scale = (.5 + u,) * 3; o.hide_render = pl not in 'AC' or u > .85
        if pl != 'F': P.pon(**no); E.pon(**el)
        return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['tazas'] = [V((x, MY, z)) for x in (MX - .30, MX + .30) for z in (MZ, MZ + .26)]; d['carg'] = [CG.matrix_world @ V((x, -.1, z)) for x in (-.13, .13) for z in (.83, 1.13)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
