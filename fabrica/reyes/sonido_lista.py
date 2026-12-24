from sonido import *
DUR, LI = datos('lista'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 176; pap = lambda d=.25: filtro(ruido(d), 1800, 9000) * (.4 + .6 * np.abs(np.sin(2 * np.pi * 11 * T(d)))) * env(T(d), .02, d / 2.5)
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .025)
for a, k in ((midi(seq(DECK, -24, .4), 58, bp, 95), .22), (midi(seq(DECK, 0, .3), 45, bp, 95), .30), (midi(marcha(8, SOLM), 45, bp, 75), .2)): pon(mus, seg(a, 2.9), 0, k)
pon(fx, pap(.3), .1, .25); pon(fx, pap(.2), 3.0, .2)
for t in (3.5, 8.9, 9.5): pon(fx, pap(.3), t, .35); pon(fx, rasca(.2), t, .06)   # se despega el papelito
pon(mus, seg(midi([(0, .3, 55), (.3, 1.2, 51)], 61, 130, 105), 1.0), 4.3, .15); pon(mus, seg(midi([(0, .3, 54), (.3, 1.2, 50)], 61, 130, 105), 1.0), 9.6, .15)
for i in range(16): t = 6.0 + i * 1.25; pon(fx, subida(500, 1150, .06), t, .16 if t < 20 else .06)   # la gota
pon(fx, pap(1.6), 10.9, .32)
for i in range(8): pon(fx, golpe(180 + 12 * i, .07, .6), 11.0 + i * .2, .12)   # el papel se desenrolla
pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 2.3), 11.2, .20)
pon(fx, metal(900, .3), 17.6, .10); pon(fx, subida(700, 200, .4), 17.7, .08); pon(fx, golpe(75, .4, 1.), 18.15, .7); pon(fx, metal(1400, .8), 18.15, .16)   # se cae la barra
pon(mus, seg(midi([(0, .3, 55), (.3, .3, 55), (.6, 1.4, 51)], 61, 130, 110), 1.2), 18.7, .14); pon(fx, grillo(.3), 19.6, .05)
remate(mus, fx, 20.1, 6.0, DECK, 200); cierra('lista', mus, fx, DUR, LI, pan=dict(noell=-.15, elfoi=.2))
