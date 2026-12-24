"""Reel de Chollesla (28/12, Inocentes): el freno del trineo ahora va por suscripción. Uso: freno.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.0
LINEAS = [('elfoe', 0, 3.34, 0.1), ('noele', 6.92, 7.86, 5.5), ('elfoe', 3.64, 5.22, 6.9), ('noele', 8.82, 9.24, 10.8), ('noele', 10.0, 10.66, 11.5), ('renof', 8.82, 9.86, 13.3), ('noele', 11.6, 14.28, 19.7)]
PL = [('A', 0, 3.4), ('B', 3.4, 6.6), ('C', 6.6, 8.6), ('D', 8.6, 10.6), ('E', 10.6, 13.0), ('F', 13.0, 15.2), ('G', 15.2, 17.2), ('H', 17.2, 19.4), ('I', 19.4, 26.0)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.55, .03, .05), (.80, .02, .02), brilla=.8); ENV = json.load(open(AQUI + '/bocas_freno.json')); K = tejado(); globals().update(vars(K)); ba0 = bpy.data.objects['ba0']; ver([BR, ba0], False); MO = monigote(P.t)
    # lista de precios en la pantalla y cartel de broma
    LI_ = [(rotulo(a, .027, (-.19, -.018, .045 - .052 * i), PA, tw, ancho='LEFT'), rotulo(b, .027, (.19, -.018, .045 - .052 * i), PA, mat('precio', (1, .72, .15), .5, em=3), ancho='RIGHT')) for i, (a, b) in enumerate((('Volante', '4,99 €/mes'), ('Cascabeles', '2,99 €/mes'), ('Freno', '9,99 €/mes')))]
    MZ = caja('marcaf', (0, -.0155, -.059), (.44, .001, .046), mat('marcaf', (.75, .04, .05), .5, em=1.2), PA, 0)
    # cartera con telaraña y billete
    CA = vacio('cartera'); cu = mat('cuero', (.13, .05, .02), .55, bump=.4, esc=60); [setattr(caja('ct', (0, y, .05), (.20, .010, .11), cu, CA, .004), 'rotation_euler', (a, 0, 0)) for y, a in ((-.012, .14), (.012, -.14))]; BI = caja('bill', (0, 0, .10), (.15, .002, .08), mat('bille', (.35, .55, .30), .8), CA, .001); po = mat('polilla', (.62, .56, .48), .9)
    PO = vacio('poli'); esf('pc', (0, 0, 0), (.007, .016, .007), po, PO, 10); AL = [esf('pa', (s_ * .018, 0, 0), (.017, .012, .002), po, PO, 12) for s_ in (-1, 1)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, br = (boca_de(ENV.get(k, []), T) for k in ('noele', 'elfoe', 'renof')); bro = T >= 13.0
        nieva(T, None if pl in 'AFGI' else -.1); emision(led, 6); X1.data.size = .034; X1.data.body = 'SUSCRIPCIÓN' if not bro else ''; X2.data.body = '' if not bro else 'INOCENTE'; X2.data.size = .072; X3.data.body = '' if not bro else 'Feliz 28 de diciembre'; X4.data.body = ''; [ver(q, not bro) for q in LI_]; ver([MZ], not bro and T > 5.3 and (T * 3) % 1 < .7)
        LP.data.energy = 1.2; PA.location = (.74, -.12, 1.0); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14)); ver(P.todo + E.todo + R.todo, True); ver(arbol(MO), T >= 13.0); ver(arbol(CA) + arbol(PO), False)
        re = dict(loc=(-.04, .12, .14), giro=6, boca=br, parp=max(.42, parpadeo(T, .7)), incl=1.1 * math.sin(T * 1.4), L=(.18, -.14, .80), R=(-.26, -.14, .80), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.5, .5)); el = dict(loc=(.27, .12, .20), giro=-14, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(.44, -.14, .84), R=(.16, -.14, .84)); no = dict(loc=(-.52, -.64, 0), giro=20, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(-.26, -.90, .80), R=(-.70, -.94, .80))
        if pl == 'A':    # el trineo ahora va por suscripción
            camara((-.06, -3.55 + .22 * suave(t, 0, 3.4), 1.44), (-.06, .2, 1.0), 53); g_ = suave(t, 1.5, 1.8); el.update(cab=(0, -22, 4 * math.sin(t * 5)), cejas=(1.0, -.3), R=(.08, -.22, .98), palma=(None, (0, -1, 0)), cierra=(.3, .1)); no.update(cab=(0, 10 + 14 * g_, 0), cejas=(.2 + .7 * g_, 0)); re.update(cab=(0, 14, 0))
        elif pl == 'B':  # la lista de precios. ¿El freno también?
            if t < 1.9: camara((.50, -1.64 + .16 * suave(t, .9, 1.7), 1.10), (.735, -.12, mez(1.0, .97, suave(t, .9, 1.7))), 32); ver(P.todo, False)
            else: camara((-.48, -2.0, 1.44), (-.50, -.4, 1.26), 41); no.update(loc=(-.50, -.62, 0), giro=10, cab=(2, 24, 0), ojos=(8, 0), cejas=(1.2, -.4), parp=.06)
        elif pl == 'C':  # el freno es prémium
            camara((.26, -1.55 + .06 * suave(t, 0, 2), 1.22), (.28, .1, 1.10), 41); ver(P.todo, False); no.update(loc=(-1.2, -.7, 0)); el.update(giro=-6, cab=(-3, -8, 6), cejas=(.9, 0), parp=.32, L=(.46, -.16, .86), palma=((0, -.2, 1), None))
        elif pl == 'D':  # el reno mira a cámara y se aguanta la risa
            camara((-.04, -1.50 + .10 * suave(t, 0, 2), 1.52), (-.04, .1, 1.42), 42); ver(P.todo, False); q = suave(t, .7, .9); tb = math.sin(T * 40) * suave(t, 1.0, 1.4); re.update(cab=(.8 * tb, -20 * (1 - q), .8 * tb), ojos=(-10 * (1 - q), 0), cejas=(.5 * q, .2), parp=.46 - .2 * q)
        elif pl == 'E':  # vale. ¿Cuánto es?
            camara((-.42, -2.0 + .08 * suave(t, 0, 2.4), 1.40), (-.44, -.4, 1.18), 43); k = suave(t, .1, .6); no.update(loc=(-.46, -.60, 0), giro=6, cab=(16 * (1 - suave(t, 1.0, 1.2)), 14 * suave(t, 1.0, 1.2), 0), ojos=(0, -10 * (1 - suave(t, 1.0, 1.2))), cejas=(-.4, .3), parp=.30, L=(-.26, -.90, .86 + .10 * k), R=(-.62, -.90, .86 + .10 * k), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.5, .5)); CA.location = (-.44, -.955, .90 + .10 * k); ver(arbol(CA) + arbol(PO), True); ver([BI], False); z_ = suave(t, .7, 2.3); PO.location = (-.44 + .10 * math.sin(t * 6) * z_, -.98, 1.04 + .52 * z_); [setattr(o, 'rotation_euler', (0, s_ * .9 * math.sin(T * 45), 0)) for s_, o in zip((-1, 1), AL)]
        elif pl == 'F':  # Inocente
            camara((.02, -2.95 + .12 * suave(t, 0, 2.2), 1.46), (.02, .1, 1.12), 50); k_ = salto(t, .1, .3); re.update(cab=(-8 * k_, -14, 5 * math.sin(t * 9)), cejas=(1.0, -.2), parp=.20); el.update(cab=(-8, -14, 7 * math.sin(t * 9 + 1)), cejas=(1.2, -.4), L=(.52, -.10, 1.18 + .05 * math.sin(t * 14)), R=(.10, -.14, 1.18 - .05 * math.sin(t * 14)), palma=((0, -1, 0), (0, -1, 0)), cierra=(.05, .05)); no.update(cab=(0, 24, 0), cejas=(1.2, -.4), parp=.04)
        elif pl == 'G':  # el monigote en la espalda
            g_ = suave(t, .1, .7); camara((-.30, -3.0, 1.42), (-.30, .1, 1.04), 46); no.update(loc=(-.42, -.66, 0), giro=20 + 160 * g_, L=None, R=None); w = math.sin(t * 9); el.update(cab=(-6, -14, 6 * w), parp=.5, cejas=(1, 0)); re.update(cab=(-6, -14, 5 * w), parp=.6, cejas=(.8, 0))
        elif pl == 'H':  # cara de Papá Noel
            camara((-.48, -1.95 + .10 * suave(t, 0, 2), 1.44), (-.50, -.4, 1.28), 40); no.update(loc=(-.50, -.62, 0), giro=6, cab=(3, 4, 0), cejas=(-.4, .8), parp=.38); w = math.sin(t * 9); re.update(cab=(-6, -10, 5 * w), parp=.6)
        else:            # todo para tu Tesla
            camara((-.06, -3.58 + .18 * suave(t, 0, 5.5), 1.44), (-.06, .2, 1.0), 53); w = math.sin(t * 2.4); no.update(loc=(-.52, -.66, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, 0), L=(-.24, -.96, .98 + .03 * math.sin(t * 5)), R=(-.72, -.94, .80), palma=((0, -1, .1), None), cierra=(.15, .3)); el.update(cab=(0, -8, 5 * w), cejas=(.6, 0)); re.update(cab=(0, 0, 4 * w))
        P.pon(**no); E.pon(**el); R.pon(**re); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; d['frenof'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.23, .23) for z in (-.085, -.033)]; d['moni'] = [MO.matrix_world @ V((x, .01, z)) for x in (-.14, .14) for z in (-.15, .25)]; d['cart'] = [CA.matrix_world @ V((x, 0, z)) for x in (-.1, .1) for z in (0, .12)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
