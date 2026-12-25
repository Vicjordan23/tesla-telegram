"""Reel de Chollesla (5/1): la pantalla recién limpia y el dedo del cuñado. Uso: huella.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('noelt', 6.93, 7.82, 1.6), ('renol', 6.05, 7.31, 3.1), ('noelt', 8.22, 9.15, 5.6), ('renol', 7.69, 8.54, 9.2), ('noelt', 9.44, 10.15, 11.5), ('noelt', 11.0, 12.1, 13.6), ('noelq', 12.2, 15.43, 20.5)]
PL = [('A', 0, 2.8), ('B', 2.8, 5.4), ('C', 5.4, 7.4), ('D', 7.4, 9.0), ('E', 9.0, 11.2), ('F', 11.2, 13.0), ('G', 13.0, 16.0), ('H', 16.0, 20.2), ('I', 20.2, 26.5)]
T1_ = 4.7; T2_ = 10.5; T3_ = 18.3   # los tres toques
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); R = Reno('reno', (.05, .24, .10), (.80, .02, .02), dibujo=(.90, .55, .10), brilla=2); ENV = json.load(open(AQUI + '/bocas_huella.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); TR.location = (-.10, .85, 0); ver(arbol(VO) + arbol(TZ), False)
    PA.location = (.42, -.12, 1.04); PA.scale = (1.15,) * 3; gr = mat('grasa', (.75, .80, .84), .55, em=.25); gn = mat('grasan', (.85, .22, .16), .6, em=.35)
    def dedo(x, z, k, g):
        v = vacio('huella', PA, (x, -.0165, z)); v.scale = (k, 1, k); v.rotation_euler.y = math.radians(g)
        for i in range(4): o = aro('hu', (0, 0, 0), .010 + .010 * i, .0024, gr, v, (math.pi / 2, 0, 0), 26); o.scale = (.80, 1.30, .4)
        return v
    H1 = [dedo(.03, .0, 1.35, 12)]; H2 = [dedo(-.09 + .055 * i, .02 + .030 * (1 - abs(i - 1.4)), 1.0, -16 + 11 * i) for i in range(4)] + [dedo(-.01, -.085, 1.9, 40)]; NZ = [esf('hn', (.05, -.0165, -.01), (.070, .002, .058), gn, PA, 30), esf('hn2', (.05, -.018, -.01), (.040, .002, .030), gr, PA, 24)]; bri = [caja('bri', (-.12 + .10 * i, -.0162, .02), (.018 + .02 * (i % 2), .001, .26), mat('brillo', (.8, .9, 1), .3, em=1.2), PA, 0) for i in range(2)]; [setattr(o.rotation_euler, 'y', .45) for o in bri]
    TPO = fundir('trapo', [((0, 0, 0), (.075, .022, .06)), ((.045, .0, -.035), (.05, .02, .045)), ((-.04, .0, -.03), (.05, .02, .05))], mat('trapom', (.95, .80, .12), .95, sheen=.6, bump=.6, esc=60), None, .009, 4)
    fi = mat('film', (.72, .88, 1), .06, coat=1, em=.12); BO = [fundir(f'bola{i}', [((0, 0, 0), (.088, .082, .088)), ((.02, .0, .055), (.060, .056, .05)), ((0, 0, -.055), (.066, .062, .05))], fi, None, .010, 3, .006) for i in (0, 1)]; VB = [[aro('vb', (0, 0, -.045 + .030 * i), .087 - .012 * abs(i - 1.5), .0045, bla, o, (.22 * (-1) ** i, .15, 0), 36) for i in range(4)] for o in BO]; RF = vacio('rollof'); cil('rf', (-.15, 0, 0), (.15, 0, 0), .040, fi, RF); [cil('rf2', (s_ * .15, 0, 0), (s_ * .18, 0, 0), .022, mat('cart', (.55, .36, .18), .85), RF) for s_ in (-1, 1)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, br = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noelt', 'noelq'), ('renol',))); u = lambda x, y: suave(t, x, y)
        nieva(T, -9 if pl in 'AI' else -.25); emision(led, 6); X1.data.body = 'Trineo'; X2.data.body = 'EN RUTA' if T < T1_ else 'CLAXON' if T < 8.4 else 'EN RUTA' if T < T2_ else 'MODO FIESTA' if T < 13 else 'EN RUTA' if T < T3_ else 'MARCHA ATRÁS'; X2.data.size = .066 if len(X2.data.body) < 9 else .050; X3.data.body = ''; X4.data.body = ''; ver([BR, bpy.data.objects['ba0']], False); LP.data.energy = 4
        ver([o for v in H1 for o in arbol(v)], T1_ <= T < 8.3); ver([o for v in H2 for o in arbol(v)], T2_ <= T < 13.0); ver(NZ, T >= T3_); br_ = pl in 'AD' and (T < 2.6 or T > 8.35); ver(bri, br_ and (T % .9) < .45); ver([TPO], pl in 'ADG' and not (pl == 'G')); em = pl in 'GHI'; ver([o for q in BO for o in arbol(q)], em); ver(arbol(RF), pl == 'G'); ver(P.todo + R.todo + arbol(PA), True); ver([BR, bpy.data.objects['ba0']], False)
        for q, on in ((H1, T1_ <= T < 8.3), (H2, T2_ <= T < 13.0)): ver([o for v in q for o in arbol(v)], on)
        ver(NZ, T >= T3_); ver(bri, br_ and (T % .9) < .45); no = dict(loc=(-.22, -.08, 0), giro=20, boca=bn, parp=max(.18, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); re = dict(loc=(1.12, -.06, 0), giro=-30, boca=br, parp=.40, incl=1.0 * math.sin(T * 1.4)); pt = lambda x, z, d=.0: PA.matrix_world @ V((x, -.03 - d, z)); W_ = lambda x, z: V((.42 + 1.15 * x, -.17, 1.04 + 1.15 * z))
        if pl == 'A':    # recién limpia
            camara((.20, -2.75 + .14 * u(0, 2.8), 1.36), (.20, .1, 1.04), 51); q = W_(-.12 + .10 * math.sin(T * 9) * (t < 1.7), .02 + .05 * math.cos(T * 9) * (t < 1.7)); h = q + V((-.05, -.09, -.02)); h = h.lerp(V((.02, -.44, .84)), u(1.8, 2.2)); no.update(L=h, palma=((.3, 1, 0), None), cierra=(.35, .3), cab=(3, 24, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.6, -.2), parp=.24); TPO.location = h + V((.05, .02, .06)); re.update(loc=(1.5, .0, 0), cab=(0, -10, 0)); ver(R.todo, False)
        elif pl == 'B':  # ¿y esto para qué es?
            camara((.56, -2.75 + .12 * u(0, 2.4), 1.38), (.56, .1, 1.06), 52); f = suave(T, T1_ - .35, T1_) * (1 - suave(T, T1_ + .25, T1_ + .6) * .5); h = V((.92, -.44, .86)).lerp(W_(.03, .0) + V((.13, -.09, -.02)), f); re.update(loc=(1.02, -.06, 0), R=h, palma=(None, (-.3, .5, -1)), cierra=(.3, .15), cab=(3, -18, 4 * math.sin(t * 5) * (br > .1)), cejas=(.6, .1)); no.update(cab=(0, 24, 0), cejas=(1.1 * (T > T1_ - .2), -.5 * (T > T1_ - .2)), parp=.2 - .18 * (T > T1_ - .2), boca=.6 * (T > T1_))
        elif pl == 'C':  # ¡no la toques!
            camara((.16, -1.95 + .16 * u(0, .25), 1.32), (.16, .1, 1.12), 48); ver(R.todo, False); no.update(giro=30, cab=(-2, 22, 7 * math.sin(t * 9) * (bn > .1)), cejas=(-.2, 1), parp=.05, L=(.10, -.40, 1.0), R=(-.44, -.44, 1.06), palma=((-1, 0, 0), (0, -1, 0)), cierra=(.1, .1))
        elif pl == 'D':  # limpia otra vez, con furia
            camara((.36, -1.42, 1.12), (.40, .0, 1.05), 46); ver(R.todo, False); q = W_(.03 + .13 * math.sin(T * 17), .0 + .07 * math.cos(T * 17)); h = q + V((-.06, -.09, -.02)); h = h.lerp(V((-.0, -.40, .84)), u(1.05, 1.3)); no.update(L=h, palma=((.3, 1, 0), None), cierra=(.35, .3), incl=5, cab=(4, 26, 0), cejas=(-.3, .9), parp=.3); TPO.location = h + V((.06, .02, .06))
        elif pl == 'E':  # ¿y esto otro? (con toda la mano)
            camara((.62, -2.55 + .12 * u(0, 2), 1.38), (.62, .1, 1.08), 50); f = suave(T, T2_ - .3, T2_) ; h = V((.92, -.44, .90)).lerp(W_(.0, .0) + V((.12, -.06, -.04)), f); re.update(loc=(1.02, -.06, 0), R=h, palma=(None, (-.3, 1, 0)), cierra=(.3, .0), cab=(3, -18, 4 * math.sin(t * 5) * (br > .1)), cejas=(.8, .1)); no.update(cab=(0, 24, 0), cejas=(1.1 * f, .6), parp=.2 - .18 * f, boca=.6 * f)
        elif pl == 'F':  # ¡otra vez!
            camara((-.10, -1.72 + .16 * u(0, .25), 1.36), (-.10, .1, 1.18), 45); ver(R.todo, False); no.update(giro=14, cab=(-6, 12, 8 * math.sin(t * 10) * (bn > .1)), cejas=(-.4, 1.1), parp=.03, L=(.10, -.36, 1.28), R=(-.36, -.36, 1.28), palma=((-1, 0, .2), (1, 0, .2)), cierra=(.1, .1))
        elif pl == 'G':  # así, sí: pezuñas envueltas en film
            camara((.50, -2.95 + .16 * u(0, 3), 1.36), (.50, .1, 1.02), 53); h = V((.06, -.46, .92)); no.update(L=h, R=(-.34, -.44, .92), palma=((0, -.2, 1), (0, -.2, 1)), cierra=(.6, .6), cab=(2, 20, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.6, -.1), parp=.3); RF.location = (-.14, -.50, .98); re.update(loc=(1.02, -.12, 0), giro=-16, L=(1.24, -.46, .98), R=(.88, -.46, .98), palma=((0, -1, 0), (0, -1, 0)), cierra=(1, 1), cab=(12 * (t < 1.4) - 2, 0 - 14 * (t > 1.4), 0), cejas=(-.3, .7), parp=.40)
        elif pl == 'H':  # sin manos… con la nariz
            camara((.58, -2.65 + .55 * suave(T, T3_ + .3, T3_ + 1.5), 1.34), (.58 - .10 * suave(T, T3_ + .3, T3_ + 1.5), .1, 1.06), 50); f = suave(T, T3_ - .55, T3_) * (1 - suave(T, T3_ + .35, T3_ + .8)); re.update(loc=(mez(1.04, .84, f), -.16, 0), giro=mez(-30, -76, f), incl=mez(0, 14, f), L=(1.26, -.46, .92), R=(.92, -.50, .92) if f < .1 else (.70, -.55, .86), palma=((0, -1, 0), (0, -1, 0)), cierra=(1, 1), cab=(6 * f, -16 * (t < 1.4) * (1 - f), 0), cejas=(.6, .2), ojos=(6 * math.sin(t * 4) * (t < 1.3), 0)); k = T > T3_ + .1; no.update(cab=(0, 24 - 24 * suave(T, T3_ + .8, T3_ + 1.0), 0), cejas=(1, -.4) if not k else (-.4, .2), parp=.2 if not k else .46)
        else:            # todo para tu Tesla
            camara((.44, -3.25 + .20 * u(0, 6), 1.40), (.44, .1, 1.02), 54); no.update(loc=(-.24, -.26, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, 0), R=(-.54, -.58, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); re.update(giro=-14, L=(1.36, -.42, 1.0 + .04 * math.sin(t * 5)), R=(1.0, -.42, 1.0 + .04 * math.sin(t * 5 + 1)), palma=((0, -1, 0), (0, -1, 0)), cierra=(1, 1), cab=(2, 0, 4 * math.sin(t * 2.4)), cejas=(-.2, .6))
        P.pon(**no); R.pon(**re)
        if em:
            bpy.context.view_layer.update()
            for o, k in zip(BO, 'LR'): o.location = R.ma[k].o.matrix_world @ V((0, .055, 0))
            ver([o for k in 'LR' for o in arbol(R.ma[k].o)], False)
        return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('reno', R)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
