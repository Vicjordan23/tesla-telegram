// Episodio 6 «La compra voladora»: ganchos de asiento Spigen (B0GRDHLWH8).
import { W, L, cx, fondo, pj, rotulo, texto, rayas, foco, palabra, arranca, clamp, ease, salta, mix } from './motor2d.js';
import { naranja, bolsa, asiento, zumo, pie } from './objetos2d.js';

// aros amarillos que señalan los dos ganchos
function marcaGanchos(t) {
  cx.save(); cx.strokeStyle = '#ffe14d'; cx.lineWidth = 14;
  for (const x of [563, 677]) { cx.beginPath(); cx.arc(x, 858, 66 + 7 * Math.sin(t * 9), 0, Math.PI * 2); cx.stroke(); }
  cx.restore();
}

// naranjas rodando hacia la cámara
function rodando(t, n = 9, desde = 0) {
  for (let i = 0; i < n; i++) {
    const f = ((t - desde) * 0.62 + i / n) % 1;
    const x = W / 2 + Math.sin(i * 2.4) * (90 + 520 * f);
    const y = 1080 + 760 * f * f - Math.abs(Math.sin(f * 14 + i)) * 130 * f;
    naranja(cx, x, y, 22 + 110 * f * f, t * 7 + i);
  }
}

