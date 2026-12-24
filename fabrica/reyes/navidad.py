"""Muñecos propios de Navidad: Papá Noel, duende, reno con jersey, pavo y robot de juguete."""
from nucleo import *
import nucleo as N

HILO = (0, 0, 1)


def noel(n='noel'): return Rey(n, (.80, .50, .38), (.86, .84, .80), (.52, .012, .02), (.52, .012, .02), gema=(.02, .02, .022), tipo='noel', gordo=1.14, pelaje=True)


def sin_capa(r, hebilla=True):
    """abrigo sin capa y cinturón con hebilla"""
    r.def_ = [x for x in r.def_ if x[0] != r.capa]; r.todo.remove(r.capa); bpy.data.objects.remove(r.capa)
    if hebilla:
        au = mat('hebilla', (1, .62, .18), .22, me=1); y = -.228 * .87 * r.faja_g - .030
        for c, s_ in (((0, 0, .032), (.10, .014, .014)), ((0, 0, -.032), (.10, .014, .014)), ((-.043, 0, 0), (.014, .014, .078)), ((.043, 0, 0), (.014, .014, .078))):
            o = caja('heb', (0, 0, 0), s_, au, r.r, .004); o.data.transform(Matrix.Translation(V(c) + V((0, y, .50)))); r.def_.append((o, r._co(o))); r.todo.append(o)
    return r


def papa_noel(n='noel'): r = noel(n); r.faja_g = 1.14; return sin_capa(r)


def duende(n='elfo'):
    r = Rey(n, (.82, .52, .40), (.42, .17, .04), (.04, .26, .09), (.04, .26, .09), oro=(1, .62, .18), gema=(.62, .03, .04), tipo='elfo', barba='no', joven=True, esc=.80); r.faja_g = 1.; return sin_capa(r)


def ojo(n, par, p, r, iris=(.09, .045, .02), parpado=None):
    """globo, pupila y párpado; devuelve (pupila, párpado)"""
    k = r / .036; e = vacio(n + 'ojo', par, p); esf(n + 'gl', (0, 0, 0), (r, r * .95, r * 1.1), mat('ojo', (.92, .92, .9), .18, coat=1), e, 24); q = vacio(n + 'pup', e)
    esf(n + 'iris', (0, -.0245 * k, 0), (.0205 * k, .0125 * k, .0225 * k), mat(n + 'iris', iris, .2, coat=1), q, 18); esf(n + 'pu', (0, -.0335 * k, 0), (.0125 * k, .006 * k, .014 * k), mat('negro', (0, 0, 0)), q, 14); esf(n + 'br', (.007 * k, -.0385 * k, .009 * k), (.0040 * k, .002 * k, .0045 * k), mat('brillo', (1, 1, 1), .2, em=2.2), q, 8)
    pa = vacio(n + 'par', e); torno(n + 'parp', [(1.13 * r * math.cos(a), 1.21 * r * math.sin(a)) for a in np.linspace(0, math.pi / 2, 9)], parpado, pa, 24); return q, pa


def cuernos(par, m, k=1., n='cuerno'):
    """dos cornamentas simples sobre `par`"""
    for x in (-1, 1):
        for pts, rs in ((((.05, 0, 0), (.10, .02, .10), (.17, .03, .20), (.20, .0, .32), (.17, -.03, .42)), (.021, .019, .017, .014, .007)), (((.115, .02, .12), (.10, -.05, .18), (.085, -.07, .25)), (.014, .012, .006)), (((.18, .02, .23), (.25, .01, .28), (.29, -.01, .36)), (.014, .011, .006))):
            t = Tubo(n, m, 18, 10); t.o.parent = par; t.pon([V((x * a * k, b * k, c * k)) for a, b, c in pts], [r * k for r in rs])


