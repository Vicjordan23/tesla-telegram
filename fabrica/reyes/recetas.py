"""Reel de Recetas: los Reyes asaltan la cocina y la freidora de aire los delata. Uso: recetas.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 30.0
# (personaje, inicio y fin en su grabación, momento en el vídeo)
LINEAS = [('melchor', 0, .64, .55), ('melchor', 1.09, 3.2, 1.15), ('gaspar', 0, 1.84, 3.75), ('melchor', 5.31, 8.67, 5.75), ('gaspar', 3.05, 4.75, 9.95), ('melchor', 9.86, 10.37, 11.95), ('baltasar', 0, .66, 12.75),
          ('gaspar', 7.13, 8.96, 13.95), ('gaspar2', .15, 4.04, 16.35), ('nino', 0, 3.16, 21.0), ('melchor', 11.66, 12.16, 24.25), ('melchor', 12.57, 13.36, 24.75)]
PL = [('A', 0, 3.4), ('B', 3.4, 5.6), ('C', 5.6, 9.2), ('D', 9.2, 11.8), ('E', 11.8, 13.6), ('F', 13.6, 17.2), ('G', 17.2, 20.3), ('H', 20.3, 24.0), ('I', 24.0, 27.2), ('J', 27.2, 30.0)]
if __name__ == '__main__' or 'bpy' in sys.modules:
    from nucleo import *
    import nucleo as N
    nueva((.012, .018, .04), 1); S = N.S; M, G, B = trio(); K = Camello(); ENV = json.load(open(AQUI + '/bocas_recetas.json'))
    # ---- cocina
    def ladrillo(n, c1, c2, junta, esc, ro=.25):
        m = mat(n, c1, ro, coat=.3); nt = m.node_tree; b = nt.nodes['Principled BSDF']; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (math.pi / 2, 0, 0); br = nt.nodes.new('ShaderNodeTexBrick')
        for k, v in (('Color1', c1), ('Color2', c2), ('Mortar', junta)): br.inputs[k].default_value = (*v, 1)
        br.inputs['Scale'].default_value = esc; br.inputs['Mortar Size'].default_value = .012; nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], br.inputs['Vector']); nt.links.new(br.outputs[0], b.inputs['Base Color']); return m
    pared = mat('pared', (.30, .36, .34), .9, bump=.1, esc=30); azul = ladrillo('azul', (.62, .66, .62), (.55, .60, .57), (.32, .34, .33), 5); verde = mat('verde', (.035, .13, .105), .45, coat=.2); mad = mat('mad', (.34, .17, .075), .45, bump=.15, esc=12, coat=.2); lat = mat('laton', (1, .66, .28), .25, me=1); bla = mat('loza', (.86, .85, .82), .2, coat=.6); suelo = mat('suelo', (.20, .11, .055), .5, bump=.1, esc=8)
    caja('suelo', (0, 1, -.05), (7, 8, .1), suelo, bis=0)
    for i in range(-14, 15): caja('junta', (i * .22, 1, .001), (.006, 8, .002), mat('junta', (.05, .03, .015), .9), bis=0)
    # pared con hueco de ventana (x -1.05..-.05, z 1.02..1.86)
    caja('p1', (-2.3, 2.5, 1.5), (2.5, .2, 3), pared, bis=0); caja('p2', (1.95, 2.5, 1.5), (4.0, .2, 3), pared, bis=0); caja('p3', (-.55, 2.504, .5), (1.02, .2, 1.04), azul, bis=0); caja('p4', (-.55, 2.504, 2.45), (1.02, .2, 1.18), pared, bis=0); caja('pi', (-3.0, 1, 1.5), (.2, 5, 3), pared, bis=0); caja('pd', (3.0, 1, 1.5), (.2, 5, 3), pared, bis=0)
    caja('zoc', (.9, 2.385, .98), (1.9, .03, .56), azul, bis=0)
    for z, h in ((1.02, .05), (1.86, .05)): caja('mv', (-.55, 2.42, z), (1.12, .16, h), bla)
    for x in (-1.07, -.03): caja('mv', (x, 2.42, 1.44), (.05, .16, .86), bla)
    hoja = vacio('hoja', None, (-1.05, 2.36, 1.44)); hoja.rotation_euler.z = math.radians(-112)
    for c, s_ in (((.25, 0, .39), (.5, .03, .04)), ((.25, 0, -.39), (.5, .03, .04)), ((.02, 0, 0), (.04, .03, .8)), ((.48, 0, 0), (.04, .03, .8)), ((.25, 0, 0), (.5, .02, .025))): caja('hj', c, s_, bla, hoja, .006)
    # noche fuera
    caja('noche', (-.55, 7, 2), (9, .05, 7), mat('noche', (.02, .045, .14), 1, em=1.1), bis=0); esf('luna', (.35, 6.8, 2.5), .22, mat('luna', (1, .93, .75), 1, em=5))
    for i in range(26): esf('est', (-3 + (i * 1.37) % 6, 6.9, 1.4 + (i * .83) % 2.4), .012 + .008 * (i % 3), mat('est', (1, .95, .8), 1, em=9), seg=8)
    for i in range(7): cil('tej', (-3 + i, 5.5, -.2), (-3 + i, 5.5, 1.15 + .25 * (i % 3)), .55, mat('casas', (.012, .018, .035), .9), r2=.5, seg=4)
    # muebles del fondo
    caja('mb', (.55, 2.12, .38), (3.6, .56, .76), verde, bis=.012); caja('enc', (.55, 2.10, .785), (3.7, .62, .05), mat('piedra', (.72, .70, .66), .25, bump=.05), bis=.012)
    for i in range(6): x = -1.0 + i * .6; caja('pu', (x, 1.83, .40), (.54, .025, .64), verde, bis=.012); caja('pu2', (x, 1.82, .40), (.42, .02, .5), mat('verde2', (.045, .16, .13), .45, coat=.2), bis=.008); cil('tir', (x + .2, 1.795, .62), (x + .2, 1.795, .50), .009, lat)
    caja('balda', (.95, 2.28, 1.42), (1.35, .24, .035), mad)
    for i, (c, h) in enumerate((((.75, .16, .10), .2), ((.82, .60, .18), .15), ((.10, .28, .38), .22), ((.80, .78, .72), .16), ((.25, .42, .16), .19), ((.72, .28, .10), .14))): cil('bote', (.40 + i * .21, 2.27, 1.44), (.40 + i * .21, 2.27, 1.44 + h), .065, mat(f'bote{i}', c, .3, coat=.6)); cil('tapa', (.40 + i * .21, 2.27, 1.44 + h), (.40 + i * .21, 2.27, 1.465 + h), .068, mad)
    # nevera roja
    nv = mat('nevera', (.62, .035, .03), .22, coat=1); caja('nev', (1.62, 1.95, .95), (.78, .72, 1.86), nv, bis=.09); caja('nevr', (1.62, 1.59, 1.32), (.79, .012, .012), mat('negro', (0, 0, 0)), bis=0); cil('nevt', (1.33, 1.545, 1.42), (1.33, 1.545, 1.72), .016, lat); cil('nevt', (1.33, 1.545, .9), (1.33, 1.545, 1.22), .016, lat); caja('dib', (1.68, 1.582, 1.10), (.24, .004, .30), bla, bis=0, giro=0)
    for i, (x, z, c) in enumerate(((1.62, 1.13, (.9, .6, .05)), (1.70, 1.06, (.05, .3, .7)), (1.76, 1.14, (.1, .5, .15)))): esf('pin', (x, 1.578, z), (.032, .003, .04), mat(f'pin{i}', c, .8), seg=14)
    # guirnalda
    cols = [(1, .10, .05), (1, .62, .12), (.12, .9, .25), (.15, .35, 1)]; lz = [mat(f'lz{i}', c, .4, em=7) for i, c in enumerate(cols)]
    for i in range(34): u = i / 33; esf('lz', (mez(-2.0, 2.2, u), 2.36, 2.28 - .10 * abs(math.sin(u * math.pi * 5))), .021, lz[i % 4], seg=10)
    # isla
    caja('isla', (0, 0, .25), (1.86, .56, .50), verde, bis=.012); caja('islat', (0, 0, .535), (2.0, .68, .06), mad, bis=.018)
    for x in (-.62, 0, .62): caja('ip', (x, -.285, .26), (.54, .02, .40), mat('verde2', (0, 0, 0)), bis=.008)
    caja('zisla', (0, -.02, .02), (1.8, .5, .06), mat('negro', (0, 0, 0)), bis=0); Z = .566
    # lámparas de la isla
    lam = mat('lampv', (1, .72, .38), .4, em=0)
    for x in (-.5, .5): cil('cab', (x, .1, 3), (x, .1, 2.18), .006, mat('negro', (0, 0, 0))); torno('pant', [(.03, .16), (.05, .14), (.12, .06), (.17, 0)], lat, vacio('pl', None, (x, .1, 2.04)), 32, grosor=.004); esf('bom', (x, .1, 2.06), .042, lam)
    # comida
    dor = mat('croq', (.58, .25, .05), .75, bump=1.0, esc=110, sss=.05); plato = vacio('plato', None, (0, -.12, Z)); torno('pl', [(.001, .006), (.10, .006), (.155, .028), (.16, .031), (.15, .022), (.09, .0), (.001, .0)], bla, plato, 40); pv = mat('polv', (.80, .66, .45), .95, bump=.5, esc=60); pap = mat('papel', (.85, .80, .72), .6)
    for i, (x, y, z) in enumerate(((-.06, 0, 0), (.05, .035, 0), (.045, -.05, 0), (-.02, .01, .045))): cil('pv', (x, y, z + .010), (x, y, z + .045), .040, pv, plato, .036); esf('az', (x, y, z + .045), (.036, .036, .008), bla, plato, 16)
    for i in range(3): x = -.72 + .13 * i; cil('vaso', (x, -.2 + .03 * (i % 2), Z), (x, -.2 + .03 * (i % 2), Z + .11), .034, mat('leche', (.88, .87, .83), .25, sss=.2, coat=.7), r2=.040)
    nota = caja('nota', (-.40, -.24, Z + .003), (.18, .12, .003), bla, bis=0, giro=8); tup = vacio('tupper', None, (.10, -.05, Z)); torno('tu', [(.001, .004), (.105, .004), (.125, .085), (.128, .088), (.118, .086), (.10, .012), (.001, .012)], mat('tup', (.10, .35, .62), .35, coat=.4), tup, 40)
    CR = []
    for i in range(12):
        a = i * 2.4; r = .035 * math.sqrt(i % 6); o = esf('cr', (r * math.cos(a), r * math.sin(a), .035 + .032 * (i // 6)), (.027, .044, .026), dor, tup, 20); o.rotation_euler.z = a * 1.7; CR.append(o)
    ltu = luz('Ltup', 'POINT', (.10, -.05, Z + .2), 0, (1, .68, .25), .06)
    # freidora de aire (diseño propio, sin marca)
    AF = vacio('AF', None, (.60, -.04, Z)); neg = mat('afn', (.018, .019, .022), .22, coat=.8); caja('afc', (0, 0, .20), (.36, .34, .40), neg, AF, .07); esf('afd', (0, 0, .385), (.15, .14, .035), neg, AF)
    caj = vacio('cajon', AF, (0, 0, 0)); caja('afq', (0, -.165, .135), (.30, .05, .20), mat('afq', (.03, .031, .035), .3, coat=.6), caj, .03); vent = mat('afv', (1, .30, .04), .3, em=0, coat=1); caja('afv', (0, -.192, .155), (.20, .008, .10), vent, caj, .02); cil('afm', (-.075, -.225, .065), (.075, -.225, .065), .015, lat, caj); [cil('afm2', (x, -.19, .065), (x, -.225, .065), .011, lat, caj) for x in (-.06, .06)]; caja('cesta', (0, -.01, .10), (.25, .26, .11), neg, caj, .02); CC = [esf('cr2', (-.08 + .054 * (i % 4), -.09 + .06 * (i // 4), .165), (.027, .036, .026), dor, caj, 16) for i in range(12)]
    pan = mat('pant', (1, .42, .06), .4, em=5); caja('afp', (0, -.170, .315), (.22, .012, .075), mat('negro', (0, 0, 0)), AF, .012); tc_ = bpy.data.curves.new('dig', 'FONT'); tc_.size = .062; tc_.align_x = 'CENTER'; tc_.align_y = 'CENTER'; DG = bpy.data.objects.new('dig', tc_); N.C.objects.link(DG); DG.parent = AF; DG.location = (0, -.178, .315); DG.rotation_euler.x = math.pi / 2; tc_.materials.append(pan); tc_.body = '200°'
    laf = luz('Laf', 'POINT', (.60, -.36, Z + .22), 0, (1, .42, .08), .08); vap = []
    # cartel final
    cart = vacio('cart', None, (0, -.16, Z)); cp = caja('cartel', (0, 0, .15), (.62, .010, .30), bla, cart, .004); cart.rotation_euler.x = math.radians(-14); tx = bpy.data.curves.new('tx', 'FONT'); tx.size = .046; tx.align_x = 'CENTER'; tx.align_y = 'CENTER'; tx.space_line = 1.05; tx.body = 'Gracias por\nlas croquetas.\nMenos polvorones.\nrecetasdeairfryer.com'
    FU = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; tx.font = tc_.font = bpy.data.fonts.load(FU) if os.path.exists(FU) else tx.font; TXO = bpy.data.objects.new('tx', tx); N.C.objects.link(TXO); TXO.parent = cart; TXO.location = (0, -.007, .155); TXO.rotation_euler.x = math.pi / 2; tx.materials.append(mat('tinta', (.05, .07, .22), .7))
    # luces: noche azulada, guirnalda, pasillo y lámparas
    luz('Lnoche', 'AREA', (-.55, 2.9, 1.6), 45, (.35, .52, 1), 1.0, (-.3, 0, .6)); luz('Lcam', 'AREA', (-1.3, -2.6, 2.5), 90, (.55, .68, 1), 1.6, (0, .4, .8)); luz('Lgui', 'AREA', (0, 1.9, 2.25), 24, (1, .60, .28), 2.2, (0, .5, .7)); LR = luz('Lrim', 'AREA', (1.6, 1.6, 2.0), 38, (1, .62, .32), .8, (0, .5, .9)); LP = luz('Lpas', 'SPOT', (-2.6, -1.5, 1.9), 0, (1, .80, .55), .15, (0, .6, .8), 60); LL = [luz('Llam', 'SPOT', (x, .1, 1.98), 0, (1, .80, .56), .10, (x, .2, 0), 120) for x in (-.5, .5)]; LF = luz('Lfr', 'AREA', (0, -2.8, 1.9), 0, (1, .84, .66), 1.6, (0, .5, .8))
    XM, XG, XB = -.50, .0, .50; Y = .66; REYES = {'melchor': M, 'gaspar': G, 'baltasar': B}

    def noche(k):
        """k=0 a oscuras, k=1 con la luz encendida"""
        emision(lam, 14 * k); LF.data.energy = 48 * k; LP.data.energy = 0
        for l in LL: l.data.energy = 75 * k

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bo = {k: boca_de(ENV.get(k, []), T) for k in REYES}
        noche(0); emision(vent, 0); emision(pan, 5); laf.data.energy = ltu.data.energy = 0; AF.location = (.52, -.04, Z); caj.location.y = 0; tc_.body = '--'; plato.location = (0, -.12, Z); plato.rotation_euler = (0, 0, 0); tup.location = (.10, -.05, Z)
        for r in (M, G, B): ver(r.todo, True)
        ver(arbol(cart), pl == 'J'); ver(arbol(plato), pl in 'ABCJ'); ver([nota], pl != 'J'); ver(arbol(tup), pl in 'DEF'); ver(arbol(caj), True); ver(CC, False); ver(K.todo, pl in 'ACHIJ')
        m = dict(loc=(XM, Y, 0), giro=6, boca=bo['melchor'], parp=parpadeo(T), incl=1.5 * math.sin(T * 1.7)); g = dict(loc=(XG, Y + .05, 0), boca=bo['gaspar'], parp=parpadeo(T, .4), incl=1.5 * math.sin(T * 1.5 + 1)); q = dict(loc=(XB, Y, 0), giro=-6, boca=bo['baltasar'], parp=parpadeo(T, .7), incl=1.5 * math.sin(T * 1.6 + 2)); k = dict(loc=(-.52, 3.75, -.50), giro=0, mast=T * 7, cab=(4, 0, 0))
        borde = lambda x, z=Z + .02: (x, .36, z)
        if pl == 'A':   # asoman uno a uno por detrás de la isla
            camara((0, -2.75 + .22 * suave(t, 0, 3), 1.40), (0, .4, .96), 50); sm, sg, sq = [mez(-1.02, 0, salto(t, v, .34)) for v in (-.16, .28, .62)]
            mi = 24 * math.sin((t - .3) * 4.2)
            m.update(loc=(XM, Y, sm), cab=(4, mi * (1 - suave(t, .5, .7)) + 34 * suave(t, .5, .7) - 34 * suave(t, 1.05, 1.25), 0), ojos=(20 * math.sin(t * 5) * (t > 1.1), 0), cejas=(.2, .5), corona=0)
            g.update(loc=(XG, Y + .05, sg), cab=(4, -26 * math.sin((t - .6) * 5) * (1 - suave(t, 1.3, 1.6)) - 22 * suave(t, 1.5, 1.7), 4), cejas=(1, 0)); q.update(loc=(XB, Y, sq), cab=(4, 22 * math.sin((t - .9) * 4) * (1 - suave(t, 1.5, 1.8)) + 24 * suave(t, 1.6, 1.8), 0), cejas=(0, .6))
            m.update(L=borde(XM + .16, Z + .02 + min(0, sm)), R=(XM + .02, Y - .31, 1.03 + sm) if .45 < t < 1.2 else borde(XM - .17, Z + .02 + min(0, sm)), cierra=(.35, .8 if .45 < t < 1.2 else .35), palma=((0, -.2, -1), (1, 0, 0) if .45 < t < 1.2 else (0, -.2, -1)))
            for d, x, s_ in ((g, XG, sg), (q, XB, sq)): d.update(L=borde(x + .16, Z + .02 + min(0, s_)), R=borde(x - .16, Z + .02 + min(0, s_)), palma=((0, -.2, -1),) * 2, cierra=(.35, .35))
            k.update(loc=(-.52, 3.75, mez(-1.5, -.50, suave(t, 1.9, 2.5))))
        elif pl == 'B':  # Gaspar levanta un polvorón
            camara((.02, -1.35, 1.12), (0, .45, .93), 36); al = suave(t, .1, .45); p = V((.02, .16, mez(Z + .10, .88, al))); plato.location = p; plato.rotation_euler.x = math.radians(20 * al)
            g.update(L=p + V((.17, .06, 0)), R=p + V((-.17, .06, 0)), cierra=(.55, .55), palma=((-1, 0, .3), (1, 0, .3)), cab=(12 - 14 * suave(t, 1.5, 1.8), 0, 7 * suave(t, 1.6, 1.9)), ojos=(0, -14 + 18 * suave(t, 1.5, 1.7)), cejas=(-.3, -.7), parp=max(.30, parpadeo(T))); m.update(loc=(XM - .06, Y + .05, 0), cab=(8, 34, 0)); q.update(loc=(XB + .06, Y + .05, 0), cab=(8, -34, 0))
        elif pl == 'C':  # queja de Melchor
            camara((-.42, -.92 + .22 * suave(t, 0, 3.6), 1.17), (-.52, .5, 1.08), 34); plato.location = (-.30, -.10, Z); q.update(loc=(XB + .3, Y, 0)); g.update(cab=(6, -30, 0), cejas=(-.4, -.6))
            m.update(giro=2, cab=(2 + 4 * math.sin(t * 1.4), 5 * math.sin(t * 1.1), -5 + 3 * math.sin(t)), ojos=(0, 0), cejas=(.1, -.8), parp=max(.34, parpadeo(T)), R=(XM - .21, .20, .83 + .035 * math.sin(t * 3.2)), L=(XM + .21, .20, .83 - .035 * math.sin(t * 3.2)), cierra=(.18, .18), palma=((0, 0, 1), (0, 0, 1)))
        elif pl == 'D':  # aparecen las croquetas
            ab = suave(t, .35, .8); camara((.05, -1.25 + .28 * suave(t, .6, 2.6), 1.15), (.03, .45, .92), 36); tup.location = (0, .15, .68); ltu.data.energy = 5.5 * ab; ltu.location = (0, .20, .80)
            g.update(R=(-.17, .22, .74), L=(.17, .22, .74), cierra=(.5, .5), palma=((-1, 0, .3), (1, 0, .3)), cab=(16 - 4 * ab, 0, 3 * math.sin(t * 2)), ojos=(0, -16), cejas=(1.2 * ab, -.5), parp=0); m.update(loc=(XM + .10 * ab, Y, 0), cab=(12, 40, -6 * ab), ojos=(10, -10), cejas=(1.2 * ab, 0), parp=0); q.update(loc=(XB - .10 * ab, Y, 0), cab=(12, -40, 6 * ab), ojos=(-10, -10), cejas=(1.2 * ab, 0), parp=0)
        elif pl == 'E':  # ¿cuántas? — Todas.
            c2 = t > .82; camara((-.12, -.75, 1.17) if not c2 else (.52, -.72, 1.17), (XM, .55, 1.12) if not c2 else (XB, .55, 1.14), 30); tup.location = (0, .15, .68); ltu.data.energy = 3; ltu.location = (0, .2, .8)
            g.update(R=(-.17, .22, .74), L=(.17, .22, .74), cierra=(.5, .5), cab=(10, 0, 0)); m.update(giro=20, cab=(4, 0, 0), cejas=(.8, .4), ojos=(8, 0)); q.update(giro=0, cab=(-3 + 7 * suave(t, .95, 1.2), 0, 0), cejas=(-.2, .9), parp=.12)
        elif pl == 'F':  # a la freidora
            z_ = suave(t, 0, 2.7); laf.location = (.52, -.40, Z + .2); camara((.34, -1.75 + .2 * z_, 1.06), (.32, .1, .86), 44); me = suave(t, .55, .85); caj.location.y = -.26 * (1 - me); ver(CC, True); ver(arbol(tup), False); tc_.body = '--' if t < .95 else '200°' if t < 1.75 else '8:00'; on = suave(t, 1.75, 1.95); emision(vent, 5 * on); laf.data.energy = 2.6 * on
            ap = suave(t, .8, 1.0) * (1 - suave(t, 1.9, 2.1)); pu = V((.52, -.235, Z + .315)); tq = .02 * (abs(t - 1.0) < .07 or abs(t - 1.75) < .07); g.update(loc=(.14, Y + .02, 0), giro=18, incl=10 * ap, L=V((.36, .22, .80)).lerp(pu + V((-.02, -.10 + tq, .01)), ap), cierra=(.0 if ap > .3 else .3, .4), palma=((0, .5, -1), None), cab=(14, 16, 0), ojos=(10, -12)); q.update(loc=(.66, Y + .06, 0), cab=(20, -8, 0), ojos=(-6, -14)); m.update(loc=(-.34, Y + .06, 0), cab=(12, 30, 0), ojos=(14, -10))
        elif pl == 'G':  # hipnotizados
            camara((0, -2.05 + .30 * suave(t, 0, 3.1), 1.0), (.0, .4, .93), 47); AF.location = (0, -.10, Z - .30); emision(vent, 6); laf.location = (0, -.50, .62); laf.data.energy = 7; la = 9 * math.sin(t * 2.4)
            for d, x in ((m, -.43), (g, 0), (q, .43)): d.update(loc=(x, Y - .02, 0), giro=-x * 26, cab=(12, 0, la), ojos=(0, -10), parp=.0, cejas=(.7, -.2), L=(x + .13, .36, .74), R=(x - .13, .36, .74), cierra=(.7, .7), palma=((-1, 0, 0), (1, 0, 0)), boca=max(.22 + .1 * math.sin(t * 3), bo['gaspar'] if d is g else 0))
            tc_.body = '8:00' if t * 2.7 < 1 else f'{max(0, 8 - int(t * 2.7))}:{(59 - int(t * 160) % 60):02d}'; ver(arbol(caj), False)
        elif pl == 'H':  # ¡pi, pi, pi! y la voz del pasillo
            camara((.0, -2.45, 1.36), (0, .4, .96), 50, 1.6 * math.sin(t * 60) * math.exp(-9 * t)); pi = t < .95; on = pi and int(t * 6.6) % 2 == 0; emision(vent, 9 if on else 1.5); laf.location = (.52, -.40, Z + .2); laf.data.energy = 9 if on else 1; tc_.body = '0:00' if on or not pi else ''; AF.location.x = .52 + .008 * math.sin(t * 90) * pi
            sus = salto(t, .06, .22); oi = suave(t, 1.05, 1.2); jp = .16 * math.sin(min(1, t / .32) * math.pi); LP.data.energy = 520 * suave(t, 2.05, 2.12)
            m.update(loc=(XM, Y, jp), cab=(-8 * (1 - oi), 30 * (1 - oi) - 48 * oi, 0), parp=0, cejas=(1.5, -.3), boca=.9 * (1 - oi) + .25 * oi, corona=10 * jp, R=(XM - .27, .38, .66 + .40 * sus * (1 - oi) + .22 * oi), L=(XM + .25, .38, .66 + .38 * sus * (1 - oi) + .22 * oi), cierra=(.0, .0), palma=((0, -1, 0), (0, -1, 0)))
            g.update(loc=(XG, Y + .05, jp * 1.2), cab=(-6 * (1 - oi), 26 * (1 - oi) - 50 * oi, 0), parp=0, cejas=(1.5, -.3), boca=.8 * (1 - oi) + .2 * oi, R=(XG - .20, .44, .66 + .30 * sus), L=(XG + .20, .44, .66 + .30 * sus), cierra=(.1, .1), palma=((-1, 0, 0), (1, 0, 0)))
            tapa = suave(t, .25, .45) * (1 - suave(t, 1.0, 1.2)); q.update(loc=(XB, Y, jp * .7), cab=(6 * tapa, 10 * (1 - oi) - 46 * oi, 0), parp=0, cejas=(1.4, .2), boca=.5 * (1 - oi), R=V((XB - .20, .36, 1.0)).lerp(V((XB - .13, .10, Z + .46)), tapa), L=V((XB + .22, .36, 1.0)).lerp(V((XB + .15, .10, Z + .46)), tapa), palma=((0, -.2, -1), (0, -.2, -1)), cierra=(.1, .1)); k.update(cab=(0, -30 * oi, 0), parp=.35 * (1 - sus))
        elif pl == 'I':  # el belén
            lu = suave(t, 1.42, 1.46); noche(lu); LP.data.energy = 520 * (1 - lu); camara((0, -2.55 + .35 * suave(t, 1.6, 3.1), 1.38), (0, .4, .96), 50); po = suave(t, .95, 1.30); emision(vent, 1.5); tc_.body = '0:00'; caj.location.y = -.18; ver(CC, True)
            tb = 0 if t > 1.35 else 1
            m.update(cab=(3 * po, -30 * (1 - po) * tb, 9 * po), ojos=(-14 * (1 - po), 6 * po), parp=0, cejas=(.7, -.6 * po), incl=0, R=V((XM - .22, .36, .96)).lerp(V((XM - .088, .30, .84)), po), L=V((XM + .22, .36, .96)).lerp(V((XM + .088, .27, .85)), po), palma=((-1, 0, 0), (1, 0, 0)), cierra=(.8 * po, .8 * po))
            hint = suave(t, 2.25, 2.4) * (1 - suave(t, 2.75, 2.9)); masc = 0 if t < 2.3 else .35 * abs(math.sin((t - 2.3) * 9)) * (t < 2.95)
            g.update(loc=(XG, Y + .05, 0), cab=(6 * po, 0, -8 * po), incl=0, parp=0, cejas=(1, -.5), ojos=(16 * hint, 0), R=(XG - .24, .40, .70 + .06 * po), L=(XG + .24, .40, .70 + .06 * po), palma=((-.2, -.5, 1), (.2, -.5, 1)), cierra=(.15, .15), boca=max(bo['gaspar'], masc)); q.update(cab=(-10 * po, 0, 6 * po), incl=0, parp=.0, ojos=(0, 12 * po), cejas=(.9, -.3), L=(XB + .13, .34, .93), R=(XB - .25, .32, mez(.9, 1.28, po)), palma=((0, 0, 1), (0, -1, 0)), cierra=(.3, .05))
            e = suave(t, 1.75, 2.4); k.update(loc=(-.42, mez(3.75, 3.02, e), -.42), cab=(6 + 6 * e, 8 * e, 0), cuello=(.05, -.05 * e), parp=.45, mast=T * 9 if t > 2.3 else 0)
        else:  # se han ido
            noche(1); camara((0, -2.2 + .12 * suave(t, 0, 2), 1.16), (-.06, .4, .98), 47); plato.location = (-.55, -.04, Z); caj.location.y = -.16; tc_.body = '0:00'; emision(vent, 0)
            for r in (M, G, B): ver(r.todo, False)
            e = salto(t, .55, .5); k.update(loc=(-.50, mez(3.9, 2.88, e), -.40), cab=(6, 6, 4 * math.sin(t * 3)), mast=T * 10, parp=.42)
        M.pon(**m); G.pon(**g); B.pon(**q); K.pon(**k); return pl

    def cajas():
        d = {n: puntos_rey(r) for n, r in REYES.items() if not r.todo[1].hide_render}; d['cam'] = [K.c.matrix_world @ V((x, y, z)) for x in (-.17, .17) for y in (-.45, .1) for z in (-.17, .2)]; d['af'] = [AF.matrix_world @ V((x, -.17, z)) for x in (-.18, .18) for z in (0, .42)]; d['tup'] = [tup.matrix_world @ V((x, -.12, z)) for x in (-.13, .13) for z in (0, .12)]; d['plato'] = [plato.matrix_world @ V((x, -.1, z)) for x in (-.16, .16) for z in (0, .1)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
