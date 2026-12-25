from sonido import *
DUR, LI = datos('aparca'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE)
pon(fx, filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * T(DUR))), 0, .07)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
mt = lambda d, a, z: np.sin(2 * np.pi * np.cumsum(np.linspace(a, z, int(d * SR))) / SR) * np.minimum(1, np.minimum(T(d) / .05, (d - T(d)) / .1))
tema(0, 2.9, 160, .8); pon(fx, mt(2.4, 260, 150), 0, .07); pon(fx, bip(1175, .08), 3.1, .25); pon(fx, bip(1568, .12), 3.2, .25); pasos(3.4, 3, g=.18)
t = 5.1
while t < 8.0: k = (t - 5.1) / 2.9; pon(fx, bip(1000, .07), t, .17); t += .42 - .32 * k
pon(fx, bip(1000, .5), 8.0, .15); pon(fx, mt(3.2, 150, 320) * np.linspace(1, .5, int(3.2 * SR)), 5.0, .07); pasos(4.9, 8, g=.2); [pon(fx, campana(f, 1.), 8.55 + .09 * i, .12) for i, f in enumerate((784, 988, 1175))]; pon(fx, clic(2300), 8.75, .3)
pasos(10.9, 4, g=.18); pon(fx, grillo(.3), 12.5, .08); [pon(fx, subida(500, 800, .14), a, .10) for a in (13.05, 13.8)]; trompa(16.0 - .15, .08)
pon(fx, filtro(ruido(3.8), 200, 900) * (.6 + .4 * np.sin(2 * np.pi * .5 * T(3.8))), 16.4, .22); pon(mus, seg(midi([(x, y * .9, n - 12) for x, y, n in seq(NOCHE)], 73, 90, 80), 3.7), 16.45, .22); pon(fx, fru(.35), 18.4, .22); trompa(19.1, .11)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('aparca', mus, fx, DUR, LI, pan=dict(noelx=-.05, elfom=-.25, noelq=-.05))
