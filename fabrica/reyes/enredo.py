"""Reel de Chollobrico (7/1): guardar bien las luces del árbol no sirve de nada. Uso: enredo.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelv', 3.67, 5.76, 0.5), ('noelv', 6.42, 7.32, 10.5), ('elfol', 11.09, 12.76, 12.8), ('noelo', 7.53, 10.25, 20.5)]
PL = [('A', 0, 3.6), ('B', 3.6, 5.4), ('C', 5.4, 7.6), ('D', 7.6, 10.0), ('E', 10.0, 12.4), ('F', 12.4, 15.6), ('G', 15.6, 20.2), ('H', 20.2, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_enredo.json')); bla, mad, neg, acero, lat = K.bla, K.mad, K.neg, K.acero, K.lat; caja('altos', (0, 2.47, 3.7), (8, .2, 1.5), bpy.data.materials['pared'], bis=0); luz('Lfre', 'AREA', (-.3, -2.9, 2.1), 60, (1, .86, .70), 1.6, (0, .3, .9))
    # el árbol ya sin luces; mesa y caja de cartón con etiqueta
    for o in N.C.objects:
        if o.name.split('.')[0] in ('lz', 'bola', 'estr') and o.parent is None: o.hide_render = True
    bpy.data.objects['Larb'].data.energy *= .15; MB = vacio('mesab', None, (.10, -.50, 0)); caja('mb1', (0, 0, .50), (.84, .48, .04), mad, MB, .015); [cil('mb2', (x, y, 0), (x, y, .49), .024, mad, MB, .030) for x in (-.36, .36) for y in (-.18, .18)]
    ct = mat('carton', (.55, .36, .18), .85, bump=.1, esc=60); CJ = vacio('cajal', None, (.10, -.50, .522)); [caja('cj', c, s, ct, CJ, .004) for c, s in (((0, -.15, .12), (.44, .012, .24)), ((0, .15, .12), (.44, .012, .24)), ((-.216, 0, .12), (.012, .30, .24)), ((.216, 0, .12), (.012, .30, .24)), ((0, 0, .006), (.43, .30, .012)))]; rotulo('LUCES', .070, (0, -.160, .125), CJ, neg); TP = vacio('tapac', CJ, (0, .156, .243)); caja('tp', (0, -.156, .010), (.46, .332, .014), ct, TP, .004); [caja('tp2', c, s, ct, TP, .003) for c, s in (((0, -.320, -.014), (.46, .010, .045)), ((-.228, -.156, -.014), (.010, .33, .045)), ((.228, -.156, -.014), (.010, .33, .045)))]
    cb = mat('cableL', (.03, .20, .06), .5); cols = [(1, .10, .05), (1, .62, .12), (.12, .9, .25), (.15, .35, 1)]; bm = [mat(f'bl{i}', c, .3, em=6) for i, c in enumerate(cols)]; rn = np.random.default_rng(12)
    # rollo perfecto y ovillo imposible, los dos con sus bombillas
    RL = vacio('rolloL'); [aro('ra', (0, 0, .018 * i), .105 + .004 * (i % 2), .010, cb, RL, seg=48) for i in range(4)]; [esf('rb', (.118 * math.cos(i * .785), .118 * math.sin(i * .785), .012 + .014 * (i % 4)), (.013, .013, .017), bm[i % 4], RL, 12) for i in range(8)]; caja('rc', (.106, 0, .028), (.05, .022, .085), mat('brida', (.75, .03, .04), .5), RL, .006)
    OV = vacio('ovillo'); pt = []; v = np.array((0., 0., .2))
    for i in range(130):
        q = i * 2.399 + .5 * rn.normal(); z = 1 - 2 * ((i * .618) % 1); r = .20 + .055 * rn.random(); d = math.sqrt(1 - z * z); pt.append((r * d * math.cos(q) * 1.15, r * d * math.sin(q), r * z * .95))
    tb = Tubo('ovt', cb, 700, 8); tb.o.parent = OV; tb.pon(pt, [.0085]); [esf('ovb', tuple(1.06 * c for c in pt[i]), (.016, .016, .021), bm[i % 4], OV, 12) for i in range(0, 130, 3)]; cil('ovp', (.20, -.18, -.05), (.30, -.25, -.16), .009, cb, OV); caja('ovc', (.31, -.26, -.18), (.045, .03, .05), neg, OV, .008)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelv', 'noelo'), ('elfol',))); u = lambda x, y: suave(t, x, y)
        ver(P.todo + E.todo, True); ver(arbol(RL), pl in 'AB'); ver(arbol(OV), pl in 'DEFGH' and not (pl == 'D' and t < .75)); [emision(m, 6 if (T * 1.5 + i * .25) % 1 < .6 else 1.5) for i, m in enumerate(bm)]; CJ.location = (.10, -.50, .522); CJ.rotation_euler = (0, 0, 0); tp = 0; OV.scale = (1, 1, 1); RL.rotation_euler = (0, 0, 0)
        no = dict(loc=(-.24, .0, 0), giro=10, boca=bn, parp=max(.16, parpadeo(T)), incl=3 + 1.2 * math.sin(T * 1.6)); el = dict(loc=(.62, .02, 0), giro=-20, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); cx = V((.10, -.50, .54))
        if pl == 'A':    # este año, bien guardadas
            camara((.12, -3.00 + .16 * u(0, 3.4), 1.42), (.12, .1, .98), 52); tp = 105; q = u(2.3, 3.2); h = V((.06, -.40, 1.02)).lerp(V((.12, -.44, .84)), q); RL.location = V((.0, -.46, 1.02)).lerp(cx + V((0, 0, .06)), q); RL.rotation_euler = (math.radians(68 * (1 - q)), 0, 0); no.update(L=h + V((.10, 0, 0)), R=h + V((-.20, 0, 0)), palma=((-1, 0, .1), (1, 0, .1)), cierra=(.45, .45), cab=(4 + 8 * q, 12, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.8, 0), parp=.24); el.update(cab=(0, 12, 0), cejas=(.8, 0), boca=.2)
        elif pl == 'B':  # tapa cerrada, palmada
            camara((.10, -2.05 + .1 * u(0, 1.6), 1.30), (.10, -.2, .84), 48); tp = 105 * (1 - u(.1, .5)); RL.location = cx + V((0, 0, .06)); g_ = u(.6, .75) * (1 - u(.9, 1.05)); no.update(L=(.20, -.44, .90 - .07 * g_), R=(-.06, -.44, .90 - .07 * g_), palma=((0, -.2, -1),) * 2, cierra=(.1, .1), cab=(8, 6, 0), cejas=(.9, 0), parp=.3); el.update(cab=(8, 10, 0), cejas=(.6, 0))
        elif pl == 'C':  # tres segundos de silencio
            camara((.10, -1.55 + .22 * u(0, 2.2), .88), (.10, -.45, .68), 42); no.update(cab=(6, 6, 0), L=None, R=None); s_ = (1.0 < t < 1.25) + (1.55 < t < 2.0); CJ.rotation_euler = (0, math.radians(3.2 * math.sin(T * 50) * s_), 0); CJ.location = (.10, -.50, .522 + .012 * abs(math.sin(T * 25)) * s_)
        elif pl == 'D':  # se abre… y ahí está
            camara((.10, -2.55 + .25 * u(.7, 1.0), 1.36), (.10, .0, .98), 50); tp = 105 * u(.3, .6); q = salto(t, .72, .5) if t > .72 else 0; OV.location = (.10, -.50, .60 + .42 * q); OV.scale = (min(1.06, .45 + .55 * q),) * 3; OV.rotation_euler = (.3, 0, T * .8); e = t > .75; no.update(loc=(-.30, .06, 0), incl=-6 * e, cab=(-4 * e, 14, 0), cejas=(1.2, -.5) if e else (.4, 0), parp=.02 if e else .2, boca=.6 * e, L=(.10, -.34, .86) if not e else (.02, -.30, 1.22), R=(-.12, -.42, .86) if not e else (-.56, -.34, 1.22), palma=((0, -1, .2), (0, -1, .2)), cierra=(.1, .1)); el.update(cab=(-4 * e, 10, 0), cejas=(1.2, -.5), parp=.02, boca=.7 * e)
        elif pl == 'E':  # ¿cómo lo hacen?
            camara((-.16, -2.0 + .1 * u(0, 2), 1.38), (-.14, .0, 1.12), 47); tp = 105; ver(E.todo, False); OV.location = (.12, -.44, .96); OV.rotation_euler = (.3, 0, 2 + T * .25); no.update(loc=(-.28, .02, 0), cab=(6, 16, 4 * math.sin(t * 5) * (bn > .1)), cejas=(-.2, -.5), parp=.26, L=(.36, -.40, .92), R=(-.12, -.44, .92), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.3, .3))
        elif pl == 'F':  # jefe, se mueven
            camara((.24, -2.5 + .1 * u(0, 3), 1.32), (.24, .0, .98), 49); tp = 105; m = 1 if t > 1.4 or (t > .2 and t < .5) else 0; OV.location = (.10 + .02 * math.sin(T * 13) * m, -.50, .92 + .03 * abs(math.sin(T * 17)) * m); OV.rotation_euler = (.3 + .25 * math.sin(T * 11) * m, .2 * math.sin(T * 9) * m, 3.0); no.update(loc=(-.34, .04, 0), cab=(6, 16 * (1 - u(1.6, 1.8)) + 14 * u(1.6, 1.8), 0), cejas=(1.1 * u(1.6, 1.8), -.4), parp=.2 - .16 * u(1.6, 1.8), L=(-.06, -.30, .74), R=(-.50, -.32, .74)); el.update(loc=(.62, .06, 0), incl=-4 * u(1.4, 1.7), cab=(4, 10 + 14 * math.sin(t * 5) * (t < .8), 3 * math.sin(t * 5) * (be > .1)), cejas=(1, -.7), parp=.04, L=(.76, -.26, .72), R=(.48, -.28, .72), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.4, .4))
        elif pl == 'G':  # a la caja, sentados encima
            camara((.10, -3.05 + .3 * u(1.0, 4), 1.42), (.10, .1, 1.02), 52); q = u(.0, .5); s_ = math.sin(T * 26) * (1 if (t % 1.3) < .8 else .15); OV.location = (.10, -.50, .66); OV.scale = (.72, .55, .50); tp = 6 + 4 * abs(s_); CJ.rotation_euler = (0, math.radians(1.6 * s_), 0); CJ.location = (.10, -.50, .522 + .010 * abs(s_)); no.update(loc=(-.16, -.10, .02 * abs(s_)), giro=24, incl=16 * q, L=(.22, -.52, .84 + .012 * s_), R=(-.02, -.56, .84 - .012 * s_), palma=((0, 0, -1),) * 2, cierra=(.1, .1), cab=(-10, -4 - 14 * u(2.4, 2.7), 0), cejas=(-.2, .9) if t < 2.4 else (.8, -.2), parp=.34, boca=.2); el.update(loc=(.46, -.12, .02 * abs(s_)), giro=-30, incl=18 * q, L=(.30, -.46, .84 - .012 * s_), R=(.14, -.60, .84 + .012 * s_), palma=((0, 0, -1),) * 2, cierra=(.1, .1), cab=(-10, 14, 0), cejas=(1.1, -.6), parp=.05, boca=.4)
        else:            # todo para tus chapuzas
            camara((.05, -3.25 + .20 * u(0, 6), 1.38), (.05, .2, .98), 54); no.update(loc=(-.34, -.10, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, 0), R=(-.64, -.42, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); tp = 105; OV.location = (.12, -.50, .90 + .02 * abs(math.sin(T * 6))); OV.rotation_euler = (.3, .15 * math.sin(T * 6), 3 + .2 * T); el.update(loc=(.66, .04, 0), cab=(6, 20, 4 * math.sin(t * 2.4)), cejas=(1, -.5), parp=.06)
        TP.rotation_euler = (math.radians(-tp), 0, 0); P.pon(**no); E.pon(**el); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['caja'] = [V((.10 + x, -.66, .522 + z)) for x in (-.22, .22) for z in (0, .25)]; q = V(OV.location); d['ovillo'] = [q + V((x, -.2, z)) for x in (-.26, .26) for z in (-.23, .23)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
