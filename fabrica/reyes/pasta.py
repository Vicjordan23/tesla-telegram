"""Reel de Recetas (31/12, 17:00): espaguetis para dos. Uso: pasta.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelz', 4.66, 6.24, 0.4), ('pavoo', 6.89, 8.3, 3.5), ('noelz', 6.93, 7.91, 5.9), ('pavoo', 8.79, 10.49, 14.5), ('pavoj', 1.31, 4.73, 20.5)]
PL = [('A', 0, 3.2), ('B', 3.2, 5.6), ('C', 5.6, 8.6), ('D', 8.6, 11.8), ('E', 11.8, 14.2), ('F', 14.2, 17.2), ('G', 17.2, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_pasta.json')); bla, lat = K.bla, K.lat; K.noche(1); K.ltu.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + arbol(K.AF) + [K.nota, K.laf] + arbol(A.di) + [o for o in N.C.objects if o.name.startswith('vaso')]: o.hide_render = True
    luz('Lfre2', 'AREA', (-.8, -3.2, 2.0), 32, (1, .86, .70), 1.6, (0, .2, .9)); PX, PY = .16, -.08; rn = np.random.default_rng(12)
    seca = mat('seca', (.93, .68, .22), .5, coat=.2); coci = mat('cocida', (.98, .66, .20), .35, coat=.5, sss=.08); ace = mat('olla', (.70, .72, .75), .22, me=1)
    OL = vacio('olla', None, (PX, PY, Z)); torno('ol', [(.001, .004), (.150, .004), (.155, .012), (.155, .20), (.163, .205), (.150, .205), (.146, .014), (.001, .014)], ace, OL, 56); [aro('ola', (s_ * .175, 0, .15), .028, .009, ace, OL, (0, 0, 0), 24) for s_ in (-1, 1)]; cil('agua', (0, 0, .17), (0, 0, .172), .147, mat('agua', (.45, .62, .66), .05, coat=1), OL)

    def cuerda(pts, r, m, par=None):
        c = bpy.data.curves.new('esp', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 2; c.resolution_u = 4; s = c.splines.new('NURBS'); s.points.add(len(pts) - 1); s.use_endpoint_u = True
        for q, p in zip(s.points, pts): q.co = (*p, 1)
        c.materials.append(m); o = bpy.data.objects.new('esp', c); N.C.objects.link(o); o.parent = par; return o

    def manojo(n, r, l=.30):
        g = vacio('manojo'); [cil('se', V((q[0], q[1], -l / 2)) + d, V((q[0] * 1.3, q[1] * 1.3, l / 2)) + d, .0036, seca, g, seg=6) for i in range(n) for a in [rn.random() * 6.28] for q in [(r * math.sqrt(rn.random()) * math.cos(a), r * math.sqrt(rn.random()) * math.sin(a))] for d in [V((0, 0, rn.uniform(-.008, .008)))]]; return g
    M1 = manojo(26, .014); M2 = manojo(90, .040)
    # montaña de espaguetis: cúpula rellena más hebras enredadas por fuera (radio 1, se escala)
    MO = vacio('monton'); fundir('mof', [((0, 0, .30), (.86, .86, .52))], coci, MO, .06, 3); HE = []
    for i in range(230):
        a = rn.random() * 6.28; h = rn.random() * .95; pts = []; g = a; e = math.acos(min(1, h)); vg, ve_ = rn.uniform(-.5, .5), rn.uniform(-.28, .28)
        for k in range(13): e = min(1.62, max(.03, e + ve_)); g += vg / max(.35, math.sin(e)); vg = .75 * vg + rn.uniform(-.28, .28); ve_ = .7 * ve_ + rn.uniform(-.16, .16); f = 1 + .03 * rn.random(); pts.append((.90 * f * math.sin(e) * math.cos(g), .90 * f * math.sin(e) * math.sin(g), max(.02, .26 + .60 * f * math.cos(e)) if e < 1.5 else .02 + .03 * rn.random()))
        HE.append(cuerda(pts, .022, coci, MO))
    SO = Tubo('sorbo', coci, 40, 10); PE = [cuerda([(PX + .15 * math.cos(q), PY + .15 * math.sin(q), Z + .19), (PX + .19 * math.cos(q), PY + .19 * math.sin(q), Z + .20), (PX + .20 * math.cos(q), PY + .20 * math.sin(q), Z + .11), (PX + .21 * math.cos(q + .1), PY + .21 * math.sin(q + .1), Z + .02), (PX + .30 * math.cos(q + .2), PY + .30 * math.sin(q + .2), Z + .012)], .0085, coci) for q in np.linspace(0, 6.1, 30)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bp = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelz',), ('pavoo', 'pavoj'))); u = lambda x, y: suave(t, x, y)
        ver(P.todo + A.todo, True); ver(arbol(A.di) + [SO.o] + PE, False); ver(arbol(M1), pl == 'A'); ver(arbol(M2), pl == 'C'); gr = pl in 'EFGH'; ver(arbol(OL), not gr); ver(arbol(MO), pl in 'DEFGH')
        no = dict(loc=(.20, .60, 0), giro=-4, boca=bn, parp=max(.16, parpadeo(T)), incl=3, L=(.50, .20, Z + .06), R=(-.10, .22, Z + .06), palma=((0, -.2, -1),) * 2); av = dict(loc=(-.50, .04, Z), giro=20, boca=bp, parp=max(.30, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=.6, cejas=(.1, .2))
        if pl == 'A':    # para dos, con esto vale
            camara((-.08, -2.65 + .16 * u(0, 3), 1.42), (-.08, .3, 1.02), 52); m = V((.02, .06, .98 + .015 * math.sin(t * 5))); M1.location = m + V((0, -.055, .03)); M1.rotation_euler = (.05, .15, 0); no.update(R=m, palma=((0, -.2, -1), (.2, .9, 0)), cierra=(.25, .75), cab=(3, -14, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.8, 0), parp=.2); av.update(cab=(0, 24, 0), cejas=(.2, 0))
        elif pl == 'B':  # eso no llega ni para uno
            camara((-.46, -1.62 + .08 * u(0, 3), 1.42), (-.46, .0, 1.27), 47); ver(P.todo + arbol(OL), False); av.update(giro=12, cab=(-4, 14, 4 * math.sin(t * 5) * (bp > .1)), cejas=(-.1, .4), parp=.52, cola=.4)
        elif pl == 'C':  # echa un poco más… y más
            camara((-.04, -2.55 + .16 * u(0, 3), 1.52), (-.04, .3, 1.03), 51); f = ((t - .2) / .56) % 1; q = 1 - f / .62 if f < .62 else (f - .62) / .38; ver(arbol(M2), f < .62 and t > .2); M2.location = (PX, PY, Z + .30 + .16 * q); M2.rotation_euler = (.1, .1, 0); m = V((PX, PY + .06, Z + .32 + .16 * q)); no.update(R=m + V((-.075, .02, 0)), L=m + V((.075, .02, 0)), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.5, .5), cab=(4, 0, 4 * math.sin(t * 5)), cejas=(.6, 0), parp=.28); av.update(giro=34, cab=(6, 6 + 8 * math.sin(t * 5), 0), cejas=(.9, -.3), parp=.10, boca=max(bp, .15))
        elif pl == 'D':  # crece y se sale
            camara((PX - .20, -2.50 + .1 * u(0, 3), 1.38), (PX - .20, .3, 1.03), 51); q = u(.1, 3.1); r_ = .148 + .06 * q; z_ = .10 + .36 * q; MO.location = (PX, PY, Z + .165); MO.scale = (r_ / .9 * (1 + .015 * math.sin(T * 9)), r_ / .9, z_ / .88); [ver([o], q > .25 + .02 * i) for i, o in enumerate(PE)]; OL.rotation_euler = (.012 * math.sin(T * 37), .012 * math.sin(T * 31), 0); no.update(loc=(.20, .60 + .12 * q, 0), cab=(4 - 12 * q, 0, 0), cejas=(.4 + .8 * q, -.8 * q), parp=.22 * (1 - q), boca=.35 * q, L=(.56, .30, .98 + .16 * q), R=(-.12, .30, .98 + .16 * q), palma=((-.3, -1, 0), (.3, -1, 0)), cierra=(.05, .05)); av.update(loc=(-.52, .04, Z), giro=30, cab=(0, 10, 0), cejas=(1.1, -.4), parp=.02, boca=.4 * q)
        else:            # la montaña
            MO.location = (.06, -.06, Z - .02); MO.scale = (.98, .36, .60 if pl != 'E' else .60 * (.75 + .25 * salto(t, 0, .4))); ar = V((-.22, -.02, Z + .47)); no.update(loc=(.30, .62, .06), L=None, R=None); av.update(loc=ar, giro=8)
            if pl == 'E': camara((.02, -3.05 + .12 * u(0, 2), 1.46), (.02, .3, 1.10), 54); no.update(cab=(8, -14 + 14 * u(1.2, 1.5), 0), cejas=(1, -.8), parp=.05 if t < 1.4 else .34); av.update(cab=(12, 14 - 20 * u(1.2, 1.5), 0), cejas=(1, -.3), parp=.04 if t < 1.4 else .4)
            elif pl == 'F': camara((-.18, -1.75 + .08 * u(0, 3), 1.84), (-.18, .0, 1.70), 48); ver(P.todo, False); av.update(cab=(-2, 6, 4 * math.sin(t * 5) * (bp > .1)), cejas=(.6, -.1), parp=.30, cola=.95, alas=((30 + 8 * math.sin(t * 6) * (bp > .1), 30), (24, 20)))
            elif pl == 'G':  # sorbe uno, y otro
                camara((.26, -2.15 + .12 * u(0, 3), 1.44), (.26, .3, 1.22), 49); ver([SO.o], t < 2.2); q = min(1, t / 2.2); bo = V((.30, .455, 1.128)); s_ = V((.34 + .02 * math.sin(t * 16), .10 + .08 * q, Z + .50 + .10 * q)); SO.pon([bo, bo + V((.0, -.05, -.02)), bo.lerp(s_, .45) + V((.03 * math.sin(t * 19), -.07, -.10 * (1 - q))), s_], [.0085]); no.update(cab=(4, 0, 0), boca=.22 if t < 2.2 else .3 * abs(math.sin(t * 12)), cejas=(.3, .1) if t < 2.2 else (-.2, .4), parp=.24 if t < 2.2 else .42); av.update(cab=(20, 20, 0), parp=.3)
            else: camara((.02, -3.10 + .20 * u(0, 6), 1.50), (.02, .3, 1.14), 55); av.update(cab=(-2 + 3 * math.sin(t * 4) * (bp > .1), 0, 5 * math.sin(t * 2.4)), cejas=(.5, 0), alas=((40, 40 + 10 * math.sin(t * 5)), (20, 10)), cola=.95); no.update(cab=(0, -10, 3 * math.sin(t * 2)), cejas=(-.1, .3), parp=.36, boca=.25 * abs(math.sin(T * 10)) * (t < 3))
        if pl != 'D': OL.rotation_euler = (0, 0, 0)
        P.pon(**no); A.pon(**av); return pl

    def cajas():
        d = {}
        if not P.todo[1].hide_render: q = P.c.matrix_world; d['hnoel'] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        q = V(M1.location); d['manojo'] = [q + V((x, 0, z)) for x in (-.07, .07) for z in (-.17, .17)]; d['monton'] = [V((.06 + x, -.3, z)) for x in (-.72, .72) for z in (Z, Z + .5)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
