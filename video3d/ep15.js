// Episodio 15 «El perro que Ramón no tiene» (tanda estilo Ricks Clips): filtro de habitáculo HEPA con carbón activado,
// pack de 2, para Model 3 y Model Y (CYBERBEANS, B0DS666HFL). Fondos 3D renderizados una vez (motor_rc.js) y 2D encima.
// Uso: node render.js <build>/ep15 --escena ep15.js [--fotos planos | --salida video.mp4]
import { THREE, W, L, cx, escena, vista, luz, mira, fondo, donde, pj, texto, cartel, rayas, foco, nube, tinte, palabra, salta, ease, clamp, arranca } from './motor_rc.js';
import { tesla } from './tesla.js';
import { garaje, pino, std, pieza } from './decorado10.js';
import { forma, trazo } from './objetos2d.js';

// ---------------------------------------------------------------- 3D
const gar = garaje();
const azul = tesla('my', 0x2f62c9), rojo = tesla('m3', 0xc8202b);
// bosque de pinos para el gag «en un bosque»
const bosque = new THREE.Group();
bosque.add(pieza(new THREE.PlaneGeometry(120, 120).rotateX(-Math.PI / 2), std(0xc9d3df, 0.9), 0, 0, 0, false));
{
  let s = 11;
  const rnd = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  for (let i = 0; i < 70; i++) {
    const a = rnd() * Math.PI * 2, r = 7 + rnd() * 26;
    const x = Math.cos(a) * r, z = Math.sin(a) * r - 4;
    if (z > 4 && Math.abs(x) < 9) continue; // hueco para la cámara
    bosque.add(pino(x, z, 1.6 + rnd() * 1.4));
  }
}
escena.add(gar.g, bosque, azul.g, rojo.g);

const pon = (k, x, z, ry) => { k.g.visible = true; k.g.position.set(x, 0, z); k.g.rotation.set(0, ry, 0); k.g.updateMatrixWorld(true); };
const lugar = (cual) => { gar.g.visible = cual === 'garaje'; bosque.visible = cual === 'bosque'; };
const NOCHE = { cieloAr: 0x0d1530, cieloAb: 0x1d2a48, solPos: [2, 6.3, 6], mira: [0, 0, 0], solColor: 0xfff0dc, solF: 1.5, hemiF: 1.35, expo: 1.12, rell: { pos: [0, 5, 7], f: 2.4, color: 0xffd9a8 } };
const P = {};
const enCoche = (k, p) => k.g.localToWorld(new THREE.Vector3(...p)).toArray();

vista('garaje', () => {
  lugar('garaje');
  pon(azul, -5.6, -0.6, Math.PI - 0.35); rojo.g.visible = false;
  luz(NOCHE);
  mira([-1.2, 3.3, 12.5], [-5.2, 1.4, -0.5], 46);
});
vista('cerca', () => {
  lugar('garaje');
  pon(azul, -5.6, -0.6, Math.PI - 0.35); rojo.g.visible = false;
  luz(NOCHE);
  mira([-2.2, 2.5, 6.4], [-5.6, 1.7, -0.4], 44);
  P.ventana = enCoche(azul, [-1.3, 1.95, -0.5]);
});
vista('esquema', () => {
  lugar('garaje');
  pon(azul, -5.0, -0.6, -Math.PI / 2); rojo.g.visible = false;
  luz(NOCHE);
  mira([-7.0, 2.5, 11.5], [-7.0, 1.4, -0.6], 46);
  P.capo = enCoche(azul, [0, 1.62, 1.35]);
  P.morro = enCoche(azul, [0, 1.05, 3.9]);
  P.cabina = enCoche(azul, [0, 1.95, -0.6]);
});
vista('bosque', () => {
  lugar('bosque');
  pon(azul, 0, -2, Math.PI / 2 - 0.5); rojo.g.visible = false;
  luz({ cieloAr: 0x7fb0ea, cieloAb: 0xffe0b8, solPos: [-12, 10, 12], mira: [0, 0, -2], solColor: 0xffd6a8, solF: 2.2, hemiF: 0.95, expo: 0.92 });
  mira([2.5, 3.6, 13], [0, 1.6, -2], 48);
  P.techo = enCoche(azul, [0, 2.7, -0.6]);
});
vista('pacoGaraje', () => {
  lugar('garaje');
  pon(rojo, 5.6, -0.6, Math.PI + 0.35); azul.g.visible = false;
  luz(NOCHE);
  mira([1.2, 3.3, 12.5], [5.2, 1.4, -0.5], 46);
});
vista('dos', () => {
  lugar('garaje');
  pon(azul, -3.1, -0.6, Math.PI - 0.15);
  pon(rojo, 3.1, -0.6, Math.PI + 0.15);
  luz(NOCHE);
  mira([0, 4.4, 22], [0, 1.6, -0.5], 44);
  P.azul = [-3.1, 3.2, -0.6];
  P.rojo = [3.1, 3.0, -0.6];
});

