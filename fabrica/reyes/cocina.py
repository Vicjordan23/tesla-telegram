"""Decorados reutilizables: la cocina (de noche o con la luz dada)."""
from types import SimpleNamespace
from nucleo import *
import nucleo as N


def cocina():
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
    pan = mat('pant', (1, .42, .06), .4, em=5); caja('afp', (0, -.170, .315), (.22, .012, .075), mat('negro', (0, 0, 0)), AF, .012); tc_ = bpy.data.curves.new('dig', 'FONT'); tc_.size = .062; tc_.align_x = 'CENTER'; tc_.align_y = 'CENTER'; DG = bpy.data.objects.new('dig', tc_); N.C.objects.link(DG); DG.parent = AF; DG.location = (0, -.178, .315); DG.rotation_euler.x = math.pi / 2; tc_.materials.append(pan); tc_.body = '200°'; tc_.font = bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', check_existing=True)
    laf = luz('Laf', 'POINT', (.60, -.36, Z + .22), 0, (1, .42, .08), .08); vap = []
    luz('Lnoche', 'AREA', (-.55, 2.9, 1.6), 45, (.35, .52, 1), 1.0, (-.3, 0, .6)); luz('Lcam', 'AREA', (-1.3, -2.6, 2.5), 90, (.55, .68, 1), 1.6, (0, .4, .8)); luz('Lgui', 'AREA', (0, 1.9, 2.25), 24, (1, .60, .28), 2.2, (0, .5, .7)); LR = luz('Lrim', 'AREA', (1.6, 1.6, 2.0), 38, (1, .62, .32), .8, (0, .5, .9)); LP = luz('Lpas', 'SPOT', (-2.6, -1.5, 1.9), 0, (1, .80, .55), .15, (0, .6, .8), 60); LL = [luz('Llam', 'SPOT', (x, .1, 1.98), 0, (1, .80, .56), .10, (x, .2, 0), 120) for x in (-.5, .5)]; LF = luz('Lfr', 'AREA', (0, -2.8, 1.9), 0, (1, .84, .66), 1.6, (0, .5, .8))

    def noche(k):
        """k=0 a oscuras, k=1 con la luz encendida"""
        emision(lam, 14 * k); LF.data.energy = 48 * k; LP.data.energy = 0
        for l in LL: l.data.energy = 75 * k
    return SimpleNamespace(**locals())
