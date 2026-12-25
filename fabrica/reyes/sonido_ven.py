from sonido import *
DUR, LI = datos('ven'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); rr = np.random.default_rng(28)
pon(fx, filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * T(DUR))), 0, .07)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
pasos = lambda t, n, k=.28, g=.26: pon(mus, seg(midi([(i, .3, m) for i, m in enumerate(((43, 50, 46, 50, 43, 51, 44, 50) * 4)[:n])], 45, 150, 92), n * .4 + .2), t, g)
banda = lambda a, d, bp, g=1.: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 104), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28), (73, 12, .12))]
mt = lambda d, a, z: np.sin(2 * np.pi * np.cumsum(np.linspace(a, z, int(d * SR))) / SR) * np.minimum(1, np.minimum(T(d) / .05, (d - T(d)) / .1)); tema(0, 2.9, 160, .8); pon(fx, clic(1500), 3.5, .5); pon(fx, bip(1175, .08), 3.6, .2); pon(fx, bip(1568, .12), 3.7, .2)
[pon(fx, bip(1000, .20), 5.1 + .4 * i, .13 * (1 - i / 7)) for i in range(5)]; pon(fx, mt(2.0, 180, 520), 5.2, .08); pon(fx, filtro(ruido(1.8), 400, 3500) * np.linspace(1, 0, int(1.8 * SR)), 5.3, .18); trompa(6.5, .12); pasos(7.25, 4, g=.2); [pon(fx, clic(1500), 9.3 + .35 * i, .4) for i in range(4)]
for t, g in ((10.7, .5), (11.2, .4), (11.75, .7)): pon(fx, golpe(60, .6, .9), t, g); pon(fx, metal(900 + 500 * rr.random(), .9), t, g * .35); pon(fx, filtro(ruido(.8), 300, 4000) * env(T(.8), .005, .16), t, g * .7)
[pon(fx, bip(f, .22), 11.95 + .25 * i, .05) for i, f in enumerate((880, 660) * 5)]; pon(fx, golpe(500, .08, 1), 12.15, .2); pon(fx, mt(3.8, 90, 420) * np.linspace(.1, 1, int(3.8 * SR)), 12.4, .16); [pon(fx, golpe(50, .3, .5), 12.5 + .42 * i * (1 - .02 * i), .35 + .04 * i) for i in range(9)]; susto(13.3, 2.8, .18)
banda(16.2, 3.9, 300, 1.0); pon(fx, mt(1.9, 420, 380), 16.2, .10); pon(fx, mt(1.9, 380, 440), 18.2, .10); [pon(fx, plas(.08), 16.25 + .14 * i, .25) for i in range(27)]; [pon(fx, subida(1300, 700, .3), t, .09) for t in (16.5, 18.5)]; pon(fx, golpe(60, .6, .9), 20.05, .7)
remate(mus, fx, 20.2, 6.0, JINGLE2, 203); cierra('ven', mus, fx, DUR, LI, pan=dict(noelw=-.15, noelq=-.1, renom=.2))
