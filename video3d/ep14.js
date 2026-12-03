// Episodio 14 «El coche que nunca está limpio» (tanda estilo Ricks Clips): guardabarros x4 para Model Y Juniper
// (SincigAG, B0H6S8FSY2). Fondos 3D renderizados una vez (motor_rc.js) y Paco y Ramón en 2D encima.
// Uso: node render.js <build>/ep14 --escena ep14.js [--fotos planos | --salida video.mp4]
import { THREE, W, L, cx, escena, vista, luz, mira, fondo, donde, pj, texto, cartel, rayas, foco, salpica, tinte, palabra, salta, ease, clamp, arranca } from './motor_rc.js';
import { tesla } from './tesla.js';
import { calleHelada, entradaCasa, cocheGenerico, std, bloque } from './decorado10.js';
import { forma, trazo, manchas } from './objetos2d.js';

// ---------------------------------------------------------------- 3D
const calle = calleHelada(), casa = entradaCasa(), otro = cocheGenerico(0x9aa0a8);
const azul = tesla('my', 0x2f62c9), rojo = tesla('my', 0xc8202b);
escena.add(calle, casa, otro, azul.g, rojo.g);
calle.pon(2.0);
casa.pinta(1.0);

// barro pegado a la carrocería (más abajo que arriba)
function textura(color) {
  const c = document.createElement('canvas');
  c.width = c.height = 64;
  const x = c.getContext('2d');
  x.fillStyle = color;
  x.beginPath();
  for (let i = 0; i <= 24; i++) { const a = (i / 24) * Math.PI * 2, r = 26 + 5 * Math.sin(a * 5); x[i ? 'lineTo' : 'moveTo'](32 + Math.cos(a) * r, 32 + Math.sin(a) * r); }
  x.fill();
  return new THREE.CanvasTexture(c);
}
function barro(k, n = 2600) {
  let s = 7;
  const rnd = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  const { D } = k, pos = [];
  for (let i = 0; i < n; i++) {
    const z = (rnd() * 2 - 1) * 3.85;
    const u = Math.pow(rnd(), 2.2);
    const y = D.abajo(z) + 0.04 + (D.arriba(z) - D.abajo(z)) * u * 0.9;
    if ([D.ejeD, D.ejeT].some((e) => Math.abs(z - e) < D.ruedaR + 0.22) && y < D.ruedaR * 2 + 0.12) continue; // hueco de la rueda
    pos.push((rnd() < 0.5 ? -1 : 1) * D.ancho(z) * (1.012 - u * u * 0.06), y, z);
  }
  for (let i = 0; i < 500; i++) { // morro y trasera
    const x = (rnd() * 2 - 1) * 1.2, y = 0.45 + rnd() * 0.6;
    pos.push(x, y, rnd() < 0.5 ? 3.97 : -3.98);
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  k.g.add(new THREE.Points(geo, new THREE.PointsMaterial({ color: 0x6a4524, size: 0.2, map: textura('#ffffff'), transparent: true, alphaTest: 0.4, depthWrite: true })));
}
barro(azul);
// los cuatro guardabarros del coche de Paco: detrás de cada rueda
const GUARDA = std(0x121216, 0.55);
for (const z0 of [rojo.D.ejeD, rojo.D.ejeT]) for (const s of [-1, 1]) {
  const z = z0 - rojo.D.ruedaR - 0.12;
  rojo.g.add(bloque(0.52, 0.5, 0.05, GUARDA, s * (rojo.D.ancho(z) - 0.27), 0.4, z, 0.03));
}

const pon = (k, x, z, ry) => { k.g.visible = true; k.g.position.set(x, 0, z); k.g.rotation.set(0, ry, 0); k.g.updateMatrixWorld(true); };
const fuera = (...ks) => ks.forEach((k) => { (k.g || k).visible = false; });
const mundo = (o) => o.getWorldPosition(new THREE.Vector3()).toArray();
const TARDE = { cieloAr: 0x6d9ee0, cieloAb: 0xffcf9a, solPos: [-12, 8, 14], solColor: 0xffc48a, solF: 2.8, hemiF: 1.05, expo: 1.06 };
const P = {}; // puntos 3D guardados al montar cada vista

vista('lavado', () => {
  calle.visible = false; casa.visible = true; fuera(otro, rojo);
  pon(azul, 0.6, -2.5, Math.PI / 2);
  luz({ ...TARDE, mira: [0, 0, -2] });
  mira([3.2, 3.0, 9.6], [0.6, 1.3, -2.5], 48);
  P.puerta = [0.4, 1.0, -1.0];
});
vista('calle', () => {
  calle.visible = true; casa.visible = false; fuera(otro, rojo);
  pon(azul, 0, -1.5, Math.PI / 2 - 0.55);
  luz({ ...TARDE, mira: [0, 0, -1] });
  mira([2.2, 3.4, 12.5], [0, 1.2, -1.2], 46);
  P.lado = mundo(azul.ruedas[0]);
});
vista('rueda', () => {
  calle.visible = true; casa.visible = false; fuera(otro, rojo);
  pon(azul, 0, -1.5, Math.PI / 2);
  luz({ ...TARDE, mira: [2, 0, 0] });
  const r = mundo(azul.ruedas[0]);
  mira([r[0] + 2.0, 1.15, r[2] + 4.2], [r[0], 0.8, r[2]], 40);
  P.rueda = r;
  P.ruedaArriba = [r[0], r[1] + azul.D.ruedaR, r[2]];
});
vista('carretera', () => {
  calle.visible = true; casa.visible = false; fuera(rojo);
  pon(azul, -5.5, -0.6, -Math.PI / 2);
  otro.visible = true; otro.position.set(2.5, 0, 2.8); otro.rotation.set(0, -Math.PI / 2, 0); otro.updateMatrixWorld(true);
  luz({ ...TARDE, solPos: [10, 9, 12], mira: [-4, 0, 0] });
  mira([12, 3.4, 2.2], [-5, 1.3, -1.2], 44);
  P.ruedaAzul = mundo(azul.ruedas[2]);
  P.otro = [2.5, 1.6, 2.8];
});
vista('atras', () => {
  calle.visible = true; casa.visible = false; fuera(rojo, azul);
  otro.visible = true; otro.position.set(2.5, 0, 2.8); otro.rotation.set(0, -Math.PI / 2, 0); otro.updateMatrixWorld(true);
  luz({ ...TARDE, solPos: [-14, 8, 10], mira: [0, 0, 0] });
  mira([-5.5, 2.6, 5.6], [2.5, 1.6, 2.6], 42);
  P.parabrisas = otro.localToWorld(new THREE.Vector3(0, 1.85, 0.9)).toArray();
});
vista('pacoRueda', () => {
  calle.visible = true; casa.visible = false; fuera(otro, azul);
  pon(rojo, 0.5, -1.5, Math.PI / 2);
  luz({ ...TARDE, mira: [0, 0, 0] });
  const r = mundo(rojo.ruedas[2]);
  mira([r[0] + 1.3, 1.05, r[2] + 3.7], [r[0] - 0.4, 0.7, r[2]], 40);
  P.ruedaP = r;
  P.guarda = rojo.g.localToWorld(new THREE.Vector3(-(rojo.D.ancho(-3.08) - 0.27), 0.4, rojo.D.ejeT - rojo.D.ruedaR - 0.12)).toArray();
});
vista('dos', () => {
  calle.visible = false; casa.visible = true; fuera(otro);
  pon(azul, -3.7, -2.2, 0.12);
  pon(rojo, 3.7, -2.2, -0.12);
  luz({ ...TARDE, mira: [0, 0, -2] });
  mira([0, 3.3, 13.5], [0, 1.5, -1.5], 46);
  P.azul = [-3.7, 1.4, -1.2];
  P.rojo = [3.7, 1.4, -1.2];
});

// ---------------------------------------------------------------- atrezo 2D
const en = (x, y, s, g, fn) => { cx.save(); cx.translate(x, y); cx.rotate(g); cx.scale(s, s); fn(); cx.restore(); };
const mano = (x, y, s, [hx, hy]) => [x + hx * s, y - 0.95 * s + hy * s];
function esponja(x, y, s = 1, g = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => cx.roundRect(-70, -45, 140, 90, 22), '#ffd23f', 8);
    cx.fillStyle = '#e0a91a';
    for (const [a, b, r] of [[-35, -10, 9], [10, 15, 7], [40, -18, 8], [-12, 24, 6], [32, 24, 5]]) { cx.beginPath(); cx.arc(a, b, r, 0, 7); cx.fill(); }
  });
}
function burbujas(t, x, y, n = 12, r = 70) {
  cx.save();
  cx.lineWidth = 5;
  cx.strokeStyle = 'rgba(20,30,50,.55)';
  for (let i = 0; i < n; i++) {
    const f = (t * 0.6 + i * 0.173) % 1;
    const rr = (10 + (i % 4) * 8) * (1 - f * 0.3);
    cx.beginPath(); cx.arc(x + Math.sin(i * 5.1) * r * 1.6, y - f * r * 3, rr, 0, 7);
    cx.fillStyle = 'rgba(255,255,255,.78)'; cx.fill(); cx.stroke();
  }
  cx.restore();
}
function cubo(x, y, s = 1) {
  en(x, y, s, 0, () => {
    forma(cx, () => { cx.moveTo(-80, -150); cx.lineTo(80, -150); cx.lineTo(62, 0); cx.lineTo(-62, 0); cx.closePath(); }, '#2f7fd1', 9);
    trazo(cx, [[-80, -150], [-40, -250], [40, -250], [80, -150]], 8);
    for (const [a, r] of [[-50, 30], [-10, 38], [35, 32], [62, 22]]) forma(cx, () => cx.arc(a, -150, r, 0, 7), '#fff', 6);
  });
}
function bolsaP(x, y, s = 1, g = 0, infla = 1) {
  en(x, y, s, g, () => {
    forma(cx, () => { cx.moveTo(-90, -40); cx.quadraticCurveTo(-90 - 40 * infla, 80, -70, 150); cx.quadraticCurveTo(0, 178, 70, 150); cx.quadraticCurveTo(90 + 40 * infla, 80, 90, -40); cx.closePath(); }, 'rgba(244,247,252,.94)', 8);
    trazo(cx, [[-90, -40], [-100, -130], [-38, -130], [-36, -40]], 8);
    trazo(cx, [[36, -40], [38, -130], [100, -130], [90, -40]], 8);
    trazo(cx, [[-40, 20], [-22, 100]], 4, 'rgba(110,120,140,.7)');
    trazo(cx, [[30, 5], [46, 96]], 4, 'rgba(110,120,140,.7)');
  });
}
function cinta(x, y, s = 1, g = 0) { en(x, y, s, g, () => forma(cx, () => cx.roundRect(-75, -18, 150, 36, 4), '#b9b2a2', 5)); }
function guarda2d(x, y, s = 1, g = 0) {
  en(x, y, s, g, () => {
    forma(cx, () => { cx.moveTo(-60, -90); cx.lineTo(60, -90); cx.quadraticCurveTo(78, 0, 62, 92); cx.quadraticCurveTo(0, 104, -62, 92); cx.quadraticCurveTo(-78, 0, -60, -90); cx.closePath(); }, '#1b1c22', 8);
    cx.strokeStyle = '#41444f';
    cx.lineWidth = 8;
    for (const yy of [-35, 5, 45]) { cx.beginPath(); cx.moveTo(-38, yy); cx.lineTo(38, yy); cx.stroke(); }
    cx.fillStyle = '#c9cdd4';
    for (const a of [-36, 36]) { cx.beginPath(); cx.arc(a, -68, 8, 0, 7); cx.fill(); }
  });
}
function taladro(x, y, s = 1) {
  en(x, y, s, 0, () => {
    forma(cx, () => cx.roundRect(-120, -55, 180, 95, 28), '#f0a030', 9);
    forma(cx, () => cx.roundRect(-75, 30, 66, 130, 20), '#2a2f45', 9);
    forma(cx, () => cx.roundRect(58, -26, 44, 40, 8), '#9aa0aa', 7);
    trazo(cx, [[100, -6], [200, -6]], 14, '#c9cdd4');
    cx.lineCap = 'round';
    cx.lineWidth = 34;
    cx.strokeStyle = '#ff3b3b';
    cx.beginPath(); cx.arc(30, 20, 205, 0, 7); cx.stroke();
    cx.beginPath(); cx.moveTo(-115, 165); cx.lineTo(175, -125); cx.stroke();
  });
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
function sudor(t, x, y, s) {
  for (const [a, b, f] of [[-0.75, -2.2, 0], [0.8, -2.35, 0.5]]) {
    const v = (t * 1.4 + f) % 1;
    forma(cx, () => { const px = x + a * s, py = y + b * s + v * s * 0.4; cx.moveTo(px, py - 30); cx.quadraticCurveTo(px + 18, py, px, py + 12); cx.quadraticCurveTo(px - 18, py, px, py - 30); }, '#7fd3ff', 5);
  }
}
// flechas de giro alrededor de una rueda en pantalla
function giro(t, x, y, r) {
  cx.save();
  cx.lineCap = 'round';
  cx.lineWidth = 18;
  cx.strokeStyle = '#fff';
  for (let i = 0; i < 2; i++) {
    const a = t * 6 + i * Math.PI;
    cx.beginPath(); cx.arc(x, y, r * 1.25, a, a + 1.6); cx.stroke();
    const fx = x + Math.cos(a + 1.6) * r * 1.25, fy = y + Math.sin(a + 1.6) * r * 1.25;
    const d = a + 1.6 + Math.PI / 2;
    cx.beginPath(); cx.moveTo(fx + Math.cos(d - 2.5) * 40, fy + Math.sin(d - 2.5) * 40); cx.lineTo(fx, fy); cx.lineTo(fx + Math.cos(d + 2.5) * 40, fy + Math.sin(d + 2.5) * 40); cx.stroke();
  }
  cx.restore();
}
const MANCHAS = Array.from({ length: 16 }, (_, i) => [Math.sin(i * 12.3) * 330, Math.cos(i * 7.7) * 150, 26 + (i % 5) * 9, i * 0.06]);
function salpicones(t, desde, x, y, s = 1) {
  manchas(cx, MANCHAS.map(([a, b, r, d]) => [x + a * s, y + b * s, r * s * salta((t - desde - d) / 0.25)]));
}

// ---------------------------------------------------------------- planos
const tSucio = palabra('gancho', 'sucio');
const tCaida = palabra('fallo', 'una');
const golpes = [[L.grito.t0, 16], [palabra('fallo', 'parabrisas'), 22], [L.producto.t0, 8]];

arranca({
  golpes,
  ficha: {
    nombre: ['Guardabarros x4', 'para Model Y Juniper'],
    precio: '27,99 €',
    fecha: '02/12',
    modelos: ['Model Y Juniper 2025-2026 (según el vendedor)', 'Se ponen sin taladrar'],
    dibujo: () => { [[420, 700, -0.12], [500, 660, -0.04], [580, 660, 0.04], [660, 700, 0.12]].forEach(([x, y, g]) => guarda2d(x, y, 0.85, g)); },
  },
  planos: [
    // 1. gancho: Ramón frotando un coche que sigue lleno de barro
    [0, (t, k) => {
      const o = { z: 1.12, x: 0.5, y: 0.55, pan: [0.03, 0] };
      fondo('lavado', k, o);
      const [px, py] = donde('lavado', P.puerta, o, k);
      burbujas(t, px, py, 14, 90);
      cubo(610, 1790, 0.95);
      const hx = 0.95 + 0.12 * Math.sin(t * 13), hy = -0.75 + 0.18 * Math.cos(t * 13);
      pj('ramon', t, 290, 1790, 255, { cara: 'enfado', mira: 0.8, der: [hx, hy, 'puno'] });
      const [mx, my] = mano(290, 1790, 255, [hx, hy]);
      esponja(mx + 20, my - 10, 0.9, Math.sin(t * 13) * 0.3);
      cartel(t, palabra('gancho', 'tres') - 0.1, 'LUN · MIÉ · VIE', 690, 560, 62, '#fff7d6', '#14141a', -0.05);
    }],
    // 2. «Y siempre está sucio»: primer plano del barro
    [palabra('gancho', 'siempre') - 0.1, (t, k) => {
      fondo('lavado', k, { z: 2.1, x: 0.56, y: 0.6 });
      salpicones(t, tSucio - 0.1, 560, 980, 1.2);
      pj('ramon', t, 900, 2050, 300, { cara: 'triste', mira: -0.8, izq: [-0.8, -0.4, 'puno'] });
      esponja(...mano(900, 2050, 300, [-0.8, -0.4]), 0.9, 0.4);
    }],
    // 3. grito
    ['grito', (t, k) => {
      fondo('lavado', k, { z: 1.7, x: 0.45, y: 0.6 });
      rayas(t, 540, 1000, 0.8);
      pj('ramon', t, 540, 2080, 430, { cara: 'enfado', izq: [-0.95, -1.05, 'abierta'], der: [0.95, -1.05, 'abierta'], bote: 0.08 });
    }],
    // 4. contexto: invierno
    ['contexto', (t, k) => {
      fondo('calle', k, { z: 1.08, x: 0.5, y: 0.52, pan: [-0.03, 0] });
      cartel(t, L.contexto.t0 + 0.05, '❄ INVIERNO', 540, 560, 76, '#e8f4ff', '#14243a', -0.04);
    }],
    // 5. «cada rueda es una manguera de barro»
    [palabra('contexto', 'rueda') - 0.15, (t, k) => {
      const o = { z: 1.05, x: 0.5, y: 0.55 };
      fondo('rueda', k, o);
      const [rx, ry] = donde('rueda', P.rueda, o, k), [, ra] = donde('rueda', P.ruedaArriba, o, k);
      cartel(t, palabra('contexto', 'manguera') - 0.1, '= MANGUERA DE BARRO', 540, 520, 60, '#ffe7c2', '#3b1f0a', 0.03);
      salpica(t, rx - (ry - ra) * 0.6, ry + (ry - ra) * 0.75, -2.5, 0.9, '#6b4423', 20, 1);
    }],
    // 6. «gira, recoge el agua sucia»
    [palabra('contexto', 'gira') - 0.1, (t, k) => {
      const o = { z: 1.35, x: 0.55, y: 0.6 };
      fondo('rueda', k, o);
      const [rx, ry] = donde('rueda', P.rueda, o, k), [, ra] = donde('rueda', P.ruedaArriba, o, k);
      giro(t, rx, ry, ry - ra);
      salpica(t, rx - (ry - ra) * 0.7, ry + (ry - ra) * 0.7, -2.2, 1.3, '#6b4423', 34, 1.7);
      salpica(t + 0.3, rx + (ry - ra) * 0.6, ry + (ry - ra) * 0.85, -1.1, 0.8, '#8fb8d8', 16, 2.3);
    }],
    // 7. «y la lanza contra tu propia carrocería»
    [palabra('contexto', 'lanza') - 0.1, (t, k) => {
      const o = { z: 1.5, x: 0.48, y: 0.58 };
      fondo('calle', k, o);
      const [lx, ly] = donde('calle', P.lado, o, k);
      salpicones(t, palabra('contexto', 'lanza'), lx + 160, ly - 170, 1.1);
      salpica(t, lx, ly + 60, -2.0, 1.2, '#6b4423', 26, 3.1);
    }],
    // 8. el plan de Ramón
    ['plan', (t, k) => {
      fondo('calle', k, { z: 1.3, x: 0.62, y: 0.55 });
      pj('ramon', t, 560, 1880, 330, { cara: 'chulo', mira: 0.5, der: [0.9, -1.0, 'puno'] });
      const [mx, my] = mano(560, 1880, 330, [0.9, -1.0]);
      bolsaP(mx + 10, my + 150, 0.95, 0.15 * Math.sin(t * 4), 1 + 0.1 * Math.sin(t * 6));
    }],
    // 9. «le pego unas bolsas de plástico a las ruedas»
    [palabra('plan', 'pego') - 0.1, (t, k) => {
      const o = { z: 1.2, x: 0.52, y: 0.58 };
      fondo('rueda', k, o);
      const [rx, ry] = donde('rueda', P.rueda, o, k), [, ra] = donde('rueda', P.ruedaArriba, o, k);
      const r = ry - ra, e = salta((t - palabra('plan', 'bolsas')) / 0.3);
      if (e > 0) {
        bolsaP(rx + r * 0.1, ry - r * 0.1, (r / 175) * e, 0.1, 1.2);
        cinta(rx - r * 0.4, ry - r * 0.55, r / 150, -0.6);
        cinta(rx + r * 0.45, ry + r * 0.4, r / 150, 0.5);
      }
      pj('ramon', t, 170, 1900, 230, { cara: 'chulo', mira: 0.8, der: [0.75, -1.25, 'indice'] });
    }],
    // 10. «las bolsas duraron doscientos metros»
    ['fallo', (t, k) => {
      const o = { z: 1.15, x: 0.45, y: 0.55, pan: [0.03, 0] };
      fondo('carretera', k, o);
      const [bx, by] = donde('carretera', P.ruedaAzul, o, k);
      const suelta = palabra('fallo', 'metros') + 0.2;
      const v = clamp((t - suelta) / 0.9);
      bolsaP(bx + v * 520, by - 40 - v * 380 + Math.sin(t * 18) * 10, 0.55 + v * 0.6, Math.sin(t * 14) * 0.5 + v * 3, 1.2);
      cartel(t, palabra('fallo', 'doscientos') - 0.1, '200 m', 540, 560, 96, '#fff7d6', '#14141a', 0.04);
      cx.save(); cx.strokeStyle = 'rgba(255,255,255,.55)'; cx.lineWidth = 8;
      for (let i = 0; i < 9; i++) { const y = 1250 + i * 60, x = ((t * 1400 + i * 260) % 1500) - 200; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x + 160, y); cx.stroke(); }
      cx.restore();
    }],
    // 11. «una acabó en el parabrisas del coche de atrás»
    [tCaida - 0.1, (t, k) => {
      const o = { z: 1.0, x: 0.5, y: 0.5 };
      fondo('atras', k, o);
      const [px, py] = donde('atras', P.parabrisas, o, k);
      const tg = palabra('fallo', 'parabrisas');
      const v = ease((t - tCaida) / Math.max(0.2, tg - tCaida));
      bolsaP(px - (1 - v) * 600, py - (1 - v) * 520, 0.9 + v * 0.9, (1 - v) * 4 + 0.05, 1.4);
      if (t > tg) texto('¡PLOF!', 760, 640, 120, '#ffe14d', salta((t - tg) / 0.25));
    }],
    // 12. Paco con el guardabarros
    ['producto', (t, k) => {
      fondo('dos', k, { z: 1.7, x: 0.7, y: 0.56 });
      brillos(t, 650, 900, 260, 7);
      pj('paco', t, 420, 1830, 300, { cara: 'chulo', mira: 0.7, der: [0.95, -1.1, 'puno'] });
      const [mx, my] = mano(420, 1830, 300, [0.95, -1.1]);
      guarda2d(mx + 30, my - 70, 1.25, 0.12 * Math.sin(t * 3));
    }],
    // 13. «paran el barro y las piedrecitas»
    [palabra('producto', 'paran') - 0.1, (t, k) => {
      const o = { z: 1.1, x: 0.5, y: 0.58 };
      fondo('pacoRueda', k, o);
      const [rx, ry] = donde('pacoRueda', P.ruedaP, o, k), [gx] = donde('pacoRueda', P.guarda, o, k);
      // el barro sale de la rueda y choca con el guardabarros: no pasa de ahí
      cx.save(); cx.beginPath(); cx.rect(gx + 20, -100, W + 200, 2200); cx.clip();
      salpica(t, rx - 30, ry + 120, Math.PI + 0.3, 0.75, '#6b4423', 26, 1.3);
      cx.restore();
      cartel(t, palabra('producto', 'barro') - 0.05, 'BARRO ✋', 540, 520, 70, '#e8ffe9', '#0f3a17', -0.03);
      cartel(t, palabra('producto', 'piedrecitas') - 0.1, 'PIEDRAS ✋', 540, 650, 70, '#e8ffe9', '#0f3a17', 0.03);
    }],
    // 14. «justo detrás de cada rueda»
    [palabra('producto', 'detrás') - 0.1, (t, k) => {
      const o = { z: 1.7, x: 0.42, y: 0.6 };
      fondo('pacoRueda', k, o);
      const [gx, gy] = donde('pacoRueda', P.guarda, o, k);
      cx.save(); cx.strokeStyle = '#ffe14d'; cx.lineWidth = 14; cx.beginPath(); cx.arc(gx, gy, 150 + 10 * Math.sin(t * 8), 0, 7); cx.stroke(); cx.restore();
      texto('x4', gx + 210, gy - 180, 140, '#ffe14d', salta((t - palabra('producto', 'cada')) / 0.3));
    }],
    // 15. «Son para el Model Y Juniper»
    ['modelo', (t, k) => {
      fondo('dos', k, { z: 1.3, x: 0.6, y: 0.52 });
      tinte('#140a04', 0.25);
      foco(640, 860, 330);
      [[520, 900, -0.12], [600, 850, -0.04], [680, 850, 0.04], [760, 900, 0.12]].forEach(([x, y, g], i) => guarda2d(x, y, 0.95 * salta((t - L.modelo.t0 - i * 0.07) / 0.3), g));
      pj('paco', t, 220, 1900, 255, { cara: 'feliz', mira: 0.8, der: [0.8, -1.25, 'indice'] });
      cartel(t, palabra('modelo', 'model') - 0.1, 'MODEL Y JUNIPER', 600, 450, 66, '#ffe14d', '#14141a', -0.02);
    }],
    // 16. «y se ponen sin taladrar»
    [palabra('modelo', 'sin') - 0.15, (t, k) => {
      fondo('pacoRueda', k, { z: 1.25, x: 0.5, y: 0.55 });
      tinte('#140a04', 0.2);
      taladro(560, 820, 1.05 * salta((t - palabra('modelo', 'sin') + 0.1) / 0.3));
      pj('paco', t, 800, 1880, 270, { cara: 'risa', mira: -0.6, izq: [-0.8, -1.1, 'abierta'] });
    }],
    // 17. remate: Paco limpio una vez al mes
    ['remate', (t, k) => {
      const o = { z: 1.12, x: 0.5, y: 0.55 };
      fondo('dos', k, o);
      const [ax, ay] = donde('dos', P.rojo, o, k);
      brillos(t, ax, ay, 220, 6);
      pj('paco', t, 760, 1850, 230, { cara: 'chulo', mira: -0.3 });
      pj('ramon', t, 300, 1850, 230, { cara: 'duda', mira: 0.6 });
      cartel(t, palabra('remate', 'una') - 0.1, '1 LAVADO / MES', 760, 600, 58, '#e8ffe9', '#0f3a17', 0.04);
    }],
    // 18. «Ramón ya va por el cuarto lavado esta semana»
    [palabra('remate', 'ramón') - 0.1, (t, k) => {
      fondo('lavado', k, { z: 1.35, x: 0.48, y: 0.57 });
      const hx = 0.95 + 0.14 * Math.sin(t * 16), hy = -0.75 + 0.2 * Math.cos(t * 16);
      pj('ramon', t, 380, 1840, 290, { cara: 'triste', mira: 0.8, der: [hx, hy, 'puno'] });
      esponja(...mano(380, 1840, 290, [hx, hy]), 1, Math.sin(t * 16) * 0.3);
      sudor(t, 380, 1840, 290);
      burbujas(t, 700, 1150, 10, 80);
      cartel(t, palabra('remate', 'cuarto') - 0.1, '4.º LAVADO', 700, 580, 72, '#ffe2e2', '#5a0f0f', -0.05);
    }],
    // 19. «Oye… ¿me pasas el enlace?»
    ['enlace', (t, k) => {
      fondo('dos', k, { z: 1.8, x: 0.3, y: 0.56 });
      pj('ramon', t, 540, 2010, 410, { cara: t > L.enlace.t1 ? 'feliz' : 'duda', ladea: -0.06, izq: [-0.2, -0.4, 'puno'], der: [0.2, -0.4, 'puno'] });
    }],
  ],
});
