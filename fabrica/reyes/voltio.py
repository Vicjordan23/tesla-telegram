"""Reel de Voltio: los Reyes cargan el camello en una electrolinera. Uso: voltio.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.0
LINEAS = [('melchor', 21.95, 22.95, 3.55), ('gaspar', 14.4, 15.05, 5.0), ('melchor', 23.72, 24.98, 6.35), ('gaspar', 16.7, 17.85, 7.95), ('melchor', 25.43, 26.25, 9.55), ('gaspar', 19.6, 20.15, 10.75), ('gaspar', 21.75, 22.48, 12.55), ('gaspar', 24.36, 25.2, 13.95), ('gaspar', 26.48, 27.3, 15.55),
          ('baltasar', 10.88, 11.7, 17.35), ('baltasar', 12.2, 13.35, 18.45), ('gaspar2', 13.92, 15.12, 21.7), ('gaspar2', 15.48, 17.34, 23.1)]
PL = [('A', 0, 3.3), ('B', 3.3, 6.15), ('C', 6.15, 7.8), ('D', 7.8, 11.6), ('E', 11.6, 17.2), ('F', 17.2, 19.75), ('G', 19.75, 21.5), ('H', 21.5, 27.0)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from nucleo import *
    import nucleo as N
    nueva((.010, .018, .055), 1); S = N.S; M, G, B = trio(); K = Camello(); ENV = json.load(open(AQUI + '/bocas_voltio.json')); rn = np.random.default_rng(3)
    P = Rey('noel', (.80, .50, .38), (.86, .84, .80), (.50, .012, .02), (.50, .012, .02), gema=(.02, .02, .022), tipo='noel')
    neg = mat('negro', (.012, .012, .014), .25, coat=.6); acero = mat('acero', (.62, .64, .68), .25, me=1); oro = mat('orot', (1, .62, .18), .25, me=1); bla = mat('bla', (.86, .86, .84), .3, coat=.4); gris = mat('gris', (.10, .11, .13), .4, coat=.4)
    # suelo, bordillo, plazas pintadas y horizonte
    caja('suelo', (2, 3, -.05), (24, 16, .1), mat('asfalto', (.050, .054, .066), .62, bump=.5, esc=60, coat=.25), bis=0); pin = mat('pintura', (.62, .64, .64), .7); verde = mat('verde', (.03, .30, .16), .7)
    for x in (-1.7, 1.75, 4.15, 7.45): caja('raya', (x, .4, .003), (.07, 4.6, .004), pin, bis=0)
    for x, w in ((.02, 3.3), (5.8, 3.2)): caja('plaza', (x, .4, .0015), (w, 4.4, .002), verde, bis=0)
    caja('bord', (2, 2.78, .06), (24, .3, .14), mat('hormigon', (.33, .33, .35), .85, bump=.3, esc=30), bis=.02); caja('seto', (2, 3.5, .30), (24, .7, .6), mat('seto', (.02, .09, .045), .9, bump=1.2, esc=30), bis=.12)
    for i in range(14): esf('colina', (-13 + i * 2.4, 14 + (i % 3), -.4), (3.2, 1.2, 1.5 + .6 * ((i * 7) % 4) / 3), mat('colina', (.020, .035, .085), 1), seg=24)
    for i in range(46): esf('pueblo', (-9 + rn.random() * 22, 12.2, .55 + rn.random() * .8), .022, mat('pueblo', (1, .66, .30), 1, em=7), seg=6)
    for i in range(110): esf('est', (-16 + rn.random() * 36, 19, 3 + rn.random() * 11), .018 + .03 * rn.random() ** 3, mat('est', (.9, .94, 1), 1, em=9), seg=6)
    ES = vacio('estrella', None, (-1.2, 17, 7.6)); em = mat('belen', (1, .82, .42), 1, em=11); [cil('rayo', (0, 0, 0), (L_ * math.cos(a), 0, L_ * math.sin(a)), .09, em, ES, .004, 8) for a, L_ in [(k * math.pi / 4, .85 if k % 2 == 0 else .42) for k in range(8)]]; cil('cola', (.1, 0, -.1), (3.2, .5, -1.5), .12, mat('cola', (1, .80, .45), 1, em=1.6), ES, .01, 8); esf('nuc', (0, 0, 0), .17, em, ES)
    # marquesina
    te = mat('techo', (.72, .75, .78), .4); led = mat('led', (.35, 1, .60), .5, em=5); lam = mat('lampara', (.95, .97, 1), .5, em=5)
    caja('techo', (3, 1.55, 3.0), (11.4, 2.7, .16), te, bis=.03); caja('led', (3, .19, 3.0), (11.4, .02, .05), led, bis=0)
    for x in (-2.35, 2.95, 8.2): cil('col', (x, 2.45, 0), (x, 2.45, 2.95), .07, bla)
    for x in (-.9, 1.2, 4.4, 6.8): caja('lamp', (x, 1.2, 2.91), (.9, .14, .02), lam, bis=0)
    FU = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    def letra(s, tam, p, par, m): c = bpy.data.curves.new('txt', 'FONT'); c.font = bpy.data.fonts.load(FU, check_existing=True); c.size = tam; c.align_x = c.align_y = 'CENTER'; c.body = s; c.materials.append(m); o = bpy.data.objects.new('txt', c); N.C.objects.link(o); o.parent = par; o.location = p; o.rotation_euler = (math.pi / 2, 0, 0); return o
    lb = mat('letrab', (1, 1, 1), .5, em=2.2); lv = mat('letrav', (.35, 1, .55), .5, em=4); lr = mat('letrar', (1, .30, .16), .5, em=4); la = mat('letraa', (1, .70, .15), .5, em=3.5)
    def poste(x, y, nom, kw, co):
        e = vacio('poste', None, (x, y, 0)); caja('pc', (0, 0, .88), (.52, .32, 1.70), bla, e, .05); caja('pf', (0, -.155, .98), (.44, .03, 1.34), gris, e, .02); caja('pp', (0, -.172, 1.30), (.38, .012, .40), mat('pantalla', (.008, .02, .035), .2, em=.3), e, .01); caja('pl', (0, -.165, 1.715), (.44, .02, .025), co, e, .004); letra(nom, .078, (0, -.176, .93), e, lb); letra(kw, .055, (0, -.176, .83), e, co); return e, letra('--', .105, (0, -.184, 1.36), e, co), letra('', .046, (0, -.184, 1.21), e, lb)
    P1, T1, S1 = poste(1.12, 1.95, 'LENTO', '3,7 kW', la); P2, T2, S2 = poste(6.72, 1.02, 'RÁPIDO', '150 kW', lv); S1.data.body = 'quedan'; T1.data.body = '8 horas'; T2.data.body = '100 %'; S2.data.body = 'terminado'
    # cables y enchufes
    goma = mat('goma', (.02, .022, .026), .55); pul = mat('pulso', (.30, 1, .55), .4, em=5); C1 = Tubo('cable1', goma, 40, 12); C2 = Tubo('cable2', goma, 40, 12)
    def enchufe(n): e = vacio(n); cil('en1', (0, 0, 0), (0, 0, .13), .036, gris, e, .030); cil('en2', (0, 0, -.03), (0, 0, .0), .050, neg, e); aro('en3', (0, 0, .012), .048, .008, pul, e); return e
    E1 = enchufe('en1'); E2 = enchufe('en2')
    # trineo: dos costados curvos, asiento, patines y saco
    TR = vacio('trineo', None, (5.55, .62, 0)); rojo = mat('rojot', (.60, .015, .025), .22, coat=1)
    pe_ = [(-.78, .28), (-.92, .62), (-.98, 1.02), (-.86, 1.10), (-.70, .92), (-.52, .70), (-.05, .60), (.40, .62), (.68, .78), (.80, .98), (.94, .96), (.93, .70), (.80, .42), (.60, .28)]
    def curva(q, k=5): q = q[-1:] + q + q[:2]; f = lambda a, b, c, d, t: .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3); return [tuple(f(*[q[i + j][n] for j in range(4)], t / k) for n in (0, 1)) for i in range(len(q) - 3) for t in range(k)]
    cu = curva(pe_); n_ = len(cu)
    for y in (-.36, .36):
        o = malla('costado', [(x, y + s_ * .025, z) for s_ in (-1, 1) for x, z in cu], [tuple(range(n_)), tuple(range(2 * n_ - 1, n_ - 1, -1))] + [(i, n_ + i, n_ + (i + 1) % n_, (i + 1) % n_) for i in range(n_)], rojo, TR, False); b_ = o.modifiers.new('b', 'BEVEL'); b_.width = .01; b_.segments = 2
        t_ = Tubo('ribete', oro, 90, 10); t_.o.parent = TR; t_.pon([(x, y + math.copysign(.03, y), z) for x, z in cu[8:62:3]], [.014]); q = Tubo('patin', oro, 60, 12); q.o.parent = TR; q.pon([(-1.0, y, .06), (-.6, y, .035), (.2, y, .035), (.8, y, .05), (1.10, y, .16), (1.18, y, .34), (1.05, y, .42), (.98, y, .33)], [.022])
        for x in (-.55, .1, .62): cil('pat', (x, y, .04), (x, y, .32), .016, oro, TR)
        for x in (-.4, .0, .4): esf('ado', (x, y + math.copysign(.028, y), .45), (.045, .012, .045), oro, TR, 14)
    caja('fondo', (-.05, 0, .32), (1.5, .70, .06), rojo, TR, .01); caja('resp', (-.80, 0, .68), (.10, .70, .66), rojo, TR, .04).rotation_euler.y = -.16; caja('fren', (.80, 0, .56), (.08, .70, .46), rojo, TR, .03).rotation_euler.y = .22; caja('asi', (-.45, 0, .46), (.55, .66, .16), mat('asiento', (.24, .09, .035), .7, sheen=.4), TR, .05)
    sa = mat('saco', (.33, .19, .085), .95, bump=1, esc=70); fundir('sacom', [((.40, .02, .62), (.27, .27, .30)), ((.42, .02, .86), (.20, .20, .16)), ((.46, .0, 1.02), (.09, .09, .10))], sa, TR, .016, 6); aro('cuerda', (.45, .0, .97), .092, .014, oro, TR); caja('rg', (.18, -.16, .74), (.17, .17, .17), mat('rg1', (.05, .28, .55), .4, coat=.3), TR, .01); caja('rg2', (.18, -.16, .74), (.176, .035, .176), bla, TR, .003)
    Z3 = [letra('Z', .16 + .07 * i, (0, 0, 0), None, lb) for i in range(3)]
    # luces
    luz('Lcie', 'AREA', (-4, -5, 6), 170, (.42, .58, 1), 4, (2, .5, .7)); luz('Lm1', 'AREA', (0, .7, 2.85), 62, (1, .95, .88), 1.6, (0, .6, 0)); luz('Lm2', 'AREA', (5.7, .5, 2.85), 62, (1, .95, .88), 1.6, (5.7, .5, 0)); luz('Lf1', 'AREA', (-1.6, -3.0, 1.9), 62, (1, .84, .68), 1.5, (0, .6, .9)); luz('Lf2', 'AREA', (4.2, -3.0, 1.9), 50, (1, .84, .68), 1.5, (5.7, .6, .9)); luz('Lr1', 'AREA', (1.8, 2.5, 2.3), 46, (.40, 1, .65), .8, (.2, .5, 1)); luz('Lr2', 'AREA', (4.2, 2.6, 2.3), 40, (.40, 1, .65), .8, (5.8, .6, 1))
    REYES = {'melchor': M, 'gaspar': G, 'baltasar': B}

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bo = {k: boca_de(ENV.get(k, []), T) for k in REYES}; emision(pul, 3.5 + 3 * math.sin(T * 5))
        for r in (M, G, B): ver(r.todo, True)
        ra = pl in 'E'; ver(P.todo, ra or pl == 'H'); ver(P.pie, False); ver(Z3, ra); ver(K.todo, True); T1.data.body = '8 h 00' if T < 20 else '7 h 59'
        XM, XG, XB, Y = -.62, .02, .62, .15; m = dict(boca=bo['melchor'], parp=parpadeo(T), incl=1.5 * math.sin(T * 1.7)); g = dict(boca=bo['gaspar'], parp=parpadeo(T, .4), incl=1.5 * math.sin(T * 1.5 + 1)); q = dict(boca=bo['baltasar'], parp=parpadeo(T, .7), incl=1.5 * math.sin(T * 1.6 + 2))
        m['loc'], g['loc'], q['loc'] = (XM, Y, 0), (XG, Y, 0), (XB, Y, 0); k = dict(loc=(-.55, 1.72, 0), giro=62, mast=T * 7, parp=.42, cab=(4, 0, 0))
        if pl == 'A':   # el camello, enchufado y mascando
            P1.location = (1.18, 1.62, 0); camara((1.05, -2.35 + .30 * suave(t, 0, 3.2), 1.38), (.62, 1.0, 1.30), 50); k.update(loc=(-.42, 1.62, 0), giro=48, cab=(4, -28 * suave(t, 1.5, 1.9), 4 * math.sin(t * 2.2)), parp=.40 + .5 * (abs(t - 2.3) < .09), orej=.5 * (abs(t - 1.0) < .1) - .3 * (abs(t - 1.15) < .08))
            m.update(loc=(-1.05, .92, 0), giro=26, cab=(2, 20, 0)); g.update(loc=(-.72, .45, 0), giro=0); ver(G.todo, False); ver(M.todo, False); ver(B.todo, False)
        elif pl == 'B':  # ¿cuánto le queda?
            camara((.72, -2.20 + .12 * suave(t, 0, 2.8), 1.22), (.70, .8, 1.06), 50); m.update(loc=(.20, .62, 0), giro=20, cab=(0, 24, 0), cejas=(.6, 0), R=None, L=(.47, .30, .80), palma=((0, 0, 1), None), cierra=(.2, .3)); g.update(loc=(1.24, .66, 0), giro=-14, cab=(4 - 4 * suave(t, .9, 1.2), -22 + 4 * suave(t, 1.4, 1.6), 0), cejas=(-.2 + .5 * suave(t, 1.3, 1.5), -.4), L=(1.52, .46, .86 + .10 * suave(t, 1.3, 1.6)), palma=((-1, 0, 0), None), cierra=(.3, .3)); P1.location = (.73, 1.42, 0); ver(B.todo, False); k.update(loc=(-.75, 2.0, 0))
        elif pl == 'C':  # ¿ocho horas?
            camara((.16, -.66 - .10 * suave(t, 0, 1.4), 1.18), (.22, .62, 1.10), 36); m.update(loc=(.20, .62, 0), giro=6, cab=(-4 * suave(t, .15, .4), 10, 0), cejas=(1.5, -.3), parp=0, corona=9 * math.sin(min(1, t / .5) * math.pi), boca=max(bo['melchor'], .18 * (t > 1.4))); g.update(loc=(1.24, .66, 0), giro=-14); ver(B.todo, False); k.update(loc=(-.75, 2.0, 0))
        elif pl == 'D':  # es el lento… ¿y el rápido? Ocupado.
            camara((.74, -2.15 + .10 * suave(t, 0, 3.6), 1.20), (.76, .8, 1.02), 50); se = suave(t, 2.75, 3.0); m.update(loc=(.20, .62, 0), giro=20 - 4 * se, cab=(2, 24 + 10 * se, 0), cejas=(.4 + .8 * suave(t, 1.7, 1.9), .2), L=V((.43, .36, .60)).lerp(V((.47, .28, .84)), suave(t, 1.6, 1.8)), palma=((0, 0, 1), None), cierra=(.15, .3)); g.update(loc=(1.24, .66, 0), giro=-14 + 26 * se, cab=(6 * (1 - se), -24 + 58 * se, 5 * math.sin(t * 1.5)), cejas=(.9, -.7), L=V((1.50, .40, .78)).lerp(V((1.70, .26, .98)), se), palma=((0, -.3, 1) if se < .5 else (0, 0, -1), None), cierra=(.15 + .3 * se, .3)); P1.location = (.73, 1.42, 0); ver(B.todo, False); k.update(loc=(-.75, 2.0, 0))
        elif pl == 'E':  # Papá Noel, dormido con el trineo al cien por cien
            z_ = suave(t, .1, 1.1); c2 = t > 3.6; X = 5.55
            if not c2: camara((mez(4.9, X + .14, z_), -3.30 + .35 * suave(t, 1.1, 3.6), 1.42), (mez(4.7, X + .14, z_), .7, 1.10), 52)
            else: camara((X - .52, -1.10, 1.32), (X - .44, .7, 1.13), 42)
            r_ = math.sin(t * 2 * math.pi / 2.4); P.pon(loc=(X - .46, .60, .20 + .006 * r_), giro=12, incl=-6 + 1.8 * r_, cab=(10 + 4 * r_, 8, 20), parp=1, boca=.10 + .16 * max(0, r_), cejas=(-.3, -.4), L=(X - .27, .28, .74), R=(X - .62, .28, .72), palma=((0, 0, -1),) * 2, cierra=(.3, .3))
            for i, o in enumerate(Z3): u = (t / 2.4 + i / 3) % 1; o.location = (X - .18 + .34 * u + .04 * math.sin(u * 9), .35, 1.42 + .62 * u); s_ = math.sin(u * math.pi) ** .6; o.scale = (s_,) * 3; o.rotation_euler = (math.pi / 2, .3 * math.sin(u * 7), 0)
            lo = [(-.02, 1.22), (.42, 1.42), (.84, 1.20)]; de = [suave(t, .5 + .2 * i, 1.2 + .2 * i) for i in range(3)]
            for i, (d, (x, y)) in enumerate(zip((m, g, q), lo)): d.update(loc=(X + x + (.0 if not c2 else (.0, .02, 0)[i]), y, .16), giro=(8, -4, -10)[i], cab=(13, (6, -26, -30)[i], (0, 6, 0)[i]), ojos=(0, -12), cejas=((.1, .8), (.7, -.7), (-.3, 1))[i], parp=max(d['parp'], (.2, 0, .3)[i]))
            if 2.2 < t < 3.6 or t > 4.6: m.update(cab=(8, 4 + 14 * math.sin((t - 2.2) * 5), 0))
            k.update(loc=(-.5, 1.8, 0))
        elif pl == 'F':  # os lo dije
            camara((.16, -.98 + .12 * suave(t, 0, 2.5), 1.20), (.10, .5, 1.10), 40); q.update(loc=(.10, .50, 0), giro=2, cab=(-3 + 7 * suave(t, .1, .3), -8, 0), cejas=(-.1, .9), parp=.22, R=(-.05, .20, .74), L=(.27, .24, .72), palma=((0, .3, -1), (0, .3, -1)), cierra=(.5, .5)); o_ = suave(t, 1.25, 1.5); q.update(R=V((-.05, .20, .74)).lerp(V((-.20, .08, .98)), o_), palma=((0, .3, -1), (1, 0, 0) if o_ > .4 else (0, .3, -1)), cierra=(.5, mez(.5, .85, o_))); ver(M.todo, False); ver(G.todo, False); k.update(loc=(-.92, 1.62, 0), giro=50, mast=T * 7 if t < 2.1 else 0, cab=(4, 0, 0))
        elif pl == 'G':  # el camello lo ha oído
            sl = suave(t, .55, .95); camara((.62 - .06 * t, -.72 + .22 * suave(t, 0, 1.7), 1.72), (.33, 1.0, 1.80), 40); k.update(loc=(-.42, 1.62, 0), giro=48, mast=T * 7 if t < .45 else 0, cab=(2 + 5 * sl, -30 * sl, -3 * sl), parp=mez(.35, .78, sl), ojos=(-6 * sl, 0), orej=-.35 * sl); ver(B.todo, False); ver(M.todo, False); ver(G.todo, False)
        else:            # a esperar todos
            camara((.05, -2.75 + .32 * suave(t, 0, 5), 1.42), (.05, .8, 1.16), 52); k.update(loc=(-.62, 1.95, 0), giro=52, cab=(4, -16, 4 * math.sin(t * 2)), parp=.5); ce = suave(t, 4.2, 4.4)
            g.update(loc=(.10, .42, 0), giro=0, cab=(-2, 0, 5 * math.sin(t * 2)), cejas=(.6, -.1), R=(-.14, .06, .86 + .03 * math.sin(t * 6)), palma=(None, (0, -.2, 1)), cierra=(.2, .2)); m.update(loc=(-.52, .52, 0), giro=14, cab=(6 + 3 * math.sin(t * 1.3), 16 * (1 - ce), -5), parp=max(.38, m['parp']), cejas=(-.2, -.5)); q.update(loc=(.72, .52, 0), giro=-12, cab=(3, -18 * (1 - ce), 0), parp=.2, cejas=(-.1, .8), R=(.60, .22, .72), L=(.87, .24, .70), palma=((0, .3, -1), (0, .3, -1)), cierra=(.5, .5))
            P1.location = (1.22, 1.35, 0); ver(P.todo, False)
        if pl in 'AFG': P1.location = (1.25, 2.15, 0)
        M.pon(**m); G.pon(**g); B.pon(**q); K.pon(**k); bpy.context.view_layer.update()
        # el cable va del poste al costado del camello
        W = K.r.matrix_world; p = W @ V((.40, -.30, 1.02)); n = (W.to_3x3() @ V((1, -.15, -.12))).normalized(); E1.matrix_world = Matrix.Translation(p) @ n.to_track_quat('Z', 'Y').to_matrix().to_4x4(); f = p + n * .13; o = P1.location + V((-.26, -.05, .95)); s_ = f + n * .16 + V((0, 0, -.12))
        C1.pon([f, s_, V(((s_.x * 2 + o.x) / 3, (s_.y * 2 + o.y) / 3, .34)), V(((s_.x + 2 * o.x) / 3, (s_.y + 2 * o.y) / 3, .30)), o + V((-.12, 0, -.16)), o], [.017])
        p = TR.location + V((.93, -.20, .62)); n = V((1, -.15, .1)).normalized(); E2.matrix_world = Matrix.Translation(p) @ n.to_track_quat('Z', 'Y').to_matrix().to_4x4(); f = p + n * .13; o = P2.location + V((-.26, -.05, .95)); C2.pon([f, f + n * .12 + V((0, 0, -.12)), V(((f.x + o.x) / 2, (f.y + o.y) / 2, .25)), o + V((-.10, 0, -.18)), o], [.022]); return pl

    def cajas():
        d = {n: puntos_rey(r) for n, r in REYES.items() if not r.todo[1].hide_render}; d['noel'] = puntos_rey(P) if not P.todo[1].hide_render else []; d['cam'] = [K.c.matrix_world @ V((x, y, z)) for x in (-.17, .17) for y in (-.45, .1) for z in (-.17, .2)]; d['trineo'] = [TR.matrix_world @ V((x, -.38, z)) for x in (-1.02, 1.18) for z in (0, 1.1)]; d['poste'] = [P1.matrix_world @ V((x, -.17, z)) for x in (-.26, .26) for z in (.75, 1.74)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
