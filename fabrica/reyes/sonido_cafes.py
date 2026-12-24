from sonido import *
DUR, LI = datos('cafes'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); al = seq(JINGLE)
pon(fx, filtro(ruido(DUR), 100, 500) / 3, 0, .05)
for p, o, g in ((58, -24, .20), (45, 0, .28)): pon(mus, seg(midi([(a, d * .4, n + o) for a, d, n in al], p, 160, 92), 7.4), 0, g)
pon(fx, metal(3100, .4), .1, .06); pon(fx, metal(3300, .4), 5.8, .07)
for i, (t, v) in enumerate(((7.5, 150), (8.9, 200), (10.2, 262), (11.4, 340))):   # la misma tonada, cada vez más deprisa
    d = (1.4, 1.3, 1.2, 1.2)[i]
    for p, o, g in ((45, 0, .28), (13, 12, .14), (58, -24, .18)): pon(mus, seg(midi([(a, k * .4, n + o + i) for a, k, n in al], p, v, 95), d), t, g)
    pon(fx, clic(1300), t, .4); pon(fx, filtro(ruido(.35), 500, 2600) * (.5 + .5 * np.sin(2 * np.pi * 24 * T(.35))) * env(T(.35), .05, .2), t + .3, .25); [pon(fx, metal(2900 + 180 * k, .25), t + d - .25 + .05 * k, .05) for k in range(2 + i)]
for i in range(34): pon(fx, golpe(70, .10, .3), 12.6 + i * .082, .28)   # el corazón, a mil
for t in (15.5, 15.95, 16.4, 16.85): pon(fx, fru(.42), t, .35); pon(fx, subida(300, 900, .2), t, .06); pon(fx, subida(900, 300, .2), t + .2, .06)
for i in range(18): pon(fx, plas(), 15.45 + i * .1, .16)
pon(mus, seg(midi(al, 13, 380, 105), 1.8), 15.45, .18); pon(fx, rasca(.3), 17.2, .3)
pon(fx, grillo(.3), 19.2, .05); remate(mus, fx, 19.9, 6.3, JINGLE2, 205)
cierra('cafes', mus, fx, DUR, LI, pan=dict(noelk=-.15, elfoh=.2))
