from sonido import *
DUR, LI = datos('cuadro'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(DECK); rr = np.random.default_rng(5)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .03)
tema = lambda a, d, bp, g=1., al=al: [pon(mus, seg(midi([(x, y * .4, n + o) for x, y, n in al], p, bp, 95), d), a, k * g) for p, o, k in ((58, -24, .20), (45, 0, .28))]
susto = lambda t, d=2., g=.2: pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 82), d), t, g)
trompa = lambda t, g=.13: pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.1), t, g)
tema(0, 3.1, 172); g_ = (3.75, 4.25, 7.45, 8.35)
pon(fx, golpe(300, .15, .9), g_[0], .5); pon(fx, metal(2300, .3), g_[0], .12); pon(fx, golpe(210, .2, 1.), g_[1], .7)
cae = lambda t0, n, k: [pon(fx, golpe(rr.uniform(130, 330), rr.uniform(.08, .2), rr.uniform(.6, 1.2)), t0 + rr.uniform(.1, .9), k * rr.uniform(.3, 1)) for _ in range(n)]
cae(4.35, 6, .25); pon(fx, grillo(.35), 5.2, .07); pon(fx, grillo(.3), 5.75, .06); pon(fx, subida(300, 700, .3), 6.9, .08); pon(fx, golpe(95, .4, 1.), g_[2], .9); cae(7.5, 10, .3)
pon(fx, subida(260, 800, .35), 7.95, .10); pon(fx, golpe(48, 1.0, 1.), g_[3], 1.1); pon(fx, filtro(ruido(1.6), 80, 2200) * env(T(1.6), .02, .45), g_[3], .75); cae(8.45, 46, .5); susto(8.4, 1.2, .18)
pon(mus, seg(midi([(i * .5, .8, n) for i, n in enumerate((67, 71, 74, 72, 71, 69, 71, 67))], 21, 130, 72), 2.4), 9.3, .12); pon(fx, metal(2600, .5), 9.7, .05)
pon(fx, grillo(.4), 11.8, .08); pon(fx, subida(600, 380, .15), 12.3, .05); pon(fx, campana(1568, .9), 12.65, .12)
pon(mus, seg(midi([(i, .3, n) for i, n in enumerate((43, 50, 46, 50, 43, 51))], 45, 150, 92), 2.5), 13.6, .28); pon(fx, golpe(150, .25, .8), 14.5, .5); pon(fx, golpe(170, .2, .8), 14.62, .35)
pon(mus, seg(midi([(0, 2, 62), (0, 2, 66), (0, 2, 69), (2, 4, 67), (2, 4, 71), (2, 4, 74)], 48, 90, 90), 3.6), 16.5, .22); pon(fx, filtro(ruido(.5), 500, 3500) * np.sin(np.pi * T(.5) / .5) ** 2, 18.2, .10); pon(fx, clic(700), 18.85, .3)
remate(mus, fx, 20.2, 6.0, DECK, 200); cierra('cuadro', mus, fx, DUR, LI, pan=dict(noelp=-.1, noelo=-.1, elfoj=.25, pavoj=.05))
