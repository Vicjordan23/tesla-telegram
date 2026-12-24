"""Reel de Chollobrico (29/12): el pegamento que lo pega todo, también las manos. Uso: pegamento.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('elfoh', 0.02, 1.71, 0.4), ('noelh', 0, 0.75, 3.4), ('noelh', 1.79, 2.95, 4.25), ('noelh', 3.33, 3.96, 6.1), ('noelh', 4.73, 5.34, 7.1), ('elfoh', 2.48, 3.4, 8.7), ('noelh', 6.37, 7.12, 12.0), ('renoh', 0.08, 0.61, 15.0), ('renoh', 1.15, 2.5, 15.75), ('noelh', 7.89, 8.33, 17.9), ('noelh', 9.26, 10.04, 18.9), ('noelh', 10.74, 13.52, 20.4)]
PL = [('A', 0, 3.2), ('B', 3.2, 5.8), ('C', 5.8, 8.4), ('D', 8.4, 10.2), ('E', 10.2, 13.0), ('F', 13.0, 14.8), ('G', 14.8, 17.2), ('H', 17.2, 20.1), ('I', 20.1, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=.8); ENV = json.load(open(AQUI + '/bocas_pegamento.json')); bla, neg = K.bla, K.neg; caja('altos', (0, 2.47, 3.5), (7, .2, 1.1), K.pared, bis=0)
    # jarrón en dos trozos: la rotura hace dientes y encaja
    por = mat('porc', (.10, .24, .62), .16, coat=1); bl2 = mat('porcb', (.90, .90, .87), .16, coat=1); oro = mat('orj', (1, .62, .18), .22, me=1); perf = [(.001, 0), (.055, 0), (.062, .012), (.092, .06), (.112, .115), (.108, .165), (.080, .215), (.052, .250), (.046, .275), (.062, .305)]
    def trozo(n, arriba):
        e = vacio(n); den = [(float(np.interp(z, [q[1] for q in perf], [q[0] for q in perf])), z) for z in np.linspace(.0, .305, 40)]; ns = 72; vs = []; fs = []
        for i in range(ns + 1):
            a = 2 * math.pi * i / ns; ro = .150 + .022 * (abs((i * 11 / ns) % 1 - .5) * 2 - .5)
            for j in range(16): z = mez(ro, .305, j / 15) if arriba else mez(0, ro, j / 15); r_ = float(np.interp(z, [q[1] for q in den], [q[0] for q in den])); vs.append((r_ * math.cos(a), r_ * math.sin(a), z))
            if i: fs += [(16 * (i - 1) + j, 16 * i + j, 16 * i + j + 1, 16 * (i - 1) + j + 1) for j in range(15)]
        o = malla(n + 'm', vs, fs, por, e); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .008
        if arriba: aro(n + 'a', (0, 0, .305), .060, .007, oro, e); aro(n + 'a2', (0, 0, .215), .082, .005, bl2, e)
        else: aro(n + 'a', (0, 0, .012), .062, .006, oro, e); [esf(n + 'f', (.108 * math.cos(a), .108 * math.sin(a), .092), (.016, .016, .022), bl2, e, 12) for a in np.linspace(0, 6.28, 9)[:-1]]
        return e
    JA, JB = trozo('jarb', False), trozo('jara', True); go = mat('goma', (1, .74, .10), .12, sss=.2, coat=1); GT = vacio('goma', JA); [esf('gt', (.108 * math.cos(a), .108 * math.sin(a), .150 - .010 * (i % 3)), (.013, .013, .014 + .012 * (i % 3)), go, GT, 12) for i, a in enumerate(np.linspace(0, 6.28, 20)[:-1])]
    # tubo de pegamento
    TB = vacio('tubo'); caja('t1', (0, 0, 0), (.085, .034, .17), mat('tubam', (1, .62, .03), .3, coat=.6), TB, .014); cil('t2', (0, 0, .085), (0, 0, .115), .018, neg, TB); cil('t3', (0, 0, .115), (0, 0, .155), .009, mat('tubro', (.75, .03, .04), .4), TB, .003); ne = mat('tintat', (.03, .03, .035), .6); caja('t4', (0, -.0175, .0), (.078, .001, .10), bla, TB, 0); rotulo('PEGA', .024, (0, -.019, .030), TB, ne); rotulo('TODO', .024, (0, -.019, .004), TB, mat('tubrj', (.80, .04, .04), .5)); rotulo('en 3 segundos', .0095, (0, -.019, -.026), TB, ne)
    MG = [Tubo(f'hilo{i}', go, 14, 8) for i in range(4)]; luz('Lfre', 'AREA', (0, -2.6, 1.9), 46, (1, .84, .66), 1.5, (0, .5, .8))

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, br = (boca_de(ENV.get(k, []), T) for k in ('noelh', 'elfoh', 'renoh'))
        ver(P.todo + E.todo, True); ver(R.todo, pl in 'GHI'); ver(arbol(TB), pl == 'B'); pg = T >= 5.8; ver(arbol(GT), pg); ver([m.o for m in MG], False); ver(arbol(JA) + arbol(JB), True)
        no = dict(loc=(-.40, .10, 0), giro=14, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(-.20, -.24, .80), R=(-.62, -.20, .80)); el = dict(loc=(.42, .06, 0), giro=-16, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), L=(.56, -.27, .72), R=(.28, -.27, .72)); re = dict(loc=(.86, .20, 0), giro=-18, boca=br, parp=max(.36, parpadeo(T, .7)), incl=1.1 * math.sin(T * 1.4), L=(1.02, -.12, .84), R=(.66, -.14, .84)); jb = V((0, 0, 0)); jr = (0, 0, 0)

        def coge(c, tira=0., s_=.155):   # el jarrón entre las dos manos de Papá Noel
            c = V(c); no.update(L=c + V((s_, .06, .06 + tira)), R=c + V((-s_, .06, .06 - tira)), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.12, .12)); return c
        if pl == 'A':    # se ha roto el jarrón
            camara((.0, -2.95 + .22 * suave(t, 0, 3), 1.34), (.0, .2, .86), 52); el.update(L=(.64, -.27, .76), R=(.28, -.27, .58), palma=((-1, 0, 0), (0, 0, 1)), cierra=(.4, .15), cab=(5, -14, 5 * math.sin(t * 5)), cejas=(1.3, -.7), parp=.03); JA.location = (.30, -.34, .60); JB.location = (.54, -.36, .66); JB.rotation_euler = (.1, .5, .3); JA.rotation_euler = (0, -.15, 0); no.update(cab=(6, 20, 0), cejas=(.6, 0))
        else: JA.rotation_euler = JB.rotation_euler = (0, 0, 0)
        if pl == 'B':    # esto lo pega todo
            camara((-.28, -1.66 + .10 * suave(t, 0, 2.4), 1.28), (-.29, .1, 1.10), 43); k = suave(t, .1, .5); h = V((-.17, -.40, .80 + .17 * k)); no.update(giro=4, cab=(0, 6, 0), cejas=(.7, 0), parp=.20, L=h, palma=((-.5, -.2, 0), None), cierra=(.6, .3)); TB.location = h + V((-.035, -.045, .055)); TB.rotation_euler = (0, .06, .05); ver(E.todo + arbol(JA) + arbol(JB), False)
        elif pl == 'C':  # como nuevo
            camara((-.36, -1.72 + .10 * suave(t, 0, 2.4), 1.26), (-.37, .1, 1.08), 43); k = suave(t, .1, .55); c = coge((-.38, -.42, .74)); JA.location = c; jb = V((0, 0, .10 * (1 - k))); JB.location = c + jb; no.update(giro=3, cab=(10 * (1 - suave(t, .7, 1)), 0, 0), cejas=(.8, 0), parp=.22); ver(E.todo, False)
        elif pl == 'D':  # ¿y las manos?
            camara((.40, -1.50 + .05 * suave(t, 0, 1.8), 1.20), (.42, .1, 1.04), 42); el.update(giro=-8, cab=(4, -16, 6), cejas=(1.2, -.3), parp=.04, R=(.26, -.36, .92), palma=(None, (.2, 0, 1)), cierra=(.3, .5)); ver(P.todo + arbol(JA) + arbol(JB), False)
        elif pl == 'E':  # no se sueltan
            camara((-.36, -1.86 + .06 * suave(t, 0, 2.6), 1.24), (-.37, .1, 1.04), 44); q = suave(t, .25, .45) * (1 - suave(t, 1.55, 1.7)); w = math.sin(t * 17) * q; c = coge((-.38 + .035 * math.sin(t * 9) * q, -.42, .74 + .02 * w)); JA.location = JB.location = c; no['L'] = no['L'] + V((.022 * abs(w), 0, 0)); no['R'] = no['R'] - V((.022 * abs(w), 0, 0)); no.update(giro=3, cab=(12 * q, 10 * suave(t, 1.6, 1.75), 5 * w), ojos=(0, -10 * q), cejas=(-.6 * q + .3, .8 * q - .3), parp=.10 + .16 * q, incl=2 * w); ver(E.todo, t > 1.55); el.update(loc=(.38, .10, 0), cab=(0, -24, 0))
            for i, m in enumerate(MG): s_ = (1, 1, -1, -1)[i]; z = .05 + .03 * (i % 2); m.o.hide_render = q < .1; m.pon([c + V((s_ * .108, -.02, z)), c + V((s_ * .125, -.025, z - .012)), c + V((s_ * (.150 + .02 * abs(w)), -.01, z))], [.006, .0025, .006])
        elif pl in 'FGHI':  # el duende tira y se queda; luego el reno
            am = 1 if pl == 'F' else .55 if pl == 'G' and t < .3 else 0; w = math.sin(T * 11) * am; dx = .05 * w; c = coge((-.50 + dx * .6, -.42, .72)); JA.location = JB.location = c; no.update(loc=(-.50 + dx * .5, .10, 0), giro=6, lad=2.5 * w); an = V((-.30 + dx * .6, -.30, .87))
            el.update(loc=(.14 + dx, .06, 0), giro=-24, lad=5 * w + 4 * (pl == 'F'), L=an + V((.10, -.03, -.03)), R=an + V((.0, -.05, -.10)), palma=((-1, .3, 0), (-1, .3, 0)), cierra=(.5, .5))
            if pl == 'F': camara((-.10, -2.7, 1.32), (-.10, .2, .90), 50); no.update(cab=(0, 16, 3 * w), cejas=(-.3, .6), parp=.3); el.update(cab=(-4, -10, 5 * w), cejas=(-.5, 1), parp=.55)
            else:
                camara((.12, -3.28 + .16 * suave(T, 17.2, 26), 1.40), (.12, .2, .92), 52); u = suave(t, 0, .8) if pl == 'G' else 1; ag = suave(t, 1.55, 1.9) if pl == 'G' else 1; hh = V((.46, -.16, 1.00)); re.update(loc=(mez(1.55, .68, u), .14, 0), paso=t * 9 if pl == 'G' and t < .85 else None, giro=mez(-60, -20, u), L=V((.86, -.16, .82)).lerp(hh + V((-.10, -.06, -.20)), ag), R=V((.52, -.20, .82)).lerp(hh + V((-.18, -.04, -.12)), ag), palma=((-1, .3, 0), (-1, .3, 0)), cierra=(.4, .4))
                if pl == 'G': re.update(cab=(0, -14, 0), cejas=(.6, 0), parp=.30); el.update(cab=(0, 26 * u, 0), cejas=(.4, -.3), parp=.10); no.update(cab=(0, 24 * u, 0), cejas=(.6, -.2)); re['L'] = re['L'] + V(((1 - u) * .8, 0, 0)); re['R'] = re['R'] + V(((1 - u) * .8, 0, 0))
                elif pl == 'H':
                    q = suave(t, .1, .2) * (1 - suave(t, .62, .75)); w = math.sin(t * 24) * q; no.update(cab=(3, 3, 3 * w), cejas=(-.4, .4), parp=.36, lad=2 * w); el.update(cab=(3, 20, -5 * w), cejas=(1.2, -.9), parp=.05, lad=3 * w); re.update(cab=(2, 10, 4 * w), cejas=(.2, .4), parp=.42, lad=3 * w)
                else: no.update(cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 2, 0), cejas=(.5, 0)); el.update(cab=(2, 18, 4 * math.sin(t * 2.4)), cejas=(1.0, -.8)); re.update(cab=(0, 10 + 5 * math.sin(t * 1.4), 0), parp=.42)
        P.pon(**no); E.pon(**el); R.pon(**re); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['jarron'] = [JA.matrix_world @ V((x, -.1, z)) for x in (-.12, .12) for z in (0, .31)]; d['manos'] = [JA.matrix_world @ V((x, -.1, z)) for x in (-.24, .24) for z in (-.02, .16)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