// ---------------------------------------------------------------- atrezo 2D
const en = (x, y, s, g, fn) => { cx.save(); cx.translate(x, y); cx.rotate(g); cx.scale(s, s); fn(); cx.restore(); };
const mano = (x, y, s, [hx, hy]) => [x + hx * s, y - 0.95 * s + hy * s];
// ambientador con forma de pino, colgado de un cordel
function ambientador(x, y, s = 1, g = 0) {
  en(x, y, s, g, () => {
    trazo(cx, [[0, -150], [0, -60]], 5, '#e8e2d0');
    forma(cx, () => {
      cx.moveTo(0, -70);
      for (const [w, yy] of [[40, -25], [24, -25], [58, 25], [34, 25], [76, 80]]) { cx.lineTo(w, yy); }
      cx.lineTo(14, 80); cx.lineTo(14, 108); cx.lineTo(-14, 108); cx.lineTo(-14, 80);
      for (const [w, yy] of [[-76, 80], [-34, 25], [-58, 25], [-24, -25], [-40, -25]]) { cx.lineTo(w, yy); }
      cx.closePath();
    }, '#2f9a48', 7);
  });
}
// filtro de habitáculo: marco blanco con pliegues; carbón (capa negra) abajo; sucio = gris pardo con pelusas
function filtro(x, y, s = 1, g = 0, sucio = 0) {
  en(x, y, s, g, () => {
    const base = sucio ? '#8a7a62' : '#f7f7f2';
    forma(cx, () => cx.roundRect(-150, -95, 300, 190, 14), base, 9);
    cx.strokeStyle = sucio ? '#5d4f3c' : '#c9ccd2';
    cx.lineWidth = 5;
    cx.beginPath();
    for (let i = 0; i <= 14; i++) { const xx = -135 + i * 19.3; cx.moveTo(xx, -82); cx.lineTo(xx, 52); }
    cx.stroke();
    forma(cx, () => cx.roundRect(-140, 52, 280, 32, 6), sucio ? '#3a3127' : '#22242a', 6);
    if (sucio) {
      cx.fillStyle = '#4b3f30';
      for (let i = 0; i < 26; i++) { cx.beginPath(); cx.arc(Math.sin(i * 7.1) * 130, Math.cos(i * 3.7) * 70, 5 + (i % 4) * 3, 0, 7); cx.fill(); }
    }
  });
}
// perro mojado (icono dentro de la nube)
function perro(x, y, s = 1, t = 0) {
  if (s <= 0) return;
  en(x, y, s, Math.sin(t * 6) * 0.08, () => {
    forma(cx, () => cx.ellipse(-78, -10, 34, 70, 0.35, 0, 7), '#6d4a2c', 7);
    forma(cx, () => cx.ellipse(78, -10, 34, 70, -0.35, 0, 7), '#6d4a2c', 7);
    forma(cx, () => cx.ellipse(0, 0, 82, 74, 0, 0, 7), '#b5835a', 8);
    forma(cx, () => cx.ellipse(0, 30, 44, 32, 0, 0, 7), '#e7c9a4', 6);
    cx.fillStyle = '#0b0b10';
    for (const k of [-1, 1]) { cx.beginPath(); cx.arc(k * 30, -14, 10, 0, 7); cx.fill(); }
    cx.beginPath(); cx.ellipse(0, 16, 15, 11, 0, 0, 7); cx.fill();
    for (const [a, b] of [[-60, -80], [40, -95], [95, 40]]) forma(cx, () => { cx.moveTo(a, b - 20); cx.quadraticCurveTo(a + 12, b, a, b + 9); cx.quadraticCurveTo(a - 12, b, a, b - 20); }, '#7fd3ff', 4);
  });
}
// flecha de aire: línea discontinua que avanza de a a b pasando por c
function aire(t, a, c, b, color = '#bfeaff') {
  cx.save();
  cx.lineCap = 'round';
  cx.lineWidth = 22;
  cx.strokeStyle = '#0b0b10';
  cx.setLineDash([46, 34]);
  cx.lineDashOffset = -t * 160;
  const camino = () => { cx.beginPath(); cx.moveTo(...a); cx.quadraticCurveTo(...c, ...b); };
  camino(); cx.stroke();
  cx.lineWidth = 12; cx.strokeStyle = color; camino(); cx.stroke();
  cx.restore();
}
function brillos(t, x, y, r, n = 6) {
  cx.save();
  cx.fillStyle = '#fffbe0';
  cx.strokeStyle = '#0b0b10';
  cx.lineWidth = 4;
  for (let i = 0; i < n; i++) {
    const a = i * 2.39, d = r * (0.4 + 0.6 * ((i * 0.37) % 1));
    const s = 26 * Math.max(0, Math.sin(t * 5 + i * 1.3));
    if (s < 3) continue;
    const px = x + Math.cos(a) * d, py = y + Math.sin(a) * d * 0.6;
    cx.beginPath();
    for (let j = 0; j < 8; j++) { const b = (j / 8) * Math.PI * 2, rr = j % 2 ? s * 0.28 : s; cx[j ? 'lineTo' : 'moveTo'](px + Math.cos(b) * rr, py + Math.sin(b) * rr); }
    cx.closePath(); cx.fill(); cx.stroke();
  }
  cx.restore();
}
function motas(t, desde, x, y, color, n = 14, r = 9, gota = false) {
  const e = clamp((t - desde) / 0.5);
  if (e <= 0) return;
  cx.save();
  cx.fillStyle = color;
  cx.strokeStyle = '#0b0b10';
  cx.lineWidth = 3;
  for (let i = 0; i < Math.round(n * e); i++) {
    const px = x + Math.sin(i * 9.7) * 120, py = y + Math.cos(i * 5.3) * 60 + Math.sin(t * 3 + i) * 6;
    cx.beginPath();
    if (gota) { cx.moveTo(px, py - r * 1.8); cx.quadraticCurveTo(px + r, py, px, py + r * 0.6); cx.quadraticCurveTo(px - r, py, px, py - r * 1.8); } else cx.arc(px, py, r, 0, 7);
    cx.fill(); cx.stroke();
  }
  cx.restore();
}

