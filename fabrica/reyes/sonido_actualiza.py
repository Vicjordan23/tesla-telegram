from sonido import *
DUR, LI = datos('actualiza'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus); x = T(DUR)
pon(fx, filtro(ruido(DUR), 90, 420) / 3 * (.7 + .3 * np.sin(2 * np.pi * .19 * x)), 0, .06)
for p, o, g in ((8, 12, .30), (48, 0, .10)): pon(mus, seg(midi(seq(JINGLE, o, .8), p, 150, 85), 1.62), 0, g)
for i in range(4): pon(fx, cascabel(), i * .4, .09)
pon(fx, bip(880, .08), 1.42, .22); pon(fx, bip(1320, .12), 1.50, .22); pon(fx, subida(900, 60, .8), 1.62, .30); pon(fx, golpe(55, .8, .3), 2.2, .5)
pon(fx, fru(.2), 3.2, .3); pon(fx, plas(), 3.25, .3)
pon(mus, seg(midi([(0, 4, 40), (0, 4, 46), (1, 3, 52)], 44, 60, 80), 1.9), 5.05, .16); pon(fx, subida(300, 900, .25), 7.15, .16)
# música de espera
bo = []; AC = [(43, (59, 62, 66, 69)), (40, (59, 62, 67, 71)), (45, (60, 64, 67, 71)), (38, (60, 66, 69, 72))]
for i in range(6): b, c = AC[i % 4]; bo += [(4 * i, 1.2, b), (4 * i + 1.5, .4, b + 7), (4 * i + 2, 1.2, b + 7), (4 * i + 3.5, .4, b)] + [(4 * i + k, .3, n) for k in (0, 1, 2.5, 3.5) for n in c]
pon(mus, seg(midi(bo, 24, 132, 80), 3.95), 10.0, .34); pon(mus, seg(midi(seq('- D5 B4:1.5 A4:.5 G4 B4 D5:2 E5:1.5 D5:.5 C5 A4 F#4:2'), 11, 132, 90), 3.95), 10.0, .26)
for i in range(10): pon(fx, filtro(ruido(.05), 5000, 12000) * env(T(.05), .001, .012), 10.0 + i * .4545 / 1, .10)
pon(fx, fru(.25), 12.65, .4)
for i, f in enumerate((784, 988, 1175, 1568)): pon(fx, campana(f, 1.), 13.98 + i * .09, .16)
pon(mus, seg(midi(seq(JINGLE, 0, .3), 45, 170), 2.7), 15.0, .18)
# claxon
t = T(1.15); boc = np.tanh(2 * sum(np.sin(2 * np.pi * f * t) for f in (311, 392))) * np.minimum(1, np.minimum(t / .02, (1.15 - t) / .06)); pon(fx, boc, 17.98, .15); pon(fx, golpe(80, .5, .6), 17.98, .5)
for i in range(6): pon(fx, cascabel(), 18.05 + i * .09, .16)
pon(fx, filtro(ruido(.5), 200, 1400) * env(T(.5), .02, .15), 19.05, .3); pon(fx, grillo(.4), 19.5, .03)
remate(mus, fx, 21.5, 6.0, JINGLE2, 205)
cierra('actualiza', mus, fx, DUR, LI, pan=dict(elfo=-.2, reno=.2), gan={('noel2', .02): 1.5})
