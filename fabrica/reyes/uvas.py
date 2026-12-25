"""Reel de Recetas (31/12): Papá Noel se come las doce uvas en los cuartos. Uso: uvas.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.0
LINEAS = [('pavoi', 0.0, 0.89, 0.4), ('pavoi', 1.32, 2.5, 1.5), ('pavoi', 3.04, 4.32, 9.15), ('noell', 8.56, 9.74, 17.2), ('pavoi', 15.21, 19.19, 20.5)]
PL = [('A', 0, 3.3), ('B', 3.3, 6.9), ('C', 6.9, 9.0), ('D', 9.0, 11.0), ('E', 11.0, 12.6), ('F', 12.6, 16.8), ('G', 16.8, 20.2), ('H', 20.2, 27.0)]
CUARTOS = [3.55 + .42 * i for i in range(8)]; CAMPANAS = [12.75 + .335 * i for i in range(12)]; ESCUPE = 18.75
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    from salon import rotulo
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); E = duende(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_uvas.json')); bla, dor = K.bla, K.dor; K.noche(1); K.ltu.data.energy = 0; K.laf.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + [K.nota] + arbol(A.di) + arbol(K.AF): o.hide_render = True
    for o in N.C.objects:
        if o.name.startswith('vaso') or o.name == 'Laf' or o.name.split('.')[0] in ('bote', 'tapa', 'balda'): o.hide_render = True
    # reloj de pared, a las doce
    ne = mat('negro', (0, 0, 0)); lat = K.lat; RE = vacio('reloj', None, (.34, 2.36, 1.72)); cil('r1', (0, 0, 0), (0, -.05, 0), .27, lat, RE, seg=48); cil('r2', (0, -.05, 0), (0, -.056, 0), .24, bla, RE, seg=48)
    for i in range(12): a = i * math.pi / 6; o = caja('r3', (.20 * math.sin(a), -.058, .20 * math.cos(a)), (.014, .004, .05 if i % 3 == 0 else .025), ne, RE, 0); o.rotation_euler.y = a
    rotulo('12', .075, (0, -.060, .125), RE, ne); HM = vacio('min', RE, (0, -.066, 0)); caja('r4', (0, 0, .08), (.016, .006, .18), ne, HM, .002); HH = vacio('hor', RE, (0, -.062, 0)); caja('r5', (0, 0, .055), (.022, .006, .12), ne, HH, .002); cil('r6', (0, -.06, 0), (0, -.074, 0), .018, lat, RE)
    # cuencos con doce uvas
    uv = mat('uva', (.30, .52, .08), .12, sss=.35, coat=1); TA = []
    def cuenco(n, x, y):
        e = vacio(n, None, (x, y, Z)); torno('cu', [(.001, .004), (.05, .004), (.085, .040), (.092, .058), (.086, .056), (.048, .012), (.001, .012)], bla, e, 40); u = []
        for i in range(12): a = i * 2.4; r = .017 * math.sqrt(i % 8 + .4) * 1.2; u.append(esf('uv', (r * math.cos(a), r * math.sin(a), .032 + .028 * (i // 8) + .006 * (i % 2)), (.019, .019, .023), uv, e, 18))
        return e, u
    CN, UN = cuenco('cn', -.12, -.10); CE, UE = cuenco('ce', .40, -.10); CP, UP = cuenco('cp', -.62, -.16); UM = [esf('uvm', (0, 0, 0), (.019, .019, .023), uv, None, 18) for _ in range(3)]; UX = esf('uvx', (0, 0, 0), (.021, .021, .025), uv, None, 18)
    MJ = [esf('moflete', (x * .098, -.092, .080), (.060, .055, .055), bpy.data.materials['noelpiel'], P.c, 24) for x in (-1, 1)]
    # gorros de fiesta y confeti
    GO = vacio('toque', A.c, (0, .012, .085)); tela = mat('tela', (.88, .88, .86), .85, sheen=.4); torno('to1', [(.082, -.02), (.086, .055)], tela, GO, 40, grosor=.006); fundir('to2', [((.055 * math.cos(a), .055 * math.sin(a), .085), (.052, .052, .045)) for a in np.linspace(0, 6.28, 8)[:-1]] + [((0, 0, .10), (.07, .07, .05))], tela, GO, .008, 3)
    CF = []; r_ = np.random.default_rng(9); cc = [mat(f'conf{i}', c, .5, em=.3) for i, c in enumerate(((.95, .10, .10), (1, .75, .10), (.10, .55, .95), (.15, .75, .25), (.95, .25, .65)))]
    for i in range(90): CF.append((caja('conf', (0, 0, 0), (.022, .002, .014), cc[i % 5], None, 0), *r_.random(5)))
    luz('Lfre2', 'AREA', (-.6, -3.2, 2.0), 34, (1, .86, .70), 1.6, (0, .2, .9))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bp = (boca_de(ENV.get(k, []), T) for k in ('noell', 'pavoi'))
        ver(P.todo + E.todo + A.todo, True); ver(arbol(A.di), False); ver(arbol(GO), True); HM.rotation_euler.y = math.radians(-9 + 9 * suave(T, 11.5, 12.7)); HH.rotation_euler.y = math.radians(-1); im = max([math.exp(-7 * (T - c)) for c in CUARTOS + CAMPANAS if T >= c] or [0]); RE.rotation_euler.y = .06 * im * math.sin(T * 60)
        com = 0 if T < 3.6 else 12 * suave(T, 3.6, 6.6); [ver([o], i < 12 - int(com)) for i, o in enumerate(UN)]; nc = sum(T >= c + .14 for c in CAMPANAS); [ver([o], i < 12 - nc) for L_ in (UE, UP) for i, o in enumerate(L_)]
        k = com / 12 * (1 if T < ESCUPE else .86) * (1 if T < 20.2 else .72); ver(MJ, k > .05)
        for x, o in zip((-1, 1), MJ): o.location = (x * (.085 + .040 * k), -.080 - .018 * k, .080); o.scale = (.6 + .75 * k + .04 * math.sin(T * 7 + x) * (T > 7),) * 3
        no = dict(loc=(.0, .76, 0), giro=2, boca=0, parp=max(.14, parpadeo(T)), incl=3 + 1.2 * math.sin(T * 1.6), L=(.20, .32, Z + .06), R=(-.22, .32, Z + .06), palma=((0, -.2, -1),) * 2); el = dict(loc=(.52, .64, .16), giro=-12, parp=max(.06, parpadeo(T, .4)), incl=2 + 1.2 * math.sin(T * 2 + 1), L=(.66, .32, Z + .06), R=(.34, .32, Z + .06), palma=((0, -.2, -1),) * 2); av = dict(loc=(-.58, .22, Z), giro=16, boca=bp, parp=max(.12, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=.35, cejas=(.4, 0), alas=((16, 0), (16, 0))); um = []
        # cada campanada, una uva a la boca del pavo y del duende
        fc = max([c for c in CAMPANAS if T >= c] or [-9]); q = T - fc; pic = math.sin(math.pi * min(1, q / .30)) if 0 <= q < .30 else 0
        if pl == 'A':    # doce uvas, una por campanada
            camara((-.02, -3.05 + .2 * suave(t, 0, 3.2), 1.42), (-.02, .3, 1.08), 52); av.update(cab=(0, 14, 5 * math.sin(t * 5) * (bp > .1)), alas=((44, 40), (16, 0))); no.update(cab=(6, -14, 0), cejas=(.7, 0)); el.update(cab=(2, -18, 0), cejas=(.8, 0))
        elif pl == 'B':  # suenan los cuartos y Papá Noel engulle a dos manos
            camara((.0, -2.72 + .22 * suave(t, 0, 3.4), 1.40), (.0, .3, 1.12), 51); f = T * 15; m1, m2 = (max(0, math.sin(f)), max(0, -math.sin(f))); act = suave(t, .2, .4) * (1 - suave(t, 3.2, 3.5)); mu = V((.0, .50, 1.075)); pr = V((.11, .13, Z + .10)); pl_ = V((-.17, .13, Z + .10)); no.update(L=V(no['L']).lerp(pr.lerp(mu + V((.10, -.05, -.05)), m1), act), R=V(no['R']).lerp(pl_.lerp(mu + V((-.10, -.05, -.05)), m2), act), palma=((-.6, .5, .3), (.6, .5, .3)) if act > .3 else ((0, -.2, -1),) * 2, cierra=(.6, .6), cab=(10 * act, 0, 3 * math.sin(f) * act), cejas=(1.1, -.3), parp=.05, boca=.75 * act * (.4 + .6 * abs(math.sin(f)))); g_ = suave(t, .6, .9); av.update(cab=(0, 34 * g_, 0), cejas=(1 * g_, 0), parp=.08); el.update(cab=(0, -34 * g_, 0), cejas=(1.1 * g_, -.3), parp=.03)
        elif pl == 'C':  # tan orgulloso, con los mofletes llenos
            camara((.0, -1.02 + .06 * suave(t, 0, 2), 1.32), (.0, .5, 1.22), 42); no.update(giro=0, incl=0, cab=(-3, 0, 4 * math.sin(t * 5)), cejas=(1, .1), parp=.36, L=(.24, .20, .92), palma=((0, -1, .3), None), cierra=(.55, .3)); ver(A.todo + arbol(GO) + arbol(CP), False)
        elif pl == 'D':  # eso eran los cuartos
            camara((-.56, -1.02 + .06 * suave(t, 0, 2), 1.50), (-.58, .1, 1.42), 42); av.update(giro=4, cab=(0, 12, 0), cejas=(-.2, .6), parp=.36, cuello=(0, 0, .04)); ver(P.todo + MJ, False)
        elif pl == 'E':  # ay
            camara((.0, -1.02 + .10 * suave(t, 0, 1.5), 1.32), (.0, .5, 1.23), 41); g_ = suave(t, .25, .4); no.update(giro=0, incl=0, cab=(0, -16 * (1 - g_), 0), ojos=(-8 * (1 - g_), 0), cejas=(.2 + 1.3 * g_, -.7 * g_), parp=.34 - .42 * g_); ver(A.todo + arbol(GO) + arbol(CP), False)
        elif pl == 'F':  # las campanadas de verdad: ellos comen, él mira
            camara((.0, -2.90 + .2 * suave(t, 0, 4), 1.42), (.0, .3, 1.12), 51); lad = 1 if int(max(0, (T - CAMPANAS[0]) / .67)) % 2 else -1; no.update(cab=(0, 24 * lad, 0), ojos=(7 * lad, 0), cejas=(.9, -.9), parp=.06, incl=2); av.update(cab=(26 * pic, -4, 0), boca=.6 * pic, cuello=(0, -.04 * pic, -.10 * pic), cejas=(.4, 0), parp=.25); mu = V((.50, .40, .93)); h = V((.40, .20, Z + .09)).lerp(mu + V((-.06, -.06, -.05)), pic); el.update(R=h, palma=((0, -.2, -1), (.5, .4, .4)), cierra=(.25, .6), cab=(-4 * pic, 0, 0), boca=.6 * pic, cejas=(.5, 0)); um = [h + V((.04, -.04, .05))] if pic > .1 else []
        elif pl == 'G':  # ¡feliz año nuevo!… y sale una uva disparada
            camara((-.04, -2.72 + .14 * suave(t, 0, 3), 1.42), (-.04, .3, 1.12), 51); go_ = suave(t, .1, .3); w = abs(math.sin(t * 8)); f = (T - ESCUPE) / .22; no.update(cab=(-4, -30 * suave(t, 1.3, 1.6), 0), cejas=(1.1, -.3), parp=.10, boca=max(.5 * bn, .8 * (0 <= f < .8)), L=(.34, .34, 1.20 + .06 * w), palma=((0, -1, 0), (0, -.2, -1)), cierra=(.05, .25)); el.update(L=(.74, .36, 1.08 + .05 * w), R=(.32, .34, 1.10 - .05 * w), palma=((0, -1, 0),) * 2, cierra=(.05, .05), cejas=(1.2, -.2), cab=(-6, 0, 6 * math.sin(t * 9)), boca=.5); re_ = math.exp(-7 * max(0, T - ESCUPE - .22)) * (T > ESCUPE + .22); av.update(cab=(-16 * re_, 20, 5 * math.sin(t * 9) * (T < ESCUPE)), cejas=(.8 if T < ESCUPE + .22 else -.4, 0 if T < ESCUPE + .22 else 1), alas=((60, 40), (60, 40)) if T < ESCUPE + .22 else ((16, 0), (16, 0)), parp=.1 if T < ESCUPE + .22 else .36, boca=.4 * (T < ESCUPE))
        else:            # la cena, en la web
            camara((-.02, -2.95 + .2 * suave(t, 0, 6), 1.42), (-.02, .3, 1.06), 52); w = math.sin(t * 2.4); av.update(cola=.8, cab=(-2 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * w), alas=((40, 40 + 10 * math.sin(t * 5)), (20, 10))); no.update(cab=(0, -8, 4 * w), cejas=(.7, -.2), parp=.3); el.update(cab=(0, -8, -5 * w), cejas=(.8, 0))
        for i, o in enumerate(UM): ver([o], i < len(um)); o.location = um[i] if i < len(um) else (0, 0, -1)
        f = (T - ESCUPE) / .22; ver([UX], 0 <= f < 6)
        if f <= 1: UX.location = V((-.03, .50, 1.13)).lerp(V((-.50, -.02, 1.32)), max(0, f))
        else: g_ = (f - 1) * .22; UX.location = (-.50 + .30 * g_, -.04 - .9 * g_, max(Z + .02 if g_ < .1 else -.5, 1.32 + .9 * g_ - 4.9 * g_ * g_))
        for o, p, q_, r, s_, v in CF:
            f = T - 16.85 - .3 * v; ok = f > 0 and T < 27; ver([o], bool(ok and pl in 'GH')); f = max(0, f); z = 2.5 - (.36 + .25 * r) * f - .2 * q_; o.location = (-1.1 + 2.2 * p + .06 * math.sin(f * 4 + 9 * s_), -.35 + 1.0 * q_, z if z > Z + .01 else Z + .008 if abs(-1.1 + 2.2 * p) < .95 and -.35 + 1.0 * q_ < .3 else z); o.rotation_euler = (f * 5 * r + p * 6, f * 4 * s_, q_ * 6) if z > Z + .01 else (math.pi / 2, 0, q_ * 6)
        P.pon(**no); E.pon(**el); A.pon(**av); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[1].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.17, .17) for z in (-.15, .28)]
        d['reloj'] = [RE.matrix_world @ V((x, -.05, z)) for x in (-.27, .27) for z in (-.27, .27)]; d['cuenco'] = [CN.matrix_world @ V((x, 0, z)) for x in (-.1, .1) for z in (0, .09)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
