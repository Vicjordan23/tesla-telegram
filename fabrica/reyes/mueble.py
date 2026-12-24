"""Reel de Chollobrico (28/12, Inocentes): el mueble que se monta en cinco minutos. Uso: mueble.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('elfoe', 7.28, 8.9, 0.4), ('noele', 23.72, 24.3, 3.5), ('noele', 25.62, 26.64, 9.3), ('elfoe', 9.34, 10.8, 11.6), ('noele', 27.42, 28.08, 13.8), ('noeld', 17.38, 19.62, 20.3)]
PL = [('A', 0, 3.2), ('B', 3.2, 4.8), ('C', 4.8, 8.4), ('D', 8.4, 10.8), ('E', 10.8, 13.2), ('F', 13.2, 16.2), ('G', 16.2, 18.4), ('H', 18.4, 20.0), ('I', 20.0, 26.5)]
HORAS = (4.8, 6.0, 7.2)   # saltos de tiempo
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_mueble.json')); bla, mad, neg = K.bla, K.mad, K.neg; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), K.pared, bis=0); MO = monigote(P.t)
    cl = mat('melam', (.72, .50, .28), .45, bump=.08, esc=10); lat = mat('tuerca', (.75, .76, .78), .25, me=1); X0, Y0 = .02, .42
    # estantería: laterales, baldas y trasera; cada pieza tiene sitio montada y tirada en el suelo
    ES = vacio('estan', None, (X0, Y0, 0)); PZ = []
    def pieza(n, c, s, suelo, giro):
        o = caja(n, (0, 0, 0), s, cl, None, .006); o.parent = ES; PZ.append((o, V(c), V(suelo), giro)); return o
    pieza('late', (-.36, 0, .66), (.035, .26, 1.32), (-.50, -.62, .03), (0, 90, 20)); pieza('late', (.36, 0, .66), (.035, .26, 1.32), (.42, -.70, .06), (0, 90, -14))
    for i, z in enumerate((.05, .46, .87, 1.29)): pieza('balda', (0, 0, z), (.69, .25, .032), ((-.30, .10, .52, -.62)[i], (-.88, -.80, -.46, -.36)[i], .04 + .035 * i), (0, 0, (15, -30, 60, 85)[i]))
    # torcida: así queda después de tantas horas. balda sobrante, tornillos y hoja de instrucciones
    SB = caja('sobra', (0, 0, 0), (.50, .20, .032), cl, None, .006); TR_ = []; rn = np.random.default_rng(3)
    for i in range(26): x, y = rn.uniform(-.85, .85), rn.uniform(-.75, -.20); a = rn.uniform(0, 6.28); TR_.append(cil('torn', (x, y, .012), (x + .035 * math.cos(a), y + .035 * math.sin(a), .012), .006, lat, seg=8)); TR_.append(esf('torn', (x, y, .012), (.011,) * 3, lat, seg=8))
    HO = vacio('hoja_'); caja('h1', (0, 0, 0), (.27, .003, .36), bla, HO, .001); ne = mat('tintah', (.03, .03, .035), .6); rj = mat('rojoh', (.80, .04, .04), .5, em=.2)
    CR = [rotulo('PASO 1 DE 248', .026, (0, -.004, .145), HO, ne), rotulo('5 min', .060, (0, -.004, -.135), HO, rj)] + [caja('hd', (x, -.003, z), (w, .001, h), ne, HO, 0) for x, z, w, h in ((-.07, .04, .010, .13), (.05, .04, .010, .13), (-.01, .10, .13, .010), (-.01, .04, .13, .010), (-.01, -.02, .13, .010))]; DT = [rotulo('INOCENTE', .044, (0, -.004, .03), HO, rj), rotulo('INOCENTE', .044, (0, -.004, -.03), HO, rj), rotulo('El fabricante', .018, (0, -.004, -.14), HO, ne)]
    LF = luz('Lfre', 'AREA', (0, -2.6, 1.9), 46, (1, .84, .66), 1.5, (0, .5, .8)); BB = []
    tb = mat('tarta', (.55, .58, .62), .9)   # telaraña del gorro
    for r in (P, E):
        w = vacio('tela', r.c, (-.13, -.06, .33)); BB.append(w)
        for i in range(6): a = i * math.pi / 10; cil('tl', (0, 0, 0), (.13 * math.cos(a), 0, -.13 * math.sin(a)), .0012, tb, w, seg=6)
        for q in (.05, .08, .11): t_ = Tubo('tl2', tb, 16, 6); t_.o.parent = w; t_.pon([(q * math.cos(i * math.pi / 10), 0, -q * math.sin(i * math.pi / 10)) for i in range(6)], [.0012])

    def arma(k, incl=0., caos=0.):
        """k 0 en el suelo … 1 montada"""
        ES.rotation_euler = (0, math.radians(incl), 0)
        for i, (o, c, s, g) in enumerate(PZ):
            q = suave(k * 1.6 - i * .1, 0, 1); o.location = s.lerp(c, q) + V((0, 0, .25 * math.sin(math.pi * q))); f = 1 - q; torc = caos * (0, 0, 7, -9, 6, -4)[i]; o.rotation_euler = (math.radians(g[0] * f), math.radians(g[1] * f + torc), math.radians(g[2] * f))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bn2, be = (boca_de(ENV.get(k, []), T) for k in ('noele', 'noeld', 'elfoe')); bn = max(bn, bn2)
        ver(P.todo + E.todo, True); ver(arbol(HO), True); ver(CR, T < 13.9); ver(DT, T >= 13.9); ver([SB], 8.4 <= T < 13.2 or T > 20); ver(arbol(MO), T >= 16.2); tl_ = T >= 7.2; [ver(arbol(w), tl_ and T < 20) for w in BB]; ver(TR_, True); LF.data.energy = 46; ES.location = (X0, Y0, 0)
        no = dict(loc=(-.58, .10, 0), giro=18, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(-.36, -.20, .80), R=(-.80, -.20, .80)); el = dict(loc=(.60, .06, 0), giro=-16, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(.73, -.27, .72), R=(.45, -.27, .72), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.6, .6)); ho = (V((.59, -.32, .65)), (-.10, 0, -.12))
        if pl == 'A':    # se monta en cinco minutos
            arma(0); camara((.0, -2.95 + .22 * suave(t, 0, 3), 1.34), (.0, .2, .84), 52); el.update(cab=(6 * (1 - suave(t, .8, 1)), -10, 4 * math.sin(t * 5)), cejas=(1.0, -.2)); no.update(cab=(16, 14, 0), ojos=(4, -8), cejas=(.4, 0))
        elif pl == 'B':  # ¿cinco?
            arma(0); camara((-.52, -1.42, 1.32), (-.56, .2, 1.24), 41); no.update(giro=8, cab=(0, 24 * (1 - suave(t, 1.0, 1.15)), 0), ojos=(8 * (1 - suave(t, 1.0, 1.15)), 0), cejas=(.2, .4), parp=.28); ver(E.todo + arbol(HO), False)
        elif pl == 'C':  # pasan las horas
            i_ = sum(T >= h for h in HORAS) - 1; tt = T - HORAS[i_]; z_ = salto(tt, 0, .3); arma((.36, .66, 1)[i_], (0, 4, 7)[i_], 1); camara((.0, -2.80, 1.36), (.0, .25, .86), 52); can = (.1, .3, .5)[i_]; w = math.sin(T * 13) * (i_ < 2)
            no.update(cab=(8 + 5 * i_, 20, 6 * (1 - z_)), cejas=(-.2 * i_, .3), parp=can, L=(-.26, -.10, .86 + .05 * w), R=(-.66, -.24, .72), cierra=(.8, .5)); el.update(cab=(10, -16 + 26 * (i_ == 1), -6 * (1 - z_)), parp=can, cejas=(.6 - .4 * i_, -.2)); LF.data.energy = (46, 34, 24)[i_]
        elif pl == 'D':  # sobra una balda
            arma(1, 7, 1); camara((-.50, -1.85 + .06 * suave(t, 0, 2.4), 1.30), (-.52, .2, 1.08), 46); k = suave(t, .15, .5); no.update(giro=8, cab=(12 * (1 - suave(t, 1.3, 1.5)), 4, 0), ojos=(0, -10 * (1 - suave(t, 1.3, 1.5))), cejas=(-.3, .3), parp=.34, L=(-.38, -.36, .77 + .22 * k), R=(-.80, -.36, .77 + .22 * k), palma=((0, 0, 1), (0, 0, 1)), cierra=(.45, .45)); SB.location = (-.59, -.42, .75 + .22 * k); SB.rotation_euler = (math.radians(24), 0, 0); LF.data.energy = 30; ver(E.todo + arbol(HO), False)
        elif pl == 'E':  # aquí atrás pone algo
            arma(1, 7, 1); camara((.52, -1.55 + .06 * suave(t, 0, 2.4), 1.22), (.54, .2, 1.02), 44); gi = suave(t, .1, .6); el.update(giro=-4, cab=(12, -4, 0), cejas=(1.2, -.4), parp=.06, L=(.73, -.27, .72), R=(.45, -.27, .72)); ho = (V((.59, -.32, .65)), (-.10, 0, math.pi * gi)); ver(P.todo + [SB], False); LF.data.energy = 30
        elif pl == 'F':  # la hoja por detrás
            arma(1, 7, 1); ho = (V((0, -.55, 1.10)), (0, 0, 0)); LF.data.energy = 40; ver(P.todo + E.todo + [SB], t > 1.8); ho = (V((.02, -.62, 1.10)), (-.04, 0, .03 * math.sin(t * 2)))
            if t < 1.8: camara((.02, -1.45 + .22 * suave(t, 0, 1.7), 1.12), (.02, -.6, 1.095), 34)
            else: camara((.0, -2.75, 1.36), (.0, .25, .92), 50); ho = (V((.59, -.32, .65)), (-.10, 0, -.12)); el.update(cab=(0, -24, 0), cejas=(1.2, -.4), parp=.04); no.update(cab=(0, 24, 0), cejas=(-.2, .5), parp=.34)
        elif pl == 'G':  # la estantería se cae despacio
            k = suave(t, .35, 1.0) ** 2; arma(1, 7 + 74 * k, 1); ES.location = (X0 + .10 * k, Y0, .05 * k); sac = math.exp(-7 * max(0, t - 1.0)) * (t > 1.0); camara((.0, -2.85, 1.34 + .02 * sac * math.sin(t * 60)), (.0, .25, .86), 52); q = suave(t, 1.25, 1.5); no.update(giro=18 + 150 * suave(t, .9, 1.6), L=None, R=None, cab=(0, 0, 0)); el.update(loc=(.60 + .20 * k, -.18 * k + .06, 0), cab=(0, -20, 0), cejas=(1.4, -.6), parp=0, L=(.86, -.40, 1.02), R=(.62, -.44, 1.02), palma=((0, -1, 0), (0, -1, 0)), cierra=(.05, .05)); ver(arbol(HO), False)
        elif pl == 'H':  # cara de Papá Noel
            arma(1, 81, 1); ES.location = (X0 + .10, Y0, .05); camara((-.52, -1.42 + .08 * suave(t, 0, 1.6), 1.32), (-.56, .2, 1.26), 40); no.update(giro=4, cab=(3, 4, 0), cejas=(-.4, .8), parp=.40); ver(E.todo + arbol(HO), False)
        else:            # herramientas, en la web
            arma(0); camara((.0, -2.95 + .18 * suave(t, 0, 5.5), 1.34), (.0, .2, .84), 52); no.update(giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, 0), L=(-.32, -.26, .98 + .03 * math.sin(t * 5)), R=(-.78, -.22, .80), palma=((0, -1, .1), None), cierra=(.15, .3)); el.update(cab=(8, -6, 4 * math.sin(t * 2.4)), cejas=(.8, 0)); SB.location = (.10, .20, .20); SB.rotation_euler = (0, .3, .5)
        P.pon(**no); E.pon(**el); HO.location = ho[0]; HO.rotation_euler = ho[1] if pl != 'E' else (ho[1][0], 0, ho[1][2] % math.pi if ho[1][2] < math.pi - .01 else 0)
        if pl == 'E': ver(CR, t < .35); ver(DT, False)
        return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['mueble'] = [ES.matrix_world @ V((x, -.13, z)) for x in (-.38, .38) for z in (0, 1.32)]; d['balda'] = [SB.matrix_world @ V((x, 0, z)) for x in (-.25, .25) for z in (-.02, .02)]; d['hoja'] = [HO.matrix_world @ V((x, 0, z)) for x in (-.14, .14) for z in (-.18, .18)]; d['moni'] = [MO.matrix_world @ V((x, .01, z)) for x in (-.14, .14) for z in (-.15, .25)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
