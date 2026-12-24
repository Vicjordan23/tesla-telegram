"""Reel de Voltio (28/12, Inocentes): le han echado «diésel» al trineo eléctrico. Uso: gasoil.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.0
LINEAS = [('renof', 0, 2.62, 0.4), ('noele', 16.02, 16.82, 3.5), ('renof', 3.22, 5.1, 5.5), ('noele', 18.04, 18.96, 8.9), ('elfoe', 5.74, 6.68, 12.4), ('renof', 5.74, 8.24, 13.75), ('noele', 19.8, 23.2, 19.9)]
PL = [('A', 0, 3.2), ('B', 3.2, 5.2), ('C', 5.2, 7.8), ('D', 7.8, 10.4), ('E', 10.4, 13.6), ('F', 13.6, 16.4), ('G', 16.4, 18.0), ('H', 18.0, 19.6), ('I', 19.6, 26.0)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=.8); ENV = json.load(open(AQUI + '/bocas_gasoil.json')); K = tejado(); globals().update(vars(K)); ba0 = bpy.data.objects['ba0']; ver([BR, ba0], False); MO = monigote(P.t)
    # bidón rojo, toma de carga, charco y taza
    ro = mat('bidon', (.62, .03, .02), .35, coat=.6); BI = vacio('bidon'); caja('b1', (0, 0, .17), (.27, .15, .34), ro, BI, .03); caja('b2', (0, -.078, .17), (.21, .006, .13), mat('etiq', (.95, .80, .10), .6, em=.15), BI, .004); rotulo('DIÉSEL', .050, (0, -.083, .172), BI, neg); cil('b3', (.08, 0, .33), (.17, 0, .45), .022, neg, BI, .017); b4 = Tubo('b4', ro, 24, 12); b4.o.parent = BI; b4.pon([(-.10, 0, .33), (-.09, 0, .40), (-.01, 0, .41), (.02, 0, .33)], [.016])
    TO = vacio('toma', None, (-.40, -.462, .52)); caja('t1', (0, 0, 0), (.17, .03, .15), neg, TO, .03); aro('t2', (0, -.018, 0), .050, .008, mat('ledv', (.12, 1, .35), .4, em=5), TO, (math.pi / 2, 0, 0), 30); LV = bpy.data.materials['ledv']
    ca = mat('cacaog', (.085, .030, .012), .18, coat=1); ch = Tubo('chorro', ca, 30, 14); CH = fundir('charco', [((-.40 + .16 * math.cos(a) * (1 + .3 * math.sin(3 * a)), -.74 + .11 * math.sin(a), .005), (.13, .10, .014)) for a in np.linspace(0, 6.28, 10)[:-1]] + [((-.40, -.74, .006), (.16, .13, .016))], ca, None, .012, 6); NB = [esf('nubec', (x, y, .03), (.03, .03, .022), bla, None, 14) for x, y in ((-.46, -.77), (-.33, -.72), (-.40, -.82))]; TZ2 = [o for o in arbol(TZ)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, br = (boca_de(ENV.get(k, []), T) for k in ('noele', 'elfoe', 'renof'))
        nieva(T, None if pl in 'AEI' else -.1); emision(led, 6); X1.data.size = .034; X1.data.body = 'TRINEO ELÉCTRICO'; X2.data.body = '100 %'; X3.data.body = 'Depósito: no tiene'; X4.data.body = ''
        LP.data.energy = 1.2; PA.location = (.60, -.10, .98); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14)); ver(P.todo + E.todo + R.todo, True); ver(arbol(MO), T >= 16.4); de = suave(T, 7.9, 9.4); ver([ch.o], 7.9 < T < 16.4); ver([CH], T > 8.2); ver(NB, T > 13.6); ver(TZ2, pl in 'EFI'); CH.scale = (mez(.15, 1, de), mez(.15, 1, de), 1); CH.location = (-.40 * (1 - mez(.15, 1, de)), -.74 * (1 - mez(.15, 1, de)), 0); emision(LV, 5, (.12, 1, .35) if T < 5.2 or T > 13.6 else (1, .08, .05))
        ch.pon([(-.40, -.47, .50), (-.40, -.56, .47), (-.40, -.65, .32), (-.40, -.68, .01)], [.020 * min(1, de * 3) + .003, .018 + .002 * math.sin(T * 30), .016 + .002 * math.sin(T * 27), .020])
        re = dict(loc=(.30, -.68, 0), giro=-16, boca=br, parp=max(.42, parpadeo(T, .7)), incl=1.1 * math.sin(T * 1.4), L=(.52, -.92, .78), R=(.10, -.96, .72), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.5, .8)); el = dict(loc=(.02, .14, .20), giro=-6, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(.18, -.14, .84), R=(-.14, -.14, .84)); no = dict(loc=(-.62, -.40, 0), giro=26, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(-.40, -.72, .80), R=(-.84, -.72, .80)); BI.location = (.10, -1.00, .30); BI.rotation_euler = (0, 0, math.radians(-10))
        if pl == 'A':    # ya lo he llenado
            camara((-.10, -3.75 + .22 * suave(t, 0, 3.2), 1.40), (-.10, .1, .94), 52); g_ = suave(t, 1.9, 2.2); no.update(cab=(0, 14 + 8 * g_, 0), cejas=(.4 + .5 * g_, 0), parp=.2); re.update(cab=(-3, -20, 0), cejas=(.3, .1)); BI.rotation_euler = (0, math.radians(5 * math.sin(t * 5)), math.radians(-10)); el.update(cab=(0, 10, 0))
        elif pl == 'B':  # ¿llenado de qué?
            camara((-.54, -1.90 + .08 * suave(t, 0, 2), 1.42), (-.58, -.3, 1.26), 41); no.update(giro=14, cab=(2, 28, 0), ojos=(8, 0), cejas=(-.1, .5), parp=.26); ver(E.todo + R.todo, False)
        elif pl == 'C':  # de diésel. Del bueno
            camara((.26, -2.50 + .10 * suave(t, 0, 2.6), 1.30), (.26, -.4, 1.08), 46); k = suave(t, .2, .55); BI.location = (.10 + .10 * k, -1.02, .30 + .36 * k); BI.rotation_euler = (0, 0, math.radians(-4)); re.update(giro=-6, cab=(-2, -12 * (1 - k), 0), cejas=(.5, .1), parp=.40, R=(.115 + .10 * k, -1.02, .30 + .39 * k + .02), palma=((-1, 0, 0), (0, 0, -1)), cierra=(.5, .8)); ver(P.todo, False)
            re['R'] = (BI.location.x - .04, BI.location.y - .0, BI.location.z + .415)
        elif pl == 'D':  # el chorro por la toma. ¡Que es eléctrico!
            if t < 1.0: camara((-.40, -1.55, .62), (-.40, -.46, .34), 38); ver(P.todo + R.todo, False)
            else: tb = math.sin(T * 40) * .8; camara((-.52, -1.62 + .02 * math.sin(T * 50), 1.44), (-.56, -.3, 1.30), 40); no.update(loc=(-.58, -.40, 0), giro=6, cab=(-6, 6 + tb, tb), cejas=(1.6, -.6), parp=0, L=(-.36, -.66, 1.20), R=(-.80, -.66, 1.20), palma=((-1, -.2, 0), (1, -.2, 0)), cierra=(.05, .05)); ver(E.todo + R.todo, False)
        elif pl == 'E':  # el duende lo prueba
            camara((-.16, -3.15 + .10 * suave(t, 0, 3), 1.38), (-.16, .0, 1.0), 51); m_ = suave(t, .5, 1.0) - suave(t, 1.75, 2.05); el.update(loc=(-.12, .10, .20), giro=0, cab=(-10 * m_, 0, 0), parp=max(.1 + .7 * m_, parpadeo(T, .4)), R=V((-.26, -.20, .86)).lerp(V((-.17, -.135, 1.045)), m_), L=(.06, -.16, .84), palma=(None, (1, 0, 0)), cierra=(.3, .7), cejas=(.6, -.2)); TZ.scale = (1.1,) * 3; no.update(cab=(0, 34, 0), cejas=(1.6, -.7), parp=0, L=(-.42, -.76, .98), R=(-.86, -.74, .98), palma=((0, -.3, 1), (0, -.3, 1)), cierra=(.05, .05), boca=max(bn, .35)); re.update(cab=(0, -24, 0), parp=.46); BI.location = (.10, -1.02, .0); re['R'] = (.10, -.96, .72)
        elif pl == 'F':  # es cacao. Inocente
            camara((.20, -2.10 + .08 * suave(t, 0, 2.5), 1.50), (.26, -.4, 1.30), 44); ver(P.todo, False); BI.location = (.1, -1.02, 0); g_ = suave(t, 1.2, 1.4); re.update(giro=-8, cab=(-4 * g_, -14 + 18 * g_, 5 * g_ * math.sin(t * 8)), cejas=(.4 + .7 * g_, 0), parp=.42 - .14 * g_, R=(.12, -.94, .80)); el.update(cab=(0, 10, 6 * math.sin(t * 7)), parp=.7, cejas=(.8, 0), R=(-.12, -.20, .88)); 
        elif pl == 'G':  # monigote
            g_ = suave(t, .05, .6); camara((-.36, -2.95, 1.40), (-.36, .1, 1.04), 45); no.update(loc=(-.46, -.62, 0), giro=26 + 154 * g_, L=None, R=None); w = math.sin(t * 9); el.update(cab=(-6, -14, 6 * w), parp=.5, cejas=(1, 0)); re.update(cab=(-6, -20, 5 * w), parp=.6, cejas=(.8, 0)); BI.location = (.1, -1.02, 0); ver([ch.o], False)
        elif pl == 'H':  # cara de Papá Noel
            camara((-.54, -1.90 + .10 * suave(t, 0, 2), 1.42), (-.58, -.3, 1.28), 40); no.update(loc=(-.58, -.40, 0), giro=6, cab=(3, 4, 0), cejas=(-.4, .8), parp=.38); ver(R.todo, False); BI.location = (.1, -1.02, 0)
        else:            # todo para tu eléctrico
            camara((-.10, -3.75 + .18 * suave(t, 0, 5.5), 1.42), (-.10, .1, .96), 52); w = math.sin(t * 2.4); BI.location = (.10, -1.02, 0); no.update(loc=(-.60, -.48, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, 0), L=(-.34, -.80, .98 + .03 * math.sin(t * 5)), R=(-.80, -.76, .80), palma=((0, -1, .1), None), cierra=(.15, .3)); re.update(cab=(0, -8, 4 * w)); el.update(cab=(0, 0, 5 * w), R=(-.12, -.20, .90), palma=(None, (1, 0, 0)), cierra=(.3, .7))
        P.pon(**no); E.pon(**el); R.pon(**re)
        if pl in 'EFI': h = E.ma['R'].o.matrix_world; TZ.location = h @ V((0, .05, -.035)); TZ.location.z -= .045
        return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['bidon'] = [BI.matrix_world @ V((x, -.08, z)) for x in (-.14, .14) for z in (0, .44)]; d['toma'] = [TO.location + V((x, 0, z)) for x in (-.1, .1) for z in (-.09, .09)]; d['moni'] = [MO.matrix_world @ V((x, .01, z)) for x in (-.14, .14) for z in (-.15, .25)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
