"""Reel de Chollesla (31/12): espectáculo de luces a las cuatro de la mañana. Uso: luces.py <salida> <escala%> <muestras> <hilos> <fotogramas>"""
import sys, os, json, math
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DUR = 27.0
LINEAS = [('noelm', 0.0, 3.02, 0.4), ('vecinoi', 0.0, 1.85, 9.35), ('vecinoi', 1.98, 3.13, 11.4), ('noelm', 3.58, 4.13, 15.5), ('noeln', 13.83, 16.32, 21.2)]
PL = [('A', 0, 3.4), ('B', 3.4, 6.2), ('C', 6.2, 7.7), ('D', 7.7, 9.1), ('E', 9.1, 12.7), ('F', 12.7, 15.0), ('G', 15.0, 16.6), ('H', 16.6, 18.7), ('I', 18.7, 20.8), ('J', 20.8, 27.0)]
BPM = 140; FIESTA = ((3.4, 9.1), (16.6, 27.0)); NEGRO = (12.7, 16.6)
if __name__ == '__main__' or 'bpy' in sys.modules:
    from navidad import *
    from tejado import tejado
    from salon import rotulo
    import nucleo as N
    nueva((.012, .022, .065), 1); S = N.S; P = papa_noel(); E = duende(); R = Reno('reno', (.55, .03, .05), (.80, .02, .02), brilla=1.4); A = Pavo(); ENV = json.load(open(AQUI + '/bocas_luces.json')); K = tejado(); globals().update(vars(K)); caja('teja', (0, -2.9, -.097), (9, 3.4, .2), nie, bis=0); ver([BR, bpy.data.objects['ba0']], False); PA.location = (.80, .30, 1.02); PA.rotation_euler = (math.radians(-8), 0, math.radians(-14))
    ojb = bpy.data.materials['oblanco'] if 'oblanco' in bpy.data.materials else None
    CLA = ((1, .10, .12), (.10, .55, 1), (.15, 1, .30), (1, .70, .08), (.85, .15, 1))
    # focos de colores: cuatro haces desde el trineo y luces de verdad sobre los muñecos
    HZ = []
    for i in range(4): m_ = mat(f'haz{i}', CLA[i], 1, em=1.6, alfa=.12); e = vacio('haz', None, (-1.5 + 1.0 * i, 1.7, .3)); cil('hz', (0, 0, 0), (0, 0, 7), .03, m_, e, .62, 28, False); HZ.append((e, m_))
    FO = [luz(f'Ldisco{i}', 'AREA', ((-2.0, 0, 2.0)[i], -2.2, 2.7), 0, CLA[i], .8, (0, -.4, .8)) for i in range(3)]
    # guirnalda a lo largo del trineo
    BO = []
    for i in range(17): x = -.92 + .115 * i; m_ = mat(f'bom{i % 5}', CLA[i % 5], .4, em=6); BO.append((esf('bom', (x, -.455, .54 + .07 * math.cos(i * 1.5) + .16 * abs(x) ** 2), (.026, .022, .034), m_, None, 12), i % 5))
    # la ventana del vecino: fachada, marco, luz de dentro y un gorro de dormir
    VE = vacio('vecino', None, (0, 40, 0)); lad = mat('fach', (.30, .10, .07), .9, bump=.6, esc=22); mar = mat('marco', (.80, .80, .78), .5); den = mat('dentro', (1, .62, .28), .9, em=.55)
    for c, s in (((-1.15, 0, 1.2), (1.3, .2, 3.4)), ((1.15, 0, 1.2), (1.3, .2, 3.4)), ((0, 0, 2.55), (1.1, .2, .9)), ((0, 0, .02), (1.1, .2, 1.1))): caja('fa', c, s, lad, VE, .01)
    for c, s in (((-.52, -.10, 1.34), (.07, .10, 1.60)), ((.52, -.10, 1.34), (.07, .10, 1.60)), ((0, -.10, 2.12), (1.11, .10, .07)), ((0, -.14, .57), (1.24, .24, .07))): caja('ma', c, s, mar, VE, .008)
    caja('de', (0, 1.0, 1.3), (2.4, .02, 2.2), den, VE, 0); fundir('alf', [((-.5 + .125 * i, -.16, .62), (.12, .10, .035)) for i in range(9)], nie, VE, .02, 5)
    for x in (-.40, .40): caja('co', (x, .09, 1.36), (.18, .03, 1.5), mat('cort', (.12, .30, .28), .9), VE, .01)
    LV = luz('Lvec', 'AREA', (0, 38.6, 2.0), 0, (1, .85, .65), .8, (0, 40, 1.4)); GN = mat('gdor', (.30, .45, .80), .8); GN2 = mat('gdor2', (.85, .86, .9), .8)
    GO = [fundir('gdo', [((0, .0, .075), (.085, .085, .06)), ((.025, .01, .13), (.065, .065, .06)), ((.075, .02, .165), (.05, .05, .045)), ((.125, .02, .15), (.035, .035, .035))], GN, A.c, .008, 5), esf('gdb', (.155, .02, .115), (.032,) * 3, GN2, A.c, 14), aro('gda', (0, 0, .055), .078, .016, GN2, A.c, seg=28)]; A.todo += GO
    ven = bpy.data.materials['ventanas']; lun = bpy.data.materials['luna']; est = bpy.data.materials['est']; base = {n: bpy.data.objects[n].data.energy for n in ('Llun', 'Lfri', 'Lcal', 'Lchi')}; nar = [m for m in bpy.data.materials if m.name.startswith('nariz')]

    def aplica(T):
        pl, a, b = next((p for p in PL if p[1] <= T < p[2]), PL[-1]); t = T - a; bn = max(boca_de(ENV.get(k, []), T) for k in ('noelm', 'noeln')); bv = boca_de(ENV.get('vecinoi', []), T)
        fi = any(x <= T < y for x, y in FIESTA); ne = NEGRO[0] <= T < NEGRO[1]; g = T * BPM / 60; n = int(g); u = g % 1; pu = math.exp(-3.2 * u); vecino = pl in 'E'; k = .05 if ne else 1
        for o, e in base.items(): bpy.data.objects[o].data.energy = e * k * (.55 if fi else 1)
        N.S.world.node_tree.nodes['Background'].inputs[1].default_value = .18 if ne else 1; emision(lun, .5 if ne else 3.4); emision(est, 1.2 if ne else 9); emision(ven, 0 if ne else (1 + 11 * pu * (n % 2 == 0) if fi else 5)); LP.data.energy = 0 if ne else .6
        emision(led, 0 if ne else (2 + 16 * pu if fi else 6), CLA[n % 5] if fi else (.35, .85, 1))
        for i, (e, m_) in enumerate(HZ): ver(arbol(e), fi); e.rotation_euler = (math.radians(6), math.radians((22 if i % 2 else -22) * math.sin(g * math.pi / 2 + i * .8)), 0); emision(m_, .7 + 1.6 * pu * ((n + i) % 2 == 0), CLA[(n + i) % 5])
        for i, l in enumerate(FO): l.data.energy = 120 * (.25 + pu) * ((n + i) % 3 != 0) if fi else 0; l.data.color = CLA[(n + i) % 5]
        for o, i in BO: emision(bpy.data.materials[f'bom{i}'], 0 if ne else (1 + 22 * pu * ((n + i) % 2 == 0) if fi else 5))
        X1.data.body = 'Modo fiesta'; X2.data.body = 'LUCES' if fi or T < 3.4 else 'SILENCIO'; X2.data.size = .066; X3.data.body = '4:00 de la mañana'; X4.data.body = ''; [emision(m, 0 if ne else e) for m, e in ((tw, 2.4), (ta, 4), (tr, 3.5))]
        nieva(T, None if pl in 'ABHJ' else -.9)
        s1 = math.sin(g * math.pi); s2 = math.sin(g * math.pi / 2); bo = .05 * abs(s1); d = 1. if fi and pl != 'J' else 0
        ver(P.todo + E.todo + R.todo, not vecino); ver(A.todo, vecino or pl == 'I'); ver(arbol(A.di), False); LV.data.energy = 30 if vecino or pl == 'I' else 0
        no = dict(loc=(0, -.70, bo * d), giro=8 * s2 * d, lad=5 * s1 * d, boca=bn, parp=max(.14, parpadeo(T)), incl=1.2 * math.sin(T * 1.6), L=(.24, -1.0, .80), R=(-.24, -1.0, .80)); el = dict(loc=(.60, -.55, .06 * abs(math.sin(g * math.pi + .6)) * d), giro=-8 - 14 * s2 * d, lad=-7 * s1 * d, parp=max(.05, parpadeo(T, .4)), L=(.76, -.84, .70), R=(.44, -.84, .70)); re = dict(loc=(-.62, -.52, .05 * abs(math.sin(g * math.pi + .3)) * d), giro=8 + 10 * s2 * d, lad=6 * s1 * d, parp=.42, L=(-.44, -.84, .78), R=(-.82, -.84, .78))
        if d:   # todos bailan: brazos arriba y abajo con el compás
            q = .5 + .5 * s1; z = no['loc'][2]; no.update(L=(.40, -.98, .86 + .52 * q + z), R=(-.40, -.98, .86 + .52 * (1 - q) + z), palma=((0, -1, 0), (0, -1, 0)), cierra=(.1, .1), cab=(-3, 0, 9 * s1), cejas=(.9, 0), parp=.30, boca=.35 * q); z = el['loc'][2]; el.update(L=(.86, -.80, 1.12 + .10 * s1 + z), R=(.36, -.80, 1.12 - .10 * s1 + z), palma=((0, -1, 0), (0, -1, 0)), cierra=(.05, .05), cab=(-6, 0, -10 * s1), cejas=(1.2, 0), boca=.6 * q, parp=.0); z = re['loc'][2]; re.update(L=(-.40, -.84, .84 + .30 * (1 - q) + z), R=(-.84, -.84, .84 + .30 * q + z), cierra=(.5, .5), cab=(6 * s1, 0, 5 * s1), cejas=(.1, 0), parp=.46)
        av = dict(loc=(0, 40.42, .62), parp=.30, cola=.8)
        if pl == 'A':    # un espectáculo de luces, para despedir el año
            camara((.0, -4.25 + .30 * suave(t, 0, 3.2), 1.42), (.0, .1, 1.02), 53); q = suave(t, 1.0, 1.35); no.update(cab=(-3, 0, 5 * math.sin(t * 4) * (bn > .1)), cejas=(.9, 0), R=(-.34, -1.0, .80 + .42 * q), L=(.34, -1.0, .80 + .42 * q), palma=((.3, -1, .2), (-.3, -1, .2)), cierra=(.1, .1)); el.update(cab=(-4, 22, 0), cejas=(.8, 0)); re.update(cab=(0, -20, 0))
        elif pl in 'BH':  # fiesta
            camara((.12 * math.sin(T * 1.6), -4.1 + .10 * pu, 1.42), (.0, .1, 1.06), 54)
        elif pl == 'C':  # el reno, serio, a lo suyo
            camara((-.62, -2.05 + .05 * pu, 1.44), (-.62, -.5, 1.34), 44)
        elif pl == 'D':  # Papá Noel, entregado
            camara((.0, -2.2 + .05 * pu, 1.46), (.0, -.6, 1.28), 47)
        elif pl == 'E':  # el vecino
            camara((.0, 37.95 + .10 * suave(t, 0, 3.6), 1.30), (.0, 40, 1.22), 40); w = suave(t, .10, .32); av.update(loc=(0, 40.30, .26 - .7 * (1 - w)), cab=(4, 0, 6 * math.sin(t * 11) * (bv > .1)), cejas=(-.6, 1), parp=.22, boca=bv, cuello=(0, -.05 * (bv > .1), 0), alas=((20 + 25 * bv, 30), (20 + 25 * bv, 30)))
        elif pl == 'F':  # a oscuras: solo se ven los ojos
            camara((.0, -3.55 + .06 * t, 1.42), (.0, .0, 1.14), 50); q = math.sin(T * 4.2) * 7 * (t > .5); no.update(loc=(0, -.70, 0), L=(.34, -.98, 1.25), R=(-.34, -.98, 1.02), palma=((0, -1, 0),) * 2, cierra=(.1, .1), ojos=(q, 0), parp=.06, cejas=(.9, -.4)); el.update(L=(.86, -.80, 1.12), R=(.36, -.80, 1.12), palma=((0, -1, 0),) * 2, cierra=(.05, .05), ojos=(-q, 0), parp=0); re.update(ojos=(q, 0), parp=.34)
        elif pl == 'G':  # otra
            camara((.0, -2.02 + .10 * suave(t, 0, 1.5), 1.44), (.0, -.6, 1.30), 43); no.update(giro=-6, cab=(6, 12, -4), ojos=(6, 0), cejas=(.4, .2), parp=.20, L=(.30, -1.0, 1.06), palma=((-1, 0, .2), None), cierra=(.15, .3)); el.update(cab=(0, 24, 0)); re.update(cab=(0, -20, 0))
        elif pl == 'I':  # el vecino también baila
            camara((.0, 37.90, 1.30), (.0, 40, 1.22), 40); ver(P.todo + E.todo + R.todo, False); av.update(loc=(.05 * s1, 40.30, .26 + .05 * abs(s1)), giro=10 * s2, cab=(8 * s1, 0, 13 * s1), cejas=(.7, 0), parp=.10, boca=.4 * abs(s1), alas=((60 + 35 * s1, 40), (60 - 35 * s1, 40)))
        else:            # todo para tu Tesla
            camara((.0, -4.0 + .22 * suave(t, 0, 6), 1.42), (.0, .1, 1.04), 53); no.update(cab=(-1 + 3 * math.sin(t * 3) * (bn > .1), 0, 0), cejas=(.5, 0), L=(.22, -1.02, 1.02 + .03 * math.sin(t * 5)), palma=((0, -1, .1), None), cierra=(.15, .3), loc=(0, -.70, 0)); q = .5 + .5 * s1; el.update(cab=(0, 6, -7 * s1), lad=-4 * s1, L=(.82, -.80, .95 + .2 * q), R=(.38, -.82, .95 + .2 * (1 - q)), palma=((0, -1, 0),) * 2, cierra=(.05, .05), cejas=(1, 0)); re.update(cab=(5 * s1, 0, 4 * s1), lad=3 * s1)
        if ojb: emision(ojb, 1.5 if pl == 'F' else (.35 if pl == 'G' else 0), (.9, .9, .9))
        if pl == 'G': LP.data.energy = 0; bpy.data.objects['Lcal'].data.energy = base['Lcal'] * .30; bpy.data.objects['Lfri'].data.energy = base['Lfri'] * .30
        P.pon(**no); E.pon(**el); R.pon(**re); A.pon(**av); return pl

    def cajas():
        d = {}
        for n, r in (('noel', P), ('elfo', E), ('reno', R)):
            if not r.todo[1].hide_render: q = r.c.matrix_world; d['h' + n] = [q @ V((x, -.12, z)) for x in (-.21, .21) for z in (-.04, .38)]
        if not A.todo[0].hide_render: q = A.c.matrix_world; d['pavo'] = [q @ V((x, -.05, z)) for x in (-.16, .16) for z in (-.14, .20)]
        d['pan'] = [PA.matrix_world @ V((x, -.02, z)) for x in (-.25, .25) for z in (-.165, .165)]; return recuadros(d)
    if __name__ == '__main__': dibuja(aplica, cajas, sys.argv[1:6])