arranca({
  golpes: [[0.15, 22], [L.fallo.t0 + 0.5, 34]],
  ficha: {
    nombre: ['Ganchos de asiento', 'Spigen · pack de 2'], precio: '34,99 €', fecha: '01/12',
    modelos: ['Model 3 Highland y Model Y Juniper', 'Solo Premium (no Performance)'],
    dibujo: () => { asiento(cx, 540, 780, 0.5); bolsa(cx, 509, 900, 0.5); },
  },
  planos: [
    [0, (t, k) => {
      fondo('carretera', t, k);
      rayas(t, W / 2, 1000, 0.6);
      pj('ramon', t, 540, 1480, 230, { cara: 'panico', salto: Math.abs(Math.sin(t * 8)) * 0.15, izq: [-1.1, -1.3, 'abierta'], der: [1.1, -1.3, 'abierta'] });
      rodando(t + 0.6);
      rotulo(t, 0.03, '🍊 ALERTA NARANJA', 390, 92, '#ffb02e');
      rotulo(t, palabra('gancho', 'escapado') - 0.1, 'COMPRA A LA FUGA', 510, 80, '#fff');
    }],
    ['grito', (t, k) => {
      fondo('carretera', t, k);
      pj('ramon', t, 520, 1900, 360, { cara: 'panico', ladea: Math.sin(t * 9) * 0.08, izq: [-0.95, -1.5 + 0.2 * Math.sin(t * 15), 'abierta'], der: [0.95, -1.5 - 0.2 * Math.sin(t * 15), 'abierta'] });
      rodando(t, 5);
      rotulo(t, L.grito.t0, '¡MIS NARANJAS!', 400, 104, '#ff5252');
    }],
    ['suelta', (t, k) => {
      fondo('calle', t, k);
      pj('paco', t, 330, 1620, 270, { cara: 'duda', mira: 0.8, der: [0.9, -0.3, 'indice'] });
      bolsa(cx, 800, 1640, 1.05, 1.35);
      [[700, 1690, 55], [900, 1720, 62], [640, 1580, 44]].forEach(([x, y, r], i) => naranja(cx, x + 60 * ease(k), y, r, k * 5 + i));
      rotulo(t, L.suelta.t0, 'BOLSA SUELTA…', 420, 96, '#8ff5e8');
    }],
    ['plan', (t, k) => {
      fondo('calle', t, k);
      pj('ramon', t, 360, 1640, 280, { cara: 'chulo', mira: 0.5, ladea: -0.1, der: [0.95, -1.25, 'indice'], izq: [-0.75, -0.15, 'puno'] });
      bolsa(cx, 820, 1650, 1.1, Math.sin(t * 5) * 0.08);
      pie(cx, 800, 1390 + 14 * Math.sin(t * 5), 0.8, 0.25);
      rotulo(t, palabra('plan', 'sujeto') - 0.15, 'PLAN: CON EL PIE 🦶', 420, 82, '#ffc08a');
    }],
    ['fallo', (t, k, u) => {
      const giro = Math.sin(u * 5) * 0.12 * (1 - k);
      cx.save(); cx.translate(540, 960); cx.rotate(giro); cx.scale(1.18, 1.18); cx.translate(-540, -960);
      fondo('carretera', t * 1.6, k);
      cx.restore();
      rayas(t, W / 2, 1000, 0.7);
      pj('ramon', t, 320 + 90 * Math.sin(u * 4), 1650, 220, { cara: 'sorpresa', ladea: 0.45 * Math.sin(u * 6), izq: [-1.0, -1.4, 'abierta'], der: [1.0, -0.2, 'abierta'] });
      bolsa(cx, mix(760, 860, k), 1400 - 500 * Math.sin(Math.PI * clamp(u / 1.8)), 0.9, u * 4.5, false);
      for (let i = 0; i < 11; i++) {
        const a = i * 0.9, r = 80 + u * (230 + (i % 3) * 90);
        naranja(cx, 760 + Math.cos(a) * r, 1150 + Math.sin(a) * r * 0.8 + 130 * u * u, 40 + (i % 3) * 14, u * 8 + i);
      }
      rotulo(t, palabra('fallo', 'rotonda') - 0.15, '💥 ROTONDA', 410, 112, '#ff5252');
    }],
    ['producto', (t, k) => {
      fondo('calle', t, k);
      const sale = salta((t - palabra('producto', 'ganchos') + 0.2) / 0.35);
      const cuelga = ease((t - palabra('producto', 'bolsa')) / 0.6);
      foco(620, 930, 450);
      asiento(cx, 620, 1030, 0.92, Math.max(0, sale));
      if (cuelga > 0) bolsa(cx, mix(1150, 563, cuelga), mix(900, 1180, cuelga) + Math.sin(t * 3) * 5, 0.9, (1 - cuelga) * 0.5);
      if (sale > 0.9) marcaGanchos(t);
      pj('paco', t, 190, 1730, 205, { cara: 'chulo', mira: 0.8, der: [0.95, -1.2, 'indice'] });
      rotulo(t, palabra('producto', 'ganchos') - 0.15, '2 GANCHOS', 340, 104, '#ffe14d');
      rotulo(t, palabra('producto', 'toca') - 0.2, 'NADA EN EL SUELO ✅', 450, 70, '#7dff9b');
    }],
    ['modelo', (t, k) => {
      fondo('calle', t, k);
      foco(620, 930, 450);
      asiento(cx, 620, 1030, 0.92);
      bolsa(cx, 563, 1180 + Math.sin(t * 3) * 5, 0.9);
      marcaGanchos(t);
      pj('paco', t, 190, 1730, 205, { cara: 'feliz', mira: 0.6, der: [0.8, -0.9, 'abierta'] });
      rotulo(t, L.modelo.t0, 'HIGHLAND · JUNIPER', 340, 78, '#ffe14d');
      rotulo(t, palabra('modelo', 'premium') - 0.1, 'SOLO PREMIUM (no Performance)', 440, 54, '#fff');
    }],
    ['remate', (t, k) => {
      fondo('calle', t, k);
      const r = t > palabra('remate', 'ramón') - 0.1;
      pj('paco', t, 300, 1620, 240, { cara: 'chulo', mira: 0.5, der: [0.85, -0.35, 'puno'] });
      bolsa(cx, 515, 1530, 0.85, Math.sin(t * 3) * 0.04);
      pj('ramon', t, 810, 1620, 240, { cara: r ? 'triste' : 'duda', mira: -0.7, izq: [-0.8, -0.55, 'puno'] });
      if (r) { zumo(cx, 610, 1390, 0.9, -0.15); for (let i = 0; i < 4; i++) naranja(cx, 690 + i * 90, 1700 + (i % 2) * 40, 34, i); }
      rotulo(t, L.remate.t0, 'COMPRA ENTERA ✅', 400, 80, '#7dff9b');
      if (r) texto('ZUMO 🧃', W / 2, 510, 96, '#ffb02e', salta((t - palabra('remate', 'ramón')) / 0.3));
    }],
    ['enlace', (t, k) => {
      fondo('calle', t, k);
      pj('ramon', t, 540, 1980, 400, { cara: t > L.enlace.t1 ? 'feliz' : 'triste', ladea: -0.06, izq: [-0.18, -0.35, 'puno'], der: [0.18, -0.35, 'puno'] });
      rotulo(t, L.enlace.t0 + 0.4, '🤫', 420, 150, '#fff');
    }],
  ],
});