// ---------------------------------------------------------------- planos
const golpes = [[L.grito.t0, 14], [palabra('fallo', 'bosque') - 0.05, 20], [L.producto.t0, 8]];
const tBosque = palabra('fallo', 'en');

arranca({
  golpes,
  ficha: {
    nombre: ['Filtro de habitáculo HEPA', 'con carbón activado · pack de 2'],
    precio: '26,99 €',
    fecha: '02/12',
    modelos: ['Model 3 2017-2026 (también Highland)', 'Model Y 2020-2026 (también Juniper)'],
    dibujo: () => { filtro(540, 640, 0.95, -0.06); filtro(560, 720, 0.95, 0.05); },
  },
  planos: [
    // 1. gancho: nubes de peste saliendo del coche; Ramón tan tranquilo
    [0, (t, k) => {
      const o = { z: 1.1, x: 0.5, y: 0.55, pan: [0.02, 0] };
      fondo('cerca', k, o);
      const [vx, vy] = donde('cerca', P.ventana, o, k);
      nube(t, vx, vy - 40, 150);
      nube(t + 1.3, vx + 170, vy - 230, 110);
      pj('ramon', t, 760, 1820, 270, { cara: 'feliz', mira: -0.4, izq: [-0.75, -0.15, 'puno'], der: [0.75, -0.15, 'puno'] });
    }],
    // 2. «huele a perro mojado»
    [palabra('gancho', 'huele') - 0.1, (t, k) => {
      fondo('cerca', k, { z: 1.6, x: 0.42, y: 0.5 });
      nube(t, 540, 880, 330);
      perro(540, 870, 1.25 * salta((t - palabra('gancho', 'perro') + 0.05) / 0.3), t);
    }],
    // 3. «Y Ramón no tiene perro»
    [palabra('gancho', 'y') - 0.1, (t, k) => {
      fondo('garaje', k, { z: 1.3, x: 0.38, y: 0.56 });
      pj('ramon', t, 540, 1860, 320, { cara: 'duda', mira: 0.2, izq: [-0.95, -0.75, 'abierta'], der: [0.95, -0.75, 'abierta'] });
      cartel(t, palabra('gancho', 'tiene') - 0.1, 'PERROS: 0', 540, 560, 84, '#fff7d6', '#14141a', 0.04);
    }],
    // 4. grito
    ['grito', (t, k) => {
      fondo('cerca', k, { z: 1.9, x: 0.6, y: 0.55 });
      rayas(t, 540, 1000, 0.7);
      nube(t, 200, 700, 140);
      nube(t + 2, 900, 760, 130);
      pj('ramon', t, 540, 2080, 430, { cara: 'chulo', ladea: 0.05, izq: [-0.75, -0.12, 'puno'], der: [0.75, -0.12, 'puno'], bote: 0.08 });
    }],
    // 5. contexto: el aire entra por delante y va al habitáculo
    ['contexto', (t, k) => {
      const o = { z: 1.15, x: 0.5, y: 0.55 };
      fondo('esquema', k, o);
      const m = donde('esquema', P.morro, o, k), c = donde('esquema', P.capo, o, k), h = donde('esquema', P.cabina, o, k);
      aire(t, [m[0] + 220, m[1] - 120], [c[0] + 40, c[1] - 260], [c[0], c[1]]);
      aire(t + 0.4, [c[0], c[1]], [c[0] - 80, c[1] + 60], [h[0], h[1]]);
    }],
    // 6. «pasa por un filtro escondido»
    [palabra('contexto', 'pasa') - 0.1, (t, k) => {
      const o = { z: 1.7, x: 0.55, y: 0.55 };
      fondo('esquema', k, o);
      const c = donde('esquema', P.capo, o, k);
      aire(t, [c[0] + 480, c[1] - 240], [c[0] + 160, c[1] - 220], [c[0], c[1]]);
      const e = salta((t - palabra('contexto', 'filtro') + 0.1) / 0.3);
      cx.save(); cx.strokeStyle = '#ffe14d'; cx.lineWidth = 14; cx.beginPath(); cx.arc(c[0], c[1], Math.max(1, 140 * e + 8 * Math.sin(t * 8)), 0, 7); cx.stroke(); cx.restore();
      if (e > 0) filtro(c[0], c[1] + 280, 0.8 * e, 0.05);
      cartel(t, palabra('contexto', 'escondido') - 0.1, 'ESCONDIDO', 540, 520, 74, '#fff7d6', '#14141a', -0.04);
    }],
    // 7. «con los años se llena de polvo, polen y humedad»
    [palabra('contexto', 'con') - 0.1, (t, k) => {
      fondo('garaje', k, { z: 1.2 });
      tinte('#0a0c18', 0.3);
      foco(540, 900, 380);
      const sucio = clamp((t - palabra('contexto', 'llena')) / 1.6);
      filtro(540, 900, 1.6, -0.03, sucio > 0.5 ? 1 : 0);
      motas(t, palabra('contexto', 'polvo') - 0.05, 540, 860, '#8c8c8c', 16, 10);
      motas(t, palabra('contexto', 'polen') - 0.05, 540, 900, '#ffd23f', 14, 8);
      motas(t, palabra('contexto', 'humedad') - 0.05, 540, 940, '#7fd3ff', 10, 10, true);
      cartel(t, palabra('contexto', 'años') - 0.1, 'AÑOS', 540, 470, 70, '#fff7d6', '#14141a', 0.03);
    }],
    // 8. «y empieza a oler»
    [palabra('contexto', 'empieza') - 0.1, (t, k) => {
      fondo('cerca', k, { z: 1.3, x: 0.45, y: 0.5 });
      filtro(540, 1000, 1.3, 0.05, 1);
      const e = salta((t - palabra('contexto', 'oler') + 0.1) / 0.35);
      if (e > 0) nube(t, 520, 760, 210 * e);
    }],
    // 9. el plan: cinco ambientadores
    ['plan', (t, k) => {
      fondo('garaje', k, { z: 1.25, x: 0.42, y: 0.55 });
      pj('ramon', t, 500, 1870, 320, { cara: 'chulo', mira: 0.5, der: [0.9, -1.15, 'puno'] });
      const [mx, my] = mano(500, 1870, 320, [0.9, -1.15]);
      for (let i = 0; i < 5; i++) ambientador(mx - 60 + i * 42, my + 150, 0.75, -0.5 + i * 0.25);
    }],
    // 10. «cinco ambientadores de pino»: colgados en fila delante de la ventana
    [palabra('plan', 'cinco') - 0.1, (t, k) => {
      fondo('cerca', k, { z: 1.45, x: 0.42, y: 0.5 });
      for (let i = 0; i < 5; i++) {
        const e = salta((t - palabra('plan', 'cinco') - i * 0.14) / 0.25);
        if (e > 0) ambientador(180 + i * 180, 560 + (i % 2) * 40, 1.25 * e, Math.sin(t * 3 + i) * 0.12);
      }
      texto('x5', 860, 1150, 150, '#7dff9b', salta((t - palabra('plan', 'ambientadores')) / 0.3));
    }],
    // 11. «Ahora huele a perro mojado.»
    ['fallo', (t, k) => {
      fondo('cerca', k, { z: 1.2, x: 0.5, y: 0.52 });
      nube(t, 520, 820, 300, 'rgba(110,160,70,.82)');
      perro(520, 810, 1.1, t);
      for (let i = 0; i < 3; i++) ambientador(330 + i * 190, 520, 0.8, Math.sin(t * 4 + i) * 0.2);
      pj('ramon', t, 850, 1900, 260, { cara: 'panico', mira: -0.7, izq: [-0.25, -1.4, 'puno'] });
    }],
    // 12. «En un bosque.»: el coche en mitad de un pinar
    [tBosque - 0.1, (t, k) => {
      const o = { z: 1.05, x: 0.5, y: 0.52, pan: [0, -0.02] };
      fondo('bosque', k, o);
      const [bx, by] = donde('bosque', P.techo, o, k);
      nube(t, bx, by - 120, 230, 'rgba(110,160,70,.8)');
      perro(bx, by - 130, 0.9, t);
      cartel(t, palabra('fallo', 'bosque') - 0.05, '🌲 + 🐕', 540, 520, 80, '#fff7d6', '#14141a', 0.04);
    }],
    // 13. Paco con el filtro nuevo
    ['producto', (t, k) => {
      fondo('pacoGaraje', k, { z: 1.35, x: 0.58, y: 0.56 });
      brillos(t, 620, 1000, 260, 7);
      pj('paco', t, 380, 1860, 300, { cara: 'chulo', mira: 0.7, der: [0.95, -1.15, 'puno'] });
      const [mx, my] = mano(380, 1860, 300, [0.95, -1.15]);
      filtro(mx + 120, my - 40, 0.95, -0.1 + 0.06 * Math.sin(t * 3));
    }],
    // 14. «HEPA, con carbón activado»
    [palabra('producto', 'hepa') - 0.1, (t, k) => {
      fondo('pacoGaraje', k, { z: 1.2 });
      tinte('#0a0c18', 0.3);
      foco(540, 900, 380);
      filtro(540, 900, 1.6, -0.03);
      cartel(t, palabra('producto', 'hepa') - 0.05, 'HEPA', 540, 470, 92, '#e8f4ff', '#14243a', -0.03);
      const tc = palabra('producto', 'carbón') - 0.05;
      if (t > tc) { cx.save(); cx.strokeStyle = '#ffe14d'; cx.lineWidth = 12; cx.beginPath(); cx.roundRect(300, 965, 480, 84, 20); cx.stroke(); cx.restore(); }
      cartel(t, tc, 'CARBÓN ACTIVADO', 540, 1180, 60, '#22242a', '#ffffff', 0.02);
    }],
    // 15. «contra los olores»: la peste entra y sale aire limpio
    [palabra('producto', 'contra') - 0.1, (t, k) => {
      fondo('pacoGaraje', k, { z: 1.5, x: 0.6, y: 0.52 });
      tinte('#0a0c18', 0.2);
      nube(t, 230, 900, 170);
      filtro(560, 900, 1.05, 0.02);
      brillos(t, 880, 900, 170, 8);
      aire(t, [880, 820], [960, 900], [1020, 1000], '#c8ffd6');
    }],
    // 16. «Vienen dos.»
    [palabra('producto', 'vienen') - 0.1, (t, k) => {
      fondo('pacoGaraje', k, { z: 1.3, x: 0.55, y: 0.55 });
      filtro(560, 820, 1.0 * salta((t - palabra('producto', 'vienen')) / 0.3), -0.08);
      filtro(620, 900, 1.0 * salta((t - palabra('producto', 'dos')) / 0.3), 0.06);
      texto('x2', 860, 640, 150, '#7dff9b', salta((t - palabra('producto', 'dos')) / 0.3));
      pj('paco', t, 230, 1900, 260, { cara: 'feliz', mira: 0.8, der: [0.85, -1.2, 'indice'] });
    }],
    // 17. «Vale para el Model 3 y el Model Y»
    ['modelo', (t, k) => {
      const o = { z: 1.08 };
      fondo('dos', k, o);
      const a = donde('dos', P.azul, o, k), r = donde('dos', P.rojo, o, k);
      cartel(t, palabra('modelo', '3') - 0.1, 'MODEL 3 ✓', Math.min(r[0], 800), r[1] - 160, 58, '#e8ffe9', '#0f3a17', 0.04);
      cartel(t, palabra('modelo', 'model', 1) - 0.1, 'MODEL Y ✓', Math.max(a[0], 280), a[1] - 160, 58, '#e8ffe9', '#0f3a17', -0.04);
      pj('paco', t, 760, 1880, 230, { cara: 'feliz', mira: -0.3 });
      pj('ramon', t, 320, 1880, 230, { cara: 'duda', mira: 0.5 });
    }],
    // 18. «también Highland y Juniper»
    [palabra('modelo', 'también') - 0.1, (t, k) => {
      fondo('pacoGaraje', k, { z: 1.25, x: 0.55, y: 0.55 });
      cartel(t, palabra('modelo', 'highland') - 0.1, 'HIGHLAND ✓', 640, 700, 70, '#e8ffe9', '#0f3a17', -0.03);
      cartel(t, palabra('modelo', 'juniper') - 0.1, 'JUNIPER ✓', 640, 880, 70, '#e8ffe9', '#0f3a17', 0.03);
      pj('paco', t, 260, 1900, 270, { cara: 'chulo', mira: 0.8, der: [0.85, -1.25, 'indice'] });
    }],
    // 19. «Tesla recomienda cambiarlo cada dos años»
    ['remate', (t, k) => {
      fondo('pacoGaraje', k, { z: 1.4, x: 0.62, y: 0.55 });
      pj('paco', t, 380, 1880, 290, { cara: 'feliz', mira: 0.6, der: [0.95, -1.1, 'puno'] });
      const [mx, my] = mano(380, 1880, 290, [0.95, -1.1]);
      filtro(mx + 120, my - 40, 0.85, -0.08);
      cartel(t, palabra('remate', 'cada') - 0.1, 'CADA 2 AÑOS', 600, 540, 76, '#e8ffe9', '#0f3a17', -0.04);
    }],
    // 20. «El de Ramón tenía cinco.»
    [palabra('remate', 'el') - 0.1, (t, k) => {
      fondo('garaje', k, { z: 1.35, x: 0.4, y: 0.56 });
      pj('ramon', t, 400, 1880, 290, { cara: 'triste', mira: 0.6, der: [0.95, -1.1, 'puno'] });
      const [mx, my] = mano(400, 1880, 290, [0.95, -1.1]);
      filtro(mx + 130, my - 30, 0.9, 0.1, 1);
      nube(t, mx + 130, my - 200, 120);
      cartel(t, palabra('remate', 'cinco') - 0.1, '5 AÑOS', 640, 540, 92, '#ffe2e2', '#5a0f0f', 0.05);
    }],
    // 21. «Oye… ¿me pasas el enlace?»
    ['enlace', (t, k) => {
      fondo('cerca', k, { z: 1.8, x: 0.6, y: 0.55 });
      nube(t, 180, 720, 120);
      pj('ramon', t, 540, 2010, 410, { cara: t > L.enlace.t1 ? 'feliz' : 'duda', ladea: -0.06, izq: [-0.2, -0.4, 'puno'], der: [0.2, -0.4, 'puno'] });
    }],
  ],
});