class Reno(Rey):
    """Cuerpo de persona con jersey de punto; cabeza de reno y pezuñas."""
    def __init__(s, n, jersey, nariz=(.05, .02, .015), col=(.36, .185, .085), brilla=0, dibujo=(.86, .84, .80), esc=1.):
        super().__init__(n, col, col, jersey, jersey, oro=(.86, .84, .80), gema=dibujo, tipo='elfo', barba='no', gordo=1.05, pelaje=True, esc=esc); s.faja_g = 1.05
        for o in s.c.children_recursive: s.todo.remove(o) if o in s.todo else None
        for o in list(s.c.children_recursive): bpy.data.objects.remove(o)
        for k in ('ba', 'bo', 'le', 'co'): setattr(s, k, vacio(n + k, s.c))
        sin_capa(s, False); pi = mat(n + 'piel', col); os = mat(n + 'osc', tuple(v * .45 for v in col), .8); cr = mat(n + 'crema', (.72, .52, .34), .8, sheen=.4); c = s.c; as_ = mat('asta', (.50, .34, .19), .6, bump=.4, esc=30)
        fundir(n + 'cab', [((0, 0, .06), (.095, .09, .10)), ((0, .01, .17), (.128, .130, .140)), ((0, -.10, .125), (.098, .11, .088)), ((0, -.20, .10), (.082, .10, .070))], pi, c, .011, 6)
        fundir(n + 'morro', [((0, -.275, .098), (.082, .062, .060)), ((-.045, -.285, .085), (.05, .05, .045)), ((.045, -.285, .085), (.05, .05, .045))], cr, c, .009, 5); esf(n + 'nar', (0, -.345, .132), (.046, .036, .036), mat(n + 'nariz', nariz, .15, coat=1, em=brilla), c, 24)
        s.jaw = vacio(n + 'jaw', c, (0, -.09, .062)); fundir(n + 'mand', [((0, -.05, -.015), (.060, .08, .026)), ((0, -.15, -.012), (.064, .062, .028))], cr, s.jaw, .008, 5); esf(n + 'boca', (0, -.17, .054), (.060, .105, .018), mat('boca', (.10, .012, .012), .6), c, 20)
        s.oj = []; s.par = []; s.ce = []
        for x in (-1, 1):
            q, p = ojo(n, c, (x * .064, -.115, .215), .038, parpado=pi); s.oj.append(q); s.par.append(p)
            b = vacio(n + 'cej', c, (0, .012, .034)); w = vacio(n + 'ceja', b, (x * .064, -.145, .232)); s.ce.append(w); esf(n + 'cejam', (0, 0, 0), (.036, .012, .011), os, w, 14)
            o = fundir(n + 'oreja', [((x * .05, 0, 0), (.055, .018, .030)), ((x * .10, 0, .004), (.05, .015, .022))], pi, c, .006, 4); o.location = (x * .11, .03, .225); o.rotation_euler = (0, -x * .25, 0); o = esf(n + 'orejai', (x * .195, .014, .243), (.045, .010, .015), cr, c, 14); o.rotation_euler = (0, -x * .25, 0)
        s.as_ = vacio(n + 'astas', c, (0, .03, .29)); cuernos(s.as_, as_, .95); fundir(n + 'flequi', [((0, -.05, .30), (.035, .05, .03)), ((.03, -.02, .31), (.03, .045, .025)), ((-.03, -.03, .305), (.03, .045, .025))], os, c, .008, 3)
        for k in 'LR':
            for o in arbol(s.ma[k].o)[1:]: s.todo.remove(o); bpy.data.objects.remove(o)
            h = esf(n + 'pez', (0, .035, 0), (.052, .062, .048), os, s.ma[k].o, 20); s.ma[k].de = []; s.ma[k].pu = vacio(n + 'nada', s.ma[k].o); s.todo += [h]
        # cenefa del jersey
        for o in (s.fr, s.faja): s.def_ = [x for x in s.def_ if x[0] != o]; bpy.data.objects.remove(o)
        d = mat(n + 'dib', dibujo, .9, sheen=.4)
        for z, k, w, h, pic in ((.76, 22, .010, .010, 0), (.69, 18, .015, .024, .012), (.62, 22, .010, .010, 0), (.54, 18, .015, .024, .012), (.46, 22, .010, .010, 0)):
            R = float(np.interp(z, (.46, .54, .64, .74, .83), (.232, .235, .235, .225, .200))) * 1.05 + .003
            for i in range(k): a = 2 * math.pi * i / k; o = esf(n + 'copo', (0, 0, 0), (w, .008, h), d, s.r, 8); o.data.transform(Matrix.Rotation(a + math.pi / 2, 4, 'Z')); o.data.transform(Matrix.Translation((R * math.cos(a), .86 * R * math.sin(a), z + pic * (-1) ** i))); s.def_.append((o, s._co(o)))
        s.todo = arbol(s.r) + s.pie + [x.o for x in s.man.values()] + list(s.puno.values()) + [q for k in 'LR' for q in arbol(s.ma[k].o)]

    def pon(s, boca=0, masca=0, **k):
        super().pon(boca=boca, **k); s.jaw.rotation_euler = (math.radians(3 + 20 * boca), 0, math.radians(6 * math.sin(masca))); s.jaw.location.x = .012 * math.sin(masca); return s


