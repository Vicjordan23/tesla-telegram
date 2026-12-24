"""Reel de Chollesla (25/12): Papá Noel pulsa «Actualizar ahora» con cien casas por repartir. Uso: actualiza.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.5
LINEAS = [('elfo', 0, 1.7, 3.35), ('noel', 0, 1.95, 5.2), ('elfo', 2.08, 4.72, 7.3), ('noel', 2.68, 5.15, 10.15), ('elfo', 5.28, 5.85, 15.05), ('noel', 5.72, 7.26, 16.05), ('noel2', .02, 1.0, 18.05), ('reno', 4.97, 6.45, 19.75), ('noel', 8.92, 12.85, 21.75)]
PL = [('A', 0, 3.2), ('B', 3.2, 5.05), ('C', 5.05, 7.15), ('D', 7.15, 10.0), ('E', 10.0, 12.7), ('F', 12.7, 14.9), ('G', 14.9, 17.75), ('H', 17.75, 19.45), ('I', 19.45, 21.5), ('J', 21.5, 27.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.55, .03, .05), (.85, .02, .02), brilla=1.2); ENV = json.load(open(AQUI + '/bocas_actualiza.json'))
    K = tejado(); globals().update(vars(K))
    def gorra(r, z, w, y=.0): return fundir('acum', [((0, y, z), (w, w * .9, .045)), ((w * .45, y, z + .02), (w * .55, w * .6, .05)), ((-w * .4, y + .01, z + .015), (w * .6, w * .6, .045))], nie, r.c, .010, 5)
    AC = [gorra(P, .355, .13, .02), gorra(E, .335, .125, .01), gorra(R, .315, .10)] + [fundir('acumh', [((s_ * .16, .0, .425), (.10, .10, .05)), ((s_ * .20, -.02, .40), (.07, .09, .045))], nie, r.t, .012, 5) for r in (P, E, R) for s_ in (-1, 1)] + [fundir('acumt', [((-.86, y, 1.12), (.10, .10, .05)) for y in (-.3, -.1, .1, .3)] + [((.90, y, .90), (.09, .10, .05)) for y in (-.3, -.1, .1, .3)], nie, TR, .015, 5)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, br = (boca_de(ENV.get(k, []), T) for k in ('noel', 'elfo', 'reno'))
        for r in (P, E, R): ver(r.todo, True)
        ver(arbol(PA), pl != 'I')
        nev = pl in 'F' ; ver(AC, T >= 12.7 and T < 19.45); on = T < 1.55 or T >= 14.0
        for i, o in enumerate(CO): o.hide_render = False; p, q, v, f = cq[i]; o.location = (-2.6 + 5.2 * p + .12 * math.sin(T * 1.3 + 9 * f), -.9 + 3.6 * q, 3.0 * ((v - T * (.16 + .08 * f)) % 1))
        # avance de la actualización
        pr = 0 if T < 1.6 else min(4, 1 + int((T - 1.6) / 2.6)) if T < 12.7 else 99 if T < 13.95 else 100
        if T < 1.55: X1.data.body = 'Actualización disponible'; X2.data.body = 'v25.12'; X3.data.body = 'Novedades de Navidad'; X4.data.body = ''; pb = 0
        elif pr < 100: X1.data.body = 'Actualizando el trineo'; X2.data.body = f'{pr} %'; X3.data.body = 'Quedan 45 minutos' if pr < 99 else 'Queda 1 minuto'; X4.data.body = 'No se puede conducir'; pb = pr / 100
        else: X1.data.body = 'Actualización completa'; X2.data.body = '100 %'; X3.data.body = 'Novedad: claxon nuevo'; X4.data.body = ''; pb = 1
        BR.scale.x = max(.001, .40 * pb); BR.location = (-.20 + .20 * pb, -.017, -.030); emision(led, 6 if on else .05); LP.data.energy = 5 if T < 1.55 or T >= 14 else 3
        PA.location = (.76, -.02, 1.05); PA.rotation_euler = (math.radians(-8), 0, math.radians(-22))
        no = dict(loc=(-.16, .10, .08), giro=12, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(.41, -.09, .93), R=(-.38, -.24, .72), palma=((0, 0, -1), None), cierra=(.6, .3)); el = dict(loc=(-.60, -.72, 0), giro=20, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); re = dict(loc=(.92, .80, 0), giro=-14, boca=br, parp=max(.40, parpadeo(T, .7)), incl=1. * math.sin(T * 1.4 + 2), L=(1.13, .40, .76), R=(.79, .38, .80), palma=((-1, 0, 0), None))
        if pl == 'A':   # le da
            k = suave(t, .75, 1.35) * (1 - suave(t, 1.75, 2.1)); camara((.20, -2.75 + .20 * suave(t, 0, 3), 1.52), (.20, .3, 1.06), 50); no.update(cab=(8 * k, 22 - 10 * suave(t, 2.2, 2.5), 0), ojos=(8, -6), cejas=(.6 + .8 * suave(t, 1.7, 1.9), -.3), L=V((.41, -.09, .93)).lerp(V((.50, -.13, 1.05)), k), palma=((0, 0, -1), None), cierra=(.6 - .5 * k, .3), parp=.12); re.update(cab=(6, -26 * suave(t, 1.9, 2.3), 0)); ver(E.todo, False)
        elif pl == 'B':  # jefe, ¿qué ha tocado?
            s_ = salto(t, .0, .3); camara((-.24, -2.45 + .12 * suave(t, 0, 1.8), 1.40), (-.26, .3, 1.04), 50); el.update(loc=(-.60, -.72, -.9 * (1 - s_)), cab=(-12, 26, 0), cejas=(1.2, -.5), parp=0, L=(-.36, -.92, .74), R=(-.84, -.90, .74), palma=((0, -1, .3), (0, -1, .3)), cierra=(.1, .1)); no.update(cab=(8, -4 - 26 * suave(t, .9, 1.2), 0), cejas=(1.2, -.4), parp=.05, L=(.40, -.09, .92))
        elif pl == 'C':  # actualizar ahora
            camara((-.10, -1.25 + .10 * suave(t, 0, 2), 1.38), (-.13, .1, 1.22), 40); no.update(giro=6, cab=(3 + 4 * suave(t, .9, 1.2), -8 + 6 * math.sin(t * 2), 0), ojos=(-16 * suave(t, 1.7, 1.9), 0), cejas=(1.0, -.7), parp=.08); ver(E.todo, False)
        elif pl == 'D':  # ¿ahora? ¡quedan cien casas!
            camara((-.52, -2.05 + .12 * suave(t, 0, 2.6), 1.10), (-.52, -.5, .92), 44); v = suave(t, .9, 1.1); el.update(giro=8, cab=(-8, 10 * math.sin(t * 6), 4 * math.sin(t * 9)), cejas=(1.5, -.6), parp=0, L=(-.29, -.86, .74 + .26 * v + .04 * math.sin(t * 14)), R=(-.90, -.86, .74 + .26 * v - .04 * math.sin(t * 14)), palma=((0, -1, .1), (0, -1, .1)), cierra=(.05, .05)); no.update(cab=(10, -30, 0), cejas=(.5, -.4))
        elif pl == 'E':  # la pantalla
            PA.rotation_euler = (math.radians(-6), 0, math.radians(-10)); camara((.74, -1.36 + .10 * suave(t, 0, 2.7), 1.14), (.77, .0, 1.05), 40); no.update(loc=(-.04, .16, .08), giro=24, cab=(6, 22, 0), ojos=(8, -4), cejas=(.8, -.5), L=(.28, -.06, .86)); ver(E.todo, False); re.update(loc=(1.05, .9, 0))
            for o in CO: o.hide_render = o.location.y < -.1
        elif pl == 'F':  # 45 minutos después
            camara((.14, -3.15 + .10 * suave(t, 0, 2), 1.50), (.14, .3, 1.02), 50); d_ = T > 14.0; x_ = salto(t, 1.32, .25) if d_ else 0; no.update(giro=4, cab=(4 - 6 * x_, 0, 0), cejas=(-.4 + 1.5 * x_, .3 - .5 * x_), parp=.42 * (1 - x_), incl=0, L=(.08, -.26, .72)); el.update(giro=6, cab=(4 - 6 * x_, 16 * x_, 0), cejas=(-.4 + 1.6 * x_, 0), parp=.42 * (1 - x_), incl=0); re.update(giro=-6, cab=(16 * (1 - x_) - 2, -14 * x_, 8 * (1 - x_)), parp=1 - .55 * x_, incl=0)
        elif pl == 'G':  # ¿y qué trae? El claxon nuevo
            camara((-.20, -2.45 + .14 * suave(t, 0, 2.8), 1.40), (-.20, .2, 1.04), 50); i_ = suave(t, 2.35, 2.7); el.update(giro=26, cab=(-12, 24, 0), cejas=(1.1, 0), parp=.05); no.update(cab=(3 - 3 * i_, -22 * (1 - suave(t, .95, 1.2)) + 14 * i_, 0), cejas=(.9, .1), parp=.12, L=V((.40, -.09, .93)).lerp(V((.42, -.11, 1.02)), i_), palma=((0, 0, -1), None), cierra=(.15, .3))
        elif pl == 'H':  # ¡jo, jo, jo!
            k = suave(t, .16, .26) * (1 - suave(t, 1.25, 1.4)); vi = k * math.sin(t * 95); camara((.14, -3.05, 1.50), (.14 + .012 * vi, .3, 1.04 + .010 * math.sin(t * 80) * k), 52, 1.2 * vi); no.update(giro=8, cab=(0, 0, 0), cejas=(.9, .4), parp=.25, L=(.41, -.10, .94 - .02 * k), palma=((0, 0, -1), None), cierra=(.05, .3), boca=.1); el.update(giro=10, cab=(-6 * k, 10, 0), cejas=(1.5, -.6), parp=0, L=(-.42, -.82, .98), R=(-.78, -.82, .98), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.05, .05), boca=.5 * k); re.update(giro=-10, cab=(-4 + 3 * vi, 0, 3 * vi), cejas=(1.4 * k, 0), parp=.4 * (1 - k))
        elif pl == 'I':  # yo no me actualizo nunca
            s_ = suave(t, 1.75, 1.95) * .6; camara((1.0, -1.10 + .08 * suave(t, 0, 2), 1.36), (1.06, .5, 1.22), 42); re.update(loc=(1.06, .55, 0), giro=-2, cab=(-2, 4 * math.sin(t * 2), -5), cejas=(-.3, .6), parp=.46, L=(1.26, .16, .74)); tz = V((.90, .10, .84)); re['R'] = tz; ver(P.todo, False); ver(E.todo, False)
        else:            # todo para tu Tesla
            camara((.14, -3.15 + .18 * suave(t, 0, 5.5), 1.50), (.14, .3, 1.02), 50); no.update(giro=4, cab=(-2 + 3 * math.sin(t * 3) * (bn > .1), 0, 4 * math.sin(t * 2)), cejas=(.6, 0), parp=.14, R=(-.42, -.16, 1.04 + .03 * math.sin(t * 5)), L=(.41, -.09, .93), palma=((0, 0, -1), (0, -1, .1)), cierra=(.6, .15)); el.update(giro=10, cab=(-4, 4, 5 * math.sin(t * 2.5)), cejas=(.7, 0), L=(-.30, -.84, .72 + .24 * suave(t, .3, .6)), R=None, palma=((0, -1, .1), None), cierra=(.1, .2)); re.update(giro=-8, cab=(0, 8, -4))
        if pl in 'FHJ':
            dx = V((.20, 0, 0)); el['loc'] = tuple(V(el['loc']) + dx)
            for k_ in 'LR':
                if el.get(k_) is not None: el[k_] = V(el[k_]) + dx
        P.pon(**no); E.pon(**el); R.pon(**re); bpy.context.view_layer.update(); m = R.ma['R'].o.matrix_world; TZ.location = m @ V((0, .045, 0)) + V((0, -.075, -.03)); TZ.rotation_euler = (0, 0, 2.4); ver(arbol(TZ), pl not in 'BCDG'); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; d['trineo'] = [V((x, -.42, z)) for x in (-1.0, 1.15) for z in (0, 1.1)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
