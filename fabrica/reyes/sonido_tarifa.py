from sonido import *
DUR, LI = datos('tarifa'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE)
pon(fx, filtro(ruido(DUR), 100, 500) / 3, 0, .05); nana = [(a, d * .9, n + 12) for a, d, n in al]
pon(mus, seg(midi(nana, 10, 120, 85), 4.8), 0, .32); pon(mus, seg(midi([(i, .8, n) for i, n in enumerate((43, 50, 55, 50) * 3)], 46, 120, 75), 4.8), 0, .16); pon(fx, grillo(.4), .1, .04); pon(fx, grillo(.4), 3.3, .04)
pon(fx, golpe(170, .12, .8), 4.25, .35); pon(fx, bip(880, .09), 4.4, .16); pon(fx, bip(1318, .12), 4.52, .16)
for i, t in enumerate((5.0, 6.2, 7.4, 8.6)):   # cada mes, la misma nana, más lenta y más desafinada; y el despertador
    for k in range(3): pon(fx, bip(1568 - 60 * i, .05), t + .02 + .09 * k, .14)
    x = midi(nana, 10, 190 - 26 * i, 90); d = 1.12; y = x[:int(d * SR * 1.1)]; ix = np.arange(int(d * SR)) * (1 - .035 * i) + 40 * i * np.sin(2 * np.pi * 4 * np.arange(int(d * SR)) / SR); ix = np.clip(ix, 0, len(y) - 1).astype(int); pon(mus, seg(y[ix], d), t, .36); pon(fx, golpe(170 - 15 * i, .12, .8), t + .45, .35); pon(fx, bip(880 - 70 * i, .09), t + .55, .12)
pon(mus, seg(midi([(0, .3, 55), (.3, 1.2, 51)], 61, 130, 105), .9), 11.75, .13); pon(fx, grillo(.3), 12.3, .05)
pon(fx, clic(1300), 15.68, .6); pon(fx, bip(1175, .10), 15.75, .2); pon(fx, bip(1568, .16), 15.87, .2)
pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 2.7), 16.6, .20); pon(mus, seg(midi([(0, .4, 55), (.5, .4, 54), (1, .4, 53), (1.5, 2.2, 52)], 57, 150, 100), 1.6), 18.5, .13)
r = T(.6); ron = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(62 + 14 * np.sin(2 * np.pi * 24 * r)) / SR)) * np.sin(np.pi * r / .6) ** 1.5; pon(fx, filtro(ron, 60, 1200), 19.5, .16); pon(fx, subida(900, 1500, .35), 20.2, .05)
remate(mus, fx, 20.8, 6.0, JINGLE2, 205); cierra('tarifa', mus, fx, DUR, LI, pan=dict(noeln=0, elfoi=-.2, noell=0))
