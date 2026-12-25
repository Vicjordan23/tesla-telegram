"""Reel de Voltio (4/1): llega Papá Noel y lo primero que pide es un enchufe. Uso: visita.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 26.5
LINEAS = [('elfok', 0.0, 1.91, 0.5), ('noels', 0.09, 1.1, 3.8), ('elfok', 2.36, 3.41, 11.5), ('noels', 1.57, 2.7, 13.4), ('noelq', 9.47, 12.1, 20.5)]
PL = [('A', 0, 3.4), ('B', 3.4, 5.4), ('C', 5.4, 8.8), ('D', 8.8, 11.0), ('E', 11.0, 13.0), ('F', 13.0, 15.8), ('G', 15.8, 20.2), ('H', 20.2, 26.5)]
PUM = 8.3   # salta la luz
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from salon import salon, rotulo
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; K = salon(); P = papa_noel(); E = duende(); ENV = json.load(open(AQUI + '/bocas_visita.json')); bla, mad, neg, acero, lat = K.bla, K.mad, K.neg, K.acero, K.lat; caja('altos', (0, 2.47, 3.7), (8, .2, 1.5), bpy.data.materials['pared'], bis=0)
    luz('Lfre', 'AREA', (-.3, -2.9, 2.1), 60, (1, .86, .70), 1.6, (0, .3, .9)); LL = {o: o.data.energy for o in N.C.objects if o.type == 'LIGHT' and o.name != 'Lnoche'}; LE = luz('Lemer', 'AREA', (.9, -1.6, 1.0), 0, (.25, 1, .50), .5, (0, .2, .9)); LA_ = luz('Lazul', 'AREA', (-.8, -2.6, 2.4), 0, (.40, .55, 1), 1.8, (0, .3, .8)); EM = {m: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value for m in bpy.data.materials if m.use_nodes and m.name.split('.')[0] in ('lz0', 'lz1', 'lz2', 'lz3', 'estr', 'pantl')}
    # enchufe en la pared, manguera gorda con su clavija y maletín con luz
    lv = mat('ledv', (.12, 1, .35), .4, em=6); EX, EY, EZ = .36, 2.375, .34; caja('ench', (EX, EY, EZ), (.13, .02, .13), bla, None, .008); [cil('ag', (EX + x, EY - .012, EZ), (EX + x, EY - .008, EZ), .009, neg) for x in (-.022, .022)]; CB = Tubo('manguera', mat('mang', (.9, .30, .02), .5, coat=.3), 60, 14); CL = vacio('clavija'); caja('clv', (0, -.05, 0), (.10, .12, .09), neg, CL, .02); aro('clv2', (0, -.112, 0), .030, .006, lv, CL, (math.pi / 2, 0, 0), 24); [cil('clv3', (x, .01, 0), (x, .045, 0), .008, acero, CL) for x in (-.022, .022)]
    TB = vacio('movil'); caja('m1', (0, 0, 0), (.13, .014, .24), neg, TB, .014); caja('m2', (0, -.008, 0), (.118, .001, .222), mat('mf', (.01, .05, .03), .2, em=.7), TB, .006); tv = mat('tvv', (.25, 1, .45), .5, em=4); T1 = rotulo('3 %', .052, (0, -.010, .02), TB, tv); T2 = rotulo('Cargando', .019, (0, -.010, -.04), TB, mat('tww', (1, 1, 1), .5, em=2))
    RG = vacio('regalo'); caja('rg', (0, 0, 0), (.24, .24, .22), mat('rgm', (.06, .28, .55), .4, coat=.4), RG, .01); [caja('rg2', (0, 0, 0), s_, mat('rgl', (.95, .85, .3), .4), RG, .003) for s_ in ((.246, .05, .226), (.05, .246, .226))]; [esf('rg3', (x * .05, 0, .135), (.055, .03, .035), bpy.data.materials['rgl'], RG) for x in (-1, 1)]
    ZZ = [rotulo('Z', .10 + .03 * i, (0, 0, 0), None, bpy.data.materials['tww']) for i in range(6)]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn, be = (max(boca_de(ENV.get(k, []), T) for k in g) for g in (('noels', 'noelq'), ('elfok',))); u = lambda x, y: suave(t, x, y); osc = PUM <= T < 20.2; par = osc and T < PUM + .5 and math.sin(T * 60) > .2; k = 1 if not osc or par else 0
        for o, e in LL.items(): o.data.energy = e * k
        for m, e in EM.items(): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = e * k
        LA_.data.energy = 26 * (1 - k); LE.data.energy = (14 + 3 * math.sin(T * 3)) * (1 - k); emision(lv, 6 if T > 8.0 else .5); T1.data.body = '3 %' if T < 15.8 else ('4 %' if T < 18.2 else '5 %') if T < 20.2 else '80 %'
        ver(P.todo + E.todo, True); ver(arbol(TB), pl in 'FG'); ver(arbol(RG), pl == 'H'); ver(ZZ, pl == 'G' and t > 1.0); en = T >= 8.0
        no = dict(loc=(-.42, -.10, 0), giro=20, boca=bn, parp=max(.16, parpadeo(T)), incl=1.2 * math.sin(T * 1.6)); el = dict(loc=(.44, -.14, 0), giro=-24, boca=be, parp=max(.05, parpadeo(T, .4)), incl=1.2 * math.sin(T * 2 + 1)); cl = V((EX, EY - .05, EZ)); mano = None
        if pl == 'A':    # ¡Papá Noel! ¿qué me has traído?
            camara((.02, -3.10 + .16 * u(0, 3), 1.34), (.02, .2, .96), 53); s_ = abs(math.sin(t * 7)) * .05 * (t < 1.4); el.update(loc=(.44, -.14, s_), cab=(-8, 14, 5 * math.sin(t * 5) * (be > .1)), cejas=(1.1, -.4), parp=.02, L=(.58, -.42, .98 + .5 * s_), R=(.26, -.42, .98 + .5 * s_), palma=((-1, 0, .2), (1, 0, .2)), cierra=(.3, .3)); mano = V((-.12, -.46, .80)); no.update(cab=(6, 16, 0), cejas=(.6, 0), L=mano, palma=((-.4, 0, -1), None), cierra=(.8, .3))
        elif pl == 'B':  # ¿tienes un enchufe?
            camara((-.30, -2.15 + .1 * u(0, 2), 1.42), (-.32, -.1, 1.20), 46); mano = V((-.10, -.46, .98)); no.update(cab=(2, 12 - 26 * u(1.2, 1.4), 4 * math.sin(t * 5) * (bn > .1)), ojos=(0, 0), cejas=(.7, .1), L=mano, palma=((-.4, 0, -1), None), cierra=(.8, .3)); ver(E.todo, False)
        elif pl == 'C':  # cruza el salón con la manguera… y salta la luz
            camara((.10, -3.55, 1.34), (.10, .4, .92), 55); q = u(.1, 2.1); x = mez(-1.25, .06, q); y = mez(-.2, 1.78, q); no.update(loc=(x, y, 0), giro=mez(120, 160, q), paso=T * 9 if q < 1 else None, incl=8 + 12 * u(2.1, 2.5), cab=(4, 0, 0), R=None); mano = V((x + .30, y - .12, .80)) if q < .98 else V((.30, 1.98, .80)).lerp(V((EX, EY - .22, EZ + .10)), u(2.1, 2.55)); no.update(L=None, R=mano, palma=(None, (0, .2, -1)), cierra=(.3, .8)); el.update(loc=(.78, -.30, 0), giro=-20 + 0, cab=(0, -30 + 0 * q, 0), cejas=(.9, -.4), ojos=(-6, 0)); en = T >= 8.0
        elif pl == 'D':  # a oscuras
            camara((.16, -2.75 + .1 * u(0, 2), 1.30), (.16, .2, 1.0), 52); no.update(loc=(-.24, .05, 0), giro=12, cab=(0, 0, 4 * math.sin(t * 2)), ojos=(9 * math.sin(t * 4) * (t < 1.4), 4), cejas=(1.1, -.4), parp=.03); el.update(loc=(.50, -.05, 0), giro=-10, cab=(0, -24 * u(1.0, 1.2), 0), cejas=(-.2, .4), parp=.3)
        elif pl == 'E':  # ¿y mi regalo?
            camara((.40, -2.05 + .1 * u(0, 2), 1.18), (.42, -.1, .98), 46); ver(P.todo, False); el.update(giro=-14, cab=(-4, -10, 4 * math.sin(t * 5) * (be > .1)), cejas=(.4, -.7), parp=.12)
        elif pl == 'F':  # cuando llegue al ochenta
            camara((-.28, -2.30 + .12 * u(0, 2.4), 1.36), (-.24, -.1, 1.12), 48); h = V((-.02, -.50, 1.00)); g_ = u(1.3, 1.6); no.update(cab=(5 * (1 - g_), 14 * (1 - g_) - 6 * g_, 4 * math.sin(t * 5) * (bn > .1)), cejas=(.3, .1), parp=.3, L=h, palma=((-1, .2, 0), None), cierra=(.5, .3)); TB.location = h + V((-.0, -.05, .10)); TB.rotation_euler = (math.radians(-6), 0, math.radians(-4)); el.update(loc=(.52, -.02, 0), cab=(0, 10, 0), cejas=(-.2, -.6), parp=.3)
        elif pl == 'G':  # tres horas después
            camara((.18, -2.75 + .12 * u(0, 4), 1.16), (.18, .3, .86), 52); r_ = math.sin(T * 1.7); no.update(loc=(-.14, .22, -.42), giro=6, incl=2 + r_, lad=5, cab=(16 + 3 * r_, 0, 12), parp=1, cejas=(-.3, -.2), boca=.22 + .22 * r_, L=(.08, -.12, .42), R=(-.36, -.12, .42), palma=((0, 0, 1), (0, 0, -1)), cierra=(.3, .2)); TB.location = (.10, -.20, .56); TB.rotation_euler = (math.radians(-24), 0, 0); el.update(loc=(.46, .20, -.34), giro=-6, incl=2 - r_, lad=-8, cab=(6, 0, -14), parp=.42 if t < 2.6 else 1, cejas=(-.2, .5), L=(.62, -.10, .36), R=(.36, -.10, .36), palma=((0, 0, -1),) * 2)
            for i, o in enumerate(ZZ): v = (t * .45 + i / 6) % 1; ver([o], t > 1.0 and (i % 2 == 0 or t > 2.8)); s_ = -1 if i % 2 == 0 else 1; o.location = ((-.10 if s_ < 0 else .50) + s_ * .22 * v, -.05, 1.12 + .55 * v); o.scale = (.4 + .8 * v,) * 3
        else:            # todo para tu eléctrico
            camara((.02, -3.25 + .20 * u(0, 6), 1.36), (.02, .2, .98), 54); no.update(loc=(-.36, -.20, 0), giro=6, cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.6, 0), R=(-.66, -.52, 1.02 + .03 * math.sin(t * 5)), palma=(None, (0, -1, .1)), cierra=(.3, .15)); h = V((.46, -.50, .66)); RG.location = h; el.update(loc=(.46, -.16, .03 * abs(math.sin(t * 6)) * (t < 3)), giro=-8, L=h + V((.17, .02, -.03)), R=h + V((-.17, .02, -.03)), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.3, .3), cab=(6, 0, 4 * math.sin(t * 2.4)), cejas=(1, -.3), parp=.05)
        CL.location = V((EX, EY - .05, EZ)) if en else (mano + V((0, -.02, -.02)) if mano is not None else V((-.1, -.4, .8))); CL.rotation_euler = (0, 0, 0) if en or pl == 'C' else (math.radians(20), 0, math.radians(-40)); c = V(CL.location); q0 = V((-2.4, .4, .03)); m1 = V((-1.3, .9 if en else -.1, .03)); f = V((c.x - .10, c.y - .34, max(.03, c.z - .30))) if en else V((c.x - .16, c.y + .02, c.z - .30)); CB.pon([tuple(q0), tuple(m1), (mez(m1.x, f.x, .7), mez(m1.y, f.y, .7), .035), tuple(f), (c.x, c.y - .13, c.z - .01) if en or pl == 'C' else tuple(c)], [.024])
        P.pon(**no); E.pon(**el); 
        if pl == 'G': ver(P.pie + E.pie, False)
        return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        q = TB.matrix_world; d['movil'] = [q @ V((x, 0, z)) for x in (-.075, .075) for z in (-.13, .13)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
