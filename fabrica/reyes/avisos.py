"""Reel de Chollesla (2/1): 214 avisos del Centinela, y todos son de él. Uso: avisos.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.0
LINEAS = [('elfoj', 3.52, 6.52, 0.35), ('noelp', 3.16, 3.94, 3.5), ('noelp', 4.68, 5.15, 4.75), ('elfoj', 6.88, 7.6, 14.95), ('elfoj', 8.16, 9.39, 16.05), ('noelp', 5.72, 6.39, 19.2), ('noelq', 12.2, 15.43, 21.1)]
PL = [('A', 0, 3.42), ('B', 3.42, 5.4), ('C', 5.4, 7.7), ('D', 7.7, 9.9), ('E', 9.9, 12.1), ('F', 12.1, 14.7), ('G', 14.7, 17.6), ('H', 17.6, 20.8), ('I', 20.8, 27.0)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_avisos.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); TR.location = (0, .55, 0)
    # tableta con el vídeo de los avisos
    TA = vacio('tableta'); caja('t1', (0, 0, 0), (.30, .018, .21), neg, TA, .014); caja('t2', (0, -.010, 0), (.275, .002, .185), fon, TA, .004); T1 = rotulo('CENTINELA', .024, (0, -.012, .062), TA, tr); T2 = rotulo('214', .085, (0, -.012, .0), TA, tw); T3 = rotulo('avisos', .024, (0, -.012, -.060), TA, tw)
    PN = fundir('pano', [((.03 * math.cos(i), .0, .03 * math.sin(i * 1.7)), (.045, .016, .040)) for i in range(6)], mat('pano', (1, .72, .10), .95, sheen=.6), None, .006, 4)
    GS = vacio('gafas', P.c, (0, -.225, .168)); [esf('gs', (x * .072, 0, 0), (.058, .014, .044), neg, GS, 24) for x in (-1, 1)]; caja('gs2', (0, 0, .012), (.06, .012, .012), neg, GS, .004)
    MV = vacio('movil'); caja('m1', (0, 0, 0), (.082, .012, .16), neg, MV, .010); caja('m2', (0, .0065, 0), (.074, .001, .150), mat('mfon', (.55, .75, 1), .2, em=1.6), MV, .004); FL = luz('Lflash', 'POINT', (0, 0, 0), 0, (.9, .95, 1), .03)
    # manta de cuadros por encima del trineo y luces de «durmiendo»
    mt = mat('manta', (.50, .06, .08), .95, sheen=.8, bump=.4, esc=60); mt2 = mat('manta2', (.86, .80, .66), .95, sheen=.8); nx, ny = 60, 26; cu = np.array([(-.98, 1.10), (-.86, 1.13), (-.62, .96), (-.40, .86), (0, .80), (.40, .82), (.68, .86), (.86, .91), (.97, .86)])
    def zt(x): return float(np.interp(x, cu[:, 0], cu[:, 1]))
    vs = []; fs = []
    for i in range(nx):
        x = mez(-1.0, .98, i / (nx - 1))
        for j in range(ny):
            v = mez(-1, 1, j / (ny - 1)); y = .47 * math.copysign(min(1, abs(v) * 1.55), v); ca_ = max(0, abs(v) - .645) / .355; z = zt(x) + .02 + .03 * math.sin(x * 9) * (1 - ca_) - ca_ * (.42 + .03 * math.sin(x * 13)); vs.append((x, y + math.copysign(.025 * ca_ * math.sin(x * 17), v), z))
    for i in range(nx - 1):
        for j in range(ny - 1): q = i * ny + j; fs.append((q, q + ny, q + ny + 1, q + 1))
    MT = malla('mantam', vs, fs, mt, TR); MT.data.materials.append(mt2)
    for k, f in enumerate(MT.data.polygons): i, j = divmod(k, ny - 1); f.material_index = int((i // 3) % 4 == 0 or (j // 2) % 4 == 0)
    m_ = MT.modifiers.new('s', 'SOLIDIFY'); m_.thickness = .02
    cz = mat('coraz', (1, .08, .16), .4, em=2.2); CZ = [fundir('cor', [((-.022, 0, .012), (.030, .014, .030)), ((.022, 0, .012), (.030, .014, .030)), ((0, 0, -.012), (.030, .013, .028)), ((0, 0, -.034), (.014, .012, .020))], cz, None, .006, 4) for _ in range(6)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelp', 'noelq'), ('elfoj',))); u = lambda x, y: suave(t, x, y); clip = pl in 'CDEF'
        nieva(T, 99 if clip else (-9 if pl in 'AI' else -.3)); emision(led, 6 if pl != 'F' else 1.2); X1.data.body = 'Centinela'; X2.data.body = 'ACTIVO'; X2.data.size = .066; X3.data.body = 'Grabando'; X4.data.body = ''; ver([BR, bpy.data.objects['ba0']], False); PA.location = (.56, .47, 1.02); PA.rotation_euler = (math.radians(-6), 0, math.radians(-10)); LP.data.energy = 0; VO.location = (.42, .53, .86)
        ver(P.todo, True); ver(E.todo, not clip); ver(arbol(TA), not clip); ver([PN], pl == 'C'); ver(arbol(GS), pl == 'E'); ver(arbol(MV), pl == 'E'); ver([MT], pl == 'F'); FL.data.energy = 0; ver(arbol(PA) + arbol(VO), pl != 'F'); ver([BR, bpy.data.objects['ba0']], False)
        for i, o in enumerate(CZ): f = (t * .55 + i / 6) % 1; ver([o], pl == 'D' and t > .8); o.location = (.10 + .22 * math.sin(i * 2.3 + f * 3), -.30, 1.30 + .75 * f); o.scale = (.5 + .9 * math.sin(math.pi * f),) * 3
        no = dict(loc=(.24, -.62, 0), giro=-14, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); el = dict(loc=(-.34, -.66, 0), giro=14, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); TH = V((-.24, -1.04, .69)); el.update(L=TH + V((.13, .02, -.03)), R=TH + V((-.15, .02, -.03)), palma=((-1, 0, .2), (1, 0, .2)), cierra=(.5, .5)); TA.location = TH + V((0, -.03, .02)); TA.rotation_euler = (math.radians(-14), 0, math.radians(10))
        if pl == 'A':    # 214 avisos
            camara((-.02, -3.55 + .2 * u(0, 3), 1.38), (-.02, .0, 1.02), 52); no.update(cab=(4, -16, 0), cejas=(.6 + .5 * u(2.2, 2.5), -.5 * u(2.2, 2.5)), parp=.24 - .2 * u(2.2, 2.5)); el.update(cab=(-2, 14 * (be > .02 or t < 2.4), 4 * math.sin(t * 5) * (be > .1)), cejas=(.9, -.4))
        elif pl == 'B':  # ¡un ladrón!
            camara((.24, -2.15 + .30 * u(0, .3), 1.42), (.24, -.5, 1.22), 43); ver(E.todo + arbol(TA), False); no.update(giro=-6, cab=(3, -8, 5 * math.sin(t * 7) * (bn > .1)), cejas=(-.3, 1), parp=.18, L=(.46, -.94, 1.04 + .05 * math.sin(t * 9) * (bn > .1)), palma=((-.6, 0, .2), None), cierra=(.95, .3))
        elif clip:       # lo que vio la cámara: siempre él
            camara((1.62, -2.55, 1.78), (.04, .10, .80), 55)
            if pl == 'C':    # sacándole brillo
                q = V((-.10 + .22 * math.sin(T * 2.2), .06, .52 + .05 * math.sin(T * 11))); PN.location = q + V((0, .03, 0)); no.update(loc=(-.12, -.28, 0), giro=176, R=None, L=q + V((0, -.05, .03)), palma=((0, 1, 0), None), cierra=(.15, .3), cab=(8, 8 * math.sin(T * 2.2), 5), incl=8)
            elif pl == 'D':  # abrazo
                g_ = u(.3, .8); no.update(loc=(.02, mez(-.55, -.18, g_), 0), giro=148, incl=14 * g_, L=V((-.46, -.02, .84)) if g_ > .3 else None, R=V((.46, -.02, .82)) if g_ > .3 else None, palma=((0, 1, 0),) * 2, cierra=(.1, .1), cab=(8 * g_, -52 * g_, 14 * g_), parp=.98 if t > .8 else .2, cejas=(.6, -.3))
            elif pl == 'E':  # foto con las gafas
                g_ = u(.3, .6); n = int(max(0, t - .8) / .42); f = (t - .8) % .42; h = V((.62, -.80, 1.24)); no.update(loc=(.12, -.62, 0), giro=44, L=h if g_ > .2 else None, R=(-.10, -.92, .98) if n % 2 else (-.12, -.60, .74), palma=((-.6, -.1, 0), (0, -1, 0)), cierra=(.6, .1), cab=((-4, 4, 4)[n % 3], (14, 26, -4)[n % 3], (-8, 10, 4)[n % 3]), cejas=(1, 0), parp=.1); MV.location = h + V((.02, -.02, .11)); MV.rotation_euler = (math.radians(-12), 0, math.radians(58)); FL.location = h + V((-.02, .10, .16)); FL.data.energy = 26 * (t > .8 and f < .07)
            else:            # y arropándolo
                q = u(1.5, 2.6); g_ = .5 + .5 * math.sin(T * 6); no.update(loc=(mez(-.10, -.9, q), mez(-.30, -.6, q), 0), giro=mez(172, 258, u(1.45, 1.75)), incl=8 * (1 - q), L=V((.02, .10, .92 + .05 * g_)) if t < 1.4 else None, R=None, palma=((0, .2, -1), None), cierra=(.05, .3), cab=(8 * (1 - q), 0, 8), parp=.4, paso=T * 7 if t > 1.6 else None)
        elif pl == 'G':  # es usted. siempre es usted
            camara((-.30, -2.45 + .14 * u(0, 2.8), 1.24), (-.26, -.5, .98), 47); no.update(loc=(.34, -.60, 0), cab=(4, -20, 0), cejas=(1, -.6), parp=.04); el.update(giro=6, cab=(-1, 6 * u(1.2, 1.4), 3 * math.sin(t * 5) * (be > .1)), ojos=(6, 0), cejas=(-.3, .3), parp=.44)
        elif pl == 'H':  # bórralo
            camara((.24, -2.10 + .22 * u(0, 3), 1.42), (.24, -.5, 1.21), 43); ver(E.todo + arbol(TA), False); g_ = u(1.3, 1.5); no.update(giro=-6, cab=(3 + 4 * g_, -16 + 16 * g_, 0), ojos=(10 * math.sin(t * 5) * (t < 1.2), 0), cejas=(.9 - .8 * g_, -.6 + .9 * g_), parp=.06 + .28 * g_)
        else:            # todo para tu Tesla
            camara((-.02, -3.70 + .2 * u(0, 6), 1.38), (-.02, .0, 1.0), 53); no.update(giro=-2, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, 0), L=(.50, -.94, 1.02 + .03 * math.sin(t * 5)), palma=((0, -1, .1), None), cierra=(.15, .3)); el.update(cab=(0, 6, 4 * math.sin(t * 2.4)), cejas=(-.2, .2), parp=.40); T2.data.body = '215'
        if pl != 'I': T2.data.body = '214'
        P.pon(**no); E.pon(**el); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['trineo'] = [TR.matrix_world @ V((x, y, z)) for x in (-1, 1.1) for y in (-.4, .4) for z in (.05, 1.1)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
