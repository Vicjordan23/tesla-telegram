from sonido import *
DUR, LI = datos('avisos'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(DECK); rr = np.random.default_rng(4)
pon(fx, filtro(ruido(DUR), 200, 1400) * (.7 + .3 * np.sin(2 * np.pi * .3 * T(DUR))), 0, .07)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
[pon(fx, bip(1320, .08), .1 + .16 * i, .16) for i in range(2)]; pon(mus, seg(midi([(i, .3, n) for i, n in enumerate((43, 50, 46, 50) * 3)], 45, 150, 92), 3.1), 0, .28)
susto(3.42, 2.0, .28); [pon(fx, golpe(50, .4, .3), 3.3 + .55 * i, .5) for i in range(4)]; pon(fx, bip(980, .12), 5.3, .2)
for p, o, g in ((58, -24, .18), (45, 0, .26), (71, 12, .11)): pon(mus, seg(midi([(a, d * .5, n + o) for a, d, n in al], p, 150, 96), 9.2), 5.45, g)
for t in (5.4, 7.7, 9.9, 12.1): pon(fx, clic(1200), t, .4); pon(fx, filtro(ruido(.12), 2000, 9000) * env(T(.12), .005, .04), t, .25)
for i in range(9): pon(fx, fru(.18), 5.6 + .24 * i, .14); (i % 3 == 1) and pon(fx, np.sin(2 * np.pi * np.cumsum(1500 + 500 * np.sin(2 * np.pi * 9 * T(.15))) / SR) * env(T(.15), .02, .06), 5.6 + .24 * i, .06)
pon(mus, seg(midi([(i * .125, 1, n) for i, n in enumerate((67, 71, 74, 79, 83, 86, 91))], 46, 90, 95), 1.6), 8.4, .24); [pon(fx, golpe(62, .2, .2), 8.6 + .5 * i + .14 * j, .4) for i in range(2) for j in (0, 1)]
for i in range(4): t = 10.72 + .42 * i; pon(fx, clic(2600), t, .5); pon(fx, subida(3000, 6000, .2), t + .02, .03)
[pon(fx, plas(.1), 12.3 + .33 * i, .2) for i in range(4)]; pon(mus, midi([(i * .5, .6, n) for i, n in enumerate((79, 74, 71, 74, 72, 71))], 10, 120, 85), 12.4, .2)
pon(fx, rasca(.3), 14.6, .35); pon(fx, grillo(.3), 15.0, .06); trompa(17.0, .14); pon(fx, grillo(.35), 17.8, .07); pon(fx, grillo(.35), 18.5, .07); pon(fx, bip(660, .12), 20.2, .2)
remate(mus, fx, 20.8, 6.0, DECK, 200); cierra('avisos', mus, fx, DUR, LI, pan=dict(noelp=.1, noelq=.05, elfoj=-.2))
