"""Reel de Voltio (6/1): sin calefacción por no gastar batería. Uso: frio.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('elfol', 6.26, 7.47, 0.5), ('noelu', 6.51, 8.08, 3.4), ('elfol', 8.19, 10.35, 7.7), ('noelu', 8.75, 11.35, 10.6), ('noelq', 9.47, 12.1, 20.5)]
PL = [('A', 0, 3.0), ('B', 3.0, 5.6), ('C', 5.6, 7.4), ('D', 7.4, 10.2), ('E', 10.2, 13.6), ('F', 13.6, 16.8), ('G', 16.8, 20.2), ('H', 20.2, 26.5)]
ALT = 3.0
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_frio.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); PA.parent = TR; VO.parent = TR; ver(arbol(TZ), False)
    for o in N.C.objects:
        if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl') and o.parent is None: o.hide_render = True
    NU = [fundir('nube', [((.32 * j - .5, .05 * (j % 2), .06 * (j % 2)), (.30, .20, .13 + .05 * ((j + i) % 3))) for j in range(4)], mat('nubem', (.34, .42, .60), 1, em=.05), None, .04, 6) for i in range(5)]; nq = np.random.default_rng(5).random((5, 3))
    base = {n: bpy.data.objects[n].data.energy for n in ('Llun', 'Lfri', 'Lcal')}; pos = {n: V(bpy.data.objects[n].location) for n in base}
    for n in base: bpy.data.objects[n].location = pos[n] + V((0, 0, ALT))
    # hielo: carámbanos en la barba, la nariz y el gorro; escarcha; bloques; vaho
    hi = mat('hielo', (.62, .84, 1), .05, coat=1, em=.10); hb = velo(mat('bloque', (.55, .80, 1), .06, coat=1, em=.04), .28)
    def caram(par, L): return [cil('car', (x, y, z), (x, y - .01, z - l), .013, hi, par, .001, 10) for x, y, z, l in L]
    CP = caram(P.c, [(-.10, -.165, .02, .10), (-.05, -.185, -.01, .14), (0, -.195, -.02, .10), (.05, -.185, -.01, .16), (.10, -.165, .02, .09), (0, -.225, .135, .07), (-.16, -.13, .255, .07), (.15, -.14, .255, .09)]); CE = caram(E.c, [(0, -.185, .120, .06), (-.13, -.12, .24, .07), (.10, -.14, .24, .08), (-.24, 0, .13, .09), (.24, 0, .13, .08)]); GP = [gorra(P, .30, .13, -.02)]; GE = [gorra(E, .37, .16, -.02)]
    BP = caja('blq', (0, 0, 0), (.82, .60, 1.44), hb, None, .07); BE = caja('blq2', (0, 0, 0), (.56, .56, 1.24), hb, None, .06); va = velo(mat('vaho', (.85, .92, 1), 1, em=.25), .22); VA = [esf('vaho', (0, 0, 0), .034, va, None, 14) for _ in range(12)]; MA_ = caja('manta', (0, 0, 0), (.1, .1, .1), va, None, 0); ver([MA_], False)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelu', 'noelq'), ('elfol',))); u = lambda x, y: suave(t, x, y); n = 'ABCDEFGH'.index(pl); ti = math.sin(T * 47) * (1 if n < 5 else 0); hel = pl in 'FG'
        fz = ALT + .05 * math.sin(T * 1.7); TR.location = (0, 0, fz); TR.rotation_euler = (0, math.radians(-3 + 1.2 * math.sin(T * 1.3)), 0); W = lambda x, y, z: V((x, y, z + fz))
        for i, o in enumerate(CO): p, q, v, f = cq[i]; o.location = (2.8 - 5.6 * ((p + T * (.55 + .3 * f)) % 1), -.9 + 3.6 * q, fz - .6 + 3.2 * ((v - T * (.12 + .05 * f)) % 1)); o.hide_render = bool(o.location.y < (-.3 if pl not in 'AGH' else -9))
        for i, o in enumerate(NU): p, q, r = nq[i]; o.location = (3.6 - 7.2 * ((p + i / 5 + T * .11) % 1), 3.2 + 1.8 * q, fz - .5 + 1.6 * ((i * .37 + r * .2) % 1))
        emision(led, 6, (.35, .85, 1)); ver([BR, bpy.data.objects['ba0']], True); barra(.94); X1.data.body = f'Fuera: {(-9, -11, -14, -17, -21, -24, -26, -26)[n]} °C'; X2.data.body = '94 %'; X2.data.size = .092; X2.location.z = .030; X3.data.body = 'Calefacción: NO'; X3.data.size = .030; X3.location.z = -.080; X4.data.body = ''; PA.location = (.60, -.10, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14)); LP.data.energy = 0
        X0 = -.05; tt = .006 * ti; no = dict(loc=W(X0 + tt, .0, .14), giro=6, boca=bn, parp=max(.16, parpadeo(T)), incl=1.0 * ti, L=W(.46 + tt, -.20, .92), R=W(.24 + tt, -.22, .90), palma=((-.4, 0, -1), (.4, 0, -1)), cierra=(.8, .8)); el = dict(loc=W(-.62 - tt, -.04, .22), giro=8, boca=be or .25 * abs(ti) * (n < 5), parp=max(.06, parpadeo(T, .4)), incl=1.5 * ti, L=W(-.52, -.26, .74), R=W(-.70, -.26, .72), palma=((1, 0, 0), (-1, 0, 0)), cierra=(.6, .6)); ver(CP, n >= 4); ver(CE, n >= 3); ver(GP, n >= 4); ver(GE, n >= 3); ver([BP, BE], hel); ver(P.todo + E.todo, True)
        for i, o in enumerate(VA): f = (T * .8 + i / 6) % 1; q = (V((X0 + .06, -.30, 1.30)) if i % 2 else V((-.56, -.30, 1.10))) + V((-.45 * f, -.05 * f, .16 * f)); ver([o], n < 5 and f < .8); o.location = W(*q); o.scale = (.3 + 1.3 * f,) * 3
        if pl == 'A':    # ¿ponemos la calefacción?
            camara((-.10, -3.55 + .2 * u(0, 3), ALT + 1.40), (-.10, .1, ALT + 1.0), 52); el.update(cab=(-3, 22, 3 * ti), cejas=(1, -.6)); no.update(cab=(3, 0, 0), cejas=(.2, .2))
        elif pl == 'B':  # nos quita seis kilómetros
            camara((-.04, -2.05 + .1 * u(0, 2), ALT + 1.42), (-.04, .0, ALT + 1.22), 46); no.update(cab=(2, -22 + 10 * u(1.6, 1.9), 3 * math.sin(t * 5) * (bn > .1)), cejas=(-.1, .5), parp=.32, R=W(-.22, -.42, 1.02), palma=((-.4, 0, -1), (0, -.4, 1)), cierra=(.8, .5))
        elif pl == 'C':  # la pantalla
            camara((.60, -1.35 + .12 * u(0, 1.8), ALT + 1.16), (.58, .0, ALT + 1.02), 42); no.update(cab=(8, 34, 0), ojos=(8, -4), parp=.3, L=W(.30, -.24, .74), R=W(.16, -.24, .74))
        elif pl == 'D':  # jefe, no siento las orejas
            camara((-.52, -1.85 + .1 * u(0, 2.4), ALT + 1.22), (-.52, .0, ALT + 1.04), 46); el.update(cab=(-2, 14, 3 * ti), cejas=(1, -.8), parp=.10, L=W(-.36, -.06, 1.05) if t > .9 else el['L'], R=W(-.88, -.06, 1.05) if t > .9 else el['R'], palma=((-1, 0, 0), (1, 0, 0)), cierra=(.15, .15)); no.update(cab=(0, -10, 0), cejas=(-.2, .4), parp=.4)
        elif pl == 'E':  # mira: noventa y cuatro por ciento
            camara((.16, -2.45 + .14 * u(0, 3), ALT + 1.36), (.18, .0, ALT + 1.12), 48); no.update(cab=(2, 6, 2 * ti), cejas=(.8, -.3), parp=.18, L=W(.40, -.36, 1.12), palma=((-.3, -.2, -1), (.4, 0, -1)), cierra=(.65, .8), ojos=(4, 0))
        elif pl == 'F':  # dos cubitos de hielo
            camara((-.26, -2.65 + .20 * u(0, 3), ALT + 1.34), (-.26, .0, ALT + 1.10), 48); oj = 9 * (1 if (t % 1.5) < .75 else -1); no.update(cab=(0, -4, 0), ojos=(-oj, 0), cejas=(1, -.4), parp=.02 if not 1.9 < t < 2.05 else 1, boca=.35); el.update(cab=(0, 4, 0), ojos=(oj, 0), cejas=(1, -.7), parp=.02 if not 2.3 < t < 2.45 else 1, boca=.3)
        elif pl == 'G':  # y siguen, ahorrando
            camara((.0, -3.9 + .35 * u(0, 3.4), ALT + 1.42), (.0, .1, ALT + 1.0), 53); no.update(cab=(0, -4, 0), cejas=(1, -.4), parp=.02, boca=.35); el.update(cab=(0, 4, 0), cejas=(1, -.7), parp=.02, boca=.3)
        else:            # todo para tu eléctrico
            camara((.0, -3.8 + .22 * u(0, 6), ALT + 1.42), (.0, .1, ALT + 1.0), 53); no.update(cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), -8, 0), giro=2, cejas=(.8, -.1), incl=.4 * ti); el.update(cab=(0, 8, 3 * ti), cejas=(1, -.6), boca=.2 * abs(ti))
        for o, x, y, z in ((BP, X0, -.10, .92), (BE, -.62, -.12, .84)): o.location = W(x, y, z); o.rotation_euler = (0, math.radians(1.5 if o is BP else -2), 0)
        P.pon(**no); E.pon(**el); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; d['hielo'] = [BP.matrix_world @ V((x, -.3, z)) for x in (-.95, .41) for z in (-.72, .72)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
