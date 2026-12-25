"""Reel de Chollesla (6/1): abre con el móvil, y el móvil al 1 %. Uso: movil.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelv', 0.47, 2.7, 0.5), ('renom', 0.0, 0.94, 7.8), ('noelv', 2.84, 3.42, 9.9), ('renom', 1.5, 2.31, 16.7), ('noelq', 12.2, 15.43, 20.5)]
PL = [('A', 0, 3.2), ('B', 3.2, 5.6), ('C', 5.6, 7.4), ('D', 7.4, 9.4), ('E', 9.4, 12.0), ('F', 12.0, 16.0), ('G', 16.0, 20.2), ('H', 20.2, 26.5)]
OFF = 4.7
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=2); ENV = json.load(open(AQUI + '/bocas_movil.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); PA.parent = TR; VO.parent = TR; ver(arbol(TZ), False); TR.location = (.62, .62, 0)
    # cúpula de cristal cerrada, con marco y luz de cerradura; dentro, la tarjeta y un cargador
    cr = velo(mat('cupula', (.55, .75, .95), .04, coat=1), .20); CU = vacio('cupula', TR); esf('cu', (-.02, 0, .66), (.92, .46, .78), cr, CU, 56); aro('cu2', (0, 0, 0), 1, .022, neg, CU, seg=80); o = CU.children[-1]; o.scale = (.90, .45, 1); o.location = (-.02, 0, .74); lk = mat('cerr', (1, .10, .05), .4, em=8); esf('lk', (.02, -.475, .80), (.030, .014, .030), lk, CU, 18)
    TJ = caja('tarj', (-.30, -.20, .60), (.17, .012, .11), mat('tarjm', (.94, .94, .95), .25, coat=.8, em=.9), TR, .006); TJ.rotation_euler = (math.radians(-14), 0, .1); rotulo('LLAVE', .040, (0, -.010, -.004), TJ, neg)
    TB = vacio('movil'); caja('m1', (0, 0, 0), (.13, .014, .25), neg, TB, .014); pm = mat('pmov', (.02, .05, .11), .2, em=1); caja('m2', (0, -.008, 0), (.118, .001, .232), pm, TB, .006); G1 = [rotulo('ABRIR', .030, (0, -.0105, .010), TB, tw), aro('g1', (0, -.010, .010), .046, .003, ta, TB, (math.pi / 2, 0, 0), 40), rotulo('Trineo', .017, (0, -.0105, .085), TB, tw), rotulo('1 %', .017, (.036, -.0105, .105), TB, tr)]; G2 = [caja('b1', c, s, tr, TB, 0) for c, s in (((0, -.010, .024), (.066, .001, .003)), ((0, -.010, -.010), (.066, .001, .003)), ((-.033, -.010, .007), (.003, .001, .034)), ((.033, -.010, .007), (.003, .001, .034)), ((.038, -.010, .007), (.006, .001, .014)), ((-.026, -.010, .007), (.007, .001, .024)))]
    GN = [gorra(P, .30, .13, -.02), gorra(P, .46, .10)]; GR = [gorra(R, .30, .12, -.02), esf('acr', (0, -.26, .115), (.05, .05, .028), nie, R.c, 16)]; GH = [fundir('hom', [((x, 0, .47), (.10, .11, .035)) for x in (-.17, .17)], nie, q.t, .012, 4) for q in (P, R)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, br = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelv', 'noelq'), ('renom',))); u = lambda x, y: suave(t, x, y)
        nieva(T, -9 if pl in 'AFGH' else -.4); emision(led, 2); X1.data.body = 'Trineo'; X2.data.body = 'CERRADO'; X2.data.size = .066; X3.data.body = ''; X4.data.body = ''; ver([BR, bpy.data.objects['ba0']], False); PA.location = (.46, -.02, 1.0); LP.data.energy = 0; emision(lk, 8 if (T % .8) < .5 else 2); on = T < OFF; ver(G1, on); ver(G2, not on and T < 9.4 and (T % .7) < .5); emision(pm, 1 if on else .02); ver(P.todo + R.todo + arbol(TB), True); ver(G1, on); ver(G2, not on and (T % .7) < .5 and T < 9.4); ni = pl in 'FGH'; ver(GN + GR + GH, ni); k = {'F': .35 + .65 * u(0, 3.6)}.get(pl, 1)
        for o in GN + GR + GH: o.scale = (.8 + .2 * k, .8 + .2 * k, .3 + .7 * k)
        no = dict(loc=(-.42, -.30, 0), giro=18, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); re = dict(loc=(.86, -.40, 0), giro=-24, boca=br, parp=.42, incl=1.0 * math.sin(T * 1.4)); h = V((-.12, -.62, .98))
        if pl == 'A':    # ¿llaves? abre con el móvil
            camara((.14, -3.35 + .18 * u(0, 3), 1.38), (.14, .1, 1.02), 53); no.update(L=h + V((0, 0, .04 * math.sin(t * 4))), palma=((-1, .2, 0), None), cierra=(.5, .3), cab=(-3, 16, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.9, -.1), parp=.24); re.update(cab=(0, -14, 0), cejas=(-.1, .5))
        elif pl == 'B':  # 1 %… y se apaga
            h = V((-.10, -.78, 1.10)); camara((-.12, -1.42 + .06 * u(0, 2), 1.24), (-.14, -.6, 1.20), 38); ver(R.todo, False); no.update(loc=(-.50, .10, 0), L=h, palma=((-1, .2, 0), None), cierra=(.5, .3), cab=(6, 20, 0), cejas=(.6, 0) if on else (1.2, -.6), parp=.1)
        elif pl == 'C':  # sonrisa congelada
            camara((-.40, -1.98 + .16 * u(.3, 1.8), 1.42), (-.40, -.1, 1.22), 45); ver(R.todo, False); no.update(giro=8, L=V((-.16, -.62, .92)), palma=((-1, .2, 0), None), cierra=(.5, .3), cab=(0, 0, 0), incl=0, ojos=(12 * u(.5, .7) - 24 * u(1.0, 1.2), 0), cejas=(1.1, -.3), parp=.04, boca=.18); h = V((-.16, -.62, .92))
        elif pl == 'D':  # ¿y la tarjeta?
            camara((.74, -2.15 + .1 * u(0, 2), 1.42), (.74, -.1, 1.22), 47); ver(P.todo, False); ver(arbol(TB), False); re.update(giro=-10, cab=(-2, -12, 4 * math.sin(t * 5) * (br > .1)), cejas=(.4, .3), L=(1.02, -.72, .98), palma=((0, -.4, 1), None), cierra=(.2, .3))
        elif pl == 'E':  # dentro
            camara((.10, -2.75 + .9 * u(1.0, 2.4), mez(1.36, 1.02, u(1.0, 2.4))), (mez(.06, .30, u(1.0, 2.4)), .3, mez(1.0, .66, u(1.0, 2.4))), 50); q = u(1.0, 1.3); ver(R.todo, False); ver(arbol(TB), False); no.update(loc=(-.52, -.18, 0), giro=40, cab=(6, 18, 0), cejas=(.4, -.7), parp=.3, L=(-.18, -.36, .92), palma=((0, -.2, -1), None), cierra=(.3, .3)); ver(P.todo, q < .5)
        elif pl == 'F':  # nieva encima; él sigue dándole al botón
            camara((.18, -3.25 + .2 * u(0, 3.8), 1.38), (.18, .1, 1.02), 53); no.update(L=h, R=(-.26, -.60, 1.02 - .03 * (math.sin(T * 14) > 0) * (t < 2.2)), palma=((-1, .2, 0), (1, .3, 0)), cierra=(.5, .55), cab=(12, 14, 0), ojos=(0, -6), cejas=(-.4, .6), parp=.34); re.update(cab=(4, 0, 0), cejas=(-.4, .4), parp=.5, L=(1.02, -.64, .74), R=(.72, -.64, .74), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.6, .6))
        elif pl == 'G':  # muy moderno
            camara((.38, -2.95 + .25 * u(0, 4), 1.38), (.38, .0, 1.06), 51); re.update(loc=(.78, -.40, 0), giro=-30, cab=(0, -14 * u(.2, .5) + 22 * u(2.0, 2.4), 4 * math.sin(t * 5) * (br > .1)), cejas=(.4, .2), parp=.44); no.update(loc=(-.02, -.30, 0), giro=20, cab=(4, 10 - 22 * u(2.0, 2.3), 0), cejas=(-.5, -.3), parp=.42, L=V((.26, -.62, .94)), palma=((-1, .2, 0), None), cierra=(.5, .3)); h = V((.26, -.62, .94))
        else:            # todo para tu Tesla
            camara((.14, -3.45 + .20 * u(0, 6), 1.40), (.14, .1, 1.02), 53); no.update(giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, 0), R=(-.72, -.62, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); re.update(cab=(2, 0, 4 * math.sin(t * 2.4)), cejas=(-.2, .6)); ver(arbol(TB), False)
        TB.location = h + V((-.03, -.045, .09)); TB.rotation_euler = (math.radians(-6), 0, math.radians(-6 if pl != 'B' else -2)); P.pon(**no); R.pon(**re); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('reno', R)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['tarj'] = [TJ.matrix_world @ V((x, 0, z)) for x in (-.1, .1) for z in (-.07, .07)]; d['movil'] = [TB.matrix_world @ V((x, 0, z)) for x in (-.075, .075) for z in (-.14, .14)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
