// Episodio 9 «La paloma del cuñado»: funda exterior para Model Y (B0GD6R5CT8). Compatibilidad según el vendedor.
import { W, L, cx, fondo, pj, rotulo, texto, rayas, palabra, arranca, clamp, ease, salta, mix } from './motor2d.js';
import { coche, paloma, manchas, paraguas, forma } from './objetos2d.js';

const luna = () => forma(cx, () => cx.arc(860, 640, 90, 0, Math.PI * 2), '#fff3b8', 8);
const caida = (t, desde, x, y0, y1) => { const f = clamp((t - desde) / 0.45); if (f > 0 && f < 1) manchas(cx, [[x, mix(y0, y1, f * f), 26]], '#f4f4ee'); };

arranca({
  golpes: [[0.55, 26], [L.fallo.t0 + 1.4, 16]],
  ficha: {
    nombre: ['Funda exterior Holthly', 'para Model Y (10 capas)'], precio: '79,96 €', fecha: '01/12',
    modelos: ['Model Y 2020-2026', 'según el vendedor'],
    dibujo: () => coche(cx, 540, 780, 0.44, 1),
  },
  planos: [
    [0, (t, k) => {
      fondo('calle', t, k);
      coche(cx, 540, 1360, 1.05, 0, salta((t - 0.55) / 0.2));
      paloma(cx, 560 + 150 * Math.sin(t * 3), 720 + 40 * Math.sin(t * 7), 1.5, t * 16, Math.cos(t * 3) > 0 ? 1 : -1);
      caida(t, 0.1, 390, 800, 1070);
      pj('ramon', t, 900, 1780, 200, { cara: t > 0.55 ? 'panico' : 'feliz', mira: -0.8, izq: [-0.9, -1.4, 'abierta'] });
      rotulo(t, 0.03, '✨ RECIÉN LAVADO', 370, 90, '#9ff3ff');
      rotulo(t, palabra('gancho', 'paloma') - 0.15, '🐦 Y ELLA LO SABE', 485, 86, '#ff5252');
    }],
    ['grito', (t, k) => {
      fondo('calle', t, k);
      rayas(t, W / 2, 1150, 0.55);
      pj('ramon', t, 520, 1950, 360, { cara: 'enfado', ladea: Math.sin(t * 10) * 0.08, izq: [-0.9, -0.5, 'puno'], der: [0.8, -1.9 + 0.3 * Math.sin(t * 14), 'puno'] });
      paloma(cx, 880, 640 + 30 * Math.sin(t * 9), 0.9, t * 18, -1);
      rotulo(t, L.grito.t0, '¡FUERA, BICHO!', 400, 104, '#ff5252');
    }],
    ['suelta', (t, k) => {
      fondo('calle', t, k);
      coche(cx, 640, 1330, 0.85, 0, 1);
      pj('paco', t, 230, 1720, 240, { cara: 'feliz', mira: 0.8, der: [0.95, -1.0, 'indice'] });
      rotulo(t, palabra('suelta', 'tápalo') - 0.3, 'TÁPALO 👆', 420, 110, '#8ff5e8');
    }],
    ['plan', (t, k) => {
      fondo('nieve', t, k, 0.15);
      luna();
      coche(cx, 540, 1420, 0.95, 0, 1);
      paraguas(cx, 520, 900 + 10 * Math.sin(t * 4), 1.35, Math.sin(t * 2) * 0.08);
      pj('ramon', t, 200, 1780, 220, { cara: 'chulo', mira: 0.7, der: [0.95, -1.3, 'puno'] });
      rotulo(t, palabra('plan', 'guardia') - 0.15, 'PLAN: GUARDIA ☂️', 400, 90, '#ffc08a');
    }],
    ['fallo', (t, k, u) => {
      fondo('nieve', t, k, 0.35);
      luna();
      coche(cx, 540, 1420, 0.95, 0, 1 + 0.5 * salta((u - 1.4) / 0.2));
      pj('ramon', t, 210, 1790, 220, { cara: 'triste', ladea: -0.35, izq: [-0.7, 0.05, 'puno'], der: [0.7, 0.05, 'puno'] });
      for (let i = 0; i < 3; i++) { const f = (u * 0.7 + i / 3) % 1; texto('Z', 330 + f * 190, 1100 - f * 260, 50 + 70 * f, '#cfe0ff', 1); }
      paloma(cx, mix(1150, 660, ease(u / 1.1)), 850 + 25 * Math.sin(t * 8), 1.15, t * 15, -1);
      caida(t, L.fallo.t0 + 1.0, 640, 900, 1120);
      rotulo(t, L.fallo.t0, '🕑 02:00', 400, 112, '#9ff3ff');
    }],
    ['producto', (t, k) => {
      fondo('calle', t, k);
      const pone = ease((t - palabra('producto', 'funda') + 0.2) / 0.9);
      coche(cx, 540, 1300, 1.08, pone, 0);
      pj('paco', t, 170, 1800, 200, { cara: 'chulo', mira: 0.8, der: [0.95, -1.35, 'indice'] });
      rotulo(t, palabra('producto', 'funda') - 0.1, 'FUNDA PARA MODEL Y', 350, 80, '#ffe14d');
      rotulo(t, palabra('producto', 'según') - 0.1, 'según el vendedor:', 455, 54, '#fff');
      rotulo(t, palabra('producto', 'lluvia') - 0.15, 'LLUVIA · POLVO · PÁJAROS', 545, 66, '#9ff3ff');
    }],
    ['modelo', (t, k) => {
      fondo('calle', t, k);
      coche(cx, 640, 1330, 0.85, 0, 0);
      for (let i = 0; i < 6; i++) texto('✨', 330 + i * 125, 960 + (i % 2) * 260 + 20 * Math.sin(t * 6 + i), 70, '#fff', 0.6 + 0.4 * Math.abs(Math.sin(t * 4 + i)));
      pj('paco', t, 220, 1730, 230, { cara: 'feliz', mira: 0.7, der: [0.9, -0.9, 'abierta'] });
      rotulo(t, L.modelo.t0, '⚠️ LIMPIO Y SECO', 400, 90, '#ffe14d');
      rotulo(t, L.modelo.t0 + 0.3, 'antes de taparlo', 505, 60, '#fff');
    }],
    ['remate', (t, k) => {
      fondo('calle', t, k);
      const r = t > palabra('remate', 'bigote') - 0.2;
      coche(cx, 300, 1230, 0.55, 1);
      pj('paco', t, 270, 1740, 220, { cara: 'risa', mira: 0.7, der: [0.8, -1.3, 'abierta'] });
      pj('ramon', t, 800, 1740, 260, { cara: r ? 'triste' : 'duda', mira: -0.4 });
      if (r) { manchas(cx, [[765, 1090, 34 * salta((t - palabra('remate', 'bigote') + 0.2) / 0.25)]], '#f4f4ee'); paloma(cx, 830, 760, 0.8, t * 14, -1); }
      rotulo(t, L.remate.t0, 'COCHE IMPECABLE ✅', 400, 80, '#7dff9b');
      if (r) texto('BIGOTE NO 💩', W / 2, 510, 90, '#ffc08a', salta((t - palabra('remate', 'bigote') + 0.2) / 0.3));
    }],
    ['enlace', (t, k) => {
      fondo('calle', t, k);
      pj('ramon', t, 540, 1980, 400, { cara: t > L.enlace.t1 ? 'feliz' : 'triste', ladea: -0.06, izq: [-0.18, -0.35, 'puno'], der: [0.18, -0.35, 'puno'] });
      manchas(cx, [[480, 1170, 52]], '#f4f4ee');
      rotulo(t, L.enlace.t0 + 0.4, '🤫', 420, 150, '#fff');
    }],
  ],
});
