from sonido import *
DUR, LI = datos('taladro'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 184
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .025); tu = midi(seq(DECK, -24, .4), 58, bp, 95); pz = midi(seq(DECK, 0, .3), 45, bp, 95); mc = midi(marcha(8, SOLM), 45, bp, 75)
for t0, d, g in ((0, 3.2, 1), (5.1, 1.75, .8)):
    for a, k in ((tu, .22), (pz, .32), (mc, .2)): pon(mus, seg(a, d), t0, k * g)
for t in (.12, 2.95): pon(fx, taladrada(.16), t, .16)
pon(mus, seg(midi([(0, 4, 40), (0, 4, 47), (1, 3, 46)], 44, 60, 75), 1.9), 3.2, .16)
for t in (5.24, 5.53, 5.81, 6.52, 6.72): pon(fx, golpe(150, .16, .5), t, .38)
pon(fx, taladrada(1.30), 7.13, .40); pon(fx, calambre(.36), 8.40, .42); pon(fx, golpe(60, .6, .8), 8.70, .7); pon(fx, apagon(1.3), 8.72, .45)
for i in range(5): pon(fx, clic(700), 8.95 + .22 * i, .22)   # las ventanas de enfrente, una a una
for t in (10.95, 11.25): pon(fx, grillo(.3), t, .05)
pon(fx, clic(2300), 12.05, .5); pon(fx, filtro(ruido(1.8), 2500, 9000) * np.linspace(1, 0, int(1.8 * SR)), 12.1, .035)
for t in (14.35, 14.57): pon(fx, clic(1500), t, .3); pon(fx, bip(100, .08), t, .2)
pon(fx, clic(900), 14.85, .7); pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.8, 51)], 61, 130, 110), 1.5), 15.0, .24); pon(fx, subida(420, 260, .6), 15.7, .10)
remate(mus, fx, 17.0, 4.72, JINGLE2, 205)
pon(fx, subida(700, 250, .4), 21.7, .14); pon(fx, golpe(110, .3, 1.), 22.12, .7); pon(fx, metal(2300, .8), 22.13, .14); pon(fx, filtro(ruido(.5), 2500, 11000) * env(T(.5), .002, .10), 22.13, .3)
pon(fx, taladrada(.30), 22.95, .30); pon(fx, taladrada(.45), 23.4, .34); pon(mus, seg(midi([(a + 0, d, n) for a, d, n in seq('G4 G4 G4 - G5:2', -12, .6)], 61, 230, 110), 1.6), 23.4, .2)
cierra('taladro', mus, fx, DUR, LI, pan=dict(noelb=.18, noelc=.18, renoc=-.1))
