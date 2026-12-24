"""Reel de Chollesla (27/12): el trineo en modo perro es el sitio más calentito del tejado. Uso: perro.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.0
LINEAS = [('noeld', 0, 2.0, 0.4), ('renoe', 0, 0.48, 4.2), ('elfod', 0, 1.36, 6.0), ('elfod', 1.74, 2.42, 8.1), ('pavod', 0, 1.05, 10.0), ('noeld', 2.46, 3.44, 16.0), ('renoe', 0.86, 1.8, 17.9), ('noele', 11.6, 14.28, 20.0)]
PL = [('A', 0, 3.6), ('B', 3.6, 5.4), ('C', 5.4, 7.9), ('D', 7.9, 11.0), ('E', 11.0, 13.6), ('F', 13.6, 15.6), ('G', 15.6, 17.6), ('H', 17.6, 19.4), ('I', 19.4, 26.0)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.55, .03, .05), (.80, .02, .02), brilla=.8); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_perro.json')); K = tejado(); globals().update(vars(K)); ba0 = bpy.data.objects['ba0']
    # cúpula de cristal que cierra el trineo, manta y taza
    cri = mat('cupula', (.25, .38, .55), .05, coat=1); cri.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .035; CU = torno('cup', [(1.0 * math.cos(a), math.sin(a)) for a in np.linspace(0, math.pi / 2, 14)], cri, TR, 64); CU.location = (-.02, 0, .72); CU.scale = (.98, .46, 1.02); aro_ = Tubo('cupa', oro, 60, 8); aro_.o.parent = TR; aro_.pon([(-.02 + .98 * math.cos(a), -.46 * math.sin(a), .72 + .02 * math.sin(a)) for a in np.linspace(0, math.pi, 24)], [.012])
    man = mat('manta', (.10, .30, .55), .95, sheen=.9, bump=.6, esc=70); fundir('man', [((-.75 + .13 * i, -.05, .60 + .02 * math.sin(i * 1.7)), (.13, .30, .12)) for i in range(11)], man, TR, .025, 6)
    HI = [gorra(P, .355, .14, .02)] + [fundir('acumh', [((s_ * .16, .0, .425), (.10, .10, .05)), ((s_ * .20, -.02, .40), (.07, .09, .045))], nie, P.t, .012, 5) for s_ in (-1, 1)]
    LC = luz('Lcab', 'POINT', (-.05, -.10, 1.45), 0, (1, .72, .42), .25)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, bn2, be, br, bp = (boca_de(ENV.get(k, []), T) for k in ('noeld', 'noele', 'elfod', 'renoe', 'pavod')); bn = max(bn, bn2)
        on = T >= 3.0; ce = pl not in 'A' or T > 2.9; nieva(T, None if pl in 'AFHI' else -.1); ver([CU, aro_.o], ce); LC.data.energy = 5 * on; emision(led, 6)
        X1.data.body = 'MODO PERRO'; X1.data.size = .046; X2.data.body = '21 ºC' if on else '-6 ºC'; X3.data.body = 'Mi humano vuelve enseguida.' if on else 'Activando…'; X3.data.size = .0235; X4.data.body = 'COMPLETO' if T >= 17.6 else ''; X4.data.size = .040; ver([BR, ba0], False)
        PA.location = (.60, -.10, .98); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14)); VO.location = (.42, -.02, .62)
        ver(P.todo, pl in 'AFGHI'); ver(HI, pl in 'FGHI'); ver(E.todo, pl in 'CDEFHI'); ver(A.todo, pl in 'DEFHI'); ver(R.todo, True); ver(arbol(A.di), False)
        re = dict(loc=(-.10, .10, .14), giro=4, boca=br, parp=max(.44, parpadeo(T, .7)), incl=1. * math.sin(T * 1.4), L=(.14, -.14, .80), R=(-.32, -.14, .80), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.5, .5)); el = dict(loc=(-.52, .12, .16), giro=10, boca=be, parp=max(.10, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(-.36, -.14, .80), R=(-.68, -.12, .80)); av = dict(loc=(.34, .16, .62), giro=-10, boca=bp, parp=max(.14, parpadeo(T, .3)), incl=1.2 * math.sin(T * 2), cola=.12, cejas=(-.3, .1)); no = dict(loc=(-.62, -.62, 0), giro=40, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(-.36, -.80, .82), R=(-.74, -.92, .74))
        if pl == 'A':   # vuelvo enseguida, te dejo en modo perro
            camara((.02, -3.55 + .25 * suave(t, 0, 3.6), 1.44), (.02, .2, 1.0), 52); k = suave(t, 2.5, 2.85) * (1 - suave(t, 3.1, 3.4)); no.update(loc=(-.36, -.62, 0), giro=52, cab=(2 + 3 * math.sin(t * 5) * (bn > .1), 8, 0), cejas=(.5, 0), L=V((-.06, -.62, .86)).lerp(V((.30, -.30, 1.00)), k), R=(-.44, -.94, .76), palma=((0, -.4, 1), None), cierra=(.15 + .3 * k, .3)); re.update(cab=(4, -14, 0), cejas=(.6, 0), parp=.26)
        elif pl == 'B':  # ¿perro?
            camara((-.08, -1.52 + .10 * suave(t, 0, 1.8), 1.50), (-.10, .1, 1.41), 42); q = suave(t, .6, .8); re.update(cab=(0, 18 * (1 - q), 0), ojos=(12 * (1 - q), 0), cejas=(1.0 * (1 - q) - .1, .2 + .3 * q), parp=.20 + .24 * q)
        elif pl == 'C':  # el elfo asoma: ¡anda, 21 grados!
            s_ = salto(t, .1, .3); camara((.18, -2.85 + .12 * suave(t, 0, 2.5), 1.34), (.18, .1, 1.02), 46); el.update(loc=(.22, -.72, -.55 * (1 - s_)), giro=26, cab=(-2, 38, 0), cejas=(1.3, -.4), parp=.03, L=(.46, -.82, .80), R=(.04, -1.0, .76)); re.update(cab=(8, 22, 0), ojos=(8, -8), cejas=(-.2, .4))
        elif pl == 'D':  # ¿queda sitio? … ¿cabe un pavo?
            q = salto(T, TPV, .3); camara((-.04, -2.80 + .20 * suave(t, 0, 3), 1.42), (-.04, .1, 1.10), 50); el.update(cab=(0, 26 * (T > TPV) + 20, 5 * math.sin(t * 4)), cejas=(.8, 0), L=(-.36, -.16, .86)); re.update(cab=(0, -26 if T < TPV else 26, 0), ojos=(-8 if T < TPV else 8, 0), cejas=(.5, .3), parp=.34); av.update(loc=(.36, .16, .62 - .72 * (1 - q)), cab=(0, 14, 6 * math.sin(t * 5)), cejas=(-.3, -.2)); ver(A.todo, T > TPV - .02); ver(arbol(A.di), False)
        elif pl == 'E':  # tan a gusto
            w = math.sin(t * 2.6); camara((-.04, -2.70 + .10 * suave(t, 0, 2.6), 1.42), (-.04, .1, 1.14), 50); el.update(cab=(-4, 0, 9 * w), parp=1, cejas=(.6, .2)); re.update(cab=(-4, 0, 9 * w), parp=1, cejas=(.4, .2)); av.update(cab=(-4, 0, 9 * w), parp=1, cejas=(-.5, .2))
        elif pl == 'F':  # vuelve Papá Noel hecho un carámbano
            u = suave(t, 0, 1.1); camara((-.06, -3.45, 1.44), (-.06, .2, 1.02), 52); no.update(loc=(mez(-1.35, -.52, u), -.66, 0), giro=76 - 20 * suave(t, 1.1, 1.4), paso=t * 9 if t < 1.1 else None, cab=(4, 10, 3 * math.sin(T * 50)), cejas=(1.0 * suave(t, 1.2, 1.5), -.3), parp=.2, L=(mez(-1.35, -.52, u) + .24, -.86, .92), R=(mez(-1.35, -.52, u) + .0, -1.02, .92), palma=((0, 0, 1), (0, 0, 1)), cierra=(.6, .6)); g_ = suave(t, 1.2, 1.5); el.update(cab=(0, -30 * g_, 0), parp=.1, cejas=(1, 0)); re.update(cab=(4, -30 * g_, 0)); av.update(cab=(0, -34 * g_, 0), cejas=(-.3, 0))
        elif pl == 'G':  # ¿y yo?
            camara((-.40, -1.98 + .10 * suave(t, 0, 2), 1.42), (-.44, -.5, 1.28), 40); no.update(loc=(-.52, -.66, 0), giro=20, cab=(5, 22, 2.5 * math.sin(T * 50)), ojos=(6, 0), cejas=(1.3, -.8), parp=.08, L=(-.30, -.92, .84), R=(-.68, -.94, .84), palma=((0, 0, 1), (0, 0, 1)), cierra=(.6, .6)); ver(E.todo, True); ver(A.todo, True); ver(arbol(A.di), False)
        elif pl == 'H':  # completo
            camara((.18, -1.95 + .10 * suave(t, 0, 2), 1.36), (.18, .1, 1.16), 46); ver(P.todo + HI, False); el.update(cab=(0, -26, 0), cejas=(1.0, -.4), parp=.05); re.update(cab=(-3, -20 + 20 * suave(t, .9, 1.1), 0), ojos=(-6, 0), cejas=(-.3, .6), parp=.46); av.update(cab=(0, -30, 0), cejas=(-.2, -.4), parp=.06)
        else:            # todo para tu Tesla
            camara((-.04, -3.55 + .18 * suave(t, 0, 5.5), 1.44), (-.04, .2, 1.0), 53); w = math.sin(t * 2.4); no.update(loc=(-.50, -.68, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 2.5 * math.sin(T * 45)), cejas=(.6, -.2), parp=.14, L=(-.22, -.96, .98 + .03 * math.sin(t * 5)), R=(-.70, -.96, .90), palma=((0, -1, .1), (0, 0, 1)), cierra=(.15, .6)); el.update(loc=(-.56, .22, .20), cab=(-4, 0, 8 * w), parp=.6, cejas=(.6, .2)); re.update(cab=(-4, 0, 8 * w), parp=.6, cejas=(.3, .2)); av.update(cab=(-4, 0, 8 * w), parp=.6, cejas=(-.4, .2))
        P.pon(**no); E.pon(**el); R.pon(**re); A.pon(**av); return pl

    TPV = 9.7

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; d['cup'] = [V((x, -.3, z)) for x in (-.80, .80) for z in (.72, 1.72)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
