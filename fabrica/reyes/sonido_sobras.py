from sonido import *
DUR, LI = datos('sobras'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); bp = 168
pon(fx, filtro(ruido(DUR), 60, 240) / 3, 0, .025); pz = midi(seq(DECK, 0, .3), 45, bp, 90); fg = midi(seq(DECK, -24, .4), 70, bp, 85); mc = midi(marcha(8, SOLM), 45, bp, 70)
for t0, d, g in ((0, 1.85, 1), (3.2, 1.65, .9), (6.3, 2.1, .8)):   # cada noche, la misma música y el mismo chasco
    for a, k in ((pz, .34), (fg, .2), (mc, .2)): pon(mus, seg(a, d), t0, k * g)
for t in (1.95, 4.95): pon(fx, metal(1900, .9), t, .14); pon(mus, seg(midi([(0, .3, 55), (.3, .3, 54), (.6, 1.2, 53)], 58, 170, 105), .95), t + .12, .26)
pon(fx, metal(1900, .9), 8.45, .16)
for i, f in enumerate((523, 659, 784, 1047, 1319)): pon(fx, campana(f, 1.0), 8.5 + i * .07, .11)
for t in (3.2, 6.3): pon(fx, fru(.3), t - .08, .4); pon(fx, plas(), t + .05, .2)   # hoja del calendario
for a, k in ((pz, .36), (fg, .2), (mc, .22)): pon(mus, seg(a, 1.7), 9.5, k)
pon(fx, rasca(.32), 11.75, .42); pon(mus, seg(midi([(0, 5, 38), (0, 5, 45), (0, 5, 39)], 44, 60, 80), 1.3), 12.05, .16); pon(fx, grillo(.3), 12.95, .05)
mastica(fx, 13.75, 5, .3)
for i, f in enumerate((784, 988, 1175)): pon(fx, campana(f, .9), 14.8 + i * .09, .10)
remate(mus, fx, 16.7, 6.3, DECK, 200)
pon(fx, fru(.3), 23.12, .45); pon(fx, plas(), 23.25, .3); pon(mus, seg(midi([(0, .3, 55), (.3, .3, 54), (.6, 1.4, 53)], 58, 170, 105), 1.1), 23.5, .28)
cierra('sobras', mus, fx, DUR, LI, pan=dict(noeld=.15, pavod=-.15))
