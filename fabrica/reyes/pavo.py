"""Reel de Recetas (25/12): el pavo se hace pasar por reno para no ser la comida. Uso: pavo.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 25.0
LINEAS = [('noel', 13.52, 14.68, 3.15), ('pavo', 0, .66, 4.85), ('pavo', .72, 2.28, 5.75), ('noel', 15.0, 15.85, 7.75), ('pavo', 2.36, 3.42, 9.35), ('noel', 16.62, 17.08, 11.15), ('pavo', 4.08, 7.0, 12.25), ('noel', 17.5, 18.12, 15.35), ('pavo', 7.0, 9.45, 16.1), ('noel', 18.78, 19.68, 19.55), ('pavo', 9.64, 11.36, 21.05)]
PL = [('A', 0, 3.0), ('B', 3.0, 4.6), ('C', 4.6, 7.55), ('D', 7.55, 10.75), ('E', 10.75, 12.05), ('F', 12.05, 15.25), ('G', 15.25, 18.6), ('H', 18.6, 20.7), ('I', 20.7, 25.0)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from cocina import cocina
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = cocina(); Z = K.Z; P = papa_noel(); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_pavo.json')); bla, dor = K.bla, K.dor
    for o in arbol(K.plato) + arbol(K.tup) + [K.nota]: o.hide_render = True
    for o in N.C.objects:
        if o.name.startswith('vaso'): o.hide_render = True
    K.ltu.data.energy = 0
    # platos: croquetas, patatas y gambones
    def plato(n): e = vacio(n); torno('pl', [(.001, .006), (.10, .006), (.155, .028), (.16, .031), (.15, .022), (.09, .0), (.001, .0)], bla, e, 40); return e
    rn = np.random.default_rng(4); P1, P2, P3 = plato('p1'), plato('p2'), plato('p3')
    for i in range(11): a = i * 2.4; r = .036 * math.sqrt(i % 7); o = esf('cr', (r * math.cos(a), r * math.sin(a), .032 + .034 * (i // 7)), (.027, .044, .026), dor, P1, 20); o.rotation_euler.z = a * 1.7
    pt = mat('patata', (.90, .55, .11), .5, bump=.4, esc=60, sss=.1)
    for i in range(34): o = caja('pa', (rn.uniform(-.06, .06), rn.uniform(-.05, .05), .025 + .0025 * i), (.105, .017, .017), pt, P2, .003, rn.uniform(0, 180)); o.rotation_euler.y = rn.uniform(-.35, .35)
    gb = mat('gamba', (.92, .24, .12), .3, coat=.6, sss=.15); gc = mat('gambac', (.95, .55, .38), .4, coat=.4)
    for i in range(6):
        e = vacio('gam', P3, ((i - 2.5) * .040, .0, .035)); e.rotation_euler = (0, 0, .25 * (-1) ** i)
        for j in range(7): u = j / 6; an = math.radians(200 * u - 10); esf('g1', (0, .060 * math.cos(an), .045 * math.sin(an) + .01), (.020 * (1 - .5 * u), .019, .021 * (1 - .5 * u)), gb if j % 2 == 0 else gc, e, 12)
        [cil('g2', (0, .06, .0), (s_ * .02, .14, .05), .0016, gb, e, .0008, 6) for s_ in (-1, 1)]; [esf('g3', (s_ * .012, .072, .012), .005, mat('negro', (0, 0, 0)), e, 8) for s_ in (-1, 1)]; o = esf('g4', (0, -.066, -.012), (.022, .016, .006), gb, e, 10)
    # bandeja de horno, gorro de cocinero y croqueta de Papá Noel
    BA = vacio('bandeja'); ac = mat('acero', (.40, .42, .46), .28, me=1); caja('b1', (0, 0, 0), (.46, .012, .32), ac, BA, .004)
    for c, s_ in (((0, -.02, .16), (.46, .045, .012)), ((0, -.02, -.16), (.46, .045, .012)), ((.23, -.02, 0), (.012, .045, .33)), ((-.23, -.02, 0), (.012, .045, .33))): caja('b2', c, s_, ac, BA, .004)
    GO = vacio('toque', A.c, (0, .012, .085)); tela = mat('tela', (.88, .88, .86), .85, sheen=.4); torno('to1', [(.082, -.02), (.086, .055)], tela, GO, 40, grosor=.006); fundir('to2', [((.055 * math.cos(a), .055 * math.sin(a), .085), (.052, .052, .045)) for a in np.linspace(0, 6.28, 8)[:-1]] + [((0, 0, .10), (.07, .07, .05))], tela, GO, .008, 3)
    CQ = esf('croqn', (0, 0, 0), (.026, .043, .026), dor)

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bp = boca_de(ENV['pavo'], T); bn = boca_de(ENV['noel'], T); luzon = T >= 2.35
        K.noche(1 if luzon else 0); emision(K.vent, 0); emision(K.pan, 5); K.laf.data.energy = 0; K.tc_.body = '--'; K.AF.location = (.88, .0, Z); K.caj.location.y = 0; ver(K.CC, False)
        ver(P.todo, T >= 2.35); ver(A.todo, pl != 'H'); ver(arbol(BA), pl == 'E' or (pl == 'F' and t < .5)); ver(arbol(GO), pl == 'I'); ver(arbol(A.di), pl != 'I'); ver([CQ], pl == 'H')
        for e, t0, ok in ((P1, 12.85, 'FGHI'), (P2, 13.45, 'FGI'), (P3, 14.25, 'FGI')): k = salto(T, t0, .3); ver(arbol(e), pl in ok and k > .02); e.scale = (max(.01, k),) * 3
        XP = -.16; av = dict(loc=(XP, .02, Z), boca=bp, parp=parpadeo(T, .3), incl=1.2 * math.sin(T * 2)); no = dict(loc=(.52, .74, 0), giro=-22, boca=bn, parp=max(.18, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), cejas=(-.2, .6))
        borde = lambda x: (x, .38, Z + .03)
        if pl == 'A':   # de puntillas por la encimera; se da la luz
            u = suave(t, 0, 2.2); x = mez(-.86, XP, min(1, t / 2.2)); cx = mez(-.16, .16, suave(t, 1.6, 2.6)); camara((cx, -2.45 + .10 * u, 1.42), (cx, .3, 1.06), 52); an = t < 2.2; pp = suave(t, 2.36, 2.44)
            av.update(loc=(x, .02, Z + .05 * salto(t, 2.38, .18) * (1 - suave(t, 2.55, 2.7))), giro=62 * (1 - suave(t, 2.1, 2.3)), paso=t * 9 if an else None, cab=(2, -50 * suave(t, .9, 1.1) * (1 - suave(t, 2.1, 2.3)), 5 * math.sin(t * 9) * an), ojos=(-14 * (1 - pp), 0), cejas=(.4 + 1.2 * pp, -.6), parp=0, alas=((25 + 65 * pp, 30 * (1 - pp)), (25 + 65 * pp, 30 * (1 - pp))), cola=.05 + .95 * pp, boca=.8 * pp, diad=8 * math.sin(t * 9) * an)
            no.update(L=borde(.72), R=borde(.36), palma=((0, -.2, -1),) * 2, cab=(8, -10, 0))
        elif pl == 'B':  # ¿tú no eres el pavo?
            camara((.14, -1.95 + .10 * suave(t, 0, 1.6), 1.40), (.16, .4, 1.16), 50); no.update(loc=(.40, .62, 0), giro=-30, incl=10, cab=(8, -14, 6), ojos=(-8, -4), cejas=(.6, .4), L=borde(.60), R=borde(.24), palma=((0, -.2, -1),) * 2, cierra=(.2, .2)); av.update(giro=14, cab=(0, 22, 0), ojos=(12, 4), parp=0, cejas=(1.3, -.8), cola=.6, alas=((20, 0), (20, 0)))
        elif pl == 'C':  # yo soy un reno
            q = suave(t, .95, 1.15); camara((XP + .02, -1.24 + .10 * suave(t, 0, 2.9), 1.45), (XP, .0, 1.41), 42); av.update(giro=6 * (1 - q), cab=(-6 * q, 20 * (1 - q) + 0 * q, 6 * math.sin(max(0, t - 1) * 3) * q), cuello=(0, 0, .05 * q), ojos=(10 * (1 - q) + 20 * suave(t, 2.35, 2.45) , 2), cejas=(.9 - .4 * q, -.7 + .9 * q), parp=max(.28 * q, parpadeo(T, .3)), cola=.6, alas=((60 * (1 - q) + 15 * q, 10 + 60 * q), (20, 0)), diad=3 * math.sin(t * 6)); ver(P.todo, False)
        elif pl == 'D':  # haz de reno… glu, glu
            c2 = t > 1.25
            if not c2: camara((.15, -2.0, 1.40), (.17, .4, 1.16), 50)
            else: camara((XP + .02, -1.28 + .10 * suave(t, 1.25, 3.2), 1.45), (XP, .0, 1.40), 42); ver(P.todo, False)
            no.update(loc=(.44, .66, 0), giro=-28, cab=(4, -10, 0), ojos=(-8, 0), cejas=(-.3, .8), R=(.24, .42, .84), L=(.62, .40, .84), palma=((1, 0, 0), (-1, 0, 0)), cierra=(.6, .6))
            g_ = 1.8 < t < 2.75; k = math.sin(t * 24) * g_; av.update(giro=10 * (not c2), cab=(4 * k, 16 * (not c2) , 10 * suave(t, 2.8, 3.0)), cuello=(0, .02 * k, .02 * k), ojos=((14 * math.sin(t * 9) if t < 1.75 else 0), 0), cejas=(1.2, -.8), parp=0 if not g_ else .15, cola=.35 + .3 * g_, alas=((18 + 26 * abs(k), 0), (18 + 26 * abs(k), 0)), diad=-34 * salto(t, 2.55, .3) if t > 2.55 else 3 * k)
        elif pl == 'E':  # ya. Y saca la bandeja
            camara((.18, -1.85 + .12 * suave(t, 0, 1.3), 1.36), (.20, .4, 1.13), 50); al = suave(t, .55, .85); pb = V((.50, .22, mez(.60, .95, al))); no.update(loc=(.46, .66, 0), giro=-10, cab=(2, -12, 0), ojos=(-6, -2), cejas=(-.5, .9), parp=max(.30, parpadeo(T)), R=pb + V((-.25, .05, -.06)), L=pb + V((.25, .05, -.06)), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.8, .8)); BA.location = pb; BA.rotation_euler = (math.radians(-10), 0, 0); av.update(giro=16, cab=(0, 30, 0), ojos=(12, -4), parp=0, cejas=(1.2, -.9), cola=.2 + .8 * suave(t, .8, 1.0), diad=-34, boca=.5 * suave(t, .8, 1.0), alas=((20, 0), (20, 0)))
        elif pl == 'F':  # ¡espera! croquetas, patatas, gambones
            camara((.13, -2.2 + .12 * suave(t, 0, 3), 1.40), (.14, .3, 1.0), 50); w = suave(t, .1, .25); P1.location = (-.27, -.18, Z); P2.location = (.09, -.23, Z); P3.location = (.45, -.18, Z); av.update(loc=(XP, .08, Z), giro=8, cola=1, cab=(4 * math.sin(t * 7), 14 * math.sin(t * 3.2), 5 * math.sin(t * 5)), parp=0, cejas=(1.3, -.8), alas=((62 + 26 * math.sin(t * 9), 30), (62 - 26 * math.sin(t * 9), 30)), diad=-34 + 6 * math.sin(t * 9), cuello=(0, 0, .04 * w))
            BA.location = (.50, .22, mez(.95, .3, suave(t, .1, .4))); BA.rotation_euler = (-.17, 0, 0); no.update(loc=(.50, .70, 0), giro=-18, cab=(4 + 10 * suave(t, .8, 1.1), -14, 0), ojos=(-6, -6), cejas=(.3 + 1.0 * suave(t, 1.0, 1.3), .2), parp=.05, L=borde(.72), R=borde(.32), palma=((0, -.2, -1),) * 2)
        elif pl == 'G':  # ¿dónde? En la web
            c2 = t > .72; P1.location = (-.27, -.18, Z); P2.location = (.09, -.23, Z); P3.location = (.45, -.18, Z)
            if not c2: camara((.40, -.95, 1.26), (.48, .5, 1.13), 36); no.update(loc=(.50, .66, 0), giro=-10, incl=5, cab=(6, -10, 0), ojos=(-8, 0), cejas=(1.2, -.2), parp=0, L=borde(.70), R=borde(.32), palma=((0, -.2, -1),) * 2)
            else: camara((.13, -2.1 + .12 * suave(t, .7, 3.3), 1.38), (.14, .3, 1.02), 50); no.update(loc=(.50, .70, 0), giro=-20, cab=(10, -16, 4), ojos=(-4, -10), cejas=(.8, 0), L=borde(.72), R=borde(.32), palma=((0, -.2, -1),) * 2); av.update(loc=(XP, .08, Z), giro=0, cola=1, cab=(-4 + 3 * math.sin(t * 4), 0, 4 * math.sin(t * 3)), cejas=(.5, .3), parp=max(.12, parpadeo(T, .3)), alas=((75, 60 + 8 * math.sin(t * 7)), (40, 20)), diad=-10, cuello=(0, 0, .04))
        elif pl == 'H':  # contratado
            camara((.36, -1.0 + .08 * suave(t, 0, 2), 1.24), (.44, .5, 1.09), 38); m_ = suave(t, .1, .45); ma = .35 * abs(math.sin(t * 9)) * (.45 < t < .92 or t > 1.75); mu = V((.44, .40, 1.055)); pr = V((.26, .30, .80)).lerp(mu + V((-.10, -.075, -.055)), m_ * (1 - suave(t, .5, .8))); no.update(loc=(.46, .64, 0), giro=-4, cab=(4, 0, 4 * math.sin(t * 3)), ojos=(0, 0), cejas=(.7, .1 if t < .9 else .5), parp=max(.30, parpadeo(T)), boca=max(bn, ma, .75 * (t < .45) * m_), R=pr, L=borde(.66), palma=((0, -.2, -1), (.9, .3, .5)), cierra=(.3, .6)); CQ.location = pr + V((.075, .02, .045)); CQ.rotation_euler = (0, 0, 1.2); ver([CQ], t < .47)
        else:            # hoy, de pavo, nada
            camara((.10, -2.5 + .25 * suave(t, 0, 4.2), 1.40), (.10, .3, 1.02), 50); P1.location = (-.10, -.22, Z); P2.location = (.24, -.23, Z); P3.location = (.57, -.20, Z); K.AF.location = (-.47, -.02, Z); on = 1; emision(K.vent, 1.2); K.laf.location = (-.42, -.4, Z + .2); K.laf.data.energy = 1.2; K.tc_.body = '200°'
            av.update(loc=(-.10, .10, Z), giro=0, cola=1, cab=(-3, 6 * math.sin(t * 1.6), 5 * math.sin(t * 2.4)), cejas=(.4, .3), parp=max(.14, parpadeo(T, .3)), alas=((55 + 10 * math.sin(t * 5), 25), (35, 65)), cuello=(0, 0, .03)); ma = .3 * abs(math.sin(t * 8)); no.update(loc=(.54, .78, 0), giro=-8, cab=(6, -6, 4 * math.sin(t * 2)), cejas=(.6, 0), parp=max(.35, parpadeo(T)), boca=ma, L=(.72, .40, .86), R=(.36, .40, .74), palma=((0, 0, 1), None), cierra=(.3, .3))
        P.pon(**no); A.pon(**av); return pl

    def cajas():
        d = {}
        if not P.todo[1].hide_render: d['noel'] = puntos_rey(P)
        if not A.todo[1].hide_render: q = A.c.matrix_world; w = A.t.matrix_world; d['pavo'] = [q @ V((x, -.05, z)) for x in (-.17, .17) for z in (-.1, .34)] + [w @ V((x, 0, z)) for x in (-.40, .40) for z in (-.25, .3)]; d['cabp'] = [q @ V((x, -.05, z)) for x in (-.17, .17) for z in (-.15, .36)]; d['cuer'] = [A.di.matrix_world @ V((x, 0, z)) for x in (-.16, .16) for z in (0, .24)]
        for n, e in (('p1', P1), ('p2', P2), ('p3', P3)): d[n] = [e.matrix_world @ V((x, 0, z)) for x in (-.16, .16) for z in (0, .13)]
        return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
