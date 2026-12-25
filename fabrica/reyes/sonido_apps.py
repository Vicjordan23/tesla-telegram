from sonido import *
DUR, LI = datos('apps'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE)
pon(fx, filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * T(DUR))), 0, .07)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
error = lambda t: [pon(fx, bip(f, .16), t + .17 * i, .22) for i, f in enumerate((330, 247))]
tema(0, 3.0, 160, .8); pon(fx, bip(1175, .08), .35, .2); pon(fx, bip(1568, .12), .45, .2); error(3.22); pasos(3.8, 5, g=.18); trompa(5.0, .09); pasos(5.9, 4, g=.2)
banda(7.6, 1.8, 260, .8); [pon(fx, bip(700 + 45 * i, .05), 7.72 + 1.35 * i / 20, .16) for i in range(20)]; pon(fx, bip(880, .1), 9.3, .2); error(10.05); pon(fx, bip(1175, .1), 10.85, .2)
[pon(fx, clic(1500), 11.8 + .3 * i, .45) for i in range(5)]; pon(fx, subida(700, 160, .5), 13.3, .22); trompa(13.55, .13); pon(fx, grillo(.3), 14.3, .07)
pasos(14.7, 3, g=.18); pon(fx, bip(1568, .10), 15.95, .3); pon(fx, bip(2093, .22), 16.07, .3); [pon(fx, campana(f, 1.), 16.3 + .09 * i, .12) for i, f in enumerate((784, 988, 1175, 1568))]
pasos(17.3, 5, g=.18); pon(fx, grillo(.4), 18.9, .09); trompa(19.1, .11)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('apps', mus, fx, DUR, LI, pan=dict(noelx=-.2, elfom=.2, noelq=-.1))
