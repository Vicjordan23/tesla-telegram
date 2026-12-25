"""Reel de Voltio (5/1): en el cargador hay alguien y no tiene prisa. Uso: muneco.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelt', 0.1, 2.35, 0.3), ('noelt', 2.91, 4.8, 3.6), ('noelt', 5.63, 6.5, 11.9), ('elfok', 10.71, 12.87, 14.0), ('noelq', 9.47, 12.1, 20.5)]
PL = [('A', 0, 2.8), ('B', 2.8, 5.8), ('C', 5.8, 7.6), ('D', 7.6, 11.2), ('E', 11.2, 13.6), ('F', 13.6, 16.6), ('G', 16.6, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_muneco.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); ver(arbol(TR) + arbol(PA) + arbol(VO), False); LP.data.energy = 0
    # plaza pintada, poste de carga con pantalla y manguera
    PX, PY = .42, .10; az = mat('plaza', (.03, .16, .52), .7); tw = mat('blancop', (.92, .94, .97), .6, em=.15); caja('pz', (PX, PY - .05, .006), (1.02, 1.30, .012), az, None, 0); [caja('pz2', (PX + x, PY - .05, .010), (.035, 1.30, .012), tw, None, 0) for x in (-.51, .51)]
    CG = vacio('cargador', None, (PX + .16, .98, 0)); caja('c1', (0, 0, .78), (.44, .28, 1.56), bla, CG, .05); caja('c2', (0, -.13, .82), (.34, .04, 1.30), neg, CG, .03); lc = mat('ledc', (.2, 1, .45), .4, em=6); caja('c3', (0, -.02, 1.575), (.36, .20, .02), lc, CG, .008); caja('c4', (0, -.152, 1.20), (.28, .006, .30), mat('pc', (.01, .04, .03), .2, em=.8), CG, .01); tv = mat('tvc', (.3, 1, .5), .5, em=4); tr_ = mat('trc', (1, .20, .12), .5, em=5); T1 = rotulo('LIBRE', .074, (0, -.158, 1.24), CG, tv); T2 = rotulo('Enchufa y listo', .028, (0, -.158, 1.14), CG, tw); W1 = rotulo('NO', .100, (0, -.158, 1.27), CG, tr_); W2 = rotulo('FUNCIONA', .048, (0, -.158, 1.16), CG, tr_)
    mg = Tubo('mang', neg, 40, 12); mg.pon([(PX - .06, .80, .95), (PX - .20, .70, .60), (PX - .22, .66, .30), (PX - .10, .66, .22), (PX + .02, .74, .50), (PX + .0, .82, .78)], [.018])
    # el muñeco de nieve: cuerpo que se derrite y complementos que bajan con él
    MN = vacio('muneco', None, (PX, PY - .08, 0)); CU = vacio('cuerpo', MN); fundir('mn1', [((0, 0, .24), (.31, .30, .27)), ((0, 0, .60), (.225, .22, .20)), ((0, 0, .90), (.165, .16, .155))], nie, CU, .014, 4); CA = vacio('carac', MN); ca = mat('carbon', (.012, .012, .014), .6); [esf('oj', (x, -.146, .945), (.019, .012, .021), ca, CA, 14) for x in (-.056, .056)]; [esf('bo', (.060 * math.sin(q), -.150 + .012 * abs(q), .868 - .018 * math.cos(q * 1.4)), (.008, .006, .008), ca, CA, 8) for q in (-1, -.5, 0, .5, 1)]; cil('za', (0, -.145, .908), (0, -.305, .895), .024, mat('zana', (.95, .36, .04), .6, bump=.4, esc=40), CA, .004)
    GO = vacio('gorro', MN); cil('g1', (0, 0, 1.025), (0, 0, 1.040), .17, neg, GO); cil('g2', (0, 0, 1.04), (0, 0, 1.23), .110, neg, GO, .118); cil('g3', (0, 0, 1.045), (0, 0, 1.085), .114, rojo, GO, .114)
    BF = vacio('bufanda', MN); aro('b1', (0, -.005, .765), .165, .036, mat('lanab', (.62, .03, .05), .95, sheen=.6, bump=.6, esc=50), BF, seg=40); caja('b2', (.09, -.195, .64), (.075, .03, .24), bpy.data.materials['lanab'], BF, .014); BT = vacio('botones', MN); [esf('bt', (0, z_, z), (.019, .012, .019), ca, BT, 12) for z, z_ in ((.69, -.200), (.60, -.224), (.51, -.216))]; BZ = vacio('brazos', MN); ram = mat('ramab', (.10, .05, .025), .9)
    for s_ in (-1, 1): cil('r1', (s_ * .17, 0, .63), (s_ * .44, -.03, .76), .013, ram, BZ, .008); [cil('r2', (s_ * .38, -.024, .73), (s_ * (.43 + d), -.03, .73 + e), .007, ram, BZ, .004) for d, e in ((.06, .02), (-.01, .13))]
    CH = esf('charco', (PX, PY - .10, .014), (1, 1, .010), mat('agua', (.42, .62, .85), .04, coat=1), None, 48); GT = [esf('gota', (0, 0, 0), (.011, .011, .017), bpy.data.materials['agua'], MN, 10) for _ in range(7)]; GN = gorra(P, .455, .11)
    LS = luz('Lsol', 'AREA', (-3.4, -2.4, 3.2), 0, (1, .70, .36), 1.6, (.2, 0, .6)); LUN = bpy.data.objects['luna']; L0 = V(LUN.location)

    def funde(m, T):
        """m: 0 entero, 1 charco"""
        CU.scale = (1 + .32 * m, 1 + .28 * m, 1 - .86 * m); d = -.90 * .86 * m; k = 1 - .86 * m; CA.location = (0, -.03 * m, d * 1.0); CA.rotation_euler = (0, math.radians(14 * m), 0); GO.location = (.02 * m, 0, -1.03 * .86 * m); GO.rotation_euler = (math.radians(-6 * m), math.radians(13 * m), 0); BF.location = (0, -.05 * m, -.765 * .86 * m); BF.scale = (1 + .55 * m, 1 + .5 * m, 1); BT.location = (0, -.09 * m, -.60 * .86 * m); BT.scale = (1, 1, max(.2, k)); BZ.location = (0, 0, -.60 * .82 * m); BZ.rotation_euler = (0, 0, 0); CH.scale = (.10 + .52 * m, .10 + .42 * m, 1); ver([CH], m > .03)
        for i, o in enumerate(GT): f = (T * .9 + i / 7) % 1; q = i * 2.4; ver([o], .04 < m < .97); o.location = (.21 * math.cos(q) * (1 + .3 * m), -.20 * abs(math.sin(q)) - .06, max(.02, (.85 * k + .06) * (1 - f * f)))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelt', 'noelq'), ('elfok',))); u = lambda x, y: suave(t, x, y)
        nieva(T, -.45 if pl in 'ABC' else 99); m = {'A': 0, 'B': 0, 'C': 0, 'D': .50 * u(.4, 3.4), 'E': .50 + .06 * u(0, 2.4), 'F': .60, 'G': .60 + .36 * u(0, 3), 'H': .98}[pl]; funde(m, T); sol = {'A': 0, 'B': 0, 'C': 0, 'D': u(1.0, 3.2)}.get(pl, 1); LS.data.energy = 95 * sol; LUN.location = L0 + V((mez(0, 4, u(0, 3)) if pl == 'D' else 0, 0, mez(0, -6, u(.4, 2.6)) if pl == 'D' else (-9 if pl > 'D' else 0))); sky = N.S.world.node_tree.nodes['Background'].inputs[0]; sky.default_value = (mez(.012, .55, sol), mez(.022, .30, sol), mez(.065, .30, sol), 1)
        av_ = pl == 'G' and t > 1.7 or pl == 'H'; ver([T1, T2], not av_); ver([W1, W2], av_); emision(lc, 6, (1, .10, .05) if av_ else (.2, 1, .45)); ver([GN], pl == 'E' or pl == 'D' and t > 1.6); ver(P.todo + arbol(MN), True); ver(arbol(TZ), False); ver([o for o in N.C.objects if o.name.startswith('est')], sol < .4); ver(E.todo, pl in 'FGH'); funde(m, T)
        no = dict(loc=(-.44, -.12, 0), giro=24, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); el = dict(loc=(-.02, -.62, 0), giro=-14, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1))
        if pl == 'A':    # ¡por fin! uno libre
            camara((-.40, -2.55 + .1 * u(0, 2.6), 1.44), (-.40, .0, 1.16), 47); ver(arbol(MN) + [CH], False); q = u(0, 1.0); no.update(loc=(mez(-1.3, -.44, q), -.12, 0), giro=mez(60, 14, q), paso=T * 9 if q < .98 else None, cab=(-4, 4, 4 * math.sin(t * 5) * (bn > .1)), cejas=(1, -.4), parp=.06, L=None if q < .98 else (-.24, -.46, 1.02), R=None if q < .98 else (-.66, -.46, 1.02), palma=((-1, 0, .2), (1, 0, .2)), cierra=(.6, .6)); no.pop('paso') if q >= .98 else None
        elif pl == 'B':  # perdone, ¿va a tardar mucho?
            camara((mez(-.30, .10, u(0, .5)), -3.15 + .12 * u(0, 3), 1.34), (mez(-.30, .10, u(0, .5)), .2, .94), 53); no.update(giro=44, incl=3, cab=(4, 14, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.6, -.2) if t > .7 else (1, -.4), L=(-.14, -.46, .92 + .03 * math.sin(t * 5)), palma=((0, -.3, 1), None), cierra=(.15, .3))
        elif pl == 'C':  # el muñeco no contesta
            camara((PX, -1.75 + .28 * u(0, 1.8), 1.06), (PX, .0, .90), 45); ver(P.todo, False)
        elif pl == 'D':  # pasan las horas
            camara((.05, -3.15, 1.34), (.05, .2, .94), 53); no.update(giro=30, cab=(3 + 8 * u(1.6, 3.2), 14, 5 * math.sin(T * 1.8)), cejas=(-.1, .3), parp=.3 + .4 * u(1.6, 3.2), loc=(-.44, -.12, 0), L=(-.24, -.38, .62), R=(-.60, -.40, .62), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.4, .4))
        elif pl == 'E':  # ya queda menos
            camara((-.12, -2.45 + .12 * u(0, 2.2), 1.36), (-.12, .0, 1.04), 49); no.update(giro=8, incl=4, cab=(2, -8 + 20 * (1 - u(.2, .4)), 4 * math.sin(t * 5) * (bn > .1)), cejas=(.9, 0), parp=.2, L=(-.10, -.44, .86), palma=((.2, .9, .6), None), cierra=(.55, .3))
        elif pl == 'F':  # jefe, es un muñeco de nieve
            camara((.02, -3.25 + .14 * u(0, 3), 1.28), (.02, .1, .92), 51); no.update(giro=20, cab=(2 + 6 * u(2.0, 2.3), 16 * u(1.6, 1.9), 0), cejas=(.4 + .8 * u(2.0, 2.2), -.1), parp=.3 - .26 * u(2.0, 2.2), loc=(-.64, -.05, 0)); el.update(loc=(-.10, -.42, 0), giro=-8, cab=(-3, -16, 4 * math.sin(t * 5) * (be > .1)), cejas=(.2, -.2), parp=.32, L=(.14, -.52, .74), palma=((0, -.3, 1), None), cierra=(.15, .3))
        elif pl == 'G':  # se queda libre… y el cargador no funciona
            q = u(1.6, 1.9); camara((mez(-.02, PX + .10, q), mez(-3.0, -1.65, q), mez(1.32, 1.30, q)), (mez(-.02, PX + .10, q), .4, mez(.94, 1.12, q)), 51); no.update(loc=(-.64, -.05, 0), giro=40, cab=(2, 10, 0), cejas=(1, -.4), parp=.06, boca=.3 * (t < 1.6)); el.update(loc=(-.12, -.42, 0), giro=20, cab=(0, 14, 0), cejas=(.6, 0)); ver(P.todo + E.todo, q < .02)
        else:            # todo para tu eléctrico
            camara((.02, -3.35 + .20 * u(0, 6), 1.38), (.02, .1, .98), 54); no.update(loc=(-.34, -.36, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, 0), R=(-.64, -.68, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); el.update(loc=(.84, -.42, 0), giro=-20, cab=(8, -10, 5 * math.sin(t * 2.4)), cejas=(.6, -.5), parp=.2)
        P.pon(**no); E.pon(**el); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['nieve'] = [V((PX + x, PY - .08, z)) for x in (-.3, .3) for z in (0, 1.2)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
