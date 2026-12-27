"""Reel de Chollesla (30/12, 10:00): el limpiaparabrisas es automático. Uso: limpia.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('elfon', 7.93, 9.35, 0.6), ('noely', 17.03, 18.7, 3.3), ('elfon', 10.38, 12.03, 11.95), ('noely', 17.03, 18.7, 15.3), ('noelq', 12.2, 15.43, 20.5)]
PL = [('A', 0, 3.0), ('B', 3.0, 5.0), ('C', 5.0, 8.0), ('D', 8.0, 11.8), ('E', 11.8, 14.0), ('F', 14.0, 17.0), ('G', 17.0, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_limpia.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); ver(arbol(TZ) + arbol(TR) + arbol(PA) + arbol(VO), False)
    for o in N.C.objects:
        if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl', 'chi', 'chi2', 'chin') and o.parent is None: o.hide_render = True
    # el trineo visto de frente: morro, faros, salpicadero y parabrisas
    F = vacio('frente'); caja('mo', (0, -.62, .50), (1.62, .62, .56), rojo, F, .16); caja('mo2', (0, -.30, .66), (1.72, .5, .50), rojo, F, .12); caja('la', (0, .55, .60), (1.72, .10, .90), rojo, F, .05); [caja('la', (s_ * .84, .12, .62), (.08, 1.0, .62), rojo, F, .035) for s_ in (-1, 1)]
    fa = mat('faros', (.85, .95, 1), .3, em=9); [fundir('faro', [((s_ * (.52 + .05 * i), -.915 + .012 * i, .60 + .012 * i), (.055, .022, .030)) for i in range(4)], fa, F, .008, 4) for s_ in (-1, 1)]; caja('tira', (0, -.935, .60), (.80, .012, .014), led, F, .005); esf('emb', (0, -.94, .48), (.045, .012, .045), oro, F); [caja('sue', (s_ * .62, -.4, .10), (.10, 1.5, .06), oro, F, .025) for s_ in (-1, 1)]; [cil('sup', (s_ * .62, y, .10), (s_ * .62, y, .30), .02, oro, F) for s_ in (-1, 1) for y in (-.75, .2)]; fundir('nmo', [((-.6 + .2 * i, -.70, .775), (.16, .16, .022)) for i in range(7)], nie, F, .016, 4)
    YV = -.52; Z0, Z1, XV = .93, 1.66, .76; T_ = Tubo('marco', oro, 60, 12); T_.o.parent = F; T_.pon([(-XV, YV, Z0), (-XV + .005, YV, Z0 + .35), (-XV + .06, YV, Z1 - .06), (-XV + .20, YV, Z1), (0, YV, Z1 + .02), (XV - .20, YV, Z1), (XV - .06, YV, Z1 - .06), (XV - .005, YV, Z0 + .35), (XV, YV, Z0)], [.020]); caja('marb', (0, YV, Z0), (1.54, .04, .04), oro, F, .01)
    cr = mat('cristal', (.75, .88, 1), .05); velo(cr, .025); caja('cri', (0, YV, (Z0 + Z1) / 2), (1.48, .004, Z1 - Z0 - .02), cr, F, 0)
    LM = [vacio('limpia', F, (x, YV - .035, Z0 + .02)) for x in (-.40, .30)]
    for g in LM: cil('li', (0, 0, 0), (0, 0, .34), .010, neg, g); caja('li2', (0, .012, .36), (.022, .020, .56), neg, g, .006); esf('li3', (0, 0, 0), .026, neg, g, 14)
    VL = vacio('volante', F, (.30, -.36, .94)); aro('vo', (0, 0, 0), .145, .017, neg, VL, (math.radians(70), 0, 0), 40); cil('vo2', (-.13, 0, 0), (.13, 0, 0), .012, neg, VL)
    # nieve pegada al cristal: copos grandes que van tapándolo; el hueco se hace delante de Papá Noel
    rn = np.random.default_rng(8); PE = []
    for i in range(15):
        for j in range(8):
            x, z = -.70 + .10 * i + rn.uniform(-.03, .03), Z0 + .05 + .092 * j + rn.uniform(-.02, .02); o = esf('pega', (x, YV - .022, z), (.082 * rn.uniform(.85, 1.15), .020, .074 * rn.uniform(.85, 1.15)), nie, F, 22); PE.append((o, rn.random() * .85 + .15 * (1 - j / 8), x, z))
    GN = [gorra(P, .47, .13), gorra(E, .44, .12)]; HN = [gorra(P, .19, .12, -.13)]; BO = [esf('bola', (0, 0, 0), .03 + .02 * rn.random(), nie, None, 12) for _ in range(14)]; bq = rn.random((14, 3))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noely', 'noelq'), ('elfon',))); u = lambda x, y: suave(t, x, y)
        tor = suave(T, 8.0, 9.2) * (1 - suave(T, 17.0, 17.6)) if pl != 'H' else 0; nieva(T * (5 if 8 <= T < 17.4 else 1), None if tor > .1 else -9); ver(CO, tor > .1 or pl == 'H'); [setattr(o, 'scale', (1 + 1.6 * tor,) * 3) for o in CO]; emision(led, 6)
        ver(P.todo + E.todo, True); ver(GN, T > 10.4 and pl != 'H'); ver(HN, pl == 'G' and t > 1.55); ver(BO, False)
        no = dict(loc=(.32, .06, .10), giro=-4, boca=bn, parp=max(.18, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(.44, -.30, 1.00), R=(.17, -.30, 1.00), palma=((-.4, 0, -1), (.4, 0, -1)), cierra=(.8, .8)); el = dict(loc=(-.36, .04, .26), giro=4, boca=be, parp=max(.06, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2), L=(-.20, -.26, .98), R=(-.52, -.26, .98), palma=((0, 0, -1),) * 2)
        # limpiaparabrisas: a tope en seco, parado cuando nieva
        fr = 7.5 if T < 5 else 11; ph = T * fr if T < 5 else 5 * 7.5 + (min(T, 8.2) - 5) * 11 + (0 if T < 8.2 else 2.6 * (1 - math.exp(-(T - 8.2) * 2.4))); an = 52 * math.sin(ph) * (1 if T < 8.2 else math.exp(-(T - 8.2) * 1.6)) - 62 * (1 - (1 if T < 8.2 else math.exp(-(T - 8.2) * 1.6))) - 6
        if pl == 'G': an = -68 + 118 * u(1.30, 1.62) - 118 * u(2.0, 2.6)
        if pl == 'H': an = -68
        ver(arbol(LM[0]), pl != 'E')
        for g in LM: g.rotation_euler = (0, math.radians(an + 10), 0)
        cu = 0 if T < 8.6 else min(1.05, (T - 8.6) / 4.2)
        if pl == 'H' or pl == 'G' and t > 1.62: cu = 0
        for o, k, x, z in PE:
            v = k < cu
            if v and T >= 14.5: d = math.hypot((x - .30) / 1.0, (z - 1.30) / .85); v = d > .235 * min(1, (T - 14.5) / .9)
            if v and pl == 'G' and t > 1.30: v = x > -.74 + 1.5 * (t - 1.30) / .32
            o.hide_render = not v
        if pl == 'A':    # jefe, que no llueve
            camara((0, -3.35 + .18 * u(0, 3), 1.34), (0, .1, 1.02), 54); no.update(cab=(0, 0, 0), cejas=(.3, 0), parp=.34); el.update(cab=(0, 18 * u(.2, .5), 4 * math.sin(t * 5) * (be > .1)), ojos=(10 * math.sin(T * 7.5), 0), cejas=(.8, -.5), parp=.05)
        elif pl == 'B':  # es automático
            camara((.32, -1.95 + .1 * u(0, 2), 1.34), (.32, .1, 1.26), 45); ver(E.todo, False); no.update(cab=(-3, 0, 4 * math.sin(t * 4) * (bn > .1)), cejas=(.8, 0), parp=.44)
        elif pl == 'C':  # aún más rápido
            camara((0, -2.75 + .2 * u(0, 3), 1.32), (0, .1, 1.12), 52); g_ = 26 * math.sin(T * 11 - .5); no.update(cab=(0, 0, 2), parp=.36, cejas=(.2, 0)); el.update(cab=(0, g_, 0), ojos=(0, 0), cejas=(1, -.6), parp=.04, boca=.25)
        elif pl == 'D':  # empieza a nevar y se para
            camara((0, -2.90 + .1 * u(0, 3.6), 1.34), (0, .1, 1.08), 53); no.update(cab=(0, 0, 0), parp=.30, cejas=(.1 + .5 * u(1.2, 1.5), 0)); el.update(cab=(-10 * u(.3, .6) * (1 - u(1.6, 1.9)), 22 * u(1.8, 2.1), 0), cejas=(1, -.7), parp=.05, boca=.2)
        elif pl == 'E':  # jefe, que está nevando (se asoma por el lado)
            camara((-.84, -2.10 + .1 * u(0, 2), 1.40), (-.86, .1, 1.24), 48); ver(P.todo, False); el.update(loc=(-.80, -.02, .30), giro=2, lad=-16, cab=(0, 14, -4 + 4 * math.sin(t * 5) * (be > .1)), cejas=(.9, -.8), parp=.12, L=(-.90, -.42, 1.06), R=(-1.16, -.30, 1.02))
        elif pl == 'F':  # limpia un agujero con la mano: es automático
            camara((.30, -1.95 + .1 * u(0, 3), 1.34), (.30, .1, 1.28), 45); ver(E.todo, False); w = t < 1.45; an_ = t * 8; no.update(loc=(.30, .12, .10), L=V((.30 + .13 * math.cos(an_), YV + .05, 1.24 + .12 * math.sin(an_))) if w else (.44, -.30, 1.0), palma=((0, -1, 0) if w else (-.4, 0, -1), (.4, 0, -1)), cierra=(.05 if w else .8, .8), cab=(0, 0, 4 * math.sin(t * 4) * (bn > .1)), cejas=(.6, 0), parp=.36)
        elif pl == 'G':  # escampa, y entonces limpia… hacia dentro
            camara((.0, -2.95 + .1 * u(0, 3), 1.34), (.0, .1, 1.08), 53); go = u(1.45, 1.6); no.update(cab=(-10 * u(.3, .6) * (1 - u(.9, 1.1)) - 8 * go * (1 - u(1.7, 2.0)), 0, 0), parp=.34 if t < 1.45 else (1 if t < 2.0 else .30), cejas=(.5 - .9 * go, -.3)); el.update(cab=(0, 30 * u(1.9, 2.2), 0), cejas=(.8, -.5), parp=.08 if t < 2.6 else .45)
            if 1.30 < t < 2.3:
                ver(BO, True); f = t - 1.36
                for o, (q, r, s_) in zip(BO, bq): o.location = (mez(-.3, .5, q) + (.32 - mez(-.3, .5, q)) * .7 * min(1, max(0, f) * 3), YV - .04 + .38 * min(1, max(0, f) * 4), 1.1 + .4 * r + max(0, f) * .9 - 4.5 * max(0, f) ** 2 * (.7 + s_))
        else:            # todo para tu Tesla
            camara((0, -3.40 + .20 * u(0, 6), 1.36), (0, .1, 1.04), 54); no.update(cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, -.1)); el.update(cab=(2, 0, 4 * math.sin(t * 2.4)), cejas=(.7, -.3), R=(-.62, -.30, 1.30 + .03 * math.sin(t * 5)), palma=((0, 0, -1), (0, -1, .1)), cierra=(.3, .1))
        P.pon(**no); E.pon(**el); ver(P.pie + E.pie, False); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['cristal'] = [V((x, YV, z)) for x in (-XV, XV) for z in (Z0, Z1)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
