from sonido import *
DUR, LI = datos('dicho'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE); rr = np.random.default_rng(3)
pon(fx, filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * T(DUR))), 0, .07)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
tic = lambda a, b, g=.10: [pon(fx, clic(2400 if i % 2 else 1900), a + .25 * i, g) for i in range(int((b - a) / .25))]
pon(mus, seg(midi([(i, .3, n) for i, n in enumerate((43, 50, 46, 50) * 4)], 45, 150, 92), 6.0), 0, .30)
for i in range(7): pon(fx, fru(.3), .2 + .9 * i, .05)
pon(fx, clic(1500), 4.75, .4); pon(fx, bip(1175, .08), 4.8, .12); [pon(fx, golpe(170, .08, .7), 6.35 + .2 * i, .16) for i in range(5)]; susto(6.3, 1.2, .16)
tic(7.65, 8.55, .22); pon(fx, clic(1200), 8.55, .6); pon(fx, bip(1568, .25), 8.57, .22); pon(fx, metal(1500, .9), 8.6, .10)
trompa(9.55, .16); [pon(fx, plas(.08), 10.3 + .12 * i, .22) for i in range(3)]; pon(fx, grillo(.3), 11.65, .06)
pon(mus, seg(midi([(0, 4, n) for n in (62, 66, 69, 74)], 48, 90, 95), 1.6), 13.75, .22); pon(mus, seg(midi([(i * .125, 1, n) for i, n in enumerate((62, 66, 69, 74, 78, 81, 86, 90))], 46, 90, 95), 2.2), 13.9, .26); [pon(fx, golpe(62, .2, .2), 14.4 + .5 * i + .14 * j, .5) for i in range(3) for j in (0, 1)]
for p, o, g in ((58, -24, .16), (21, 0, .13), (45, 0, .16)): pon(mus, seg(midi([(a, d * .8, n + o) for a, d, n in al], p, 230, 88), 4.2), 16.0, g)
for i in range(30): pon(fx, filtro(np.sign(np.sin(2 * np.pi * np.cumsum(np.full(int(.08 * SR), rr.uniform(130, 330))) / SR)), 200, 1500) * env(T(.08), .01, .04), 16.1 + .14 * i, .05)
remate(mus, fx, 20.4, 5.9, JINGLE2, 205); cierra('dicho', mus, fx, DUR, LI, pan=dict(renok=-.2, elfoj=-.05, noelp=.1, noelq=0, pavoj=.25))
