// Episodio 16 «La tarjeta que nunca aparece» (Ricks Clips, coches sencillos con el símbolo de Tesla):
// llavero tarjetero Spigen pack de 2 (B0CJD762WD). Uso: node render.js <build>/ep16 --escena ep16.js [--fotos planos | --salida video.mp4]
import { W, L, cx, escena, vista, luz, mira, fondo, pj, texto, cartel, rayas, foco, tinte, palabra, salta, ease, arranca } from './motor_rc.js';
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
  pon(azul, 2.6, -2.2, Math.PI / 2 - 0.5);
  luz({ ...TARDE, mira: [0, 0, -2] });
  mira([-1.5, 3.0, 11.5], [1.2, 1.4, -2.2], 48);
});
vista('calle', () => {
  calle.visible = true; casa.visible = false; rojo.visible = false;
  pon(azul, -2.5, -1.0, Math.PI / 2 + 0.4);
  luz({ ...TARDE, mira: [0, 0, -1] });
  mira([3.5, 3.2, 12], [-1.5, 1.2, -1], 46);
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
function signoT(x, y, s, color = '#e8e8ec') {
  cx.save(); cx.translate(x, y); cx.scale(s, s); cx.fillStyle = color;
  cx.beginPath(); cx.moveTo(-34, -22); cx.quadraticCurveTo(0, -42, 34, -22); cx.lineTo(28, -12); cx.quadraticCurveTo(0, -28, -28, -12); cx.closePath(); cx.fill();
  cx.beginPath(); cx.moveTo(-7, -16); cx.lineTo(7, -16); cx.lineTo(4, 40); cx.lineTo(-4, 40); cx.closePath(); cx.fill();
  cx.restore();
}
function tarjeta(x, y, s = 1, g = 0, tl = 1) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.roundRect(-110, -70, 220, 140, 16), '#1c1d24', 8);
    signoT(0, 0, 1.15, '#d9dce4');
    if (tl) { cx.fillStyle = '#7e8394'; cx.fillRect(-85, 50, 70, 8); }
  });
}
function calcetin(x, y, s = 1, g = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => { cx.moveTo(-40, -100); cx.lineTo(40, -100); cx.lineTo(40, 30); cx.quadraticCurveTo(110, 40, 100, 100); cx.quadraticCurveTo(60, 130, -20, 100); cx.quadraticCurveTo(-40, 60, -40, 30); cx.closePath(); }, '#e8d34a', 8);
    cx.fillStyle = '#c4452e'; cx.fillRect(-36, -96, 72, 24);
  });
}
function lavadora(t, x, y, s = 1) {
  en(x, y, s, 0, () => {
    forma(cx, () => cx.roundRect(-190, -250, 380, 500, 24), '#e9edf4', 10);
    forma(cx, () => cx.arc(0, 40, 130, 0, 7), '#8fb8d8', 12);
    cx.save(); cx.beginPath(); cx.arc(0, 40, 118, 0, 7); cx.clip();
    cx.translate(0, 40);
    cx.rotate(t * 7);
    forma(cx, () => cx.roundRect(-30, -80, 60, 90, 20), '#e8d34a', 6);
    cx.translate(0, 50); forma(cx, () => cx.roundRect(-45, -22, 90, 44, 6), '#1c1d24', 6);
    cx.restore();
    cx.fillStyle = '#c9cdd6'; cx.fillRect(-150, -215, 90, 26);
    forma(cx, () => cx.arc(120, -202, 16, 0, 7), '#ff5a5f', 5);
  });
}
function estuche(x, y, s = 1, g = 0, conTarjeta = 1) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.roundRect(-85, -130, 170, 260, 28), '#23252d', 9);
    cx.strokeStyle = '#3d414d'; cx.lineWidth = 6;
    for (let i = -110; i < 110; i += 22) { cx.beginPath(); cx.moveTo(-70, i); cx.lineTo(70, i + 14); cx.stroke(); }
    if (conTarjeta) { forma(cx, () => cx.roundRect(-60, -40, 120, 100, 10), '#15161b', 6); signoT(0, 8, 0.75, '#d9dce4'); }
    forma(cx, () => cx.arc(0, -105, 14, 0, 7), '#9aa0ae', 6);
  });
}
function mosqueton(x, y, s = 1, g = 0) {
  en(x, y, s, g, () => {
    cx.strokeStyle = '#0b0b10'; cx.lineWidth = 26; cx.beginPath(); cx.roundRect(-30, -66, 60, 132, 30); cx.stroke();
    cx.strokeStyle = '#c9cdd6'; cx.lineWidth = 14; cx.beginPath(); cx.roundRect(-30, -66, 60, 132, 30); cx.stroke();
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
function interrog(t, x, y, s = 1) {
  texto('?', x, y + 10 * Math.sin(t * 8), 190 * s, '#ffe14d', 1);
}
function burbujas(t, x, y, n = 10, r = 70) {
  cx.save(); cx.lineWidth = 5; cx.strokeStyle = 'rgba(20,30,50,.55)';
  for (let i = 0; i < n; i++) {
    const f = (t * 0.6 + i * 0.173) % 1, rr = (10 + (i % 4) * 8) * (1 - f * 0.3);
    cx.beginPath(); cx.arc(x + Math.sin(i * 5.1) * r * 1.6, y - f * r * 3, rr, 0, 7); cx.fillStyle = 'rgba(255,255,255,.78)'; cx.fill(); cx.stroke();
  }
  cx.restore();
}

// ---------------------------------------------------------------- planos
const golpes = [[L.grito.t0, 16], [palabra('fallo', 'lavadora'), 22], [L.producto.t0, 8]];
arranca({
  golpes,
  ficha: {
    nombre: ['Llavero tarjetero Spigen', 'pack de 2'],
    precio: '22,99 €',
    fecha: '02/12',
    modelos: ['Model 3 y Model Y, también Highland y Juniper', 'Con mosquetón · según el vendedor'],
    dibujo: () => { estuche(430, 700, 0.8, -0.1); estuche(640, 700, 0.8, 0.1); },
  },
  planos: [
    // 1. gancho: Ramón se registra los bolsillos
    [0, (t, k) => {
      fondo('casa', k, { z: 1.12, x: 0.55, y: 0.55 });
      interrog(t, 760, 700, 1);
      pj('ramon', t, 400, 1850, 300, { cara: 'panico', mira: 0.5, izq: [-0.9, -0.3 + 0.2 * Math.sin(t * 14), 'abierta'], der: [0.9, -0.3 + 0.2 * Math.cos(t * 14), 'abierta'] });
      cartel(t, 0.15, '¿DÓNDE ESTÁ?', 640, 560, 70, '#fff7d6', '#14141a', -0.05);
    }],
    // 2. «por tercera vez»
    [palabra('gancho', 'tercera') - 0.1, (t, k) => {
      fondo('calle', k, { z: 1.4, x: 0.45, y: 0.55 });
      pj('ramon', t, 540, 2050, 400, { cara: 'triste', mira: 0, izq: [-0.7, -0.2, 'abierta'], der: [0.7, -0.2, 'abierta'] });
      cartel(t, palabra('gancho', 'tercera') - 0.1, '3.ª VEZ ESTE MES', 540, 560, 66, '#ffe2e2', '#5a0f0f', 0.04);
    }],
    // 3. grito
    ['grito', (t, k) => {
      fondo('casa', k, { z: 1.7, x: 0.45, y: 0.6 });
      rayas(t, 540, 1000, 0.8);
      pj('ramon', t, 540, 2080, 430, { cara: 'enfado', izq: [-0.95, -1.05, 'abierta'], der: [0.95, -1.05, 'abierta'], bote: 0.08 });
    }],
    // 4. contexto: la tarjeta llave
    ['contexto', (t, k) => {
      fondo('calle', k, { z: 1.1, x: 0.5, y: 0.55 });
      tinte('#0a0a14', 0.3);
      foco(540, 900, 380);
      tarjeta(540, 900, 1.9 * salta((t - L.contexto.t0) / 0.35), 0.1 * Math.sin(t * 3));
      cartel(t, L.contexto.t0 + 0.1, 'TARJETA LLAVE', 540, 540, 76, '#e8f4ff', '#14243a', -0.03);
    }],
    // 5. «fina, lisa»
    [palabra('contexto', 'fina') - 0.1, (t, k) => {
      fondo('casa', k, { z: 1.3, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.25);
      tarjeta(540, 960, 2.4, 0.15 * Math.sin(t * 2));
      cartel(t, palabra('contexto', 'fina') - 0.05, 'FINA', 300, 540, 80, '#fff7d6', '#14141a', -0.06);
      cartel(t, palabra('contexto', 'lisa') - 0.05, 'LISA', 780, 700, 80, '#fff7d6', '#14141a', 0.06);
    }],
    // 6. «tamaño de una tarjeta de crédito»
    [palabra('contexto', 'tamaño') - 0.1, (t, k) => {
      fondo('calle', k, { z: 1.2, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.3);
      tarjeta(380, 1000, 1.5);
      texto('=', 540, 1020, 150, '#ffe14d', 1);
      en(700, 1000, 1.5, 0, () => forma(cx, () => cx.roundRect(-110, -70, 220, 140, 16), '#f0b429', 8));
      cartel(t, palabra('contexto', 'crédito') - 0.1, 'TAMAÑO TARJETA', 540, 560, 64, '#e8f4ff', '#14243a', 0.03);
    }],
    // 7. «perfecta para esconderse»
    [palabra('contexto', 'esconderse') - 0.2, (t, k) => {
      fondo('casa', k, { z: 1.5, x: 0.4, y: 0.6 });
      const v = ease((t - palabra('contexto', 'esconderse') + 0.2) / 0.8);
      tarjeta(700 - v * 160, 1000 + v * 380, 1.4 - v * 0.8, 0.5 * v, 0);
      texto('¿?', 700, 760, 130, '#ffe14d', salta((t - palabra('contexto', 'cualquier')) / 0.3));
      pj('ramon', t, 300, 2000, 330, { cara: 'duda', mira: 0.8 });
    }],
    // 8. plan
    ['plan', (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.55, y: 0.55 });
      pj('ramon', t, 560, 1880, 330, { cara: 'chulo', mira: 0.5, der: [0.9, -1.0, 'puno'] });
      const [mx, my] = mano(560, 1880, 330, [0.9, -1.0]);
      calcetin(mx + 10, my + 150, 0.8, 0.15 * Math.sin(t * 4));
    }],
    // 9. «el calcetín»
    [palabra('plan', 'calcetín') - 0.1, (t, k) => {
      fondo('casa', k, { z: 1.2, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.25);
      calcetin(540, 1000, 2.0, 0.08 * Math.sin(t * 3));
      tarjeta(560, 760 + (1 - ease((t - palabra('plan', 'calcetín')) / 0.5)) * -180, 0.9, -0.2, 0);
      cartel(t, palabra('plan', 'calcetín') - 0.05, 'ESCONDITE «SEGURO»', 540, 540, 60, '#fff7d6', '#14141a', -0.03);
    }],
    // 10. «dos horas después»
    ['fallo', (t, k) => {
      fondo('calle', k, { z: 1.15, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.35);
      cartel(t, L.fallo.t0, '2 HORAS DESPUÉS', 540, 560, 78, '#fff7d6', '#14141a', -0.03);
      calcetin(540, 1250, 1.7, 0.05 * Math.sin(t * 4));
    }],
    // 11. «en la lavadora»
    [palabra('fallo', 'lavadora') - 0.5, (t, k) => {
      fondo('casa', k, { z: 1.2, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.3);
      lavadora(t, 540, 1050, 1.3);
      burbujas(t, 540, 760, 10, 80);
      cartel(t, palabra('fallo', 'lavadora') - 0.4, 'LAVADORA', 540, 480, 90, '#e8f4ff', '#14243a', 0.03);
    }],
    // 12. Paco con el llavero
    ['producto', (t, k) => {
      fondo('dos', k, { z: 1.7, x: 0.7, y: 0.56 });
      brillos(t, 650, 900, 260, 7);
      pj('paco', t, 420, 1830, 300, { cara: 'chulo', mira: 0.7, der: [0.95, -1.1, 'puno'] });
      const [mx, my] = mano(420, 1830, 300, [0.95, -1.1]);
      estuche(mx + 30, my - 110, 0.85, 0.12 * Math.sin(t * 3));
    }],
    // 13. «la tarjeta va dentro, sin rayones»
    [palabra('producto', 'dentro') - 0.2, (t, k) => {
      fondo('calle', k, { z: 1.2, x: 0.5, y: 0.6 });
      tinte('#0a0a14', 0.4);
      foco(540, 900, 380);
      const v = ease((t - palabra('producto', 'dentro') + 0.2) / 0.5);
      estuche(540, 920, 1.5, 0, 0);
      tarjeta(540, 580 + v * 330, 1.0, 0, 0);
      cartel(t, palabra('producto', 'rayones') - 0.1, 'SIN RAYONES', 540, 460, 80, '#e8ffe9', '#0f3a17', -0.03);
    }],
    // 14. «mosquetón para colgarla»
    [palabra('producto', 'mosquetón') - 0.1, (t, k) => {
      fondo('casa', k, { z: 1.3, x: 0.55, y: 0.6 });
      tinte('#0a0a14', 0.3);
      mosqueton(540, 540, 1.4, 0.1 * Math.sin(t * 3));
      estuche(540, 1040, 1.4, 0.1 * Math.sin(t * 3 + 1));
      cartel(t, palabra('producto', 'mosquetón') - 0.05, 'MOSQUETÓN', 700, 760, 66, '#ffe14d', '#14141a', 0.05);
    }],
    // 15. «vienen dos»
    [palabra('producto', 'vienen') - 0.1, (t, k) => {
      fondo('dos', k, { z: 1.3, x: 0.6, y: 0.52 });
      tinte('#140a04', 0.3);
      foco(540, 880, 360);
      estuche(400, 900, 1.0 * salta((t - palabra('producto', 'vienen')) / 0.3), -0.1);
      estuche(680, 900, 1.0 * salta((t - palabra('producto', 'dos')) / 0.3), 0.1);
      texto('x2', 540, 1260, 150, '#ffe14d', salta((t - palabra('producto', 'dos')) / 0.3));
    }],
    // 16. modelos
    ['modelo', (t, k) => {
      fondo('dos', k, { z: 1.3, x: 0.6, y: 0.55 });
      pj('paco', t, 220, 1900, 255, { cara: 'feliz', mira: 0.8, der: [0.8, -1.25, 'indice'] });
      cartel(t, L.modelo.t0 + 0.05, 'MODEL 3 · MODEL Y', 620, 520, 64, '#ffe14d', '#14141a', -0.02);
      cartel(t, palabra('modelo', 'highland') - 0.1, 'HIGHLAND · JUNIPER', 620, 660, 56, '#e8f4ff', '#14243a', 0.03);
    }],
    // 17. remate: Paco encuentra su tarjeta
    ['remate', (t, k) => {
      fondo('dos', k, { z: 1.12, x: 0.5, y: 0.55 });
      brillos(t, 760, 900, 220, 6);
      pj('paco', t, 760, 1850, 230, { cara: 'chulo', mira: -0.3, der: [0.9, -1.0, 'puno'] });
      const [mx, my] = mano(760, 1850, 230, [0.9, -1.0]);
      estuche(mx + 40, my - 80, 0.55, 0.1 * Math.sin(t * 3));
      pj('ramon', t, 300, 1850, 230, { cara: 'duda', mira: 0.6 });
      cartel(t, L.remate.t0 + 0.1, '✔ ENCONTRADA', 760, 600, 58, '#e8ffe9', '#0f3a17', 0.04);
    }],
    // 18. «la cuarta»
    [palabra('remate', 'cuarta') - 0.4, (t, k) => {
      fondo('calle', k, { z: 1.35, x: 0.48, y: 0.57 });
      pj('ramon', t, 380, 1860, 290, { cara: 'triste', mira: 0.8, izq: [-0.8, -0.8, 'abierta'], der: [0.8, -0.8, 'abierta'] });
      sudor(t, 380, 1860, 290);
      for (let i = 0; i < 4; i++) tarjeta(740, 740 + i * 90, 0.7, 0.12 * (i - 1.5), 0);
      cartel(t, palabra('remate', 'cuarta') - 0.2, '4.ª TARJETA', 740, 560, 66, '#ffe2e2', '#5a0f0f', -0.05);
    }],
    // 19. «Oye… ¿me pasas el enlace?»
    ['enlace', (t, k) => {
      fondo('dos', k, { z: 1.8, x: 0.3, y: 0.56 });
      pj('ramon', t, 540, 2010, 410, { cara: t > L.enlace.t1 ? 'feliz' : 'duda', ladea: -0.06, izq: [-0.2, -0.4, 'puno'], der: [0.2, -0.4, 'puno'] });
    }],
  ],
});
