// Episodio 17 «El móvil que siempre se cae» (Ricks Clips, coches sencillos con el símbolo de Tesla):
// soporte magnético MagSafe Spigen para Model Y Juniper / Model 3 Highland (B0FLRDQYV3).
// Uso: node render.js <build>/ep17 --escena ep17.js [--fotos planos | --salida video.mp4]
import { L, cx, escena, vista, luz, mira, fondo, pj, texto, cartel, rayas, foco, tinte, palabra, salta, ease, arranca } from './motor_rc.js';
import { calleHelada, entradaCasa } from './decorado10.js';
import { cocheT } from './cochet.js';
import { forma } from './objetos2d.js';

// ---------------------------------------------------------------- 3D
const calle = calleHelada(), casa = entradaCasa();
const azul = cocheT(0x2f62c9), rojo = cocheT(0xc8202b);
escena.add(calle, casa, azul, rojo);
calle.pon(2.0);
casa.pinta(1.0);
const pon = (k, x, z, ry) => { k.visible = true; k.position.set(x, 0, z); k.rotation.set(0, ry, 0); k.updateMatrixWorld(true); };
const TARDE = { cieloAr: 0x6d9ee0, cieloAb: 0xffcf9a, solPos: [-12, 8, 14], solColor: 0xffc48a, solF: 2.8, hemiF: 1.05, expo: 1.06 };
vista('casa', () => {
  calle.visible = false; casa.visible = true; rojo.visible = false;
  pon(azul, -2.4, -2.2, Math.PI / 2 + 0.5);
  luz({ ...TARDE, mira: [0, 0, -2] });
  mira([1.5, 3.0, 11.5], [-1.2, 1.4, -2.2], 48);
});
vista('calle', () => {
  calle.visible = true; casa.visible = false; rojo.visible = false;
  pon(azul, 2.5, -1.0, Math.PI / 2 - 0.4);
  luz({ ...TARDE, mira: [0, 0, -1] });
  mira([-3.5, 3.2, 12], [1.5, 1.2, -1], 46);
});
vista('dos', () => {
  calle.visible = false; casa.visible = true;
  pon(azul, -3.8, -2.2, 0.12); pon(rojo, 3.8, -2.2, -0.12);
  luz({ ...TARDE, mira: [0, 0, -2] });
  mira([0, 3.3, 13.5], [0, 1.5, -1.5], 46);
});

