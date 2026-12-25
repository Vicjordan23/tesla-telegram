"""Reel de Recetas (2/1): abrir la nevera tres veces por si ha cambiado algo. Uso: nevera.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelo', 10.58, 11.4, 4.0), ('noelo', 11.78, 13.08, 9.5), ('pavoj', 0.01, 0.89, 13.9), ('pavoj', 1.31, 4.73, 20.7)]
PL = [('A', 0, 3.0), ('B', 3.0, 5.4), ('C', 5.4, 7.6), ('D', 7.6, 10.8), ('E', 10.8, 13.0), ('F', 13.0, 15.6), ('G', 15.6, 17.6), ('H', 17.6, 20.4), ('I', 20.4, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    from salon import rotulo
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); P = papa_noel(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_nevera.json')); bla, lat = K.bla, K.lat; K.noche(0); K.ltu.data.energy = 0; K.laf.data.energy = 0; caja('altos', (0, 2.47, 3.7), (8, .2, 1.5), bpy.data.materials['pared'], bis=0); caja('fondo', (0, -3.6, 1.6), (8, .1, 3.4), mat('pfondo', (.42, .30, .20), .9), bis=0); caja('puf', (.75, -3.54, 1.02), (.95, .04, 2.04), mat('puf', (.62, .55, .44), .6), bis=.01); [caja('cuf', (x, -3.53, 1.55), (.42, .03, .54), mat(f'cuf{x}', c, .6), bis=.01) for x, c in ((-.35, (.10, .30, .32)), (-1.0, (.60, .30, .08)))]
    for o in N.C.objects:   # sin isla ni nevera vieja: aquí manda la nevera nueva
        if o.name.split('.')[0] in ('isla', 'islat', 'ip', 'zisla', 'nev', 'nevr', 'nevt', 'dib', 'pin', 'cab', 'bom', 'pant', 'nota', 'vaso'): o.hide_render = True
    for o in arbol(K.plato) + arbol(K.tup) + arbol(K.AF) + arbol(A.di): o.hide_render = True
    # nevera hueca: fondo hacia +Y, puerta con bisagra a la derecha
    FX, FY, W_, D_, H_ = .52, .95, .86, .66, 1.86; nv = mat('nevera', (.62, .035, .03), .22, coat=1); inte = mat('interior', (.86, .90, .95), .4, coat=.3); NE = vacio('nevera', None, (FX, FY, 0))
    for c, s in (((-W_ / 2 + .03, 0, .95), (.06, D_, H_)), ((W_ / 2 - .03, 0, .95), (.06, D_, H_)), ((0, 0, 1.85), (W_, D_, .06)), ((0, 0, .06), (W_, D_, .08)), ((0, D_ / 2 - .02, .95), (W_, .04, H_))): caja('nc', c, s, nv, NE, .02)
    for c, s in (((-W_ / 2 + .066, 0, .95), (.012, D_ - .04, 1.72)), ((W_ / 2 - .066, 0, .95), (.012, D_ - .04, 1.72)), ((0, 0, 1.815), (.74, D_ - .04, .012)), ((0, 0, .106), (.74, D_ - .04, .012)), ((0, D_ / 2 - .05, .95), (.74, .012, 1.72))): caja('ni', c, s, inte, NE, 0)
    vid = mat('vidrio', (.70, .85, .92), .1, coat=1); BL = [[caja('ba', (0, -.02, z), (.735, .56, .010), vid, NE, .002), caja('bab', (0, -.30, z), (.735, .012, .022), bla, NE, .003)] for z in (.50, .92, 1.44)]
    PU = vacio('puerta', None, (FX + W_ / 2, FY - D_ / 2 - .01, 0)); caja('pu', (-W_ / 2, -.035, .95), (W_ - .01, .07, H_), nv, PU, .03); caja('pui', (-W_ / 2, .004, .95), (W_ - .10, .012, H_ - .12), inte, PU, .01); [cil('pum', (-W_ + .07, -.105, z), (-W_ + .07, -.105, z + .34), .016, lat, PU) for z in (.92,)]; [cil('pum2', (-W_ + .07, -.105, z), (-W_ + .07, -.06, z), .011, lat, PU) for z in (.95, 1.23)]; [caja('bal', (-W_ / 2, .05, z), (.66, .09, .05), bla, PU, .01) for z in (.55, 1.05)]
    for i, (x, z, c) in enumerate(((-.60, 1.42, (.9, .6, .05)), (-.48, 1.30, (.05, .3, .7)))): esf('im', (x, -.074, z), (.030, .004, .038), mat(f'im{i}', c, .8), PU, 14)
    LN = luz('Lnev', 'AREA', (FX, FY - .05, 1.78), 0, (.82, .92, 1), .5, (FX, FY - .2, .5)); LN2 = luz('Lnev2', 'AREA', (FX - .1, FY - .30, 1.30), 0, (.82, .92, 1), .55, (FX - .25, -.6, 1.05)); li = mat('luzn', (.9, .96, 1), .4, em=0); LB = caja('lun', (0, -.1, 1.80), (.24, .12, .014), li, NE, .004)
    # lo que hay: un limón y un bote casi vacío
    LM = vacio('limon', None, (FX - .06, FY - .20, .926)); esf('li', (0, 0, .034), (.046, .036, .034), mat('limonm', (1, .72, .04), .45, bump=.4, esc=70, sss=.1, em=.35), LM, 24); [esf('li2', (x * .046, 0, .034), (.011, .010, .010), bpy.data.materials['limonm'], LM, 10) for x in (-1, 1)]
    BO = vacio('bote', None, (FX + .22, FY - .14, .926)); cil('bo', (0, 0, 0), (0, 0, .11), .040, mat('botev', (.75, .85, .80), .1, coat=1), BO); cil('bo2', (0, 0, .11), (0, 0, .135), .043, mat('tapaa', (.12, .42, .18), .4), BO); cil('bo3', (0, 0, .004), (0, 0, .02), .041, mat('acei', (.20, .28, .05), .4), BO)
    dor = K.dor; PC = vacio('platoc'); torno('pc', [(.001, .006), (.11, .006), (.155, .028), (.16, .031), (.15, .022), (.09, .0), (.001, .0)], bla, PC, 40)
    for i in range(9): a = i * 2.4; r = .085 if i < 6 else .04; a = i * 1.047 if i < 6 else i * 2.09; o = esf('cq', (r * math.cos(a), r * math.sin(a), .040 + .040 * (i > 5)), (.026, .042, .026), dor, PC, 20); o.rotation_euler.z = a
    # el pavo abriga: bufanda y gorro
    la = mat('lana', (.85, .30, .04), .95, sheen=.6, bump=.8, esc=60); BF = [aro('buf', (0, -.115, .455), .098, .036, la, A.t, (.25, 0, 0), 40), caja('buf2', (.06, -.225, .35), (.065, .022, .18), la, A.t, .01)]; GR = [fundir('gor', [((0, .005, .075), (.088, .088, .06)), ((0, .01, .125), (.060, .060, .05))], la, A.c, .008, 5), aro('gor2', (0, .003, .060), .080, .018, mat('lana2', (.92, .88, .80), .95, sheen=.6), A.c, seg=30), esf('gor3', (0, .01, .185), .030, bpy.data.materials['lana2'], A.c, 14)]; A.todo += BF + GR
    luz('Lfre2', 'AREA', (-1.0, -3.0, 2.3), 17, (.50, .62, 1), 1.8, (.1, .3, .9)).data.energy = 30; BAJ = {n: bpy.data.objects[n].data.energy for n in ('Lcam', 'Lgui')}
    for n, k in (('Lcam', .30), ('Lgui', .8)): bpy.data.objects[n].data.energy = BAJ[n] * k

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bp = (boca_de(ENV.get(k, []), T) for k in ('noelo', 'pavoj')); u = lambda x, y: suave(t, x, y); pa_ = T >= 12.0
        ab = {'A': u(1.7, 2.15), 'B': 1, 'C': 1 - u(.15, .5), 'D': u(.0, .25), 'E': (1 - u(.1, .35)) if t < 1.2 else u(1.45, 1.75), 'H': 1 - .86 * u(1.0, 2.0) if t < 2.5 else .14}.get(pl, 1); PU.rotation_euler = (0, 0, math.radians(112 * ab)); lz = 1 if ab > .06 else 0; LN.data.energy = 16 * lz; LN2.data.energy = 26 * lz * min(1, ab * 1.4); emision(li, 14 * lz)
        ver(P.todo, True); ver(A.todo, pa_ and pl != 'G'); ver(arbol(A.di), False); ver([q for f in BL[:3] for q in f], not pa_); ver(arbol(LM) + arbol(BO), not pa_); ver(arbol(PC), pl == 'I'); ver(arbol(PU), pl not in 'BDG')
        SX, SY = FX - .62, .02; no = dict(loc=(SX, SY, 0), giro=128, boca=bn, parp=max(.22, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); av = dict(loc=(FX - .02, FY + .06, .13), giro=-10, boca=bp, parp=max(.30, parpadeo(T, .3)), cola=.35, cejas=(.4, .3), incl=.8 * math.sin(T * 2)); asa = lambda: PU.matrix_world @ V((-W_ + .07, -.13, 1.06)); bpy.context.view_layer.update()
        if pl == 'A':    # las dos de la mañana
            camara((-.60, -3.15 + .18 * suave(t, 0, 3), 1.42), (.06, .5, 1.02), 54); q = u(0, 1.3); x = mez(-1.05, SX, q); no.update(loc=(x, mez(-.35, SY, q), 0), giro=mez(70, 118, q), paso=T * 6 if q < 1 else None, cab=(4, 0, 0), cejas=(.7, -.2), parp=.14)
            if q > .85: no.update(R=None, L=asa() if ab < .5 else None, cierra=(.7, .3), palma=((0, 0, -1), None))
        elif pl in 'BDG':  # la cara de Papá Noel, vista desde dentro
            LN2.data.energy = 7 * lz; LN.data.energy = 8 * lz; camara((FX - .10, FY + .20, 1.24), (FX - .13, -.6, 1.08), 62); no.update(loc=(FX - .16, -.02, 0), giro=180, parp=max(.10, parpadeo(T)))
            if pl == 'B': no.update(cab=(6 * u(.2, .4), 9 * math.sin(t * 2.6) * (t < 1.4), 0), ojos=(8 * math.sin(t * 2.6) * (t < 1.4), 0), cejas=(.4, .2)); LM.location = (FX - .06, FY - .20, .926)
            elif pl == 'D':
                k = u(.8, 1.1) * (1 - u(1.6, 1.9)); hx = V((FX + .04, FY - .24, 1.0)); LM.location = V((FX - .06, FY - .20, .926)) + V((0, -.02, .09)) * k; q = u(.4, .8) * (1 - u(1.9, 2.2)); no.update(L=V((FX - .30, -.24, .9)).lerp(V((LM.location.x - .02, LM.location.y - .13, LM.location.z + .05)), q), palma=((0, 1, -.3), None), cierra=(.5, .2), cab=(8 * k, 6 * math.sin(t * 3) * (t < .7), 10 * k), ojos=(0, -6 * k), cejas=(.6 - .8 * u(2.0, 2.2), .1 + .4 * u(2.0, 2.2)), parp=.12 + .22 * u(2.0, 2.2))
            else: g_ = u(.5, .7); no.update(cab=(-3 + 6 * g_, 0, 7 * g_), cejas=(1.2 - .3 * g_, -.7), parp=.02 + .14 * g_, ojos=(9 * g_, -3 * g_), boca=max(bn, .45 * (1 - g_)))
        elif pl == 'C':  # cierra, se va, y se para
            camara((-.55, -2.95, 1.42), (.18, .5, 1.02), 53); q = u(.6, 1.35); no.update(loc=(mez(SX, -.72, q), mez(SY, -.35, q), 0), giro=mez(118, -62, u(.45, .75)) + 26 * u(1.6, 1.9), paso=T * 6 if .55 < t < 1.35 else None, cab=(3, 38 * u(1.55, 1.8), 0), ojos=(8 * u(1.5, 1.6), 0), cejas=(-.3 + 1.2 * u(1.5, 1.7), 0), parp=.30 - .16 * u(1.5, 1.7), L=asa() if t < .5 else None, cierra=(.6, .3))
        elif pl == 'E':  # por si acaso
            camara((-.55, -2.95 + .3 * u(1.0, 2.2), 1.42), (.18, .5, 1.02), 53); no.update(giro=118, cab=(2, -30 * u(.5, .7) * (1 - u(1.05, 1.2)), 0), cejas=(.5, 0), parp=.2, L=asa(), cierra=(.6, .3))
        elif pl == 'F':  # ¿qué esperabas?
            camara((-.14, -1.62 + .16 * suave(t, 0, 2.6), 1.16), (FX - .06, FY, .82), 47); ver(P.todo, False); av.update(cab=(-2, -6, 5 * math.sin(t * 5) * (bp > .1)), cejas=(-.2, .7), parp=.42, alas=((10 + 50 * u(.5, .7), 20 * u(.5, .7)), (10, 0)))
        elif pl == 'H':  # la cierra despacito
            camara((-.55, -2.65, 1.40), (.20, .5, 1.00), 53); no.update(giro=118, cab=(5, 0, 5), cejas=(1.1, -.6), parp=.06, L=asa() if t > 1.35 else None, cierra=(.6, .3)); av.update(cab=(0, -20, 6), cejas=(-.4, .8), parp=.44)
        else:            # ideas para cenar, en la web
            camara((-.26, -2.10 + .14 * suave(t, 0, 6), 1.20), (.06, FY - .3, .92), 54); no.update(loc=(-.34, .16, 0), giro=52, cab=(6, 10, 0), ojos=(4, -8), cejas=(.9, -.2), parp=.12, boca=.0, L=(-.06, -.06, .74), R=(-.36, -.22, .72), palma=((-.2, 0, 1), (.2, 0, 1)), cierra=(.1, .1)); PC.location = (-.19, -.24, .775); av.update(cab=(-2 + 3 * math.sin(t * 4) * (bp > .1), -12, 4 * math.sin(t * 2.4)), cejas=(.5, .1), alas=((10, 0), (56 + 8 * math.sin(t * 5), 30)))
        P.pon(**no); A.pon(**av); return pl

    def cajas():
        d = {}
        if not P.todo[1].hide_render: q = P.c.matrix_world; d['hnoel'] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        q = LM.matrix_world; d['limon'] = [q @ V((x, 0, z)) for x in (-.07, .07) for z in (-.01, .08)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