class Pavo:
    """Pavo con una diadema de cuernos. Mira hacia -Y; mide unos 95 cm."""
    def __init__(s, n='pavo'):
        pl = mat(n + 'plu', (.17, .070, .028), .7, sheen=.5, bump=.7, esc=38); os = mat(n + 'osc', (.065, .028, .014), .7, sheen=.4); cl = mat(n + 'cla', (.62, .40, .20), .8, sheen=.4); ro = mat(n + 'roj', (.62, .025, .03), .35, sss=.15, coat=.3); az = mat(n + 'cara', (.42, .27, .33), .55, sss=.1, bump=.3, esc=50); pi = mat(n + 'pico', (1, .52, .08), .35, coat=.3); pt = mat(n + 'pata', (.80, .36, .07), .5)
        s.r = vacio(n); s.t = vacio(n + 'T', s.r, (0, 0, .30)); fundir(n + 'cuerpo', [((0, .02, .10), (.235, .25, .215)), ((0, -.09, .16), (.18, .17, .18)), ((0, .16, .16), (.15, .15, .13)), ((0, -.10, .30), (.10, .09, .10))], pl, s.t, .016, 8, .004, 26)
        s.cola = vacio(n + 'cola', s.t, (0, .20, .16)); s.plu = []
        for capa, (L, w, k, m1) in enumerate(((.42, .070, 13, pl), (.30, .058, 11, os))):
            for i in range(k):
                a = math.radians(-82 + 164 * i / (k - 1)); e = vacio(n + 'pl', s.cola, (0, .03 - .035 * capa, 0)); esf(n + 'p1', (0, 0, L * .62), (w, .010, L * .46), m1, e, 18); esf(n + 'p2', (0, -.004, L * .93), (w * .92, .010, L * .15), cl, e, 16); esf(n + 'p3', (0, -.007, L * .83), (w * .80, .010, L * .07), os, e, 14); s.plu.append((e, a))
        s.ala = {}
        for k, x in (('L', 1), ('R', -1)):
            e = vacio(n + 'ala' + k, s.t, (x * .205, -.03, .22)); fundir(n + 'alam', [((x * .02, 0, -.05), (.045, .085, .085)), ((x * .03, -.01, -.14), (.034, .075, .085)), ((x * .03, -.02, -.23), (.026, .055, .07))], pl, e, .010, 5); [esf(n + 'dd', (x * .034, -.055 + .036 * i, -.285 + .012 * i), (.017, .021, .052), os, e, 12) for i in range(3)]; s.ala[k] = e
        s.pat = []
        for x in (-1, 1):
            e = vacio(n + 'pata', s.r, (x * .10, .02, .26)); cil(n + 'pt', (0, 0, .04), (0, 0, -.23), .017, pt, e); [cil(n + 'dedo', (0, 0, -.235), (.075 * math.sin(a), -.085 * math.cos(a), -.248), .014, pt, e, .008) for a in (-.6, 0, .6)]; cil(n + 'dedo', (0, 0, -.235), (0, .05, -.248), .012, pt, e, .008); s.pat.append(e)
        s.cu = Tubo(n + 'cuello', az, 26, 20); s.cu.o.parent = s.t; c = s.c = vacio(n + 'C', s.t, (0, -.16, .60)); fundir(n + 'cabm', [((0, 0, .02), (.082, .088, .088)), ((0, -.03, -.01), (.070, .075, .065))], az, c, .008, 5)
        s.ps = vacio(n + 'ps', c, (0, -.085, .008)); s.pb = vacio(n + 'pb', c, (0, -.08, -.004)); o = torno(n + 'pic1', [(.042, 0), (.036, .035), (.020, .075), (.002, .10)], pi, s.ps, 24); o.rotation_euler.x = math.radians(97); o.scale = (1, .62, 1); o = torno(n + 'pic2', [(.034, 0), (.028, .03), (.015, .06), (.002, .075)], pi, s.pb, 24); o.rotation_euler.x = math.radians(97); o.scale = (1, .40, 1); esf(n + 'bo', (0, -.095, .0), (.026, .03, .008), mat('boca', (.10, .012, .012), .6), c, 14)
        s.mo = Tubo(n + 'moco', ro, 16, 12); s.mo.o.parent = c; s.bar = vacio(n + 'barb', c, (0, -.06, -.05)); fundir(n + 'barbm', [((0, 0, -.02), (.028, .022, .04)), ((0, .008, -.07), (.024, .02, .045)), ((.012, .01, -.10), (.014, .014, .025))], ro, s.bar, .006, 4); [esf(n + 've', (.05 * math.cos(a) , .012 + .035 * math.sin(a), -.075 - .015 * (i % 3)), .016, ro, c, 10) for i, a in enumerate(np.linspace(0, 6.28, 9)[:-1])]
        s.oj = []; s.par = []; s.ce = []
        for x in (-1, 1): q, p = ojo(n, c, (x * .046, -.052, .052), .036, (.30, .13, .02), az); s.oj.append(q); s.par.append(p); w = vacio(n + 'ce', c, (x * .048, -.082, .105)); esf(n + 'cej', (0, 0, 0), (.030, .009, .008), os, w, 12); s.ce.append(w)
        s.di = vacio(n + 'diad', c, (0, .015, .095)); aro(n + 'dia', (0, 0, -.06), .088, .008, mat('diad', (.75, .03, .04), .4), s.di, (math.pi / 2, 0, 0), 30); cuernos(s.di, mat('fieltro', (.46, .25, .09), .95, sheen=.6), .52, n + 'cu'); [esf(n + 'casc', (x * .035, -.02, .025), .014, mat('cascabel', (1, .62, .18), .2, me=1), s.di, 12) for x in (-1, 0, 1)]
        s.todo = arbol(s.r)

    def pon(s, loc=(0, 0, 0), giro=0, incl=0, cab=(0, 0, 0), cuello=(0, 0, 0), boca=0, parp=0, ojos=(0, 0), cejas=(0, 0), alas=((0, 0), (0, 0)), cola=.0, paso=None, diad=0):
        """alas=((L abre, L adelante), (R...)) en grados; cola 0 plegada, 1 abanico"""
        g = math.radians; b = 0 if paso is None else .02 * abs(math.sin(paso)); s.r.location = V(loc) + V((0, 0, b)); s.r.rotation_euler = (0, 0 if paso is None else g(5 * math.sin(paso)), g(giro)); s.t.rotation_euler = (g(incl), 0, 0); p = V((0, -.16, .60)) + V(cuello); s.c.location = p; s.c.rotation_euler = (g(cab[0]), g(cab[2]), g(cab[1])); s.cu.pon([(0, -.09, .28), (0, -.17, .38), (cuello[0] * .5, -.16, .48 + cuello[2] * .5), p + V((0, .012, -.02))], [.088, .062, .050, .052])
        for (k, x), (ab, ad) in zip((('L', 1), ('R', -1)), alas): s.ala[k].rotation_euler = (g(-ad), g(-x * ab), 0)
        for e, a in s.plu: e.rotation_euler = (g(-14), a * mez(.22, 1, cola), 0)
        for i, e in enumerate(s.pat): e.rotation_euler.x = 0 if paso is None else .5 * math.sin(paso + i * math.pi)
        s.ps.rotation_euler.x = g(-9 * boca); s.pb.rotation_euler.x = g(24 * boca)
        for q in s.oj: q.rotation_euler = (g(-ojos[1]), 0, g(ojos[0]))
        for q in s.par: q.rotation_euler.x = g(mez(-26, 62, parp))
        for x, q in zip((-1, 1), s.ce): q.location.z = .108 + .020 * cejas[0]; q.rotation_euler = (0, g(-x * 24 * cejas[1] + x * 6 * cejas[0]), 0)
        w = .012 * math.sin((cab[1] + cab[2]) * .2); s.mo.pon([(0, -.075, .045), (.030, -.105, .04), (.045 + w, -.125, .0), (.048 + w * 2, -.128, -.05)], [.012, .013, .013, .009]); s.bar.rotation_euler = (g(8 * boca), g(-cab[2] * .7), 0); s.di.rotation_euler = (0, g(diad), 0); return s