// ---------------------------------------------------------------- atrezo 2D
const en = (x, y, s, g, fn) => { cx.save(); cx.translate(x, y); cx.rotate(g); cx.scale(s, s); fn(); cx.restore(); };
const mano = (x, y, s, [hx, hy]) => [x + hx * s, y - 0.95 * s + hy * s];
function movil(x, y, s = 1, g = 0, grieta = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.roundRect(-85, -170, 170, 340, 28), '#16171c', 9);
    forma(cx, () => cx.roundRect(-70, -150, 140, 300, 14), '#cfe9ff', 5);
    cx.fillStyle = '#7ec17a'; cx.fillRect(-70, -40, 140, 60);
    cx.fillStyle = '#e8d9a0'; cx.fillRect(-70, -150, 60, 110);
    cx.strokeStyle = '#2f62c9'; cx.lineWidth = 12; cx.lineCap = 'round';
    cx.beginPath(); cx.moveTo(-50, 120); cx.lineTo(-20, 40); cx.lineTo(30, 20); cx.lineTo(55, -90); cx.stroke();
    forma(cx, () => cx.arc(55, -95, 14, 0, 7), '#ff5a5f', 5);
    if (grieta) {
      cx.strokeStyle = '#0b0b10'; cx.lineWidth = 5; cx.beginPath(); cx.moveTo(-60, -140); cx.lineTo(-10, -60); cx.lineTo(-40, 0); cx.lineTo(30, 80); cx.lineTo(10, 140); cx.stroke();
    }
  });
}
function chicle(x, y, s = 1) {
  en(x, y, s, 0, () => forma(cx, () => { cx.moveTo(-60, 0); cx.quadraticCurveTo(-70, -60, 0, -50); cx.quadraticCurveTo(70, -60, 60, 0); cx.quadraticCurveTo(70, 50, 0, 40); cx.quadraticCurveTo(-70, 50, -60, 0); }, '#ff8fb8', 8));
}
function goma(x, y, s = 1, g = 0) {
  en(x, y, s, g, () => {
    cx.strokeStyle = '#0b0b10'; cx.lineWidth = 30; cx.beginPath(); cx.ellipse(0, 0, 150, 60, 0, 0, 7); cx.stroke();
    cx.strokeStyle = '#ffd23f'; cx.lineWidth = 16; cx.beginPath(); cx.ellipse(0, 0, 150, 60, 0, 0, 7); cx.stroke();
  });
}
function rejilla(x, y, s = 1) {
  en(x, y, s, 0, () => {
    forma(cx, () => cx.roundRect(-200, -70, 400, 140, 40), '#2a2c34', 9);
    cx.strokeStyle = '#0f1014'; cx.lineWidth = 10;
    for (let i = -140; i <= 140; i += 40) { cx.beginPath(); cx.moveTo(i, -50); cx.lineTo(i, 50); cx.stroke(); }
  });
}
function soporte(x, y, s = 1, g = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.roundRect(-30, -10, 60, 120, 10), '#1a1b21', 8);
    forma(cx, () => cx.arc(0, -40, 80, 0, 7), '#23252d', 9);
    cx.fillStyle = '#8b90a0';
    for (let i = 0; i < 8; i++) { cx.beginPath(); cx.arc(Math.cos(i * 0.785) * 48, -40 + Math.sin(i * 0.785) * 48, 8, 0, 7); cx.fill(); }
    cx.fillStyle = '#8b90a0'; cx.beginPath(); cx.arc(0, -40, 14, 0, 7); cx.fill();
  });
}
function rotonda(t, x, y, n, s = 1) {
  en(x, y, s, 0, () => {
    forma(cx, () => cx.arc(0, 0, 130, 0, 7), '#2f62c9', 10);
    cx.strokeStyle = '#fff'; cx.lineWidth = 16; cx.lineCap = 'round';
    for (let i = 0; i < 3; i++) {
      const a = t * 2 + i * 2.09;
      cx.beginPath(); cx.arc(0, 0, 66, a, a + 1.3); cx.stroke();
    }
    texto(String(n), 0, 175, 90, '#ffe14d', 1);
  });
}
function brillos(t, x, y, r, n = 6) {
  cx.save(); cx.fillStyle = '#fffbe0'; cx.strokeStyle = '#0b0b10'; cx.lineWidth = 4;
  for (let i = 0; i < n; i++) {
    const a = i * 2.39, d = r * (0.4 + 0.6 * ((i * 0.37) % 1)), s = 26 * Math.max(0, Math.sin(t * 5 + i * 1.3));
    if (s < 3) continue;
    const px = x + Math.cos(a) * d, py = y + Math.sin(a) * d * 0.6;
    cx.beginPath();
    for (let j = 0; j < 8; j++) { const b = (j / 8) * Math.PI * 2, rr = j % 2 ? s * 0.28 : s; cx[j ? 'lineTo' : 'moveTo'](px + Math.cos(b) * rr, py + Math.sin(b) * rr); }
    cx.closePath(); cx.fill(); cx.stroke();
  }
  cx.restore();
}
function sudor(t, x, y, s) {
  for (const [a, b, f] of [[-0.75, -2.2, 0], [0.8, -2.35, 0.5]]) {
    const v = (t * 1.4 + f) % 1;
    forma(cx, () => { const px = x + a * s, py = y + b * s + v * s * 0.4; cx.moveTo(px, py - 30); cx.quadraticCurveTo(px + 18, py, px, py + 12); cx.quadraticCurveTo(px - 18, py, px, py - 30); }, '#7fd3ff', 5);
  }
}

