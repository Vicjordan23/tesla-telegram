"""Reel de Chollobrico (27/12): la llave del diez nunca está. Uso: diez.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noeld', 12.8, 13.92, 0.4), ('elfod', 4.82, 7.02, 3.3), ('noeld', 14.54, 15.16, 6.8), ('elfod', 7.42, 8.04, 8.8), ('noeld', 16.02, 16.64, 10.3), ('renoe', 2.68, 3.62, 12.7), ('robotd', 0, 0.7, 14.4), ('robotd', 1.18, 1.92, 15.15), ('robotd', 2.2, 2.86, 15.9), ('robotd', 3.16, 3.84, 16.6), ('noeld', 17.38, 19.62, 20.4)]
PL = [('A', 0, 3.0), ('B', 3.0, 6.5), ('C', 6.5, 8.1), ('D', 8.1, 10.0), ('E', 10.0, 11.7), ('F', 11.7, 14.3), ('G', 14.3, 17.4), ('H', 17.4, 19.9), ('I', 19.9, 26.5)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=.6); B = Robot(); ENV = json.load(open(AQUI + '/bocas_diez.json')); K = tejado(); globals().update(vars(K)); emision(fon, .1)
    cro = mat('cromo', (.74, .76, .80), .22, me=1); tin = mat('tinta', (.02, .02, .025), .5)
    def llave(n, par=None, k=1.):
        """llave fija: boca abierta arriba, estrella abajo y el número en el mango"""
        e = vacio('llave', par); e.scale = (k,) * 3; caja('l1', (0, 0, 0), (.030, .012, .17), cro, e, .005); aro('l2', (0, 0, -.108), .026, .010, cro, e, (math.pi / 2, 0, 0), 24); fundir('l3', [((0, 0, .088), (.034, .008, .020)), ((-.027, 0, .112), (.012, .008, .026)), ((.027, 0, .112), (.012, .008, .026))], cro, e, .005, 3); rotulo(str(n), .036, (0, -.0075, .0), e, tin); return e
    # caja de herramientas abierta sobre la nieve, con el hueco del diez
    CJ = vacio('cajah', None, (.42, -1.02, 0)); rj = mat('rojoh', (.70, .03, .03), .3, coat=.7); caja('c1', (0, 0, .13), (.62, .30, .24), rj, CJ, .02); caja('c2', (0, .15, .42), (.62, .04, .40), rj, CJ, .015); caja('c3', (0, .126, .42), (.56, .012, .34), mat('espuma', (.045, .045, .05), .95, bump=.4, esc=90), CJ, .004); caja('c4', (0, -.156, .20), (.10, .02, .05), cro, CJ, .006)
    LV = {}
    for i, n in enumerate((8, 9, 10, 11, 12)):
        x = (i - 2) * .108
        if n != 10: LV[n] = llave(n, CJ); LV[n].location = (x, .110, .425)
        else: HU = vacio('hueco', CJ, (x, .118, .425)); hm = mat('huecom', (.004, .004, .005), .9); caja('h1', (0, 0, 0), (.032, .003, .17), hm, HU, .001); aro('h2', (0, 0, -.108), .026, .010, hm, HU, (math.pi / 2, 0, 0), 24); esf('h3', (0, 0, .10), (.036, .003, .034), hm, HU); rotulo('10', .030, (0, -.004, 0), HU, mat('hue10', (1, .75, .1), .5, em=2.5))
        rotulo(str(n), .026, (x, .117, .262), CJ, tw)
    LM = {n: llave(n, None, 1.15) for n in (8, 9, 11)}
    # el escondite del robot: un montón de llaves del diez detrás de la chimenea
    MX, MY = -.95, 1.15; rn = np.random.default_rng(3); MON = vacio('monton10', None, (MX, MY, 0)); fundir('montn', [((x, y, .05), (.34, .28, .22)) for x in (-.12, .12) for y in (-.05, .08)], mat('hierro', (.33, .34, .37), .35, me=1), MON, .03, 6)
    MOL = llave(10, None, .95); [setattr(o, 'hide_render', True) for o in arbol(MOL)]
    def copia(m, par):   # misma malla: se construye al instante
        e = m.copy(); N.C.objects.link(e); e.parent = par
        for h in m.children: q = h.copy(); N.C.objects.link(q); q.parent = e
        return e
    for i in range(130):   # llaves tumbadas sobre el montón
        a = 2.39996 * i; h = 1 - (i + .5) / 130 * .96; q = math.sqrt(1 - h * h); n_ = V((q * math.cos(a), q * math.sin(a), h)); e = copia(MOL, MON); e.location = (.45 * n_.x, .36 * n_.y, .04 + .26 * n_.z); e.rotation_mode = 'QUATERNION'; n_ = V((n_.x / .45, n_.y / .36, n_.z / .26)).normalized(); e.rotation_quaternion = n_.to_track_quat('-Y', 'Z') @ Euler((rn.uniform(-.25, .25), rn.uniform(0, 6.28), rn.uniform(-.3, .3))).to_quaternion()
    LRO = luz('Lrob10', 'SPOT', (-1.0, -1.2, 2.6), 0, (1, .88, .65), .1, (MX, MY, .4), 34); LL = llave(10, None, 1.15)
    SAC = [o for o in N.C.objects if o.name.split('.')[0] in ('sacom', 'cuerda', 'reg', 'rgl')]
    XN, XE, XR = -.30, .44, .20

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be, br = (boca_de(ENV.get(k, []), T) for k in ('noeld', 'elfod', 'renoe')); bw = boca_de(ENV.get('robotd', []), T)
        for r in (P, E, R): ver(r.todo, True)
        ver(arbol(TR) + [VO] + arbol(VO), True); ver(arbol(PA) + SAC, False); ver(arbol(MON), T >= 14.3); nieva(T, -.1 if pl in 'BCEG' else None); ro = T >= 14.3; ver(B.todo, ro); LRO.data.energy = 210 * (ro and pl in 'GHI'); ver(arbol(LL), False); [ver(arbol(e), False) for e in LM.values()]; [ver(arbol(LV[n]), not (pl in 'BD' and n in LM and T > 3.2 + .0 * n)) for n in LV]
        CJ.location = (.42, -1.02, 0); TR.rotation_euler = (0, math.radians(-3), 0)
        no = dict(loc=(XN, -.62, 0), giro=20, boca=bn, parp=max(.14, parpadeo(T)), incl=6 + 1.2 * math.sin(T * 1.6), L=(XN + .30, -.92, .82), R=(XN - .26, -.44, .62), palma=((0, 0, 1), None), cierra=(.05, .5)); el = dict(loc=(XE + .06, -.66, 0), giro=-6, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1), R=(XE - .10, -.92, .72), L=(XE + .22, -.92, .72)); re = dict(loc=(XR, .72, 0), giro=-6, boca=br, parp=max(.40, parpadeo(T, .7)), incl=1. * math.sin(T * 1.4 + 2), R=(XR - .12, .34, .80), L=(XR + .12, .34, .80), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.5, .5)); HX, HY = -.62, -.55; rb = dict(loc=(MX, MY - .02, .29), giro=16, on=0, t=T)
        if pl == 'A':   # pásame la llave del diez
            camara((.06, -3.55 + .22 * suave(t, 0, 3), 1.42), (.06, .1, .92), 52); o_ = math.sin(t * 7) * (t > 2.0); no.update(cab=(6, 6 + 16 * suave(t, .2, .5), 0), cejas=(-.2, .6), parp=.24, L=(XN + .30, -.92, .82 + .03 * o_)); el.update(cab=(6, -30, 0), cejas=(.9, 0)); re.update(cab=(8, -14, 0))
        elif pl == 'B':  # la del ocho, la del nueve, la del once
            k = 0 if T < TX_[0] else 1 if T < TX_[1] else 2; n = (8, 9, 11)[k]; s_ = suave(T, (3.0, TX_[0], TX_[1])[k], (3.0, TX_[0], TX_[1])[k] + .18); camara((XE + .02, -2.35 + .10 * suave(t, 0, 3), 1.12), (XE + .02, -.7, .84), 40); pm = V((XE - .13, -.94, mez(.74, 1.02, s_))); el.update(cab=(8 * (1 - s_) - 4 + 4 * math.sin(t * 5), -14, 0), cejas=(.8, 0), parp=.06, R=pm, palma=(None, (0, 1, 0)), cierra=(.3, .75)); ver(P.todo, False); e = LM[n]; ver(arbol(e), True); e.location = pm + V((.01, -.075, .055)); e.rotation_euler = (math.radians(-8), math.radians(-8), .05); re.update(cab=(6, 0, 0))
        elif pl == 'C':  # la del diez
            camara((XN + .10, -2.02 + .10 * suave(t, 0, 1.6), 1.42), (XN + .04, -.6, 1.27), 40); no.update(cab=(3, 14, 0), ojos=(4, 0), cejas=(-.6, 1), parp=.30, incl=0, L=(XN + .24, -.96, 1.0), palma=((0, 0, 1), None)); ver(E.todo, False)
        elif pl == 'D':  # el hueco. No está
            z_ = suave(t, 0, 1.6); camara((.42, mez(-2.15, -1.95, z_), .92), (.42, -.9, .62), 46); el.update(loc=(XE - .02, -.60, 0), cab=(22 * (1 - suave(t, .7, .95)), 0, 6), cejas=(1.3, -.6), parp=.05, R=(XE - .24, -.80, .66), L=(XE + .20, -.80, .66), palma=((0, -.4, -1),) * 2); ver(P.todo, False); [ver(arbol(LV[n]), True) for n in LV]
        elif pl == 'E':  # nunca está
            q = suave(t, .1, .3); camara((XN + .06, -1.86 + .10 * suave(t, 0, 1.7), 1.40), (XN + .02, -.6, 1.29), 38); no.update(giro=10, cab=(2, -8 * q, -3), ojos=(0, 0), cejas=(.3, .3), parp=.30, incl=0); ver(E.todo, False)
        elif pl == 'F':  # los dos miran al reno
            g_ = suave(t, .2, .6); camara((.12, -3.20 + .3 * suave(t, .5, 2.5), 1.42), (.14, .2, 1.05), 51); no.update(giro=30, cab=(0, 60 * g_, 0), cejas=(-.2, .7), parp=.2, incl=0); el.update(giro=-40, cab=(-4, -52 * g_, 0), cejas=(.2, .5), loc=(XE + .14, -.60, 0), R=(XE - .02, -.92, .72), L=(XE + .30, -.86, .72)); re.update(cab=(8 - 10 * suave(t, .9, 1.1), 0, 0), cejas=(-.1 + 1.1 * suave(t, .9, 1.1), 0), parp=.42 - .24 * suave(t, .9, 1.1))
        elif pl == 'G':  # ¡diez! ¡diez! ¡diez!
            camara((-.80, -.60 + .12 * suave(t, 0, 3), .92), (MX, MY, .36), 46, 1.5 * math.sin(t * 9)); rb.update(on=1); ver(P.todo + E.todo + R.todo, False); ver(arbol(TR), False)
        else:
            c2 = pl == 'I'; camara((.0, -3.75 + .20 * suave(T, 17.4, 24), 1.42), (.0, .2, .90), 54); CJ.location = (.62, -1.05, 0); rb.update(on=1 if T < 25.2 else 0, loc=(HX, HY - .02, .29)); LRO.data.energy = 60
            if not c2: no.update(loc=(.10, -.58, 0), giro=-10, cab=(-2, -44, 0), cejas=(1.3, -.2), parp=.05, incl=0, L=(.32, -.90, .74), R=(-.14, -.90, .74), palma=(None, None)); el.update(loc=(XE + .20, -.62, 0), giro=-20, cab=(-6, -44, 0), cejas=(1.4, -.5), parp=0, boca=.4); re.update(cab=(0, -40, 0), cejas=(.8, .2), parp=.25)
            else:
                f = max(0, T - 24.75); m_ = V((-.14, -.92, 1.04 + .03 * math.sin(t * 5))); no.update(loc=(.10, -.58, 0), giro=0, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1) + 24 * suave(T, 24.95, 25.2), 0, 4 * math.sin(t * 2)), cejas=(.6 + .8 * (f > .1), 0), parp=.14, incl=0, L=(.34, -.88, .74), R=m_, palma=(None, (0, -1, .1)), cierra=(.3, .65 if f == 0 else .1)); el.update(loc=(XE + .20, -.62, 0), cab=(-4 + 20 * suave(T, 25.05, 25.3), -12, 0), cejas=(.7 + .7 * (f > .2), 0)); re.update(cab=(0, -8, 0)); ver(arbol(LL), f < .62); LL.location = m_ + V((.0, -.03, .05 - 4.2 * f * f)); LL.rotation_euler = (f * 6, math.radians(-10) + f * 3, 0)
        MON.location = (MX, MY, 0) if pl not in 'HI' else (HX, HY, 0)
        P.pon(**no); E.pon(**el); R.pon(**re); B.pon(**rb); return pl

    TX_ = (4.2, 5.3)

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: d[n] = puntos_rey(r); q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['hueco'] = [HU.matrix_world @ V((x, 0, z)) for x in (-.05, .05) for z in (-.14, .14)]; d['robot'] = [B.r.matrix_world @ V((x, -.05, z)) for x in (-.15, .15) for z in (0, .39)]; d['monton'] = [MON.matrix_world @ V((x, -.3, z)) for x in (-.5, .5) for z in (0, .4)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