class Robot:
    """Robot de juguete a pilas, de unos 34 cm. Mira hacia -Y."""
    def __init__(s, n='robot'):
        ro = mat(n + 'roj', (.75, .03, .03), .25, coat=.8); am = mat(n + 'ama', (1, .55, .03), .3, coat=.6); gr = mat(n + 'gri', (.55, .58, .62), .3, me=.8); ne = mat('negro', (0, 0, 0)); s.luz = mat(n + 'led', (.25, .9, 1), .4, em=0)
        s.r = vacio(n); caja(n + 'cu', (0, 0, .13), (.17, .12, .14), ro, s.r, .02); caja(n + 'pa', (0, -.062, .14), (.11, .008, .07), am, s.r, .004); s.bot = [esf(n + 'bo', (-.03 + .03 * i, -.068, .14), .010, mat(f'{n}b{i}', c, .4, em=1.5), s.r, 12) for i, c in enumerate(((1, .1, .05), (.1, 1, .3), (.2, .4, 1)))]
        s.c = vacio(n + 'C', s.r, (0, 0, .215)); cil(n + 'cue', (0, 0, -.02), (0, 0, .02), .028, gr, s.c); caja(n + 'cab', (0, 0, .065), (.14, .11, .095), am, s.c, .018); caja(n + 'vis', (0, -.054, .072), (.112, .008, .046), ne, s.c, .006); [esf(n + 'oj', (x * .030, -.060, .072), (.016, .006, .016), s.luz, s.c, 14) for x in (-1, 1)]; s.boc = caja(n + 'boc', (0, -.057, .032), (.06, .006, .010), s.luz, s.c, .002); cil(n + 'an', (0, 0, .11), (0, 0, .165), .005, gr, s.c); esf(n + 'anb', (0, 0, .172), .015, s.luz, s.c, 14)
        s.br = {}
        for k, x in (('L', 1), ('R', -1)): e = vacio(n + 'br' + k, s.r, (x * .10, 0, .175)); cil(n + 'b1', (0, 0, 0), (x * .012, 0, -.09), .014, gr, e); aro(n + 'pin', (x * .012, 0, -.108), .018, .007, ro, e, (math.pi / 2, 0, 0), 20); esf(n + 'hom', (0, 0, 0), .022, ro, e, 14); s.br[k] = e
        for x in (-1, 1): caja(n + 'pie', (x * .045, -.01, .025), (.06, .11, .05), gr, s.r, .012); cil(n + 'pi', (x * .045, 0, .04), (x * .045, 0, .08), .018, ne, s.r)
        s.todo = arbol(s.r)

    def pon(s, loc=(0, 0, 0), giro=0, on=0, t=0, tumba=0):
        g = math.radians; k = on; s.r.location = V(loc) + V((0, 0, .018 * abs(math.sin(t * 17)) * k)); s.r.rotation_euler = (g(tumba), g(5 * math.sin(t * 17) * k), g(giro + 9 * math.sin(t * 8.5) * k)); s.c.rotation_euler = (0, 0, g(28 * math.sin(t * 12) * k)); s.br['L'].rotation_euler.x = g(-90 + 80 * math.sin(t * 17)) * k; s.br['R'].rotation_euler.x = g(-90 - 80 * math.sin(t * 17)) * k
        emision(s.luz, 7 * k * (.6 + .4 * math.sin(t * 25))); s.boc.scale = (1, 1, 1 + 1.6 * abs(math.sin(t * 20)) * k); return s


def monigote(par, y=.262, z=.20):
    """muñeco de papel de los Santos Inocentes, pegado en la espalda"""
    MO = vacio('moni', par, (0, y, z)); pa = mat('papelm', (.95, .95, .92), .8, em=.08); tn = mat('tintam', (.03, .03, .035), .6)
    pts = [(-.035, .15), (-.045, .20), (-.02, .24), (.02, .24), (.045, .20), (.035, .15), (.13, .13), (.13, .08), (.045, .08), (.045, .0), (.08, -.14), (.025, -.14), (0, -.03), (-.025, -.14), (-.08, -.14), (-.045, .0), (-.045, .08), (-.13, .08), (-.13, .13)]
    o = malla('mon', [(x, 0, z_) for x, z_ in pts], [tuple(range(len(pts)))], pa, MO, False); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .004
    for x in (-.017, .017): esf('mo', (x, .004, .205), (.006, .003, .008), tn, MO, 10)
    b = Tubo('mob', tn, 12, 8); b.o.parent = MO; b.pon([(-.02, .005, .182), (0, .005, .172), (.02, .005, .182)], [.003]); return MO
