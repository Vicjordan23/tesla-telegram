"""Reel de Recetas (4/1): «espera, que quema»… y no espera. Uso: quema.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelr', 6.24, 6.75, 0.45), ('pavok', 4.58, 4.9, 1.45), ('noelr', 7.89, 8.45, 2.7), ('pavok', 5.39, 5.67, 3.55), ('noelr', 9.34, 9.85, 4.8), ('pavok', 6.18, 7.75, 7.1), ('noelr', 10.74, 11.4, 15.2), ('pavoj', 1.31, 4.73, 20.5)]
PL = [('A', 0, 2.4), ('B', 2.4, 4.4), ('C', 4.4, 6.8), ('D', 6.8, 9.6), ('E', 9.6, 11.0), ('F', 11.0, 14.4), ('G', 14.4, 17.0), ('H', 17.0, 20.2), ('I', 20.2, 26.5)]
DING = 6.2; ZAM = 9.95
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_quema.json')); bla, lat = K.bla, K.lat; K.noche(1); K.ltu.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + [K.nota] + arbol(A.di) + [o for o in N.C.objects if o.name.startswith('vaso')]: o.hide_render = True
    dor = K.dor; PL_ = vacio('platoq', None, (-.06, -.18, Z)); torno('pq', [(.001, .006), (.13, .006), (.19, .028), (.196, .031), (.185, .022), (.12, .0), (.001, .0)], bla, PL_, 48); CQ = []
    for i in range(12): a = i * 1.047 if i < 6 else i * 1.257; r = (.115 if i < 6 else .062) if i < 11 else 0; o = esf('cq', (r * math.cos(a), r * math.sin(a), .040 + .038 * (i > 5) + .02 * (i == 11)), (.028, .046, .028), dor, PL_, 20); o.rotation_euler.z = a; CQ.append(o)
    CR = esf('cqm', (0, 0, 0), (.028, .046, .028), dor, None, 20); GO = vacio('toque', A.c, (0, .012, .085)); tela = mat('tela', (.88, .88, .86), .85, sheen=.4); torno('to1', [(.082, -.02), (.086, .055)], tela, GO, 40, grosor=.006); fundir('to2', [((.055 * math.cos(a), .055 * math.sin(a), .085), (.052, .052, .045)) for a in np.linspace(0, 6.28, 8)[:-1]] + [((0, 0, .10), (.07, .07, .05))], tela, GO, .008, 3)
    # vapor de dibujos: chorros por las orejas y lagrimones
    va = mat('vaporb', (.95, .97, 1), .9, em=.35); VP = [[esf('vap', (0, 0, 0), .05, va, P.c, 16) for _ in range(9)] for _ in (0, 1)]; lg = mat('lagr', (.45, .75, 1), .05, coat=1, em=.3); LG = [esf('lag', (0, 0, 0), (.013, .010, .019), lg, P.c, 12) for _ in range(6)]; PI = bpy.data.materials['noelpiel'].node_tree.nodes['Principled BSDF'].inputs['Base Color']; P0 = tuple(PI.default_value); LRJ = luz('Lroj', 'POINT', (.24, -.12, 1.25), 0, (1, .08, .03), .2)
    luz('Lfre2', 'AREA', (-.8, -3.2, 2.0), 32, (1, .86, .70), 1.6, (0, .2, .9))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bp = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelr',), ('pavok', 'pavoj'))); u = lambda x, y: suave(t, x, y); li = T >= DING
        ver(P.todo + A.todo, True); ver(arbol(A.di), False); ver(arbol(GO), True); K.AF.location = (.42, -.06, Z) if pl in 'ABC' else (.74, .02, Z); K.AF.rotation_euler = (0, 0, 0); emision(K.vent, 0 if li else 1.1 + .2 * math.sin(T * 7)); K.laf.data.energy = 0 if li else 3; K.laf.location = (.42, -.40, Z + .22); s = max(0, 6 - T); K.tc_.body = 'LISTO' if li else f'0:0{int(s)}' if s < 9 else '0:09'; K.tc_.size = .046 if li else .062; ver(arbol(K.AF), pl not in 'EFG' ); ver(K.CC, False)
        ver([PL_] + arbol(PL_), pl in 'DEFGHI'); n = 12 if T < ZAM else 11 if pl != 'I' else 6; [ver([o], pl in 'DEFGHI' and i < n) for i, o in enumerate(CQ)]; ver([CR], False)
        k = suave(T, 11.3, 12.6) * (1 - .55 * suave(T, 14.6, 16.6)) * (T < 20.2) * (1 if T < 17 else .45); PI.default_value = (mez(P0[0], .75, k), mez(P0[1], .03, k), mez(P0[2], .02, k), 1); LRJ.data.energy = 5 * k * (pl in 'FG')
        for j, q in enumerate(VP):
            for i, o in enumerate(q): f = (T * 2.6 + i / 9) % 1; s_ = (-1, 1)[j]; on = pl == 'F' and T > 12.2; ver([o], on); o.location = (s_ * (.16 + .42 * f), .02 - .04 * f, .16 + .16 * f + .02 * math.sin(i * 5 + T * 9)); o.scale = (.35 + 1.5 * f * (1 - .5 * f),) * 3
        for i, o in enumerate(LG): f = (T * .7 + i / 6) % 1; s_ = 1 if i % 2 else -1; on = T > 12.8 and pl in 'FGH'; ver([o], on); o.location = (s_ * (.075 + .045 * f), -.150 + .02 * f, .150 - .15 * f)
        no = dict(loc=(.30, .56, 0), giro=-6, boca=bn, parp=max(.14, parpadeo(T)), incl=3, L=(.56, .20, Z + .05), R=(.06, .20, Z + .05), palma=((0, -.2, -1),) * 2); av = dict(loc=(-.42, .10, Z), giro=16, boca=bp, parp=max(.34, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=.8, cejas=(-.1, .5))
        if pl == 'A':    # ¿ya está? no
            camara((.02, -2.60 + .14 * u(0, 2.4), 1.36), (.02, .3, 1.02), 52); no.update(loc=(.10, .60, 0), L=(.20, .20, Z + .05), R=(-.10, .22, Z + .05), cab=(6, 16 - 44 * u(.2, .4) * (1 - u(1.6, 1.8)), 0), cejas=(.8, 0)); av.update(loc=(-.56, .10, Z), cab=(0, 14, 0))
        elif pl == 'B':  # ¿ya está? no
            camara((.06, -2.10 + .08 * u(0, 2), 1.30), (.06, .3, 1.04), 50); no.update(loc=(.14, .46, -.06), incl=12, L=(.24, .16, Z + .05), R=(-.08, .16, Z + .05), cab=(8, 20 - 44 * u(.1, .25) * (1 - u(1.4, 1.6)), 6), cejas=(1, -.3), parp=.05); av.update(loc=(-.54, .10, Z), cab=(0, 14, 0), cejas=(-.3, .8), parp=.46)
        elif pl == 'C':  # la nariz pegada al cristal
            camara((.16, -1.75 + .08 * u(0, 2), 1.12), (.20, .0, .90), 46); ver(A.todo, False); d_ = T >= DING; no.update(loc=(-.03, .40, -.20), giro=34, incl=9, L=None, R=None, cab=(4, 10, 0), ojos=(5, -4), cejas=(.6 + .6 * d_, 0), parp=.02, palma=(None, None))
        elif pl == 'D':  # ya está. espera, que quema
            camara((-.02, -2.45 + .12 * u(0, 2.6), 1.36), (-.02, .3, 1.02), 51); no.update(cab=(12, -10, 0), ojos=(0, -8), cejas=(1.1, -.3), parp=.02, L=(.44, .04, Z + .12 + .03 * abs(math.sin(t * 9))), R=(.14, .04, Z + .12 + .03 * abs(math.cos(t * 9))), cierra=(.1, .1)); av.update(cab=(0, 16 + 14 * u(1.2, 1.4), 5 * math.sin(t * 5) * (bp > .1)), cejas=(.4 * (1 - u(1.2, 1.4)), .3 + .4 * u(1.2, 1.4)), alas=((10, 0), (20 + 50 * u(1.2, 1.4), 30)))
        elif pl == 'E':  # ¡zas!
            camara((.18, -1.55, 1.30), (.20, .4, 1.10), 47); ver(A.todo, False); q0 = V((-.02, -.20, Z + .14)); bo = V((.30, .30, 1.10)); f = suave(T, ZAM - .15, ZAM + .22); h = V((.04, .0, Z + .16)).lerp(q0, u(0, .3)).lerp(bo + V((-.10, -.05, -.03)), f); no.update(R=h, palma=((0, -.2, -1), (.6, .2, -.6)), cierra=(.1, .6), cab=(10 * (1 - f), 0, 0), ojos=(0, -8 * (1 - f)), cejas=(1, 0), parp=.1, boca=.9 * suave(T, ZAM - .05, ZAM + .15) * (1 - suave(T, ZAM + .24, ZAM + .34)) + .3 * abs(math.sin(T * 12)) * (T > ZAM + .4)); ver([CR], T > ZAM - .12 and T < ZAM + .26); CR.location = h + V((.05, -.02, .03))
        elif pl == 'F':  # quema
            camara((.28 + .01 * math.sin(T * 50) * (T > 12.2), -1.12 + .10 * u(0, 1.2), 1.24), (.28, .4, 1.17), 46); ver(A.todo + [q for q in arbol(PL_)], False); g_ = suave(T, 11.4, 11.6); no.update(incl=0, giro=-2, cab=(-4 * g_, 0, 3 * math.sin(T * 21) * suave(T, 12, 12.6)), cejas=(1.2 * g_, -.6 * g_), parp=.02 + .20 * (1 - g_), boca=.12 + .75 * suave(T, 12.1, 12.3) * (.6 + .4 * abs(math.sin(T * 13))), L=(.52, .14, 1.02 + .08 * math.sin(T * 24)), R=(.08, .14, 1.02 + .08 * math.sin(T * 24 + 1.5)), palma=((-1, 0, .2), (1, 0, .2)), cierra=(.05, .05)); 
            if T < 12: no.update(boca=.25 * abs(math.sin(T * 12)) * (T < 11.35), L=(.56, .20, Z + .05), R=(.06, .20, Z + .05), palma=((0, -.2, -1),) * 2)
        elif pl == 'G':  # no quema
            camara((.28, -1.02 + .06 * u(0, 2), 1.24), (.28, .4, 1.18), 42); ver(A.todo + [q for q in arbol(PL_)], False); no.update(incl=0, giro=-2, cab=(0, 0, 2.5 * math.sin(T * 26) * (1 - .6 * u(.4, 2.4))), cejas=(.4, -.5), parp=.30 + .04 * math.sin(T * 20))
        elif pl == 'H':  # y coge otra
            camara((-.02, -2.45 + .10 * u(0, 3), 1.36), (-.02, .3, 1.02), 51); av.update(cab=(0, 24, 0), cejas=(-.4, .8), parp=.46); f = u(1.2, 1.7); h = V((.06, .16, Z + .08)).lerp(V((.0, -.12, Z + .15)), f); h = h.lerp(V((.20, .26, 1.06)), u(2.0, 2.5)); no.update(R=h, palma=((0, -.2, -1), (.6, .2, -.6)), cierra=(.1, .2 + .4 * u(1.7, 1.9)), cab=(8 * f * (1 - u(2, 2.4)), -8, 0), ojos=(8 * math.sin(t * 4) * (t < 1.1), -6 * f), cejas=(.4, -.3), parp=.24, boca=.5 * u(2.2, 2.5)); ver([CR], t > 1.8); CR.location = h + V((.05, -.02, .03))
        else:            # ideas para cenar, en la web
            camara((.0, -2.65 + .20 * u(0, 6), 1.38), (.0, .3, 1.02), 53); av.update(loc=(-.36, .08, Z), cab=(-2 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * math.sin(t * 2.4)), cejas=(.5, 0), alas=((40, 40 + 10 * math.sin(t * 5)), (20, 10)), cola=.9); no.update(loc=(.32, .62, 0), cab=(3, -10, 0), cejas=(.8, -.2), parp=.2, boca=.25 * abs(math.sin(T * 9)) * (t < 4))
        P.pon(**no); A.pon(**av); return pl

    def cajas():
        d = {}
        if not P.todo[1].hide_render: q = P.c.matrix_world; d['hnoel'] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        d['plato'] = [V((-.06 + x, -.18, Z + z)) for x in (-.2, .2) for z in (0, .14)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