// ---------------------------------------------------------------- planos
const golpes = [[L.grito.t0, 16], [palabra('fallo', 'suelo'), 22], [L.producto.t0, 8]];
arranca({
  golpes,
  ficha: {
    nombre: ['Soporte de móvil magnético', 'Spigen MagSafe'],
    precio: '28,99 €',
    fecha: '02/12',
    modelos: ['Model Y Juniper y Model 3 Highland (Standard y Premium)', 'iPhone con MagSafe · según el vendedor'],
    dibujo: () => { soporte(540, 690, 1.0); movil(540, 590, 0.6, 0); },
  },
  planos: [
    // 1. gancho: Ramón y el móvil pegado con un chicle
    [0, (t, k) => {
      fondo('casa', k, { z: 1.12, x: 0.45, y: 0.55 });
      chicle(720, 900, 1.1);
      movil(720, 760 + 40 * Math.max(0, Math.sin(t * 6)), 0.9, 0.08 * Math.sin(t * 6));
      pj('ramon', t, 330, 1850, 300, { cara: 'chulo', mira: 0.6, der: [0.95, -1.0, 'puno'] });
      cartel(t, 0.15, 'CHICLE ®', 600, 520, 66, '#ffe2f0', '#5a0f3a', -0.05);
    }],
    // 2. «y el chicle ya no pega»
    [palabra('gancho', 'chicle', 1) - 0.1, (t, k) => {
      fondo('calle', k, { z: 1.4, x: 0.55, y: 0.55 });
      const v = ease((t - palabra('gancho', 'ya')) / 0.7);
      chicle(540, 760, 1.6);
      movil(540, 880 + v * 700, 1.3, v * 1.2);
      cartel(t, palabra('gancho', 'pega') - 0.1, 'YA NO PEGA', 540, 500, 76, '#ffe2e2', '#5a0f0f', 0.04);
    }],
    // 3. grito
    ['grito', (t, k) => {
      fondo('casa', k, { z: 1.7, x: 0.45, y: 0.6 });
      rayas(t, 540, 1000, 0.8);
      pj('ramon', t, 540, 2080, 430, { cara: 'enfado', izq: [-0.95, -1.05, 'abierta'], der: [0.95, -1.05, 'abierta'], bote: 0.08 });
    }],
    // 4. contexto: GPS a la vista
    ['contexto', (t, k) => {
      fondo('calle', k, { z: 1.1, x: 0.5, y: 0.55 });
      tinte('#0a0a14', 0.3);
      foco(540, 900, 380);
      movil(540, 920, 1.5 * salta((t - L.contexto.t0) / 0.35), 0.05 * Math.sin(t * 3));
      cartel(t, L.contexto.t0 + 0.1, 'EL GPS, A LA VISTA', 540, 480, 66, '#e8f4ff', '#14243a', -0.03);
    }],
    // 5. «sin que baile en cada bache»
    [palabra('contexto', 'baile') - 0.3, (t, k) => {
      fondo('casa', k, { z: 1.25, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.25);
      movil(540 + 30 * Math.sin(t * 22), 960 + 40 * Math.abs(Math.sin(t * 11)), 1.4, 0.2 * Math.sin(t * 11));
      cartel(t, palabra('contexto', 'bache') - 0.2, '¡BACHE!', 540, 500, 90, '#fff7d6', '#14141a', 0.05);
    }],
    // 6. plan
    ['plan', (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.55, y: 0.55 });
      pj('ramon', t, 560, 1880, 330, { cara: 'chulo', mira: 0.5, der: [0.9, -1.0, 'puno'] });
      const [mx, my] = mano(560, 1880, 330, [0.9, -1.0]);
      goma(mx + 20, my + 120, 0.7, 0.2 * Math.sin(t * 4));
    }],
    // 7. «una goma elástica»
    [palabra('plan', 'goma') - 0.1, (t, k) => {
      fondo('casa', k, { z: 1.2, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.25);
      movil(540, 960, 1.4, 0.05 * Math.sin(t * 3));
      goma(540, 900 + 25 * Math.sin(t * 5), 1.9 * salta((t - palabra('plan', 'goma') + 0.1) / 0.3));
      cartel(t, palabra('plan', 'goma') - 0.05, 'SUJECIÓN «PRO»', 540, 480, 64, '#fff7d6', '#14141a', -0.03);
    }],
    // 8. «hasta la primera rotonda»
    ['fallo', (t, k) => {
      fondo('calle', k, { z: 1.15, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.35);
      rotonda(t, 540, 760, 1, 1.5);
      movil(540, 1250, 1.0, 0.04 * Math.sin(t * 9));
      goma(540, 1200, 1.2);
      cartel(t, L.fallo.t0, 'ROTONDA 1 ✔', 540, 480, 72, '#e8ffe9', '#0f3a17', -0.03);
    }],
    // 9. «el móvil, hasta la segunda»
    [palabra('fallo', 'segunda') - 0.7, (t, k) => {
      fondo('casa', k, { z: 1.2, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.3);
      const v = ease((t - palabra('fallo', 'segunda')) / 0.6);
      rotonda(t, 540, 700, 2, 1.5);
      movil(540 + v * 160, 1050 + v * 520, 1.0, v * 2.2);
      cartel(t, palabra('fallo', 'segunda') - 0.4, 'ROTONDA 2 ✘', 540, 460, 72, '#ffe2e2', '#5a0f0f', 0.03);
    }],
    // 10. «ya en el suelo»
    [palabra('fallo', 'suelo') - 0.3, (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.5, y: 0.65 });
      tinte('#1a0a0a', 0.3);
      movil(540, 1250, 1.6, 1.3, 1);
      texto('¡CRAC!', 540, 640, 130, '#ffe14d', salta((t - palabra('fallo', 'suelo') + 0.3) / 0.25));
    }],
    // 11. Paco con el soporte
    ['producto', (t, k) => {
      fondo('dos', k, { z: 1.7, x: 0.7, y: 0.56 });
      brillos(t, 650, 900, 260, 7);
      pj('paco', t, 420, 1830, 300, { cara: 'chulo', mira: 0.7, der: [0.95, -1.1, 'puno'] });
      const [mx, my] = mano(420, 1830, 300, [0.95, -1.1]);
      soporte(mx + 40, my - 90, 0.75, 0.12 * Math.sin(t * 3));
    }],
    // 12. «a la rejilla de ventilación»
    [palabra('producto', 'rejilla') - 0.2, (t, k) => {
      fondo('casa', k, { z: 1.3, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.45);
      foco(540, 900, 400);
      rejilla(540, 1000, 1.8);
      soporte(540, 930, 1.5);
      const v = ease((t - palabra('producto', 'rejilla') + 0.2) / 0.5);
      movil(540, 520 + (1 - v) * -300 + 300, 1.0 * 0.9, 0);
      cartel(t, palabra('producto', 'rejilla') - 0.1, 'REJILLA', 540, 400, 72, '#e8f4ff', '#14243a', -0.03);
    }],
    // 13. «sin herramientas ni adhesivos»
    [palabra('producto', 'sin') - 0.1, (t, k) => {
      fondo('calle', k, { z: 1.2, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.4);
      soporte(540, 1100, 1.6);
      cartel(t, palabra('producto', 'herramientas') - 0.1, 'SIN HERRAMIENTAS', 540, 500, 62, '#e8ffe9', '#0f3a17', -0.03);
      cartel(t, palabra('producto', 'adhesivos') - 0.1, 'SIN ADHESIVOS', 540, 640, 62, '#e8ffe9', '#0f3a17', 0.03);
    }],
    // 14. modelos
    ['modelo', (t, k) => {
      fondo('dos', k, { z: 1.3, x: 0.6, y: 0.55 });
      pj('paco', t, 220, 1900, 255, { cara: 'feliz', mira: 0.8, der: [0.8, -1.25, 'indice'] });
      cartel(t, L.modelo.t0 + 0.05, 'MODEL Y JUNIPER', 620, 500, 62, '#ffe14d', '#14141a', -0.02);
      cartel(t, palabra('modelo', 'highland') - 0.1, 'MODEL 3 HIGHLAND', 620, 630, 62, '#ffe14d', '#14141a', 0.03);
      cartel(t, palabra('modelo', 'standard') - 0.1, 'STANDARD · PREMIUM', 620, 760, 52, '#e8f4ff', '#14243a', -0.02);
    }],
    // 15. «iPhone con MagSafe»
    [palabra('modelo', 'iphone') - 0.2, (t, k) => {
      fondo('casa', k, { z: 1.25, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.4);
      foco(540, 900, 380);
      soporte(540, 1080, 1.4);
      movil(540, 800 + 20 * Math.sin(t * 4), 1.1);
      cartel(t, palabra('modelo', 'iphone') - 0.1, 'iPHONE + MAGSAFE', 540, 400, 66, '#e8f4ff', '#14243a', 0.03);
    }],
    // 16. remate: Paco llega con el móvil en su sitio
    ['remate', (t, k) => {
      fondo('dos', k, { z: 1.12, x: 0.5, y: 0.55 });
      brillos(t, 760, 900, 220, 6);
      pj('paco', t, 760, 1850, 230, { cara: 'chulo', mira: -0.3, der: [0.9, -1.0, 'puno'] });
      const [mx, my] = mano(760, 1850, 230, [0.9, -1.0]);
      movil(mx + 40, my - 120, 0.55, 0.1 * Math.sin(t * 3));
      pj('ramon', t, 300, 1850, 230, { cara: 'duda', mira: 0.6 });
      cartel(t, L.remate.t0 + 0.1, '✔ EN SU SITIO', 760, 600, 58, '#e8ffe9', '#0f3a17', 0.04);
    }],
    // 17. «lo busca bajo el asiento»
    [palabra('remate', 'busca') - 0.4, (t, k) => {
      fondo('calle', k, { z: 1.35, x: 0.48, y: 0.57 });
      pj('ramon', t, 380, 1860, 290, { cara: 'triste', mira: 0.8, izq: [-0.8, -0.8, 'abierta'], der: [0.8, -0.8, 'abierta'] });
      sudor(t, 380, 1860, 290);
      texto('¿?', 740, 760 + 20 * Math.sin(t * 6), 170, '#ffe14d', 1);
      cartel(t, palabra('remate', 'asiento') - 0.2, 'BAJO EL ASIENTO', 700, 560, 58, '#ffe2e2', '#5a0f0f', -0.05);
    }],
    // 18. «Oye… ¿me pasas el enlace?»
    ['enlace', (t, k) => {
      fondo('dos', k, { z: 1.8, x: 0.3, y: 0.56 });
      pj('ramon', t, 540, 2010, 410, { cara: t > L.enlace.t1 ? 'feliz' : 'duda', ladea: -0.06, izq: [-0.2, -0.4, 'puno'], der: [0.2, -0.4, 'puno'] });
    }],
  ],
});
