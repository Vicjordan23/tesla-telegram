"""Reel de Chollobrico: los Reyes montan una bici a las 4 de la mañana. Uso: brico.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 29.5
LINEAS = [('melchor', 14.62, 16.25, 1.25), ('gaspar', 9.02, 9.46, 3.0), ('baltasar', 1.4, 4.97, 3.85), ('baltasar', 6.1, 7.47, 7.75), ('melchor', 17.15, 19.15, 12.45), ('melchor', 20.0, 21.2, 15.15), ('baltasar', 7.9, 8.55, 16.65), ('gaspar', 11.8, 12.42, 17.75),
          ('baltasar', 9.25, 10.52, 22.05), ('gaspar2', 8.49, 12.42, 24.35)]
PL = [('A', 0, 3.6), ('B', 3.6, 9.3), ('C', 9.3, 12.0), ('D', 12.0, 14.9), ('E', 14.9, 17.55), ('F', 17.55, 21.8), ('G', 21.8, 24.1), ('H', 24.1, 29.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from nucleo import *
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; M, G, B = trio(); K = Camello(); ENV = json.load(open(AQUI + '/bocas_brico.json')); rn = np.random.default_rng(5)
    neg = mat('negro', (.012, .012, .014), .25, coat=.6); lat = mat('laton', (1, .66, .28), .25, me=1); bla = mat('loza', (.86, .85, .82), .3, coat=.3); mad = mat('mad', (.34, .17, .075), .45, bump=.15, esc=12, coat=.2); acero = mat('acero', (.62, .64, .68), .25, me=1)
    pared = mat('pared', (.46, .20, .13), .9, bump=.1, esc=30); suelo = mat('suelo', (.30, .17, .085), .45, bump=.1, esc=8, coat=.2)
    caja('suelo', (0, 1, -.05), (8, 8, .1), suelo, bis=0)
    for i in range(-16, 17): caja('junta', (i * .24, 1, .001), (.006, 8, .002), mat('junta', (.06, .03, .015), .9), bis=0)
    WX, WZ, YW = -.24, 1.46, 2.5   # ventana
    caja('p1', (WX - 1.85, YW, 1.5), (2.6, .2, 3), pared, bis=0); caja('p2', (WX + 2.6, YW, 1.5), (4.1, .2, 3), pared, bis=0); caja('p3', (WX, YW + .004, .5), (1.1, .2, 1.04), pared, bis=0); caja('p4', (WX, YW + .004, 2.45), (1.1, .2, 1.18), pared, bis=0); caja('pi', (-3.2, 1, 1.5), (.2, 5, 3), pared, bis=0); caja('pd', (3.2, 1, 1.5), (.2, 5, 3), pared, bis=0); caja('rod', (0, 2.38, .08), (6.4, .04, .16), bla, bis=.01)
    for z in (1.02, 1.88): caja('mv', (WX, 2.42, z), (1.14, .16, .05), bla)
    for x in (WX - .53, WX + .53): caja('mv', (x, 2.42, 1.45), (.05, .16, .88), bla)
    co = mat('cortina', (.10, .22, .24), .9, sheen=.5, bump=.2)
    for x in (WX - .72, WX + .72): o = torno('cort', [(.13, .55), (.12, 1.2), (.13, 2.05)], co, None, 48, lambda t, z: 1 + .22 * math.sin(9 * t)); o.location = (x, 2.32, 0); o.scale = (1.15, .45, 1)
    cil('barra', (WX - .95, 2.30, 2.08), (WX + .95, 2.30, 2.08), .014, lat)
    caja('noche', (WX, 7, 2), (9, .05, 7), mat('noche', (.02, .045, .14), 1, em=1.1), bis=0); esf('luna', (.1, 6.8, 2.5), .2, mat('luna', (1, .93, .75), 1, em=5))
    for i in range(26): esf('est', (-3 + (i * 1.37) % 6, 6.9, 1.4 + (i * .83) % 2.4), .012 + .008 * (i % 3), mat('est', (1, .95, .8), 1, em=9), seg=8)
    # alfombra, sofá, lámpara y cuadros
    cil('alf', (0, .25, .0), (0, .25, .018), 1.45, mat('alf', (.62, .55, .42), .95, sheen=.6, bump=.8, esc=80), seg=64); aro('alfo', (0, .25, .016), 1.36, .022, mat('alfo', (.55, .10, .07), .95), seg=64)
    so = mat('sofa', (.05, .16, .19), .85, sheen=.8, bump=.25, esc=90)
    for c, s_ in (((1.45, 1.95, .30), (1.5, .75, .36)), ((1.45, 2.22, .66), (1.5, .26, .62)), ((.66, 1.95, .46), (.22, .78, .52)), ((2.24, 1.95, .46), (.22, .78, .52))): caja('sofa', c, s_, so, bis=.09)
    for x in (1.12, 1.78): caja('coj', (x, 1.90, .52), (.64, .60, .16), so, bis=.07)
    o = caja('cojin', (1.95, 1.98, .74), (.34, .13, .34), mat('coj', (.80, .48, .10), .9, sheen=.6), bis=.06); o.rotation_euler = (-.3, .25, 0)
    for x, z, w, h, c in ((1.18, 1.62, .34, .44, (.75, .45, .15)), (1.62, 1.70, .30, .30, (.12, .30, .32)), (2.02, 1.60, .32, .42, (.55, .12, .08))): caja('cu', (x, 2.385, z), (w, .03, h), mad, bis=.006); caja('cu2', (x, 2.368, z), (w - .06, .01, h - .06), bla, bis=0); esf('cu3', (x, 2.36, z), (w * .22, .004, h * .24), mat(f'cu{x}', c, .8))
    # árbol con luces y regalos
    pin = mat('pino', (.018, .085, .035), .9, bump=.6, esc=40); AX, AY = -1.02, 1.72; cil('tro', (AX, AY, 0), (AX, AY, .3), .06, mad); cols = [(1, .10, .05), (1, .62, .12), (.12, .9, .25), (.15, .35, 1)]; lz = [mat(f'lz{i}', c, .4, em=9) for i, c in enumerate(cols)]
    for i in range(6): o = torno('rama', [(.60 * (1 - i / 6.6), 0), (.50 * (1 - i / 6.6), .06), (.10, .38)], pin, None, 60, lambda t, z: 1 + .10 * math.sin(15 * t + i) * (z < .1)); o.location = (AX, AY, .24 + i * .27)
    for i in range(60): u = i / 60; a = u * 44; r = .60 * (1 - u * .95); esf('lz', (AX + r * math.cos(a), AY + r * math.sin(a), .27 + u * 1.70), .024, lz[i % 4], seg=10)
    for i in range(18): u = i / 18; a = u * 31 + 1; r = .57 * (1 - u * .95); esf('bola', (AX + r * math.cos(a), AY + r * math.sin(a), .24 + u * 1.6), .045, [lat, mat('br', (.7, .03, .04), .15, me=.6, coat=1), bla][i % 3], seg=16)
    esf('estr', (AX, AY, 2.1), .075, mat('estr', (1, .78, .25), .3, em=12))
    for x, y, w, h, c, c2 in ((-1.36, .98, .36, .26, (.65, .05, .06), (1, .75, .3)), (-1.02, 1.02, .28, .34, (.06, .25, .42), (.85, .85, .85)), (-1.62, 1.30, .30, .18, (.10, .38, .16), (.8, .05, .05))): m_ = mat(f'reg{x}', c, .4, coat=.4); l_ = mat(f'laz{x}', c2, .4); caja('reg', (x, y, h / 2), (w, w, h), m_, bis=.012); caja('rl', (x, y, h / 2), (w + .006, .05, h + .006), l_, bis=.004); caja('rl', (x, y, h / 2), (.05, w + .006, h + .006), l_, bis=.004); [esf('lz2', (x + s * .05, y, h + .035), (.055, .03, .035), l_) for s in (-1, 1)]
    cil('lp', (.74, 2.12, 0), (.74, 2.12, 1.42), .014, lat); cil('lpb', (.74, 2.12, 0), (.74, 2.12, .03), .13, lat); pan = mat('pantl', (1, .78, .48), .8, em=2.6); torno('lpp', [(.20, 1.36), (.13, 1.64)], pan, vacio('lpv', None, (.74, 2.12, 0)), 32)
    # ---- bici: piezas sueltas con su sitio de montaje (de lado, mira a la derecha)
    rojo = mat('rojo', (.75, .03, .03), .22, coat=1); gom = mat('goma', (.02, .02, .022), .8); cinta = mat('cintaam', (.52, .54, .57), .38, me=.75, bump=.5, esc=60); PZ = {}
    def rueda(n, r=.20):
        e = vacio(n); aro('ll', (0, 0, 0), r, .026, gom, e, (math.pi / 2, 0, 0), 48); aro('lr', (0, 0, 0), r - .028, .010, acero, e, (math.pi / 2, 0, 0), 40); cil('bj', (0, -.045, 0), (0, .045, 0), .020, acero, e)
        for i in range(10): a = i * math.pi / 5; cil('ra', (0, 0, 0), ((r - .03) * math.cos(a), 0, (r - .03) * math.sin(a)), .0028, acero, e, seg=6)
        return e
    PZ['rt'] = (rueda('rt'), V((-.33, 0, .226))); PZ['rd'] = (rueda('rd'), V((.35, 0, .226))); cu = vacio('cuadro'); PZ['cu'] = (cu, V((0, 0, .226)))
    for a, b, r in (((-.33, 0, 0), (-.10, 0, .02), .014), ((-.10, 0, .02), (-.17, 0, .30), .018), ((-.33, 0, 0), (-.16, 0, .24), .012), ((-.10, 0, .02), (.22, 0, .30), .024), ((-.155, 0, .24), (.21, 0, .34), .022), ((.20, 0, .38), (.24, 0, .26), .024)): cil('tb', a, b, r, rojo, cu)
    for s in (-1, 1): cil('hq', (.235, s * .035, .27), (.35, s * .035, 0), .012, rojo, cu)
    aro('pl', (-.10, -.045, .02), .055, .009, acero, cu, (math.pi / 2, 0, 0)); [cil('bi', (-.10, s * .06, .02), (-.10 + s * .07, s * .06, .02 - s * .06), .008, acero, cu) for s in (-1, 1)]; [caja('pd', (-.10 + s * .07, s * .095, .02 - s * .06), (.07, .06, .018), gom, cu) for s in (-1, 1)]
    ma = vacio('manillar'); PZ['ma'] = (ma, V((.20, 0, .61))); cil('po', (0, 0, -.02), (-.02, 0, .10), .014, acero, ma); cil('mb', (-.03, -.20, .13), (-.03, .20, .13), .012, acero, ma); [cil('pu', (-.03, s * .14, .13), (-.05, s * .23, .125), .019, mat('puno', (1, .72, .05), .5), ma) for s in (-1, 1)]; esf('timb', (-.03, -.07, .155), .024, lat, ma); caja('cest', (.10, 0, .09), (.14, .22, .13), mat('cesta', (.50, .27, .09), .7, bump=1., esc=70), ma, .015)
    for s in (-1, 1):
        for i in range(5): cil('fl', (-.05, s * .235, .125), (-.09 - .03 * i, s * (.25 + .01 * i), .02 - .012 * i), .003, lz[i % 4], ma, seg=6)
    si = vacio('sillin'); PZ['si'] = (si, V((-.17, 0, .53))); cil('ti', (0, 0, -.06), (-.01, 0, .05), .012, acero, si); fundir('sil', [((-.05, 0, .07), (.075, .065, .028)), ((.04, 0, .072), (.07, .032, .022))], neg, si, .008, 4)
    BI = [o for e, _ in PZ.values() for o in arbol(e) if o.type == 'MESH']; MO = [o.data.materials[0] for o in BI]
    env = vacio('envoltorio'); PE = [cil('ev', a, b, r, cinta, env, seg=14) for a, b, r in (((-.10, 0, .246), (.22, 0, .526), .040), ((-.155, 0, .466), (.21, 0, .566), .038), ((-.10, 0, .246), (-.17, 0, .50), .034), ((-.33, 0, .226), (-.10, 0, .246), .030), ((.20, 0, .53), (.185, 0, .74), .034), ((.235, 0, .50), (.35, 0, .226), .055), ((-.02, -.12, .246), (.10, .10, .62), .02), ((-.42, 0, .12), (-.24, 0, .34), .030), ((.26, 0, .34), (.44, 0, .11), .030))]
    laz = vacio('lazo', None, (.02, -.06, .60)); lr = mat('lazor', (.80, .02, .05), .35, coat=.6, sheen=.4); [setattr(esf('lz3', (s * .085, 0, .02), (.085, .035, .055), lr, laz), 'rotation_euler', (0, -s * .35, 0)) for s in (-1, 1)]; esf('lzn', (0, -.02, .01), .032, lr, laz); [cil('lzc', (0, -.02, 0), (s * .09, -.03, -.16), .018, lr, laz, .026) for s in (-1, 1)]
    # tornillos, taladro, instrucciones y cinta
    tm = bpy.data.meshes.new('torn'); q = [cil('a', (0, 0, 0), (0, 0, .034), .0045, acero, None, .003, 8), cil('b', (0, 0, .034), (0, 0, .041), .0095, acero, None, seg=6)]; bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in q]; bpy.context.view_layer.objects.active = q[0]; bpy.ops.object.join(); T0 = bpy.context.object; T0.hide_render = True; TO = []
    MT = V((.50, -.42, .015))
    for i in range(330):
        o = T0.copy(); N.C.objects.link(o); o.hide_render = False; r = .23 * math.sqrt(rn.random()); a = rn.random() * 6.28; h = .15 * max(0, 1 - r / .235) * rn.random() ** .5; o.scale = (1.45,) * 3; o.location = MT + V((r * math.cos(a), r * math.sin(a) * .8, h)); o.rotation_euler = tuple(rn.uniform(-3, 3, 3)); TO.append(o)
    MANO = [T0.copy() for _ in range(5)]
    for o in MANO: N.C.objects.link(o)
    tal = vacio('taladro'); am = mat('amar', (1, .52, .02), .4, coat=.3); caja('t1', (0, .03, .055), (.062, .20, .075), am, tal, .025); caja('t2', (0, -.01, -.045), (.044, .055, .14), am, tal, .015); caja('t3', (0, -.005, -.125), (.075, .11, .05), neg, tal, .012); cil('t4', (0, .13, .055), (0, .175, .055), .028, neg, tal, .018); br = vacio('broca', tal, (0, .175, .055)); cil('t5', (0, 0, 0), (0, .10, 0), .006, acero, br, .004, 6); caja('t6', (0, .07, 0), (.016, .02, .004), acero, br, 0)
    pap = mat('papel', (.88, .86, .80), .8); ins = vacio('instr'); caja('ip', (0, 0, 0), (.66, .004, .60), pap, ins, 0); FU = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    def letra(n, s, tam, p, par, m, gi=0): c = bpy.data.curves.new(n, 'FONT'); c.font = bpy.data.fonts.load(FU, check_existing=True); c.size = tam; c.align_x = c.align_y = 'CENTER'; c.body = s; c.materials.append(m); o = bpy.data.objects.new(n, c); N.C.objects.link(o); o.parent = par; o.location = p; o.rotation_euler = (math.pi / 2, 0, gi); return o
    ti = mat('tinta', (.03, .05, .16), .7); letra('i1', 'BICI FÁCIL', .085, (0, -.004, .17), ins, ti); letra('i2', 'Se monta en 5 minutos', .036, (0, -.004, .08), ins, ti); letra('i3', '(487 pasos)', .040, (0, -.004, -.20), ins, mat('tintar', (.7, .03, .03), .7)); aro('d1', (-.12, -.003, -.06), .065, .006, ti, ins, (math.pi / 2, 0, 0)); aro('d2', (.12, -.003, -.06), .065, .006, ti, ins, (math.pi / 2, 0, 0)); [cil('d3', a, b, .005, ti, ins, seg=6) for a, b in (((-.12, -.003, -.06), (-.02, -.003, .03)), ((-.02, -.003, .03), (.12, -.003, -.06)), ((-.02, -.003, .03), (.10, -.003, .035)), ((.12, -.003, -.06), (.09, -.003, .05)))]
    ro = vacio('rollo'); torno('rol', [(.052, -.028), (.085, -.028), (.085, .028), (.052, .028), (.052, -.028)], cinta, ro, 40); tira = Tubo('tira', cinta, 12, 10)
    tj = vacio('tarjeta', None, (-.20, -.42, .012)); caja('tjp', (0, 0, .13), (.40, .008, .24), bla, tj, .003); letra('t1', 'Hecho a mano', .042, (0, -.006, .185), tj, ti); letra('t2', '(más o menos)', .032, (0, -.006, .13), tj, ti); letra('t3', 'chollobrico.es', .038, (0, -.006, .068), tj, mat('tintar', (0, 0, 0))); tj.rotation_euler = (math.radians(-14), 0, math.radians(6))
    # luces
    luz('Lnoche', 'AREA', (WX, 2.9, 1.6), 30, (.35, .52, 1), 1.0, (-.3, 0, .6)); LC = luz('Lcam', 'AREA', (-1.2, -2.6, 2.6), 85, (1, .84, .68), 1.6, (0, .4, .6)); luz('Lpie', 'POINT', (.74, 2.02, 1.5), 42, (1, .66, .34), .15); luz('Larb', 'POINT', (AX + .6, 1.0, 1.0), 14, (1, .55, .25), .4); luz('Lrim', 'AREA', (1.9, 1.7, 2.1), 46, (1, .70, .42), .8, (0, .4, .8)); luz('Lsu', 'AREA', (.8, -1.6, 1.4), 10, (.6, .75, 1), 1.2, (0, 0, .3))
    XM, XG, XB = -.52, .0, .52; Y = .72; REYES = {'melchor': M, 'gaspar': G, 'baltasar': B}

    def bici(k=1., desp={}, giro={}):
        """k=1 montada; desp y giro por pieza"""
        for n, (e, p) in PZ.items(): e.location = p + V((0, -.05, 0)) + V(desp.get(n, (0, 0, 0))); e.rotation_euler = giro.get(n, (0, 0, 0))

    def coge(o, r, k, d=(0, .055, -.025), q=None):
        """pega un objeto a la mano: el mango va del meñique al pulgar y la punta hacia los dedos"""
        A = Matrix(((0, 0, 1), (0, 1, 0), (-1, 0, 0))).to_4x4(); o.matrix_world = r.ma[k].o.matrix_world @ Matrix.Translation(d) @ (q or A)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bo = {k: boca_de(ENV.get(k, []), T) for k in REYES}
        for r in (M, G, B): ver(r.todo, True)
        ver(arbol(tal), pl in 'AC'); ver(arbol(ins), pl in 'ABC'); ver(TO, pl in 'EFGH' or pl == 'A'); ver(MANO, pl == 'E'); ver(arbol(ro) + [tira.o], pl == 'G'); ver(arbol(env) + arbol(laz) + arbol(tj), pl == 'H'); ver(K.todo, True)
        for o, m_ in zip(BI, MO): o.data.materials[0] = m_
        m = dict(loc=(XM, Y, 0), giro=6, boca=bo['melchor'], parp=parpadeo(T), incl=1.5 * math.sin(T * 1.7)); g = dict(loc=(XG, Y + .05, 0), boca=bo['gaspar'], parp=parpadeo(T, .4), incl=1.5 * math.sin(T * 1.5 + 1)); q = dict(loc=(XB, Y, 0), giro=-6, boca=bo['baltasar'], parp=parpadeo(T, .7), incl=1.5 * math.sin(T * 1.6 + 2)); k = dict(loc=(WX + .02, 3.75, -.46), mast=T * 7, cab=(4, 0, 0)); fin = []
        ab = dict(cu=(0, .02, -.06), rt=(-.30, -.42, -.19), rd=(.24, -.30, .0), ma=(.30, -.38, -.52), si=(-.08, -.52, -.49)); gb = dict(cu=(math.radians(20), 0, .15), rt=(math.pi / 2 - .1, 0, .3), rd=(.12, 0, .25), ma=(.5, 1.5, .6), si=(0, .3, 1.))
        ancho = lambda z=0, f=50: camara((0, -2.62 + z, 1.36), (0, .4, .88), f)
        if pl == 'A':   # ¡brrrr!
            br_ = t < 1.12; camara((.06, -1.72 + .10 * suave(t, 0, 1), 1.10), (.02, .45, .86), 48, 1.3 * math.sin(t * 70) * br_); bici(1, ab, gb); v = .012 * math.sin(t * 110) * br_; pa = salto(t, 1.12, .2)
            g.update(loc=(XG + v, Y + .02, 0), R=(XG - .10 + v, .22, mez(.80, .72, pa)), L=(XG + .15, .26, mez(.80, .70, pa)), cierra=(.75, .85), palma=((-.6, 0, .8), (1, 0, 0)), cab=(10 + 2 * math.sin(t * 90) * br_ - 6 * pa, -34 * suave(t, 1.25, 1.45), 4 * pa), parp=.55 if br_ else 0, cejas=(1.3 * pa, .7 * br_ - .7 * pa), corona=2 * math.sin(t * 80) * br_, boca=bo['gaspar'] if not br_ else .25)
            m.update(loc=(XM, Y, 0), giro=26, cab=(2, 24, 0), parp=.9 if br_ else 0, cejas=(-.4, .8), R=(XM - .23, Y - .10, 1.10) if br_ else (XM + .10, .34, 1.0 + .05 * math.sin(t * 13)), L=(XM + .21, Y - .12, 1.10) if br_ else (XM + .25, .36, .72), palma=((-1, 0, 0), (1, 0, 0)) if br_ else (None, (1, 0, 0)), cierra=(.1, .1) if br_ else (.2, .5)); q.update(giro=-22, cab=(2, -20, 0), parp=.9 if br_ else 0, cejas=(1, 0), L=(XB + .22, Y - .10, 1.12) if br_ else None, R=(XB - .22, Y - .12, 1.12) if br_ else None, palma=((-1, 0, 0), (1, 0, 0)), cierra=(.05, .05)); ver(arbol(ins), False); br.rotation_euler.y = t * 90 * br_; fin.append(lambda: coge(tal, G, 'R')); k.update(loc=(WX, 3.75, mez(-.46, -1.2, suave(t, .1, .3)) if t < .6 else mez(-1.2, -.46, suave(t, 1.6, 2.4))))
        elif pl == 'B':  # las instrucciones
            z = suave(t, 0, 3.8); of = suave(t, 4.0, 4.25); camara((.30, -1.55 + .22 * z, 1.18), (.34, .45, .94), 44); bici(1, ab, gb); baj = .17 * suave(t, 3.95, 4.2)
            P = V((XB - .02, .28, .83 - baj)); ins.location = P; ins.rotation_euler = (math.radians(-6), math.radians(3 * math.sin(t * 1.2) + (180 if .28 < t < .29 else 0)), 0); q.update(loc=(XB, Y + .04, 0), giro=0, L=P + V((.33, .05, -.05)), R=P + V((-.33, .05, -.05)), cierra=(.8, .8), palma=((-1, 0, 0), (1, 0, 0)), cab=(12 * (1 - of) - 4 * of, 0, 0), ojos=(5 * math.sin(t * 2.4) * (1 - of), -12 * (1 - of)), cejas=(.2, .1 + .9 * of), parp=max(.14 + .12 * of, parpadeo(T, .7)))
            g.update(loc=(XG - .06, Y + .06, 0), cab=(4, 26 - 60 * suave(t, 4.9, 5.1) * 0, 7 * of), giro=14, ojos=(10, 0)); m.update(loc=(XM - .02, Y, 0), giro=22, cab=(4, 24, 0))
        elif pl == 'C':  # a cámara rápida
            ancho(); u = t * 1.0; ph = T * 26; kk = suave(t, .3, 2.5); de = {}; gi = {}
            for i, n in enumerate(PZ): w = max(0, 1 - kk) * (1 if int(t * 7 + i) % 3 else 1.6); de[n] = tuple(V(ab[n]) * w + V((.10 * math.sin(ph * .7 + i * 2), -.05, .10 * abs(math.sin(ph * .5 + i)))) * (1 - kk)); gi[n] = tuple(x * w for x in gb[n])
            bici(1, de, gi); jx = lambda f, a_: a_ * math.sin(int(t * 11) * 2.3 + f)
            m.update(loc=(XM + jx(0, .14), Y + jx(1, .10), 0), giro=20 + jx(2, 40), cab=(16, jx(3, 30), jx(4, 8)), R=(XM + .1 + jx(5, .2), .22, .55 + jx(6, .2)), L=(XM + .3 + jx(7, .1), .2, .6 + jx(8, .2)), cierra=(.7, .7)); g.update(loc=(XG + jx(9, .08), Y + .05, 0), giro=jx(10, 26), cab=(18, jx(11, 24), 0), R=(XG - .12 + jx(12, .1), .16, .6 + jx(13, .16)), L=(XG + .2, .2, .55 + jx(14, .2)), cierra=(.7, .8)); q.update(loc=(XB + jx(15, .14), Y + jx(16, .08), 0), giro=-20 + jx(17, 30), cab=(12, jx(18, 30), 0), L=(XB + .22 + jx(19, .1), .3, .8 + jx(20, .2)), R=(XB - .22, .3, .8 + jx(21, .2)), cierra=(.6, .6)); fin.append(lambda: coge(tal, G, 'R')); ins.location = (XB + jx(22, .25), .20 + jx(23, .1), .7 + jx(24, .25)); ins.rotation_euler = (jx(25, .5), jx(26, 1.2), jx(27, .4))
        elif pl == 'D':  # ha quedado perfecta
            camara((0, -2.62 + .5 * suave(t, .2, 2.7), 1.20), (0, .3, .80), 50); bici(); ap = suave(t, .15, .6)
            m.update(giro=14, cab=(8, 8, 0), cejas=(.8, -.4), R=(XM - .03, .37, .78), L=(XM + .06, .36, .80), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.6, .6)); g.update(cab=(12, 0, 8 * math.sin(t * 2)), cejas=(1, -.3), ojos=(0, -10), R=(XG - .27, .50, .56), L=(XG + .27, .50, .56), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.8, .8), boca=.3); q.update(giro=-14, cab=(8, -8 + 14 * suave(t, 2.2, 2.4), 6 * math.sin(t * 2 + 1)), cejas=(.8, .2), L=(XB + .26, .52, .56), R=(XB - .06, .34, .86), palma=((-1, 0, 0), (0, .4, 1)), cierra=(.7, .9), boca=.15)
        elif pl == 'E':  # sobran tornillos
            c2 = t > 1.62; bici(); (camara((-.32, -1.0, 1.10), (XM + .06, .5, .98), 38) if not c2 else camara((.40, -.95, 1.17), (XB, .55, 1.10), 34)); p = V((XM + .06, .20, .82)); m.update(giro=10, cab=(14 - 12 * suave(t, .9, 1.2), 16 * suave(t, .9, 1.2), 0), ojos=(0, -14 * (1 - suave(t, .9, 1.2))), cejas=(.4, -.5), R=p, palma=((0, 0, 1),) * 2, cierra=(.2, .15), L=None); q.update(giro=-4, cab=(4 + 4 * suave(t, 1.8, 2.0), -14, 0), ojos=(-12, 0), cejas=(-.2, .9), parp=.15); g.update(loc=(XG + .04, Y + .08, 0), cab=(6, -20 if not c2 else 0, 0))
            def tn():
                c = M.ma['R'].o.matrix_world
                for i, o in enumerate(MANO): o.location = c @ V((-.015 + .016 * (i % 3), .045 + .022 * (i // 3), -.030)); o.rotation_euler = (1.5, .4 * i, i * 1.3); o.scale = (1.1,) * 3
            fin.append(tn)
        elif pl == 'F':  # todos… y se cae
            c2 = t > 1.02; u = t - 1.95   # u=0: se desmonta
            if not c2: camara((.46, -2.05 + .12 * t, 1.0), (.34, .15, .46), 50); 
            else: ancho(.30 * suave(t, 1.0, 1.9), 50)
            cr = .02 * math.sin(t * 34) * (1.15 < t < 1.95); de = {}; gi = {n: (cr * 1.6, 0, 0) for n in PZ}
            if u > 0:
                ca = lambda t0, h: -h * min(1, max(0, (u - t0)) / .22) ** 2; s1 = lambda t0: suave(u, t0, t0 + .22); bo_ = lambda t0, h: h * abs(math.sin(max(0, u - t0) * 14)) * math.exp(-5 * max(0, u - t0))
                gi['rd'] = (0, min(u, 1.7) * 6.2, 0) if u < 1.7 else (math.radians(84) * suave(u, 1.7, 2.0), 0, 0); de['rd'] = (min(u, 1.7) * .15 + .02, -.30 * suave(u, .1, 1.0), -.19 * suave(u, 1.7, 2.0)); de['cu'] = (0, 0, ca(.10, .15) + bo_(.32, .05)); gi['cu'] = (math.radians(76) * suave(u, .16, .55), math.radians(16) * s1(.1), 0); gi['rt'] = (math.radians(82) * suave(u, .3, .75), 0, -.3 * s1(.3)); de['rt'] = (-.14 * s1(.3), -.10 * s1(.3), -.19 * suave(u, .4, .75)); de['ma'] = (.10 * u, -.2 * s1(.1), .5 * u - 2.6 * u * u if u < .62 else -.57 + bo_(.62, .06)); gi['ma'] = (min(u, .62) * 4, min(u, .62) * 3, 0); de['si'] = (-.1 * s1(.0), -.35 * s1(.0), .5 * u - 3.2 * u * u if u < .50 else -.50 + bo_(.5, .05)); gi['si'] = (min(u, .5) * 5, 0, 1)
            bici(1, de, gi); su = salto(u, .02, .2) if u > 0 else 0; jp = .10 * math.sin(min(1, max(0, u) / .3) * math.pi); mi = suave(u, 1.15, 1.4)
            g.update(cab=(12 - 8 * suave(t, .5, .8) + 14 * mi, 0, 0), ojos=(0, -14 + 10 * suave(t, .4, .6)), cejas=(1.1, -.9), loc=(XG, Y + .05, jp), R=(XG - .20, .44, .5 + .42 * su * (1 - mi)), L=(XG + .20, .44, .5 + .42 * su * (1 - mi)), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.1, .1), boca=max(bo['gaspar'], .6 * su * (1 - mi)))
            for d, x, s_ in ((m, XM, 1), (q, XB, -1)): d.update(loc=(x, Y, jp * .8), cab=(10 - 8 * su + 12 * mi, s_ * (24 - 20 * su), 0), cejas=(1.2 * su + .2, -.3), ojos=(s_ * 8, -12), parp=0 if u > 0 else d['parp'], boca=.7 * su * (1 - mi), R=(x - .22, .42, .5 + .40 * su * (1 - mi)), L=(x + .22, .42, .5 + .40 * su * (1 - mi)), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.1, .1))
            k.update(parp=.35 * (1 - su), cab=(4 + 8 * su, 0, 0))
        elif pl == 'G':  # cinta americana
            bici(1, dict(cu=(0, 0, -.15), rt=(-.14, -.1, -.19), rd=(.28, -.3, -.19), ma=(.06, -.2, -.57), si=(-.1, -.35, -.5)), dict(cu=(1.32, .28, 0), rt=(1.43, 0, -.3), rd=(1.46, 0, 0), ma=(2.4, 1.8, 0), si=(2.5, 0, 1))); camara((.38, -1.12 + .16 * suave(t, 0, 1.5), 1.10), (.44, .5, 1.0), 42); al = suave(t, .05, .4); es = suave(t, 1.45, 1.75); pr = V((XB - .17, .24, mez(.55, .74, al))); pl_ = pr + V((.12 + .30 * es, -.02, .02 + .04 * es)); q.update(giro=0, R=pr, L=(V((XB + .22, .42, .66)).lerp(pl_, suave(t, .9, 1.35))), cierra=(.75, .45), palma=((0, 0, -1), (1, 0, 0)), cejas=(-.1, .9), parp=.2, cab=(-4 * al, 0, -5 * es)); ro.location = pr + V((.035, -.075, .09)); ro.rotation_euler = (math.pi / 2, t * 4 * es, 0); g.update(cab=(4, 34, 0), cejas=(1, 0), ojos=(12, 0)); tira.pon([ro.location + V((.0, 0, .085)), ro.location + V((.06, 0, .087)), pl_ + V((.02, -.07, .04)) if t > 1.45 else ro.location + V((.07, 0, .08))], [.02, .02, .02], sec=(.12, 1.3), ref=(0, 0, 1))
        else:  # hecho a mano
            for o in BI:
                if o.name.startswith(('tb', 'hq', 'ti', 'po')): o.data.materials[0] = cinta
            bici(1, dict(ma=(-.01, 0, .02), rd=(0, 0, 0)), dict(ma=(0, .25, .25), si=(.3, .2, 0), rd=(.12, 0, .1))); camara((-.02, -2.55 + .45 * suave(t, 0, 4.5), 1.12), (0, .3, .82), 48); laz.rotation_euler.y = .06 * math.sin(t * 2)
            hb = suave(t, .1, .3); m.update(giro=12, cab=(6, 20 * suave(t, .3, .5) * (1 - suave(t, 3.9, 4.1)), 0), cejas=(.5, -.4), R=(XM - .02, .37, .76), L=(XM + .06, .36, .78), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.6, .6)); g.update(cab=(0, 0, 5 * math.sin(t * 2)), cejas=(.6, 0), R=(XG - .20, .22, .84 + .03 * math.sin(t * 6)), L=None, palma=(None, (0, -.2, 1)), cierra=(.2, .2)); q.update(giro=-12, cab=(4, -18 * suave(t, .3, .5) * (1 - suave(t, 3.9, 4.1)), 0), cejas=(0, .7), parp=.15, L=(XB + .22, .40, .72), palma=((0, 0, -1), None)); ver(arbol(ins), t > 1.0); e = suave(t, 1.0, 1.4); k.update(cab=(6, 0, 4 * math.sin(t * 3)), mast=T * 10, parp=.42); ins.scale = (.62,) * 3; fin.append(lambda: setattr(ins, 'matrix_world', K.c.matrix_world @ Matrix.Translation((.06, -.40, -.20)) @ Euler((.35, .25 + .12 * math.sin(t * 10), 0)).to_matrix().to_4x4() @ Matrix.Scale(.55, 4)))
        if pl != 'H': ins.scale = (1, 1, 1)
        M.pon(**m); G.pon(**g); B.pon(**q); K.pon(**k); bpy.context.view_layer.update(); [f() for f in fin]; return pl

    def cajas():
        d = {n: puntos_rey(r) for n, r in REYES.items()}; d['cam'] = [K.c.matrix_world @ V((x, y, z)) for x in (-.17, .17) for y in (-.45, .1) for z in (-.17, .2)]; d['rollo'] = [ro.matrix_world @ V((x, y, 0)) for x in (-.09, .09) for y in (-.09, .09)]; d['bici'] = [V((x, -.05, z)) for x in (-.58, .60) for z in (.0, .78)]; d['mont'] = [MT + V((x, 0, z)) for x in (-.24, .24) for z in (0, .16)]; d['ins'] = [ins.matrix_world @ V((x, 0, z)) for x in (-.33, .33) for z in (-.3, .3)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
