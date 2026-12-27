"""Reel de Chollesla (31/12, 10:00): el asiento calefactable, al tres. Uso: asiento.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelz', 11.91, 12.75, 0.4), ('elfoo', 5.99, 7.84, 2.9), ('noelz', 13.54, 14.61, 5.6), ('noelz', 15.45, 16.03, 10.5), ('elfoo', 8.54, 9.99, 16.2), ('noelq', 12.2, 15.43, 20.5)]
PL = [('A', 0, 2.6), ('B', 2.6, 5.2), ('C', 5.2, 7.8), ('D', 7.8, 10.4), ('E', 10.4, 12.4), ('F', 12.4, 15.8), ('G', 15.8, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_asiento.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); PA.parent = TR; VO.parent = TR; ver(arbol(TZ), False)
    for o in N.C.objects:
        if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl') and o.parent is None: o.hide_render = True
    # respaldo que se pone al rojo, humo, vapor y carámbanos de la barba
    br = mat('brasa', (1, .13, .01), .5, em=0); RE = caja('resc', (-.05, .24, .92), (.62, .10, .66), br, TR, .06); LB = luz('Lbra', 'POINT', (-.05, .12, .75), 0, (1, .30, .06), .12); hu = mat('humo', (.42, .42, .45), 1, sss=.3); va = mat('vaho', (.90, .94, 1), 1, sss=.3, em=.15); rn = np.random.default_rng(2); hq = rn.random((26, 4)); nube = lambda n, r, m: fundir(n, [((r * rn.uniform(-.9, .9), r * rn.uniform(-.4, .4), r * rn.uniform(-.6, .6)), (r * rn.uniform(.5, .8),) * 3) for _ in range(6)], m, None, r * .14, 3); HU = [nube('hum', .040, hu) for _ in range(12)]; VA = [nube('vah', .075, va) for _ in range(26)]
    ic = velo(mat('hielo', (.75, .90, 1), .05, coat=1, em=.10), .75); IC = [cil('ica', (x, -.150 - .01 * (i % 2), -.02 - .02 * (i % 2)), (x, -.158, -.15 - .05 * ((i * 7) % 3)), .013, ic, P.c, .001, 10) for i, x in enumerate((-.075, -.04, -.005, .03, .065))] + [cil('ica', (0, -.182, .105), (0, -.187, .055), .008, ic, P.c, .001, 10)]; SU = [esf('sud', (0, 0, 0), (.011, .009, .017), mat('sudor', (.55, .80, 1), .08, coat=1, em=.25), None, 12) for _ in range(6)]
    HO = aro('hoyo', (.86, -.92, .015), .42, .07, nie, None, (0, 0, 0), 48); MV = vacio('movila'); caja('mv1', (0, 0, 0), (.085, .012, .165), neg, MV, .012); caja('mv2', (0, -.0065, 0), (.076, .002, .150), mat('pmv', (.02, .05, .11), .2, em=1), MV, .008); MT = rotulo('3', .10, (0, -.009, -.01), MV, tr); rotulo('ASIENTO', .014, (0, -.009, .058), MV, tw); GN = [gorra(P, .47, .13), gorra(E, .44, .12)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelz', 'noelq'), ('elfoo',))); u = lambda x, y: suave(t, x, y)
        nieva(T, -9 if pl in 'AFGH' else -.35); emision(led, 6); ver(P.todo + E.todo, True); ver(GN[:1] + IC, pl in 'A'); ver(GN[1:], False); ver(SU, pl == 'D' and t > .7 or pl == 'E'); ver(HU, pl in 'DE'); ver(VA, pl in 'FG'); ver([HO], pl in 'FG'); ver(arbol(MV), pl in 'BG'); MT.data.body = '3' if not (pl == 'G' and t > 2.6) else '2'
        cal = 0 if T < 5.2 else min(1, (T - 5.2) / 4.2) if T < 12.4 else .5 if pl != 'H' else 0; emision(br, 1.6 * cal ** 2, (1, .07, .005)); br.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (mez(.35, .95, cal), mez(.02, .09, cal), .01, 1); LB.data.energy = 3.5 * cal ** 2
        TR.location = (0, .15, 0); TR.rotation_euler = (0, 0, 0); LB.location = (-.05, .22, .8); X1.data.body = 'Asiento'; X2.data.body = '3' if T > 4.2 else '0'; X2.data.size = .115; X3.data.body = 'Tibio' if T < 4.2 else 'Muy caliente'; X4.data.body = ''; X3.data.size = .030; X1.location.z = .118; ver([BR, bpy.data.objects['ba0']], False); PA.location = (.60, -.10, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14)); LP.data.energy = 0
        bpy.context.view_layer.update(); W = lambda x, y, z: V((x, y + .15, z)); fr = .010 * math.sin(T * 44)
        no = dict(loc=W(-.05, 0, .12), giro=4, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=W(.46, -.20, .92), R=W(.24, -.22, .90), palma=((-.4, 0, -1), (.4, 0, -1)), cierra=(.8, .8)); el = dict(loc=W(-.62, -.04, .22), giro=10, boca=be, parp=max(.06, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2), L=W(-.48, -.24, .82), R=W(-.76, -.24, .82), palma=((0, 0, -1),) * 2)
        abr = dict(L=W(-.16 + fr, -.33, .86), R=W(.06 + fr, -.35, .80), palma=((0, .6, -.3),) * 2, cierra=(.4, .4))
        if pl == 'A':    # qué frío hace
            camara((-.12, -3.35 + .2 * u(0, 2.6), 1.42), (-.12, .1, 1.02), 53); no.update(**abr); no.update(loc=W(-.05 + fr * .6, 0, .12), cab=(4, 100 * fr, 0), cejas=(.6, -.8), parp=.24, boca=max(bn, .14 * abs(math.sin(T * 40)))); el.update(cab=(0, 18, 0), cejas=(.6, -.3))
        elif pl == 'B':  # le pongo el asiento al tres
            camara((-.62, -1.85 + .1 * u(0, 2), 1.36), (-.62, .1, 1.18), 47); ver(P.todo, False); h = W(-.42, -.40, .98); toc = max(0, math.sin((t - 1.2) * 9)) * (1.2 < t < 2.2); el.update(L=h, R=h + V((-.13, -.09 + .03 * toc, -.01)), palma=((-1, .1, 0), (.4, .8, 0)), cierra=(.55, .6), cab=(4, 14 - 14 * u(.1, .4), 4 * math.sin(t * 5) * (be > .1)), cejas=(.8, 0), parp=.12); MV.location = h + V((-.03, -.055, .075)); MV.rotation_euler = (math.radians(-8), 0, math.radians(-4))
        elif pl == 'C':  # uy, qué gustito
            camara((-.05, -1.95 + .14 * u(0, 2.6), 1.42), (-.05, .1, 1.24), 47); ver(E.todo, False); no.update(cab=(-8, 0, 8 * math.sin(t * 1.8)), cejas=(.9, -.1), parp=.75, incl=-2)
        elif pl == 'D':  # la cara le va cambiando
            camara((-.05, -2.05 + .30 * u(0, 2.6), 1.40), (-.05, .1, 1.22), 47); ver(E.todo, False); k = u(.9, 2.2); no.update(cab=(-6 + 6 * k, 0, 6 * math.sin(t * 1.8) * (1 - k)), cejas=(.9, -.1 - .9 * k), parp=.75 - .75 * u(1.1, 1.3), ojos=(18 * math.sin(t * 9) * k * (t > 1.4), 0), incl=-2 + 3 * k, boca=.18 * k)
        elif pl == 'E':  # ¡que me quemo!
            camara((-.12, -2.95, 1.62), (-.12, .1, 1.30), 53); z_ = .42 * abs(math.sin(t * 5.6)); no.update(loc=W(-.05, 0, .12 + z_), L=W(.42, -.30, 1.45 + z_), R=W(-.52, -.30, 1.45 + z_), palma=((-.3, -1, .2), (.3, -1, .2)), cierra=(.05, .05), cab=(-8, 0, 8 * math.sin(t * 16)), cejas=(1.2, -1), parp=0, boca=max(bn, .5)); el.update(loc=W(-.70, -.04, .22), cab=(-10, 24, 0), cejas=(1.2, -.5), parp=0, boca=.3)
        elif pl in 'FG':  # se sienta en la nieve
            q = suave(T, 12.4, 12.95); no.update(loc=(.86, -.92, mez(.55, -.40, q ** 2)), giro=-6, L=(1.22, -1.16, .22 + .4 * (1 - q)), R=(.50, -1.16, .22 + .4 * (1 - q)), palma=((0, 0, -1),) * 2, cierra=(.2, .2), cab=(-14 * u(.5, .9) if pl == 'F' else -14 + 14 * suave(t, 1.9, 2.2), -34 * suave(t, 1.9, 2.2) * (1 - suave(t, 3.1, 3.4)) if pl == 'G' else 0, 0), parp=.86 if T < 17.7 else .30, cejas=(1, -.3) if T < 17.7 else (-.2, .8), boca=.35 * (T < 14.5))
            if pl == 'F': camara((.80, -3.35 + .15 * u(0, 3), 1.02), (.80, -.8, .62), 50); ver(E.todo, False)
            else: camara((.32, -4.25 + .15 * u(0, 4), 1.36), (.32, -.2, .84), 54); h = W(-.34, -.44, .96); el.update(loc=W(-.52, -.08, .22), giro=30, L=h, R=W(-.72, -.40, .84), palma=((-1, .1, 0), (0, 0, -1)), cierra=(.55, .5), cab=(8, 26, 4 * math.sin(t * 5) * (be > .1)), cejas=(.8, -.2), parp=.10); MV.location = h + V((-.02, -.055, .075)); MV.rotation_euler = (math.radians(-8), 0, 0)
            for i, o in enumerate(VA): p_, r1, r2, v = hq[i]; f = (T * (.55 + .3 * v) + p_) % 1; g_ = 6.28 * r1; o.location = (.86 + (.40 + .12 * f) * math.cos(g_), -.92 + (.34 + .1 * f) * math.sin(g_), .05 + .95 * f); s_ = (.5 + 1.2 * f) * (1 - f) * 1.5 * (1 - .45 * suave(T, 16, 19)) * (T > 12.8); o.scale = (max(.001, s_),) * 3
        else:            # todo para tu Tesla
            camara((0, -3.75 + .20 * u(0, 6), 1.46), (0, .2, 1.04), 56); no.update(cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, -.1), R=W(-.30, -.42, 1.20) + V((0, 0, .03 * math.sin(t * 5))), palma=((-.4, 0, -1), (0, -1, .1)), cierra=(.8, .15)); el.update(cab=(2, 0, 4 * math.sin(t * 2.4)), cejas=(.7, -.3))
        for i, o in enumerate(HU): p_, r1, r2, v = hq[i]; f = (T * (.7 + .3 * v) + p_) % 1; o.location = (-.05 + (.36 if r1 > .5 else -.36) + .10 * math.sin(i + f * 4), .30, .80 + .95 * f); o.scale = (max(.001, (.4 + 1.1 * f) * (1 - f) * 1.8 * (cal - .3)),) * 3
        for i, o in enumerate(SU): v = (t * .8 + i / 6) % 1; s_ = 1 if i % 2 else -1; o.location = V(no['loc']) + V((s_ * (.17 + .05 * v), -.14, 1.22 - .22 * v))
        P.pon(**no); E.pon(**el); ver(P.pie + E.pie, False); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['resp'] = [TR.matrix_world @ V((-.05 + x, .2, z)) for x in (-.33, .33) for z in (.62, 1.22)]; q = MV.matrix_world; d['movil'] = [q @ V((x, 0, z)) for x in (-.045, .045) for z in (-.085, .085)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
