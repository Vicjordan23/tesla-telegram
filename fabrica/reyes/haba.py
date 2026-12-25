"""Reel de Recetas (5/1): a quien le toca el haba, paga. Y a Papá Noel le toca. Uso: haba.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.0
LINEAS = [('elfok', 5.94, 8.31, 0.6), ('elfok', 8.74, 10.05, 11.2), ('noels', 9.55, 10.6, 13.0), ('pavok', 8.19, 9.2, 18.8), ('pavok', 10.05, 14.08, 21.1)]
PL = [('A', 0, 3.6), ('B', 3.6, 6.2), ('C', 6.2, 8.8), ('D', 8.8, 10.8), ('E', 10.8, 12.8), ('F', 12.8, 14.8), ('G', 14.8, 18.0), ('H', 18.0, 20.8), ('I', 20.8, 27.0)]
CRAC = 7.1; GLUP = 9.7; HIPO = (15.4, 16.2, 17.0)
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); E = duende(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_haba.json')); bla = K.bla; K.noche(1); K.ltu.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + arbol(K.AF) + [K.nota, K.laf] + arbol(A.di) + [o for o in N.C.objects if o.name.startswith('vaso')]: o.hide_render = True
    ver(K.CC, False)
    # roscón entero, roscón empezado y tres trozos
    ma = mat('masa', (.62, .27, .06), .5, coat=.45, bump=.35, esc=30, sss=.05); nat = mat('nata', (.95, .92, .84), .6, sss=.2); fr = [mat(f'fru{i}', c, .2, coat=1, sss=.2) for i, c in enumerate(((.75, .03, .03), (.10, .42, .06), (.90, .42, .03)))]; az = mat('azu', (.95, .95, .93), .9)
    def rosca(n, a0, a1, par):
        g = [(.155 + .058 * math.cos(q), .052 + .044 * math.sin(q)) for q in np.linspace(0, 6.283, 22)]; torno(n, g, ma, par, 72, None, (a0, a1)); torno(n + 'n', [(.155 + .060 * math.cos(q), .046 + .013 * math.sin(q)) for q in np.linspace(0, 6.283, 14)], nat, par, 72, None, (a0 + .01, a1 - .01))
        for i in range(16):
            a = i * .3927 + .1
            if a0 + .08 < a < a1 - .08: o = esf(n + 'f', (.155 * math.cos(a), .155 * math.sin(a), .096), (.030, .013, .009), fr[i % 3], par, 14); o.rotation_euler.z = a + .5; [esf(n + 'z', ((.155 + .02 * math.cos(j * 2)) * math.cos(a + .16 + .02 * j), (.155 + .02 * math.cos(j * 2)) * math.sin(a + .16 + .02 * j), .094), .0055, az, par, 6) for j in range(4)]
    miga = mat('miga', (.86, .66, .36), .9, bump=.6, esc=50)
    def corte(par, *an):
        for q in an: o = esf('corte', (.155 * math.cos(q), .155 * math.sin(q), .052), (.056, .010, .042), miga, par, 20); o.rotation_euler.z = q; o = esf('corten', (.155 * math.cos(q), .155 * math.sin(q), .047), (.059, .0115, .012), nat, par, 20); o.rotation_euler.z = q
    BA = vacio('bandeja', None, (.0, -.16, Z)); torno('bj', [(.001, .004), (.23, .004), (.25, .014), (.25, .009), (.23, .0), (.001, .0)], mat('oroh', (1, .62, .18), .3, me=1), BA, 60); R1 = vacio('r1', BA); rosca('ro', 0, 6.2832, R1); R2 = vacio('r2', BA); rosca('rp', 0, 4.35, R2); corte(R2, 0, 4.35); TZ = []
    for i in range(3): g = vacio(f'tz{i}'); h = vacio(f'th{i}', g, (-.155, 0, -.05)); rosca(f't{i}', -.30, .30, h); corte(h, -.30, .30); TZ.append(g)
    # el haba: bulto en el carrillo, bulto que baja y proyectil
    hb = mat('haba', (.36, .20, .06), .35, coat=.6); BU = esf('bulto', (.100, -.155, .105), (.034, .024, .030), bpy.data.materials['noelpiel'], P.c, 20); HB = vacio('haba'); fundir('hb', [((-.012, 0, 0), (.019, .013, .016)), ((.012, 0, .004), (.019, .013, .016))], hb, HB, .003, 4)
    luz('Lfre2', 'AREA', (-.8, -3.2, 2.0), 32, (1, .86, .70), 1.6, (0, .2, .9))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, bp = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noels',), ('elfok',), ('pavok',))); u = lambda x, y: suave(t, x, y)
        ver(P.todo + E.todo + A.todo, True); ver(arbol(A.di), False); en = pl == 'A'; ver(arbol(R1), en or pl == 'I'); ver(arbol(R2), not en and pl != 'I'); [ver(arbol(g), pl == 'B') for g in TZ]; ver([BU], pl in 'CD' and T < GLUP); ver(arbol(HB), False); mas = lambda f: .30 * abs(math.sin(T * 6.2 + f))
        no = dict(loc=(.10, .60, 0), giro=0, boca=bn, parp=max(.16, parpadeo(T)), incl=2, L=(.32, .22, Z + .05), R=(-.10, .22, Z + .05), palma=((0, -.2, -1),) * 2); el = dict(loc=(-.56, .46, .16), giro=16, boca=be, parp=max(.06, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2)); av = dict(loc=(.60, .12, Z), giro=-20, boca=bp, parp=max(.32, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=.8, cejas=(.1, .3)); H = lambda x, y, z: V((x, y, z))
        if pl == 'A':    # quien encuentre el haba, paga el roscón
            camara((.02, -2.85 + .14 * u(0, 3.4), 1.40), (.02, .3, .98), 53); el.update(cab=(-3, 6 + 14 * math.sin(t * 1.6), 4 * math.sin(t * 5) * (be > .1)), cejas=(.8, 0), L=(-.40, .16, Z + .30 + .03 * math.sin(t * 5)), palma=((0, -.4, 1), None), cierra=(.2, .3)); no.update(cab=(8, -20, 0), ojos=(0, -4), cejas=(.8, 0)); av.update(cab=(0, 26, 0))
        elif pl == 'B':  # todos mastican y se miran de reojo
            camara((.02, -2.75 + .16 * u(0, 2.6), 1.36), (.02, .3, 1.00), 52); q = 8 * math.sin(t * 3.2); h = H(.30, .16, Z + .26); no.update(boca=mas(0), cab=(3, q * 2, 0), ojos=(q, 0), cejas=(-.2, .7), parp=.42, L=h, palma=((-.6, 0, .8), (0, -.2, -1)), cierra=(.3, .2)); TZ[0].location = h + V((-.05, -.05, .05)); h = H(-.38, .14, Z + .20); el.update(boca=mas(1), cab=(2, -q * 2 + 10, 0), ojos=(-q, 0), cejas=(-.1, .6), parp=.36, L=h, palma=((-.6, 0, .8), None), cierra=(.3, .3)); TZ[1].location = h + V((-.05, -.05, .05)); av.update(boca=mas(2), cab=(0, 24 + q * 1.5, 0), ojos=(q, 0), cejas=(-.2, .8), parp=.46); TZ[2].location = (.42, -.10, Z + .06)
            for g in TZ: g.rotation_euler = (math.radians(12), 0, math.radians(-90))
        elif pl == 'C':  # crac
            camara((.14, -1.30 + .16 * u(.9, 1.15), 1.26), (.12, .4, 1.17), 46); ver(E.todo + A.todo, False); c = T >= CRAC; d_ = math.exp(-14 * max(0, T - CRAC)) * c; no.update(L=None, R=None, palma=(None, None), incl=0, boca=mas(0) if not c else .10, cab=(2 + 3 * d_, 0, 0), ojos=(0, 0) if T < 8.0 else (9 * math.sin((T - 8.0) * 8), 0), cejas=(.2 + 1.1 * c, -.1 - .4 * c), parp=.18 if not c else .02); BU.scale = (1, 1, 1) if c else (.3, .3, .3); ver([BU], c)
        elif pl == 'D':  # glup
            camara((.10, -1.62 + .06 * u(0, 2), 1.18), (.10, .4, 1.08), 47); ver(E.todo + A.todo, False); g_ = suave(T, GLUP - .25, GLUP) * (1 - suave(T, GLUP + .15, GLUP + .45)); no.update(L=None, R=None, palma=(None, None), incl=0, cab=(-10 * g_, 0, 0), ojos=(8 * math.sin(t * 5) * (t < .7), 5 * g_), cejas=(1.1, -.5), parp=.05 + .95 * g_, boca=.06)
        elif pl == 'E':  # ¿a quién le ha tocado?
            camara((-.50, -1.95 + .1 * u(0, 2), 1.18), (-.50, .3, 1.00), 47); ver(P.todo, False); ver(A.todo, False); el.update(giro=6, cab=(-2, 18 * math.sin(t * 2.4), 4 * math.sin(t * 5) * (be > .1)), cejas=(.4, .5), parp=.28)
        elif pl == 'F':  # a mí, no
            camara((.10, -1.85 + .1 * u(0, 2), 1.30), (.10, .4, 1.10), 48); ver(E.todo + A.todo, False); g_ = u(.9, 1.1); no.update(incl=0, cab=(-2 - 5 * g_, 14 * math.sin(t * 7) * (bn > .08) + 26 * g_, 0), ojos=(4 * g_, 8 * g_), cejas=(.8, -.2), parp=.12, L=(.36, .20, Z + .30), R=(-.16, .20, Z + .30), palma=((0, -.3, 1), (0, -.3, 1)), cierra=(.1, .1), boca=max(bn, .30 * g_))
        elif pl == 'G':  # hip… hip… ¡hip!
            camara((.06, -2.55 + .14 * u(0, 3), 1.36), (.06, .3, 1.02), 52); h = sum(math.exp(-7 * (T - x)) for x in HIPO if T >= x); f = (T - HIPO[2]) / .30; no.update(loc=(.10, .60, .07 * h), cab=(-12 * h, 34 * suave(T, HIPO[1] + .3, HIPO[2]), 0), boca=min(1, .9 * h), cejas=(1.2 * min(1, .3 + h), -.4), parp=.04, R=(-.02, .30, .98) if HIPO[0] + .25 < T < HIPO[2] - .1 else (-.10, .22, Z + .05), palma=((0, -.2, -1), (.3, 1, .2)) if HIPO[0] + .25 < T < HIPO[2] - .1 else ((0, -.2, -1),) * 2); el.update(cab=(0, -16, 0), cejas=(.2 + .5 * h, .3)); k = T >= HIPO[2] + .28; av.update(cab=(-9 * math.exp(-6 * max(0, T - HIPO[2] - .28)) * k, 22, 0), cejas=(.6 if k else 0, .4), parp=.4 if not k else .08)
            if T >= HIPO[2]: ver(arbol(HB), True); f = min(1, f); p0 = V((.16, .42, 1.13)); A.pon(**av); bpy.context.view_layer.update(); p1 = A.c.matrix_world @ V((0, -.092, .072)); HB.location = p0.lerp(p1, f) + V((0, 0, .10 * math.sin(f * math.pi))); HB.rotation_euler = (T * 30 * (f < 1), 0, T * 21 * (f < 1)); HB.scale = (1.5,) * 3
        elif pl == 'H':  # paga usted
            camara((.58, -1.42 + .08 * u(0, 2.6), 1.40), (.58, .2, 1.30), 46); ver(E.todo, False); ver(P.todo, False); ver(arbol(HB), True); av.update(giro=-6, cab=(-2, 0, 0), cejas=(-.5, .9), parp=.46); HB.parent = A.c; HB.location = (.0, -.092, .072); HB.rotation_euler = (math.radians(20), 0, .4); HB.scale = (1.5,) * 3
        else:            # el roscón, en la web
            camara((.02, -2.75 + .20 * u(0, 6), 1.40), (.02, .3, 1.02), 53); av.update(cab=(-2 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * math.sin(t * 2.4)), cejas=(.5, 0), alas=((20, 10), (40, 40 + 10 * math.sin(t * 5))), cola=1); no.update(cab=(6, 18, 0), cejas=(-.3, -.7), parp=.34, R=(-.12, .12, Z + .22), palma=((0, -.2, -1), (0, -.3, 1)), cierra=(.2, .2)); el.update(cab=(0, 10, 5 * math.sin(t * 2.6)), cejas=(1, -.2), boca=.2, L=(-.42, .16, Z + .20), R=(-.60, .10, Z + .22 + .03 * math.sin(t * 6)), palma=((-1, 0, 0), (1, 0, 0)))
        if pl != 'H' and HB.parent: HB.parent = None
        P.pon(**no); E.pon(**el); A.pon(**av); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not BU.hide_render: q = P.c.matrix_world; d['haba'] = [q @ V((.100 + x, -.17, .105 + z)) for x in (-.05, .05) for z in (-.045, .045)]
        if not HB.children[0].hide_render: d['habap'] = [HB.matrix_world @ V((x, 0, z)) for x in (-.04, .04) for z in (-.03, .03)]
        return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
