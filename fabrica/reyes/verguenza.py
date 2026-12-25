"""Reel de Recetas (30/12): la última croqueta, la de la vergüenza. Uso: verguenza.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.0
LINEAS = [('pavoh', 11.91, 12.59, 0.5), ('noelj', 12.89, 13.5, 3.1), ('elfoh', 12.01, 13.86, 5.0), ('renoh', 10.19, 12.01, 7.7), ('pavoh', 12.91, 13.63, 15.0), ('noelj', 14.12, 14.85, 18.0), ('pavoh', 14.21, 19.15, 20.4)]
PL = [('A', 0, 2.9), ('B', 2.9, 4.8), ('C', 4.8, 7.4), ('D', 7.4, 9.6), ('E', 9.6, 12.0), ('F', 12.0, 14.6), ('G', 14.6, 17.4), ('H', 17.4, 20.1), ('I', 20.1, 27.0)]
APAGA, ENCIENDE = 12.0, 14.3
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    import nucleo as N
    nueva((.03, .04, .06), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); E = duende(); R = Reno('reno', (.05, .24, .10), (.05, .02, .015), dibujo=(.90, .55, .10)); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_verguenza.json')); bla, dor = K.bla, K.dor; K.noche(1); K.ltu.data.energy = 0; K.laf.data.energy = 0; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), bpy.data.materials['pared'], bis=0)
    for o in arbol(K.plato) + arbol(K.tup) + [K.nota] + arbol(A.di) + arbol(K.AF): o.hide_render = True
    for o in N.C.objects:
        if o.name.startswith('vaso') or o.name == 'Laf': o.hide_render = True
    PX, PY = -.02, -.15; PP = vacio('platov', None, (PX, PY, Z)); torno('pl', [(.001, .006), (.13, .006), (.185, .028), (.19, .031), (.18, .022), (.12, .0), (.001, .0)], bla, PP, 48); rn = np.random.default_rng(3)
    CQ = esf('ultima', (0, 0, 0), (.030, .050, .029), dor); MI = [caja('miga', (.13 * math.sqrt(rn.random()) * math.cos(a), .13 * math.sqrt(rn.random()) * math.sin(a), .013), (.008, .007, .006), dor, PP, .002) for a in np.linspace(0, 6.28, 16)]
    GO = vacio('toque', A.c, (0, .012, .085)); tela = mat('tela', (.88, .88, .86), .85, sheen=.4); torno('to1', [(.082, -.02), (.086, .055)], tela, GO, 40, grosor=.006); fundir('to2', [((.055 * math.cos(a), .055 * math.sin(a), .085), (.052, .052, .045)) for a in np.linspace(0, 6.28, 8)[:-1]] + [((0, 0, .10), (.07, .07, .05))], tela, GO, .008, 3)
    # migas que delatan: en la barba, en el morro del reno y en la nariz del duende
    MG = [caja('migab', (x, y, z), (.015, .011, .012), dor, P.c, .003) for x, y, z in ((-.030, -.172, .040), (.022, -.176, .028), (.045, -.158, .055), (-.052, -.155, .062), (.004, -.178, .005))]
    LU = {o: o.data.energy for o in N.C.objects if o.type == 'LIGHT'}; lam = K.lam; ojb = bpy.data.materials['ojo']; LF2 = luz('Lfre2', 'AREA', (-.6, -3.2, 2.0), 34, (1, .86, .70), 1.6, (0, .2, .9)); LU[LF2] = 34; FO = luz('Lfoco', 'SPOT', (PX, PY, 2.0), 0, (1, .86, .62), .05, (PX, PY, Z), 22)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, br, bp = (boca_de(ENV.get(k, []), T) for k in ('noelj', 'elfoh', 'renoh', 'pavoh'))
        ne = suave(T, APAGA, APAGA + .05) * (1 - suave(T, ENCIENDE, ENCIENDE + .06)); fo = suave(T, 9.6, 10.0) * (1 - suave(T, 11.95, 12.0)); k = mez(1, .012, ne) * mez(1, .45, fo)
        for o, e in LU.items(): o.data.energy = e * k
        FO.data.energy = 60 * fo; emision(lam, 14 * (1 - ne) * (1 - .6 * fo)); emision(ojb, .9 * ne, (.9, .9, .9)); N.S.world.node_tree.nodes['Background'].inputs[1].default_value = mez(1, .12, ne); [emision(m, 7 * (1 - .97 * ne)) for m in K.lz]; emision(bpy.data.materials['noche'], mez(1.1, .25, ne)); emision(bpy.data.materials['luna'], mez(5, .5, ne)); emision(bpy.data.materials['est'], mez(9, 1, ne))
        ver(P.todo + E.todo + R.todo + A.todo, True); ver(arbol(A.di), False); ver(arbol(GO), True); ver([CQ], T < 12.6); CQ.location = (PX, PY, Z + .040); CQ.rotation_euler = (0, 0, .9); ver(MG, T >= 14.2); ver(arbol(PP), True)
        nk = lambda x, ab=0: ((0, -.2, -1),) * 2
        re = dict(loc=(-.70, .72, .05), giro=16, boca=br, parp=max(.34, parpadeo(T, .7)), incl=2 + 1. * math.sin(T * 1.4), L=(-.54, .36, Z + .05), R=(-.88, .36, Z + .05), palma=nk(0)); no = dict(loc=(-.16, .76, 0), giro=2, boca=bn, parp=max(.18, parpadeo(T)), incl=3 + 1.2 * math.sin(T * 1.6), L=(.02, .36, Z + .05), R=(-.36, .36, Z + .05), palma=nk(0)); el = dict(loc=(.31, .62, .16), giro=-14, boca=be, parp=max(.06, parpadeo(T, .4)), incl=2 + 1.2 * math.sin(T * 2 + 1), L=(.45, .34, Z + .05), R=(.17, .34, Z + .05), palma=nk(0)); av = dict(loc=(.74, .14, Z), giro=-24, boca=bp, parp=max(.14, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=.12, cejas=(.3, .1), alas=((16, 0), (16, 0)))
        if pl == 'A':    # queda una
            camara((.0, -3.05 + .22 * suave(t, 0, 2.8), 1.42), (.0, .3, 1.02), 52); ab = suave(t, .5, .8); av.update(cab=(8, -14, 4 * math.sin(t * 5) * (bp > .1))); re.update(cab=(12 * ab, 14 * ab, 0), ojos=(4, -8 * ab)); no.update(cab=(12 * ab, 0, 0), ojos=(0, -10 * ab), cejas=(.4, 0)); el.update(cab=(12 * ab, -10 * ab, 0), ojos=(-4, -10 * ab), cejas=(.8, 0))
        elif pl == 'B':  # cógela tú
            camara((-.14, -1.12 + .06 * suave(t, 0, 1.9), 1.32), (-.15, .5, 1.20), 43); no.update(cab=(0, 24, 3), ojos=(8, 0), cejas=(.8, -.4), parp=.22, L=(.10, .20, .88), palma=((0, -.3, 1), None), cierra=(.1, .3)); ver(A.todo + arbol(GO), False)
        elif pl == 'C':  # no, no: yo estoy lleno
            camara((.29, -1.04 + .06 * suave(t, 0, 2.5), 1.22), (.30, .5, 1.09), 42); n_ = math.sin(t * 13) * (t < 1.2); q = suave(t, 1.75, 1.95); el.update(giro=-4, cab=(12 * q, -8 + 9 * n_, 0), ojos=(-6, -11 * q), cejas=(.9, -.5 + .3 * q), parp=.10, L=(.47, .20, .90), R=(.13, .20, .90), palma=((0, -1, .2),) * 2, cierra=(.08, .08)); ver(A.todo + arbol(GO), False)
        elif pl == 'D':  # yo tampoco puedo más
            camara((-.69, -1.04 + .06 * suave(t, 0, 2.1), 1.50), (-.69, .5, 1.39), 43); q = suave(t, 1.45, 1.65); re.update(giro=6, cab=(-3 + 16 * q, 8, 5 * math.sin(t * 4) * (br > .1)), ojos=(4, -10 * q), cejas=(.6 - .3 * q, 0), parp=.40 - .22 * q); ver(A.todo + arbol(GO), False)
        elif pl == 'E':  # todos la miran
            if t < 1.2: camara((PX, -1.35 + .25 * suave(t, 0, 1.2), .98), (PX, PY, .64), 32)
            else: camara((.02, -3.0 + .10 * suave(t, 1.2, 2.4), 1.38), (.02, .3, 1.08), 47)
            w = suave(t, 1.3, 2.3); mir = math.sin(t * 5) * 6; re.update(cab=(16, 14, 0), ojos=(4 + mir, -8), cejas=(.2, .5), parp=.12); no.update(cab=(16, 0, 0), ojos=(-mir, -9), cejas=(-.2, .6), parp=.10); el.update(cab=(15, -12, 0), ojos=(mir, -9), cejas=(.4, .2), parp=0); av.update(cab=(12, -22, 0), ojos=(0, -8), cejas=(-.2, .6), parp=.05, cuello=(0, -.03 * w, 0))
        elif pl == 'F':  # se va la luz
            camara((.02, -2.9, 1.38), (.02, .3, 1.08), 47); w = lambda f: math.sin(T * 41 + f) * (12.35 < T < 13.9); re.update(cab=(4, 14 + 9 * w(0), 6 * w(1)), cejas=(1, 0), parp=.02); no.update(loc=(-.16 + .02 * w(2), .76, 0), cab=(4, 9 * w(3), 5 * w(2)), cejas=(1, 0), parp=0); el.update(cab=(4, -12 + 9 * w(4), 7 * w(5)), cejas=(1, 0), parp=0); av.update(cab=(3, -20 + 12 * w(1), 8 * w(3)), cejas=(.8, 0), parp=0)
            if T > ENCIENDE - .1: q = 1; re.update(cab=(-6, -22, 0), ojos=(-8, 8), cejas=(.8, 0)); no.update(cab=(-6, 16, 0), ojos=(8, 9), cejas=(1, -.4)); el.update(cab=(-8, 24, 0), ojos=(8, 9), cejas=(1, -.4)); av.update(cab=(0, -10, 0), cejas=(.8, 0))
        elif pl == 'G':  # ¿quién ha sido?
            m = lambda f, k_=.30: k_ * abs(math.sin(T * 8 + f)); camara((.02, -2.9 + .10 * suave(t, 0, 2.8), 1.38), (.02, .3, 1.07), 47); q = suave(t, 1.3, 1.5); av.update(cab=(8 * (1 - q), -26 * q + 6, 4 * math.sin(t * 5) * (bp > .1)), cejas=(-.4, 1), parp=.20); si = 1 - .0 * q; re.update(cab=(-6, -22, 0), ojos=(-8, 8), cejas=(.8, 0), boca=0); no.update(cab=(-6, 16, 0), ojos=(8, 9), cejas=(1, -.4), boca=m(0, .22)); el.update(cab=(-8, 24, 0), ojos=(8, 9), cejas=(1, -.4))
        elif pl == 'H':  # yo no he sido (con la boca llena y migas en la barba)
            camara((-.15, -.98 + .14 * suave(t, 0, 2.5), 1.30), (-.16, .5, 1.21), 40); n_ = math.sin(t * 12) * (.3 < t < 1.6); no.update(giro=2, incl=0, cab=(0, 9 * n_, 0), cejas=(1, -.5), parp=.08, boca=max(bn, .30 * abs(math.sin(T * 8)) * (t > 1.7 or t < .5)), L=(.08, .28, .86), R=(-.40, .28, .86), palma=((0, -1, .2),) * 2, cierra=(.08, .08)); ver(A.todo + arbol(GO), False)
        else:            # la próxima vez, haz el doble
            camara((.0, -2.95 + .22 * suave(t, 0, 6.5), 1.42), (.0, .3, 1.02), 52); w = math.sin(t * 2.4); av.update(giro=-14, cola=.3, cab=(-2 + 3 * math.sin(t * 4) * (bp > .1), -4, 5 * w), cejas=(.4, .1), alas=((30, 10), (40 + 10 * math.sin(t * 5), 50))); re.update(cab=(0, 8, 4 * w), cejas=(.4, 0)); no.update(cab=(0, 14, 0), cejas=(.5, 0), boca=.22 * abs(math.sin(T * 8)) * (t < 3.5)); el.update(cab=(0, 4, -5 * w), cejas=(.8, 0))
        P.pon(**no); E.pon(**el); R.pon(**re); A.pon(**av); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        q = P.c.matrix_world; d['migas'] = [q @ V((x, -.17, z)) for x in (-.09, .09) for z in (-.04, .10)]
        if not A.todo[1].hide_render: q = A.c.matrix_world; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.17, .17) for z in (-.15, .28)]
        d['ulti'] = [V((PX + x, PY, Z + z)) for x in (-.06, .06) for z in (0, .08)]; d['plato'] = [V((PX + x, PY, Z + z)) for x in (-.19, .19) for z in (0, .06)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
