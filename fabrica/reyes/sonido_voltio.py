from sonido import *
import math
DUR, LI = datos('voltio'); mus = np.zeros((int((DUR + 3) * SR), 2)); fx = np.zeros_like(mus)
seg = lambda x, d: x[:int(d * SR)] * np.minimum(1, np.linspace(d / .12, 0, int(d * SR)))[:, None][:len(x)]
bp = 168; tu = midi(seq(REYES, -12, .5), 58, bp, 95); pz = midi(seq(REYES, 0, .35), 45, bp); ac = midi(vals(16, MENOR), 45, bp, 70); cl = midi(seq(REYES, 0, .8), 71, bp, 80)
for t0, d, g in ((0, 6.15, 1), (7.8, 3.8, .85)): pon(mus, seg(tu, d), t0, .20 * g); pon(mus, seg(pz, d), t0, .30 * g); pon(mus, seg(ac, d), t0, .22 * g); pon(mus, seg(cl, d), t0, .10 * g)
nn = seq(NOCHE, 12, .95)   # nana para el que duerme
for p, g in ((10, .34), (46, .14)): pon(mus, seg(midi(nn, p, 105, 95), 5.5), 11.65, g)
for t0, d in ((17.2, 2.4),): pon(mus, seg(pz, d), t0, .28); pon(mus, seg(ac, d), t0, .2)
es = seq(ESTRELLA, 0, .9)
for p, o, g in ((61, 0, .24), (73, 12, .20), (48, 0, .22), (9, 24, .12)): pon(mus, midi([(a, d, n + o) for a, d, n in es + [(a + 24, d, n) for a, d, n in es]], p, 235, 105)[:int(7 * SR)], 21.5, g)
pon(mus, midi(vals(16, MAYOR), 45, 235, 95), 21.5, .26)
x = T(DUR); pon(fx, filtro(ruido(DUR), 80, 380) / 3 * (.7 + .3 * np.sin(2 * np.pi * .17 * x)), 0, .045); pon(fx, (np.sin(2 * np.pi * 100 * x) + .5 * np.sin(2 * np.pi * 200 * x)) * .5, 0, .012)   # viento y zumbido
def masca(t, g=.16):
    for k in (0, .10): pon(fx, filtro(ruido(.12), 300, 2200) * env(T(.12), .015, .035), t + k, g)
for a, b, g in ((.1, 3.3, .20), (3.6, 6.1, .06), (8, 11.5, .06), (17.3, 19.3, .10), (19.75, 20.15, .22)):
    for t in np.arange(a, b, 2 * math.pi / 7): masca(t, g)
for i, f in enumerate((523, 784)): pon(fx, bip(f, .13), .25 + i * .15, .10)
pon(fx, golpe(70, .5, .4), 6.2, .4); pon(fx, bip(330, .14), 8.0, .09); pon(fx, fru(.5), 11.6, .45); pon(fx, fru(.2), 10.7, .3)
def ronca(t, g=.22):
    d = 1.05; x = T(d); y = filtro(ruido(d), 90, 900) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 27 * x))) * np.sin(np.pi * x / d) ** 1.2; pon(fx, y, t, g); d = .8; x = T(d); y = np.sin(2 * np.pi * np.cumsum(1050 - 420 * x / d) / SR) * np.sin(np.pi * x / d) ** 2; pon(fx, y, t + 1.2, g * .16)
for k in range(3): ronca(11.62 + 2.4 * k, .30)
for i, f in enumerate((659, 880, 1175)): pon(fx, campana(f, .5), 13.3 + i * .11, .10)
pon(fx, golpe(48, .9, .25), 20.35, .55); pon(fx, subida(300, 110, .5), 20.32, .10)
cierra('voltio', mus, fx, DUR, LI, pan=dict(melchor=-.15, baltasar=.15))
